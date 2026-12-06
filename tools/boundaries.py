"""Score application grouping.

Additive. A finding detected at the right file but attributed to the wrong
application fails this section. File-level detection still counts in the
main score.
"""
from __future__ import annotations


def evaluate(bom: dict) -> dict:
    """Check that findings carry the application path of their directory."""
    components = bom.get("components") or []
    correct = 0
    wrong = 0
    for comp in components:
        props = {p.get("name"): p.get("value") for p in (comp.get("properties") or [])}
        app = props.get("qci:applicationPath", "")
        evidence = comp.get("evidence") or {}
        occurrences = evidence.get("occurrences") or []
        for occ in occurrences:
            loc = occ.get("location", "")
            if "/billing/" in loc or loc.startswith("apps/billing"):
                if app.endswith("billing"):
                    correct += 1
                elif app:
                    wrong += 1
            elif "/auth/" in loc or loc.startswith("apps/auth"):
                if app.endswith("auth"):
                    correct += 1
                elif app:
                    wrong += 1
    total = correct + wrong
    return {
        "grouped_correctly": correct,
        "grouped_wrong": wrong,
        "pct": round(100 * correct / total, 1) if total else None,
        "ok": wrong == 0 and correct > 0,
    }
