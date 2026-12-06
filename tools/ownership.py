"""Score ownership and ticket gating.

Additive. Does not change the detection denominator. A scanner that emits a
remediation ticket without an owner fails this section.
"""
from __future__ import annotations


def evaluate(bom: dict) -> dict:
    """Check that tickets appear only for components with an owner."""
    components = bom.get("components") or []
    owned_tickets = 0
    unowned_tickets = 0
    owned_present = 0
    unowned_present = 0
    for comp in components:
        props = {p.get("name"): p.get("value") for p in (comp.get("properties") or [])}
        path = props.get("qci:applicationPath", "")
        has_owner = bool(props.get("qci:owner"))
        is_ticket = "qci:remediationTicket" in props or props.get("qci:ticketStatus") == "emitted"
        if path.endswith("owned"):
            owned_present += 1
            if has_owner and is_ticket:
                owned_tickets += 1
        elif path.endswith("unowned"):
            unowned_present += 1
            if is_ticket and not has_owner:
                unowned_tickets += 1
    return {
        "owned_apps_seen": owned_present,
        "owned_tickets_correct": owned_tickets,
        "unowned_apps_seen": unowned_present,
        "unowned_tickets_refused": unowned_present - unowned_tickets if unowned_present else 0,
        "ok": owned_tickets >= 1 and unowned_tickets == 0,
    }
