"""Score the supplemental attribution answer key against a CycloneDX JSON report."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import unquote


BASE = Path(__file__).resolve().parent
POLICY_PROPERTIES = {
    "resource": "infrastructureResource",
    "field": "infrastructureField",
    "state": "policyResolution",
    "value": "tlsPolicy",
    "reference": "policyReference",
    "reference_state": "policyReferenceResolution",
    "minimum_tls_version": "tlsMinimumVersion",
    "maximum_tls_version": "tlsMaximumVersion",
    "validation_hostname": "tlsValidationHostname",
    "vendor_source": "tlsProtocolSource",
}


def path_key(value: str) -> str:
    path = PurePosixPath(value.replace("\\", "/"))
    if path.is_absolute() or ".." in path.parts:
        return ""
    text = path.as_posix()
    for prefix in ("attribution/corpus/", "corpus/"):
        if text.startswith(prefix):
            return text.removeprefix(prefix)
    return text


def props(component: dict) -> dict:
    return {p["name"]: p.get("value") for p in component.get("properties", [])}


def metric(correct: int, total: int) -> dict:
    return {"numerator": correct, "denominator": total, "percent": round(100 * correct / total, 1) if total else None}


def walk(components: list[dict]):
    for component in components:
        yield component
        yield from walk(component.get("components", []))


def family(component: dict) -> str:
    name = component.get("name", "").upper().replace("_", "-")
    crypto = component.get("cryptoProperties", {}).get("algorithmProperties", {})
    mode = str(crypto.get("mode", "")).upper()
    parameter = str(crypto.get("parameterSetIdentifier", "")).upper()
    if name == "AES" and (mode == "GCM" or parameter.endswith("-GCM")):
        return "AES-GCM"
    if name in {"SHA256", "SHA-256"}:
        return "SHA-256"
    return name


def package(component: dict) -> tuple[str, str | None]:
    purl = component.get("purl", "").split("#", 1)[0].split("?", 1)[0]
    key, _, version = purl.partition("@")
    if key.lower().startswith("pkg:pypi/"):
        key = "pkg:pypi/" + re.sub(r"[-_.]+", "-", unquote(key.split("/", 1)[1]).lower())
    return key, unquote(version) or None


class Evidence:
    def __init__(self, bom: dict):
        root = bom.get("metadata", {}).get("component", {})
        self.nodes = {}
        self.sites = defaultdict(list)
        self.parents = defaultdict(set)
        self.depends_on = defaultdict(set)
        self.providers = defaultdict(set)
        for component in walk([root, *bom.get("components", [])]):
            ref = component.get("bom-ref")
            if ref:
                if ref in self.nodes:
                    raise ValueError(f"Duplicate bom-ref {ref!r}")
                self.nodes[ref] = component
            for occurrence in component.get("evidence", {}).get("occurrences", []):
                loc, line = occurrence.get("location", ""), occurrence.get("line")
                if loc and isinstance(line, int) and line > 0:
                    self.sites[path_key(loc), line].append(component)
        self.applications = {}
        for ref, component in self.nodes.items():
            if component.get("type") != "application":
                continue
            app_path = props(component).get("qci:applicationPath")
            if app_path:
                self.applications[ref] = path_key(app_path)
            elif ref == root.get("bom-ref"):
                self.applications[ref] = "."
        for row in bom.get("dependencies", []):
            ref = row["ref"]
            for target in row.get("dependsOn", []):
                self.depends_on[ref].add(target)
                if ref in self.applications:
                    self.parents[target].add(ref)
            if self.nodes.get(ref, {}).get("type") == "library":
                for target in row.get("provides", []):
                    self.providers[target].add(ref)

    def scopes(self, component: dict) -> set[str]:
        properties = props(component)
        result = {self.applications[ref] for ref in self.parents[component.get("bom-ref")]}
        if ref := properties.get("qci:applicationRef"):
            # A flat root edge is compatible with an explicit application assignment.
            result.discard(".")
            result.add(self.applications.get(ref, f"unresolved:{ref}"))
        if path := properties.get("qci:applicationPath"):
            result.add(path_key(path))
        return result

    def links(self, component: dict) -> set[str]:
        ref = component.get("bom-ref")
        links = set(self.providers[ref])
        links.update(
            target for target in self.depends_on[ref]
            if self.nodes.get(target, {}).get("type") == "library"
        )
        if explicit := props(component).get("qci:libraryRef"):
            links.add(explicit)
        return links


def _graph_case(case: dict, components: list[dict], evidence: Evidence) -> dict:
    expected = case["expected"]
    library = expected["library"]
    app = expected["application"]
    findings = [
        c for c in components if c.get("type") == "cryptographic-asset" and family(c) == expected["finding"]
    ]
    app_claims = sorted({scope for c in findings for scope in evidence.scopes(c)})
    app_matches = app in app_claims
    asserted = defaultdict(set)
    for finding in findings:
        for target in evidence.links(finding):
            asserted[target].add(frozenset(evidence.scopes(finding)))

    links = []
    for ref, finding_scopes in sorted(asserted.items()):
        component = evidence.nodes.get(ref, {})
        identity, purl_version = package(component)
        library_apps = evidence.scopes(component)
        properties = props(component)
        correct = (
            library["state"] == "known" and component.get("type") == "library"
            and identity == library["purl"]
            and finding_scopes == {frozenset({app})} and library_apps == {app}
        )
        versions = sorted({v for v in (purl_version, component.get("version")) if isinstance(v, str) and v})
        source = properties.get("qci:versionSource")
        version_state = properties.get("qci:versionStatus")
        expected_source = library.get("version_source") or library.get("dependency_source")
        version_correct = (
            correct and library.get("version") is not None and versions == [library["version"]]
            and version_state == library.get("version_state")
            and expected_source is not None and path_key(source or "") == expected_source["path"]
        )
        links.append({
            "ref": ref, "purl": identity or None, "application_claims": sorted(library_apps),
            "correct": correct, "reported_versions": versions, "version_state": version_state,
            "version_source": source, "version_correct": version_correct,
            "version_overclaim": bool(versions and library.get("version") is None),
        })

    implementation = library.get("implementation_site")
    implementation_matched = bool(implementation and any(link["correct"] for link in links) and any(
        path_key(props(c).get("qci:implementationPath") or "") == implementation["path"]
        and str(props(c).get("qci:implementationLine", "")) == str(implementation["line"])
        for c in findings
    ))
    return {
        "id": case["id"], "kind": "graph", "site": case["site"],
        "finding_detected": bool(findings),
        "expected_application": app, "application_claims": app_claims, "application_matched": app_matches,
        "expected_library_state": library["state"], "expected_version": library.get("version"),
        "links": links,
        "implementation_expected": implementation is not None,
        "implementation_matched": implementation_matched,
    }


def _policy_assertions(case: dict, components: list[dict]) -> dict:
    expected = case["expected"]
    policy = expected.get("policy")
    required = {}
    if policy:
        required = {name: policy[name] for name in POLICY_PROPERTIES if name in policy}
        if source := policy.get("value_source"):
            required["value_source_path"] = source["path"]
            required["value_source_line"] = str(source["line"])

    claims = []
    seen = set()
    for component in components:
        p = props(component)
        is_policy = (
            any(f"qci:{name}" in p for name in POLICY_PROPERTIES.values())
            or component.get("cryptoProperties", {}).get("assetType") == "protocol"
        )
        if not is_policy:
            continue
        values = {name: p.get(f"qci:{prop}") or None for name, prop in POLICY_PROPERTIES.items()}
        if source_path := p.get("qci:policyValuePath"):
            values["value_source_path"] = path_key(source_path)
        if source_line := p.get("qci:policyValueLine"):
            values["value_source_line"] = str(source_line)
        signature = (component.get("name", ""), tuple(values.items()))
        if signature in seen:
            continue
        seen.add(signature)

        conflicts = [key for key, want in required.items() if values.get(key) is not None and values[key] != want]
        missing = [key for key, want in required.items() if want is not None and values.get(key) is None]
        outcome = "incorrect" if not policy or conflicts else "partial" if missing else "correct"
        claims.append({
            "name": component.get("name"), "outcome": outcome, "conflicts": conflicts,
            "missing": missing, "values": values,
        })
    observed = {claim["outcome"] for claim in claims}
    outcome = (
        ("false_positive" if claims else "clean") if not policy
        else next((label for label in ("correct", "incorrect", "partial") if label in observed), "missing")
    )
    return {"id": case["id"], "kind": "policy" if policy else "negative", "site": case["site"],
            "outcome": outcome, "assertions": claims}


def evaluate(bom: dict, answer_key: dict) -> dict:
    if bom.get("bomFormat") != "CycloneDX":
        raise ValueError("Expected a CycloneDX JSON report")
    if answer_key.get("schema_version") != 1:
        raise ValueError("Unsupported attribution answer-key version")
    evidence = Evidence(bom)
    rows = []
    for case in answer_key["cases"]:
        site = case["site"]
        components = evidence.sites[path_key(site["path"]), site["line"]]
        if "library" in case["expected"]:
            rows.append(_graph_case(case, components, evidence))
        else:
            rows.append(_policy_assertions(case, components))
    graph = [r for r in rows if r["kind"] == "graph"]
    policy = [r for r in rows if r["kind"] == "policy"]
    negatives = [r for r in rows if r["kind"] == "negative"]
    known = [r for r in graph if r["expected_library_state"] == "known"]
    versions = [r for r in known if r["expected_version"] is not None]
    valid_version_reports = [link for r in versions for link in r["links"] if link["correct"] and link["reported_versions"]]
    links = [link for r in graph for link in r["links"]]

    return {
        "score_version": 1,
        "summary": {
            "graph_finding_coverage": metric(sum(r["finding_detected"] for r in graph), len(graph)),
            "application_coverage": metric(sum(r["application_matched"] for r in graph), len(graph)),
            "application_accuracy": metric(sum(r["application_matched"] for r in graph),
                                           sum(len(r["application_claims"]) for r in graph)),
            "library_link_coverage": metric(sum(any(link["correct"] for link in r["links"]) for r in known), len(known)),
            "library_link_precision": metric(sum(link["correct"] for link in links), len(links)),
            "version_coverage": metric(sum(any(link["correct"] and link["reported_versions"] for link in r["links"])
                                           for r in versions), len(versions)),
            "version_accuracy": metric(sum(link["version_correct"] for link in valid_version_reports), len(valid_version_reports)),
            "version_overclaims": sum(link["version_overclaim"] for link in links),
            "wrapper_evidence_coverage": metric(sum(r["implementation_matched"] for r in graph),
                                                sum(r["implementation_expected"] for r in graph)),
            "policy_full_coverage": metric(sum(r["outcome"] == "correct" for r in policy), len(policy)),
            "policy_outcomes": dict(sorted(Counter(r["outcome"] for r in policy).items())),
            "incorrect_policy_assertions": sum(a["outcome"] == "incorrect" for r in policy for a in r["assertions"]),
            "negative_sites_with_assertions": sum(bool(r["assertions"]) for r in negatives),
            "negative_sites": len(negatives),
        },
        "cases": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cbom", type=Path)
    parser.add_argument("--cases", type=Path, default=BASE / "expected/cases.json")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(json.loads(args.cbom.read_text()), json.loads(args.cases.read_text()))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    output = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.write_text(output)
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
