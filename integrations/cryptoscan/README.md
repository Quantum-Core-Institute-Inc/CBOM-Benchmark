# cryptoscan

Measured on CBOM Benchmark 2.6.8 against the shipped corpus (410 findings, policy nist).

| | |
|---|---|
| Scanner | cryptoscan 1.5.0 (csnp/cryptoscan) |
| Adapter | `tools/adapters/cryptoscan.py` |
| Recall | 34.6% (142/410) |
| Precision | 59.2% (98 false positives) |
| Parameters correct | 37.3% |
| Tier 5 | 0/42 |
| PQC | 18/44 |

cryptoscan emits CycloneDX 1.6. The adapter passes cryptographic-asset components through.

This is a results revision. It does not change the methodology.
