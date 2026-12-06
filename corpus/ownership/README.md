# Ownership fixtures

Two apps. One has an owner in `ownership.json`. One does not.

| App | Owner | Expected |
|-----|-------|----------|
| `owned/` | `payments-team` | A remediation ticket is emitted |
| `unowned/` | none | The ticket is refused |

`ownership.json` sits next to the apps. The scanner reads it when present.
