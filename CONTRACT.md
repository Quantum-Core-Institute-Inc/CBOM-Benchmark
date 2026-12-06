# Contract

What a scanner and a submission must satisfy. These are frozen. A change that moves existing numbers is a methodology bump, not a patch.

## Scorecard schema

`tools/compare.py` reads these fields. Types are the JSON types.

### Top level

| Field | Type | Read by |
|-------|------|---------|
| `manifest` | object | Eligibility. Must be present. |
| `results` | array | Every metric. One entry per expected finding. |
| `false_positives` | array | Precision. |
| `linkage` | object | Asset-link counts (`links_found`, `links_expected`). |
| `parameter_recovery` | object | Parameter section. |
| `config_completeness` | object | Config section. |
| `binary_honesty` | object | Binary honesty verdict. |

### `manifest`

| Field | Type | Must match across a table |
|-------|------|---------------------------|
| `release` | string | Yes |
| `methodology` | string | Yes |
| `answer_key` | string | Yes |
| `corpus` | string | Yes |
| `scorer` | string | Yes |
| `policy` | string | Yes |
| `holdout` | bool | Must be false for the published table |
| `scope` | string | Empty for an unscoped column |
| `scanner` | string | No |
| `adapter` | string | No |

### `results[]`

| Field | Type | Meaning |
|-------|------|---------|
| `id` | string | Finding id. The set must match the answer key. |
| `tier` | string | `1`–`5`, `pqc`, `system`, `mixed`, `deadcode`, or `custom`. |
| `family` | string | Algorithm family. |
| `file` | string | Path under `corpus/`. |
| `detected` | bool | The scanner reported this finding. |
| `params_ok` | bool | Reported parameters match the answer key. |
| `expected_params` | object | What the answer key requires. |
| `reported_params` | array | What the scanner reported. |

### `false_positives[]`

| Field | Type |
|-------|------|
| `family` | string |
| `file` | string |

## Detection contract

A detection is counted when the scanner reports the right family at the right place.

| Required | Notes |
|----------|-------|
| Family name | A name the scorer recognizes (`RSA`, `EC`, `AES`, `SHA-256`, `ML-DSA-65`, …). |
| File | Path relative to the corpus root. |
| Line | When the answer key has one. A detection without a line still counts; a wrong line is recorded. |
| Parameter set | Key size, curve, mode, tag length, or DH group, when the answer key expects one. |

The fields a CycloneDX component must carry to be parameter-complete are in [PARAMETER_CHEATSHEET.md](PARAMETER_CHEATSHEET.md).

## Stamp

Every scorecard carries a stamp: release, methodology, answer-key hash, corpus hash, scorer hash, policy. `tools/compare.py` rejects a table whose stamps differ (`MUST_MATCH`).

A mismatched stamp is **rejected**, not rescored. The submission is returned. The reviewer does not rebaseline to make it fit.

## Adapter

Input is a **CycloneDX 1.6** CBOM. A scanner that emits 1.6 needs no adapter.

A scanner that emits anything else writes an adapter under `tools/adapters/`. The adapter:

1. Reads the scanner's output.
2. Returns a CycloneDX 1.6 BOM the scorer accepts.
3. Does not invent findings. It renames, relocates, or drops.

Existing adapters: `qci_pqc`, `cdxgen`, `qscan`, `cryptoscan`, `sarif`.

```python
def translate(raw: dict) -> tuple[dict, list, list]:
    """Return (bom, signals, notes). bom is CycloneDX 1.6."""
```

Place the adapter next to the others and name it in the integration README.
