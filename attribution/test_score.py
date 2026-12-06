"""Regression checks for the supplemental scorer using small CycloneDX reports."""

import json
from pathlib import Path
import unittest

from score import evaluate


def component(ref, kind, name, *, location=None, fields=None, **extra):
    output = {"bom-ref": ref, "type": kind, "name": name, **extra}
    if location:
        path, line = location
        output["evidence"] = {"occurrences": [{"location": path, "line": line}]}
    if fields:
        output["properties"] = [{"name": f"qci:{key}", "value": value} for key, value in fields.items()]
    return output


def score(cases, components=(), dependencies=()):
    return evaluate({
        "bomFormat": "CycloneDX",
        "metadata": {"component": component("project", "application", "test")},
        "components": list(components),
        "dependencies": list(dependencies),
    }, {"schema_version": 1, "cases": cases})


def graph_case(library_state="known", version="1.2"):
    scope = "apps/checkout"
    library = {"state": library_state, "purl": "pkg:pypi/cryptography" if library_state == "known" else None,
               "version": version, "version_state": "declared" if version else "unknown",
               "dependency_source": {"path": f"{scope}/requirements.txt", "line": 1}}
    return {"id": "G", "site": {"path": f"{scope}/worker.py", "line": 7},
            "expected": {"finding": "AES-GCM", "application": scope, "library": library}}


class GraphScoring(unittest.TestCase):
    def setUp(self):
        self.app = component("app", "application", "checkout", fields={"applicationPath": "apps/checkout"})
        self.other = component("other", "application", "billing", fields={"applicationPath": "apps/billing"})
        self.finding = component(
            "finding", "cryptographic-asset", "AES", location=("attribution/corpus/apps/checkout/worker.py", 7),
            fields={"applicationRef": "app", "libraryRef": "library"},
            cryptoProperties={"algorithmProperties": {"mode": "gcm"}},
        )
        self.library = component(
            "library", "library", "cryptography",
            purl="pkg:pypi/cryptography@1.2", version="1.2",
            fields={"applicationRef": "app", "versionStatus": "declared", "versionSource": "apps/checkout/requirements.txt"},
        )
        self.edges = [
            {"ref": "app", "dependsOn": ["finding", "library"]},
            {"ref": "library", "provides": ["finding"]},
            {"ref": "finding", "dependsOn": ["library"]},
        ]

    def test_multiple_representations_count_as_one_correct_link(self):
        out = score([graph_case()], [self.app, self.finding, self.library], self.edges)["summary"]
        self.assertEqual(out["library_link_precision"], {"numerator": 1, "denominator": 1, "percent": 100.0})
        self.assertEqual(out["version_accuracy"]["percent"], 100.0)
        self.assertEqual(out["version_coverage"]["percent"], 100.0)

    def test_wrong_app_fails_link_even_with_correct_package(self):
        self.library["properties"][0]["value"] = "other"
        edges = [{"ref": "app", "dependsOn": ["finding"]}, {"ref": "other", "dependsOn": ["library"]}]
        out = score([graph_case()], [self.app, self.other, self.finding, self.library], edges)["summary"]
        self.assertEqual(out["library_link_precision"]["percent"], 0.0)
        self.assertEqual(out["version_coverage"]["percent"], 0.0)
        self.assertIsNone(out["version_accuracy"]["percent"])

    def test_link_and_version_metrics_distinguish_wrong_and_missing_evidence(self):
        self.library["version"] = "1.3"
        out = score([graph_case()], [self.app, self.finding, self.library], self.edges)["summary"]
        self.assertEqual(out["library_link_coverage"]["percent"], 100.0)
        self.assertEqual(out["version_coverage"]["percent"], 100.0)
        self.assertEqual(out["version_accuracy"]["percent"], 0.0)
        self.library["version"] = "1.2"
        self.library["properties"][2]["value"] = "apps/billing/requirements.txt"
        out = score([graph_case()], [self.app, self.finding, self.library], self.edges)["summary"]
        self.assertEqual(out["version_accuracy"]["percent"], 0.0)

    def test_ambiguous_or_standard_library_claims_count_against_precision(self):
        for state in ("ambiguous", "not_applicable"):
            with self.subTest(state=state):
                out = score([graph_case(state, None)], [self.app, self.finding, self.library], self.edges)["summary"]
                self.assertEqual(out["library_link_precision"]["percent"], 0.0)
                self.assertEqual(out["version_overclaims"], 1)

    def test_range_only_case_can_link_without_guessing_a_version(self):
        out = score([graph_case(version=None)], [self.app, self.finding, self.library], self.edges)["summary"]
        self.assertEqual(out["library_link_coverage"]["percent"], 100.0)
        self.assertEqual(out["version_overclaims"], 1)
        self.library.pop("version")
        self.library["purl"] = "pkg:pypi/cryptography"
        out = score([graph_case(version=None)], [self.app, self.finding, self.library], self.edges)["summary"]
        self.assertEqual(out["library_link_coverage"]["percent"], 100.0)
        self.assertEqual(out["version_overclaims"], 0)

    def test_no_claims_means_no_precision_and_missed_coverage(self):
        # A different source line must never satisfy a scoring site.
        self.finding["evidence"]["occurrences"][0]["line"] = 8
        out = score([graph_case()], [self.app, self.finding, self.library], self.edges)["summary"]
        self.assertEqual(out["library_link_coverage"]["percent"], 0.0)
        self.assertIsNone(out["library_link_precision"]["percent"])
        self.assertEqual(out["graph_finding_coverage"]["percent"], 0.0)


