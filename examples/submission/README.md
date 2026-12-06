# Example submission

A complete results-revision submission, using qScan 0.12.0 as the example. Copy this shape for your own scanner.

## What an outside team submits

1. A CycloneDX 1.6 CBOM from scanning `corpus/`.
2. `reports/<scanner>/scorecard.json` — produced by `python tools/bench.py score`.
3. `integrations/<scanner>/README.md` — version, command, adapter, headline numbers.
4. A PR labeled `results-revision`.

## Checklist

- [ ] CBOM is CycloneDX 1.6
- [ ] Scorecard manifest release matches `VERSION`
- [ ] Scorecard has 410 results
- [ ] `holdout` is false
- [ ] No declared scope
- [ ] PR labeled `results-revision`

## What happens

CI (`.github/workflows/verify-submission.yml`) checks the stamp and the finding count. A reviewer merges. No `release_run.sh`, no version bump.

See [THIRD_PARTY.md](../../THIRD_PARTY.md) and [CONTRACT.md](../../CONTRACT.md).
