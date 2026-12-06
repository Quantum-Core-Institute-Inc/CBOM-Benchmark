# CBOMkit-theia

Measured on CBOM Benchmark 2.6.8. CBOMkit-theia finds certificates, keys, and secrets in a directory. It does not scan source code. It is the PQCA / IBM Research CBOM tool for assets.

| | |
|---|---|
| Scanner | cbomkit-theia 1.1.2 |
| Role | Certificate and key scanner |
| Command | `cbomkit-theia dir corpus` |
| Adapter | None — emits CycloneDX 1.6 |
| Recall | 5.1% (21/410) |
| Precision | 55.3% (17 false positives) |

The low recall is expected: the corpus is mostly source, and theia does not read source. It is in the comparison to show what an asset scanner finds.

This is a results revision. It does not change the methodology.
