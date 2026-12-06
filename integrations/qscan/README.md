# qScan

Measured on CBOM Benchmark 2.6.8 against the shipped corpus (410 findings, policy nist).

| | |
|---|---|
| Scanner | qScan 0.12.0 (`@quantakrypto/qscan`) |
| Adapter | `tools/adapters/qscan.py` |
| Recall | 18.3% (75/410) |
| Precision | 83.3% (15 false positives) |
| Parameters correct | 17.3% |
| Tier 5 | 0/42 |
| PQC | 4/44 |

qScan emits CycloneDX 1.6. The adapter strips the parenthesised primitive from component names and splits the line number out of the location, which is what the scorer reads.

This is a results revision. It does not change the methodology.