class PolicyScoring(unittest.TestCase):
    def test_correct_and_incorrect_claims_at_one_site_are_both_visible(self):
        site = {"path": "envoy.yaml", "line": 4}
        case = {"id": "P", "site": site, "expected": {"policy": {
            "resource": "Listener/edge", "field": "tls.min", "state": "unknown", "minimum_tls_version": None,
        }}}
        fields = {"infrastructureResource": "Listener/edge", "infrastructureField": "tls.min",
                  "policyResolution": "unknown"}
        first = component("unknown", "cryptographic-asset", "Policy", fields=fields, location=("envoy.yaml", 4))
        wrong = component("guess", "cryptographic-asset", "Policy", fields={**fields, "tlsMinimumVersion": "TLSv1.2"},
                          location=("envoy.yaml", 4))
        result = score([case], [first, wrong])
        self.assertEqual(result["summary"]["policy_outcomes"], {"correct": 1})
        self.assertEqual(result["summary"]["incorrect_policy_assertions"], 1)
        self.assertEqual(result["cases"][0]["assertions"][1]["conflicts"], ["minimum_tls_version"])

    def test_partial_protocol_and_negative_control(self):
        fixture = component("protocol", "cryptographic-asset", "TLS-1.0", location=("switch.yaml", 8),
                            cryptoProperties={"assetType": "protocol"})
        site = {"path": "switch.yaml", "line": 8}
        policy = {"id": "P", "site": site, "expected": {"policy": {
            "resource": "Listener/edge", "field": "tls.min", "state": "declared", "minimum_tls_version": "TLSv1.0",
        }}}
        negative = {"id": "N", "site": site, "expected": {"no_finding": True}}
        result = score([policy, negative], [fixture])["summary"]
        self.assertEqual(result["policy_outcomes"], {"partial": 1})
        self.assertEqual(result["negative_sites_with_assertions"], 1)


class Replay(unittest.TestCase):
    def test_published_baseline_replays(self):
        base = Path(__file__).resolve().parent
        read = lambda path: json.loads((base / path).read_text())
        self.assertEqual(
            evaluate(read("baselines/qci-v2.8.0.cbom.json"), read("expected/cases.json")),
            read("baselines/qci-v2.8.0.score.json"),
        )


if __name__ == "__main__":
    unittest.main()
