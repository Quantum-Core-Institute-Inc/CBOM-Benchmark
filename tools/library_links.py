"""Score library links.

Additive. The existing library section scores "found in the manifest."
This scores "the finding points at the library."
"""
from __future__ import annotations


def evaluate(bom: dict) -> dict:
    """Check that a finding component depends on a library component."""
    components = {c.get("bom-ref"): c for c in (bom.get("components") or [])}
    deps = {d.get("ref"): d.get("dependsOn") or [] for d in (bom.get("dependencies") or [])}
    libraries = {ref for ref, c in components.items() if c.get("type") == "library"}
    linked = 0
    unlinked = 0
    for ref, comp in components.items():
        if comp.get("type") != "cryptographic-asset":
            continue
        evidence = comp.get("evidence") or {}
        locs = [o.get("location", "") for o in (evidence.get("occurrences") or [])]
        if not any("liblink" in loc for loc in locs):
            continue
        targets = deps.get(ref, [])
        if any(t in libraries for t in targets):
            linked += 1
        else:
            unlinked += 1
    total = linked + unlinked
    return {
        "linked": linked,
        "unlinked": unlinked,
        "pct": round(100 * linked / total, 1) if total else None,
        "ok": linked > 0 and unlinked == 0,
    }
