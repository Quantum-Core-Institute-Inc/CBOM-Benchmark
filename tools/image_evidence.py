"""Score image evidence.

Additive. A scanner that only reads source scores zero. A container-aware
scanner reports the OpenSSL package build and its version.
"""
from __future__ import annotations


def evaluate(bom: dict) -> dict:
    """Check for an OpenSSL image finding with a package version."""
    found = 0
    versioned = 0
    for comp in bom.get("components") or []:
        props = {p.get("name"): p.get("value") for p in (comp.get("properties") or [])}
        name = (comp.get("name") or "").lower()
        if "openssl" in name or "libssl" in name or props.get("qci:imagePackage"):
            found += 1
            if props.get("qci:imageVersion") or props.get("qci:packageVersion"):
                versioned += 1
    return {
        "image_findings": found,
        "versioned": versioned,
        "ok": versioned >= 1,
    }
