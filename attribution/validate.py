"""Validate fixture labels and source anchors without running a scanner."""

import ast
import json
from pathlib import Path


BASE = Path(__file__).resolve().parent
CORPUS = BASE / "corpus"


def check_site(site: dict) -> tuple[str, int]:
    path = site["path"]
    line = site["line"]
    resolved = (CORPUS / path).resolve()
    if Path(path).is_absolute() or not resolved.is_relative_to(CORPUS.resolve()):
        raise ValueError(f"Source anchor leaves the fixture corpus: {path}")
    source = resolved.read_text().splitlines()
    if not isinstance(line, int) or not 1 <= line <= len(source) or source[line - 1].strip() != site["text"]:
        raise ValueError(f"Stale source anchor: {path}:{line}")
    return path, line


def main() -> None:
    corpus = json.loads((BASE / "expected/cases.json").read_text())
    if corpus["schema_version"] != 1:
        raise ValueError("Unsupported attribution answer-key version")
    ids = set()
    sites = set()
    for case in corpus["cases"]:
        case_id = case["id"]
        site = check_site(case["site"])
        if case_id in ids or site in sites:
            raise ValueError(f"Duplicate case ID or evidence site: {case_id}")
        ids.add(case_id)
        sites.add(site)

        expected = case["expected"]
        if "library" in expected:
            app = Path(expected["application"])
            scope = (CORPUS / app).resolve()
            if app.is_absolute() or not scope.is_relative_to(CORPUS.resolve()) or not scope.is_dir():
                raise ValueError(f"Invalid expected application: {case_id}")
            if not (CORPUS / site[0]).resolve().is_relative_to(scope):
                raise ValueError(f"Finding is outside its expected application: {case_id}")
            library = expected["library"]
            state = library["state"]
            if state not in {"known", "ambiguous", "not_applicable"}:
                raise ValueError(f"Invalid library state: {case_id}")
            if state == "known":
                if not library["purl"]:
                    raise ValueError(f"Missing expected library identity: {case_id}")
                version_state = library["version_state"]
                version = library["version"]
                if version_state not in {"declared", "resolved", "unknown"} or (
                    (version is None) != (version_state == "unknown")
                ):
                    raise ValueError(f"Invalid library version evidence: {case_id}")
                check_site(library["dependency_source"])
                if version_state == "resolved":
                    check_site(library["version_source"])
                if implementation := library.get("implementation_site"):
                    check_site(implementation)
            elif library["purl"] is not None or library["version"] is not None:
                raise ValueError(f"Unknown or inapplicable library has an exact identity: {case_id}")
        elif "policy" in expected:
            policy = expected["policy"]
            if policy["state"] not in {"declared", "resolved", "unknown"}:
                raise ValueError(f"Invalid policy state: {case_id}")
            if policy["state"] == "unknown" and (
                policy.get("value") is not None or policy.get("minimum_tls_version") is not None
            ):
                raise ValueError(f"Unknown policy asserts a value or minimum TLS version: {case_id}")
            if policy["state"] == "resolved" or policy.get("reference_state") == "resolved":
                check_site(policy["value_source"])
        elif not expected.get("no_finding"):
            raise ValueError(f"Case lacks a scoring expectation: {case_id}")

    for path in CORPUS.rglob("*.py"):
        ast.parse(path.read_text(), filename=str(path))
    print(f"Validated {len(ids)} attribution cases and their source anchors.")


if __name__ == "__main__":
    main()
