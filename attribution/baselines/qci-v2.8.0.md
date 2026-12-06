# QCI scanner v2.8.0 attribution baseline

Scanner tag `v2.8.0`, commit `4c361d82deaaad9796f2ff72a7a4f211269d347a`. The installed wheel's package files were compared with that tag. The internal adapter scanned the frozen supplemental corpus with reproducible output. The saved CBOM passed CycloneDX 1.6 schema validation.

| Metric | Result |
| --- | ---: |
| Graph finding coverage | 4/7 (57.1%) |
| Correct application coverage | 4/7 (57.1%) |
| Application accuracy | 4/4 (100%) |
| Correct library-link coverage | 0/5 (0%) |
| Library-link precision | Unavailable (no links asserted) |
| Version coverage on known-version sites | 0/4 (0%) |
| Version accuracy on correctly linked reports | Unavailable (no versions reported on correct links) |
| Wrapper implementation evidence | 0/2 (0%) |
| Fully supported infrastructure policies | 9/9 (100%) |
| Negative infrastructure sites with assertions | 0/1 (0%) |

Both shared wrapper calls and the runtime-selected provider call were missed at their labeled service sites. The reported primitive in a shared implementation file does not satisfy the call-site labels. Standalone library inventory entries are outside the site-specific version metric.

Benchmark 2.6.8 was rerun separately at tag [v2.6.8](https://github.com/Quantum-Core-Institute-Inc/CBOM-Benchmark/tree/v2.6.8). It retained 371/410 detections with zero crypto false positives. The three previously reported skipped assets remained skipped. Supplemental outcomes use a focused fixture set and do not estimate overall coverage.

## Reproduce

From the benchmark repository root with the released scanner installed:

```sh
qci-pqc scan attribution/corpus --adapter internal --reproducible --out /tmp/attribution-scan --json
python attribution/score.py /tmp/attribution-scan/cbom.json
PYTHONDONTWRITEBYTECODE=1 python attribution/test_score.py
```

The included [raw CBOM](qci-v2.8.0.cbom.json) replays to the [saved scorecard](qci-v2.8.0.score.json). The reviewer-only cases were reserved for a later review.
