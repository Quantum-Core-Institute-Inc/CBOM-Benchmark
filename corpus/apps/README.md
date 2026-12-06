# Application boundary fixtures

Two apps, each with its own `pyproject.toml`. A finding in `billing/` belongs to billing. A finding in `auth/` belongs to auth.

| App | Manifest | Uses |
|-----|----------|------|
| `billing/` | `pyproject.toml` | RSA, AES |
| `auth/` | `pyproject.toml` | RSA, AES |

The scorer checks `qci:applicationPath`. A finding detected at the right file but attributed to the wrong app fails this section. File-level detection still counts in the main score.
