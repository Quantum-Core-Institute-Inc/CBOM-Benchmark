# Release owner runbook

Two things only the release owner can do. Both need the private holdout seed.

## Fill the holdout gap

The comparison has a Holdout gap row. It reads `n/a` until a holdout is measured.

```bash
QCI_BIN=/path/to/qci-pqc \
CDXGEN_BIN=/path/to/cbom \
CBOM_HOLDOUT_SEED=<private seed> \
tools/release_run.sh
```

This rescans every published scanner, rebuilds the evidence bundles, and writes the holdout gap into the scorecards. About 30 minutes.

## Rebuild the QCI v2.5.0 bundle

The comparison table shows QCI v2.5.0. The evidence bundle is still `evidence/qci-v2.3.4.5/`. `bench.py verify` points at the old bundle.

The same `release_run.sh` command rebuilds `evidence/qci-v2.5.0/` and restamps it to the current release. After it runs, update:

- `tools/bench.py` docstring examples (`bundles/qci-v2.3.4.5` → `bundles/qci-v2.5.0`)
- `tools/render_docs.py` `EVIDENCE` mapping

Do not restamp a bundle by hand. The stamp must come from the run.
