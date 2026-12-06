# Changelog

## 2.6.10 (2026-12-06): additive fixtures

Fixtures for what the scanner added in v2.7.0 and v3.0.0. None are in the answer key. The 410-finding denominator is unchanged.

- `corpus/ownership/` — owner present and absent; ticket gating
- `corpus/apps/` — two apps, application boundary grouping
- `corpus/deps/liblink/` — a finding linked to its library
- `corpus/images/openssl-flat/` — flattened image layer with an OpenSSL package
- `corpus_sha()` excludes these directories until their findings join the answer key
- Methodology unchanged at 2.3


## 2.6.9 (2026-12-06): neutral instrument

The benchmark is a neutral instrument. QCI is one column.

- Title is CBOM Benchmark. QCI is a participant.
- Comparison has five columns: QCI v2.5.0, cryptoscan 1.5.0, qScan 0.12.0, cdxgen 12.9.3 (BOM), grep baseline.
- `CONTRACT.md` freezes the scorecard schema, the detection contract, the stamp rule, and the adapter rule.
- A results revision no longer needs `release_run.sh`: label, checklist, `--add-scanner`, and a verify workflow.
- Config completeness and holdout gap are rows in the comparison.
- CBOMkit-theia added as an asset-scanner column.
- Methodology unchanged at 2.3.


## 2.6.8 (2026-12-05): SHA-384 signature mapping

Methodology stays 2.3. Patch on the 2.6 line.

- Adapter maps `sha384WithRSAEncryption` to SHA-384 (#55).
- Gates adapter hash restamped (#56).
- Measured QCI results recorded (#57). Comparison regen still requires `tools/release_run.sh`.


## Measured (not yet published in comparison)

Scored locally against 2.6.7. The comparison table was refreshed to 2.6.8 with QCI v2.5.0, cryptoscan, qScan, and cdxgen 12.9.3.

| Scanner | Recall | Precision | Params | PQC | SHA-384 | Notes |
|---------|--------|-----------|--------|-----|---------|-------|
| v2.3.4.7 | 79.0% | 99.7% | 92.6% | 38/44 | 0/3 | Binary honesty passes |
| v2.3.4.8 | 81.0% | 97.1% | 92.8% | 40/44 | 0/3 | LMS/XMSS complete; 10 FP |
| v2.3.5 | 83.9% | 97.2% | 93.0% | 39/44 | 3/3 | SHA-384 closed; PQ-AS-04 dropped |
| main (+#285) | 84.1% | 96.6% | 93.0% | 40/44 | 3/3 | Signature-both restores PQ-AS-04 |

Full comparison regeneration requires `tools/release_run.sh` by the release owner.


## 2.6.7 (2026-11-25): publish QCI v2.3.4.7 measurement

Methodology stays 2.3. Patch release on the 2.6 line.

- **QCI v2.3.4.7 measured.** Recall 79.0% (324/410), precision 99.7% (1 FP), parameters 92.6%. Binary honesty passes. LMS/XMSS 5/7 (SPKI OID fix is in the scanner main; next scanner release closes the remaining two).
- Comparison table updated for the QCI column. cdxgen and grep unchanged.
- Full gate rebaseline and evidence bundle rebuild still require `tools/release_run.sh` by the release owner.


## 2.6.6 (2026-11-13): QCI PQC Scanner v2.3.4.5; Semgrep, Opengrep and CodeQL

A measured release: every scanner was rescanned by `tools/release_run.sh`, gate floors were reset
from the scan, and all evidence was rebuilt. Corpus, answer key and scorer are unchanged (410
findings, methodology 2.3).

- **Scanner v2.3.4.5 replaces v2.3.4.3.** Recall 62.2% to 76.6% (255 to 314 of 410), parameters
  correct 90.2% to 92.7%, ticket-ready 80.0% to 86.9%, precision still 100% with no false
  positives. Overfit gap -1.6 (-6.5 to +3.2). It scores the same in the sandbox and in its own
  container. The gain is TLS cipher suites, minified JavaScript, compiled Java and native binaries.
  Details in `integrations/qci-pqc/FINDINGS.md`.
- **QCI adapter 1.3.** IANA cipher-suite names (`TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384`) pass
  through to the scorer, which already splits a suite into its parts. The adapter is an allowlist,
  so without this the scanner's suite findings were dropped as unknown names.
- **QCI's declared scope no longer excludes `*.jar`.** The scanner reads archives now. 19 findings
  remain out of its scope (`.pyc`, `.der`, `.p12`, `.jks`, certificate signature algorithms), down
  from 21.
- **Gate floors reset** to v2.3.4.5: recall 79.8, parameters 92.6, precision 100, ticket-ready 87.5.
- **SARIF adapter 0.1 and three static-analysis tools.** `tools/adapters/sarif.py` reads the crypto
  results out of SARIF 2.1.0. The third-party workflow runs Semgrep 1.183.0 and Opengrep 1.16.0
  with the community rule set pinned by date, and CodeQL through the runner's CLI. First results
  are in `integrations/third-party/README.md`; none is in the published comparison yet.
- **Calibration rerun** on five public seeds: answer key 0; grep -4.0 to -1.5; QCI -2.4 to +0.5, none
  significant.
- **cryptoscan and qScan are out of the comparison until rerun.** Their bundles were measured on
  2.6.5 and are not carried onto a new release. They come back as 2.6.6.1 when the rerun bundles
  are read and committed.

## 2.6.5.1 (2026-11-13): cryptoscan and qScan back in the comparison

A results revision of 2.6.5: results added, nothing rescored.

- **cryptoscan 1.5.0 and qScan 0.12.0 rerun on 2.6.5** by the third-party workflow, verified, and
  committed under `evidence/`. Their scores repeat the 2.6.4 run exactly, as expected with the
  corpus, answer key and scorer unchanged: cryptoscan 34.6% recall, 59.2% precision, 98 false
  positives; qScan 18.3%, 83.3%, 15.

## 2.6.5 (2026-11-13): QCI PQC Scanner v2.3.4.3

A measured release: every scanner was rescanned by `tools/release_run.sh`, gate floors were reset
from the scan, and all evidence was rebuilt. Corpus, answer key and scorer are unchanged (410
findings, methodology 2.3).

- **Scanner v2.3.4.3 replaces v2.3.4.1.** Parameters correct 54.4% to 90.2%, ticket-ready 45.2% to
  80.0%, precision 99.6% to 100% (no false positives), recall 61.0% to 62.2%. Overfit gap -0.8
  (-5.6 to +4.2). It scores the same in the sandbox and in its own container. Details in
  `integrations/qci-pqc/FINDINGS.md`.
- **QCI adapter 1.2.** Adds `RC4`, which the scanner has always reported and the name table lacked,
  so three RC4 detections were being scored as misses. Adds the hash-qualified HMAC and PBKDF2 names
  the new scanner emits (`PBKDF2-SHA-512`, `HMAC-MD5` and others). Of the five findings recall
  gained, three are this correction and two are the scanner.
- **Gate floors reset** to v2.3.4.3: parameters 90.8, precision 100, ticket-ready 81.3, recall 65.5,
  config completeness 100.
- **The scanner now exits 1 when it skips files** and lists them in its coverage file. The benchmark
  scores such a run; `tools/recalibrate.py` no longer treats that exit code as a crash.
- **Calibration rerun** on five public seeds: answer key 0; grep -4.0 to -1.8; QCI -1.3 to +0.9, none
  significant.
- **cryptoscan and qScan are out of the comparison until rerun.** Their bundles were measured on
  2.6.4 and are not carried onto a new release. The third-party workflow reruns them; they come back
  as 2.6.5.1 when their bundles are read and committed.

## 2.6.4.1 (2026-11-13): cryptoscan and qScan published

A results revision of 2.6.4 (see VERSIONING.md): results were added and nothing was rescored. The
measurement release is still 2.6.4, `VERSION` is unchanged, and every scorecard and evidence bundle
stamped 2.6.4 is still valid and still verifies. The fourth number lives in `REVISION`.

- **cryptoscan 1.5.0 and qScan 0.12.0 are in the published comparison.** Their bundles from the
  third-party workflow were verified and read, and are committed under `evidence/`. No scoring
  change: both were measured on 2.6.4. cryptoscan needs no adapter; qScan is scored through
  `tools/adapters/qscan.py`. Neither has a holdout run or a timing run.
- The third-party workflow prints each scorecard, the unrecognized names, false positives by family
  and any component a scanner could not name, in the job log.

## 2.6.4 (2026-11-12): measured, not restamped

A repair release. Methodology stays 2.3; the corpus and answer key are unchanged (410 findings).
Releases 2.6.1 to 2.6.3 changed the scorer and the holdout generator and then rewrote the release
field and scorer hash in the published scorecards and evidence manifests instead of rescanning. On
2.6.3 as published, no evidence bundle verified, the docs check failed, and the holdout generator
crashed. Everything here was rescanned and rebuilt on this release's code.

- **Every published number measured again.** QCI v2.3.4.1, cdxgen and grep rescanned; gate floors
  set from the scan; timing rerun; all evidence bundles rebuilt and verifying.
- **`tools/release_run.sh`**: one command that does all of that. There was no committed way to
  measure a release before, which is how restamping crept in.
- **`tools/stamp.py` no longer rewrites anything.** It lists what was measured on another tree and
  exits 1. The `--scorer` option, which overwrote the scorer hash in published evidence, is gone.
- **Holdout generator 1.4.** The three 1.3 "hard cell" emitters are removed: they wrote stub files,
  duplicated what generator 1.2 already builds for real, and crashed the generator on some seeds
  (4242 among them). In their place, real HSS/LMS public keys identifiable only by OID, checked
  against Bouncy Castle.
- **Config completeness measures something.** Its definition matched no finding in the answer key,
  so it reported zero for every scanner. It now covers the 62 findings in configuration files and
  reports recall and parameter completeness on them. See CONFIG_COMPLETENESS.md.
- **The two new gates are fed.** `parameter_recovery` and `config_completeness` were in the gates
  file with hand-entered floors and no metric behind them. Both are now computed and their floors
  measured.
- **`tools/recalibrate.py`** replaces `recalibrate.sh`, which scored the scanner's raw output
  without the adapter. It calibrates the answer key, grep and QCI over five seeds and fails if the
  answer key doesn't read zero.
- A leftover test file is removed.

## 2.6.3 (2026-11-12): hard holdout cells and leaderboard adapters

Methodology stays 2.3. Patch release on the 2.6 line.

- **Holdout hard cells.** Generator 1.3 emits minified-JS, stripped-binary, and LMS/XMSS OID-only cells.
- **Recalibration script.** `tools/recalibrate.sh` runs a five-seed holdout recalibration.
- **Leaderboard adapters.** Stubs for cryptoscan and qScan so open scanners can join the comparison table.


## 2.6.2 (2026-11-12): additive scorecard sections and stamp tooling

Methodology stays 2.3. This is a patch release on the 2.6 line.

- **Parameter Recovery.** Scorecards emit a dedicated Parameter Recovery section (overall and by tier/language/family).
- **Config Completeness.** Scorecards emit a Config Completeness section for findings that carry protocol version, cipher/proposal, or DH/group size.
- **Binary evidence honesty.** Known stripped binaries must produce findings or a recorded skip; an empty result without a skip is a coverage honesty failure.
- **Stamp tooling.** `tools/stamp.py` restamps release fields; `--scorer` also updates the scorer hash so a scorer change no longer leaves CI red.
- **Comparison table.** Header updated to the current stamp.


## 2.6.1 (2026-11-12): versioning discipline and parameter recovery

Methodology stays 2.3. This is a patch release on the 2.6 line.

- **Versioning policy.** Ordinary work (corpus, docs, tooling, additive metrics) stays on the 2.6 line as patch releases. A minor bump happens only when a scoring rule that can move existing numbers changes (and then the methodology version also changes). See [VERSIONING.md](VERSIONING.md).
- **Parameter Recovery.** Scorecards now surface a dedicated Parameter Recovery section (overall and by tier/language/family). A [PARAMETER_CHEATSHEET.md](PARAMETER_CHEATSHEET.md) lists the exact CycloneDX fields required for a component to be parameter-complete.
- **Binary / adversarial evidence.** Expected evidence sources for stripped ELF and Go binaries (dynsym symbols, `.rodata` strings, immediate operands) are documented. Scanners must either report from those sources or declare the files out of scope with a recorded skip. Holdout generator coverage for the new minified-JS and stripped-binary cells is planned.

## 2.6.0 (2026-11-12): deeper Tier 5

Sixteen new findings, 410 in all; methodology 2.3. Everything rescanned, gates rebaselined, every
bundle rebuilt. The minified-JavaScript and native-binary rows had three findings each, too few to
read a percentage from; each now has eleven.

- **Two more minified bundles.** `payments-sdk.min.js` (SHA-1, HMAC-MD5, 3DES-CBC, P-256): algorithm
  names that were values of a config object become four one-letter constants. `webhook-relay.min.js`
  (PBKDF2-SHA-1, AES-256-GCM, DH group `modp2`, Ed25519): the crypto functions were destructured, so
  no call site names its module.
- **Two more stripped binaries.** `keyd` (SHA-1, HMAC-MD5, AES-256-GCM, P-256) shows algorithms as
  imported symbols and its curve as a numeric id. `fwcheck` (SHA-512, AES-128-ECB, DH `ffdhe2048`,
  X25519) fetches everything by name, so it imports no algorithm symbol and the evidence is strings
  in read-only data.
- `build_tier5_compiled.py` and `verify_corpus.py` handle every source under `tier5-sources/` and
  every binary under `corpus/tier5/c/bin/` instead of one named file each.
- The README's Tier 5 notes now describe the obfuscated jar, the bundles and the binaries.

## 2.5.0 (2026-11-12): LMS without a library

One new finding, 394 in all; methodology 2.3. Everything rescanned, every bundle rebuilt.

- **LMS implemented in Python.** `corpus/pqc/python/firmware_verify_lms.py` is RFC 8554 signing and
  verification on `hashlib` alone (LMS_SHA256_M32_H5 over LMOTS_SHA256_N32_W8), the way firmware
  verifiers are often written. No API call names the scheme. Checked against Bouncy Castle in both
  directions: its signatures verify there, and Bouncy Castle's verify here. This replaces the
  library-based Python case that couldn't be built.
- **Gate floors reset.** The floors are now v2.3.4.1's own numbers; the ones carried in 2.4.1 from
  earlier QCI releases are gone, and so is the `carried_from` note. v2.3.4.1 therefore passes its
  ratchet gates by construction. The six findings it stopped reporting are still item 1 in
  `integrations/qci-pqc/FINDINGS.md`, now with the line of scanner code that causes it.
- **Container-lane bundle restored.** `evidence/qci-v2.3.4.1-container/` is v2.3.4.1 run in its own
  container, for comparison with the namespace lane.

## 2.4.1 (2026-11-11): one scanner release, remeasured

The corpus, answer key, scorer and methodology (2.3) are those of 2.4.0. What changed is what is
published about them. Everything was rescanned and every bundle rebuilt.

- **One QCI release.** The published QCI column, `reports/qci-pqc/`, the gates and the evidence are
  now v2.3.4.1 only. Reports, bundles and document sections for earlier QCI releases are removed;
  they remain in the git history.
- **Floors were carried, not reset.** The ratchet floors measured on 2.4.0 stay in force, because the
  corpus and answer key didn't change: `rebaseline.py --carry` keeps existing floors as candidates
  and refuses when the stamp shows a different corpus, answer key, scorer or policy. v2.3.4.1 raises
  the precision floor (99.6%) and fails five others. It reads 67.2% recall in scope: it no longer
  reports anything from the two binaries, which costs six findings and removes two false positives.
  Its CBOM now validates. Details in `integrations/qci-pqc/FINDINGS.md`.
- **Holdout numbers are generator 1.2 throughout.** Reports and bundles were remeasured, so the
  mismatch noted when the generator was merged is gone. Calibration on five seeds: answer key 0, grep
  -4.0 to -2.2, QCI v2.3.4.1 -0.9 to +1.0, none significant. METHODOLOGY.md section 6 names
  generator 1.2.
- **No container-lane bundle in this release.** The lane is unchanged and CI still tests it, but the
  Docker daemon wasn't available where this release was built, so the bundle showing the same score
  in both lanes couldn't be remade for v2.3.4.1.
- **README reorganised**: requirements, usage with option tables, outputs, a documentation index and
  a shorter layout. The tier, PQC and scoring sections are kept.
- **CI additions since 2.4.0**: the image is built from the real base images on pull requests that
  touch it (`image.yml`), and three open-source scanners run in the sandbox on GitHub with no secrets
  (`third-party-scanners.yml`); their results are artifacts until someone has read them.
- **Fixes.** Two stray report files removed. `rebaseline.py` records where a carried floor came from.

## 2.4.0 (2026-11-11): more of what's deployed

55 new findings, 393 in all. No scoring rule changed, so the methodology stays 2.3; the release, the
corpus and the answer key are part of every stamp, so 2.3.0 scorecards and gates don't carry over.
Every scanner rescanned; gates rebaselined; evidence rebuilt.

- **C#.** A seventh language. 14 single-file .NET 8 projects, 19 findings: Tier 1 (`MD5.HashData`,
  `RSA.Create(2048)`, `ECDiffieHellman`, `AesGcm`, `TripleDES`, `Rfc2898DeriveBytes.Pbkdf2`, `DSA`)
  and Tier 2 (constants, `IncrementalHash` by name, a `Func<HashAlgorithm>` table, a settings class
  behind a wrapper, a curve picked by a helper). Two negative controls. Each project builds with an
  empty package source list, so nothing is fetched.
- **LMS and XMSS.** The stateful hash-based signatures of SP 800-208, which CNSA 2.0 wants for
  firmware signing first. Bouncy Castle signing code for each, an HSS/LMS and an XMSS public key
  recognisable only by OID, and a firmware signing policy naming both beside a P-384 signer kept for
  old devices: 7 findings. The NIST and CNSA 2.0 policies gain a rule for them (approved, for
  software and firmware signing, state kept in hardware). The normalizer reads `LMS_SHA256_M32_H10`
  as LMS, not SHA-256. There's no Python case yet: installing the PyPI LMS package was blocked where this was built.
- **Harder Tier 5.** Three artifacts with no source in the corpus, 9 findings: a ProGuard-obfuscated
  jar (names replaced, algorithm strings intact), a minified JavaScript bundle, and a stripped ELF
  binary that shows MD5 and 3DES only as imported libcrypto symbols and its RSA key size only as an
  immediate operand. Sources are in `tier5-sources/`; `build_tier5_compiled.py` rebuilds them.
- **More config formats.** Apache httpd (`SSLProtocol -all +TLSv1.1 +TLSv1.2`), HAProxy (a minimum
  version, TLS 1.2 and 1.3 suites on separate lines, the DH group size on a tuning line), and
  strongSwan in both spellings (`swanctl.conf` proposals and a legacy `ipsec.conf` with
  `3des-sha1-modp1024!`): 20 findings. The normalizer reads `modp2048` as a 2048-bit DH group.
- **Toolchain.** The corpus check needs the .NET 8 SDK and Bouncy Castle's provider jar
  (`libbcprov-java`); CI and the Dockerfile install both. The Dockerfile's new .NET stage is
  untested here, like the rest of the image.
- **QCI v2.3.4 on the new cases:** 68.6% recall in scope (74.7% on 2.3.0), two new false positives,
  three gates failed. Details in `integrations/qci-pqc/FINDINGS.md`.
- **Fixes.** The docs check reports a missing or half-written evidence bundle instead of crashing on
  it. Calibration cases are only generated for languages that have a generator.
- **Not covered by the holdout generator.** None of the above has a generator yet, so these 55
  findings don't enter the overfit gap (HOLDOUT.md says so).

## 2.3.0 (2026-11-11): three positions

Methodology 2.3. The headline denominator is now 338 findings (330, plus 10 dead-code, minus 2
password-gated). Every scanner rescanned; gates rebaselined; evidence rebuilt.

- **Dead code counts.** New tier, ten findings in five languages: uncalled functions, branches behind
  a constant false, statements after a return. Every file runs.
- **Password-gated findings are scored separately.** The RSA key and SHA-256 signature inside the
  PKCS#12 keystore, readable only with the default password, are reported on their own line and are
  out of every headline number, gate and comparison. Holdout sets mark PKCS#12 contents the same way.
- **A hybrid must be reported as the hybrid.** Already the scoring rule; now written down as QCI's
  position in METHODOLOGY.md, section 6a, with the other two.

## 2.2.0 (2026-11-11): evidence that fails when it should

The response to the external review of 2.1.0. All five of its findings reproduced, and each fix has
a regression test built from the reviewer's own reproduction. Methodology 2.2. Every scanner was
rescanned, the gates rebaselined first and the scanners run after, and all evidence rebuilt.

**P0: a current baseline could pass with nothing measured**
- Every gate is now a required measurement. A missing one makes the run "not evaluated" (exit 3),
  or "fail" if another gate failed, and is listed by name. A skip needs a reason on record:
  `--without-holdout`, or `when_missing: skip` in the gates file. The shipped baseline with no
  metrics now exits 3 with every gate listed.

**P0: a bundle could verify without its evidence**
- `bench.py verify` requires the artifacts each claim rests on (a scored or finished bundle without
  its raw CBOM fails) and re-derives every section of every scorecard, including libraries and
  linkage, plus the fix-and-rescan result, the schema verdict and the gate verdict (the gates file
  and the metrics it was applied to are in the bundle).
- The holdout result can't be re-derived without the private seed; verify now says so instead of
  staying silent, and `verify --holdout-seed --holdout-cbom` re-derives it after a reveal.

**P0 for external submissions: isolation**
- The sandbox has a filesystem boundary: home and temp directories, the testbench tree with its
  answer key, and any holdout set are hidden behind empty mounts. `--allow-path` names exceptions,
  and they're recorded. `--require-isolation` now requires the boundary as well as the network cut.
- The scanner's `--version` call runs in the sandbox. The install step, which can't, gets an
  environment with the seed and credentials removed.
- The scanner workflow is two jobs: build wheels with no secrets, then install the wheels (no build
  code) and score with the seed. Tested locally: the wheel hand-off installs and runs.

**P1: the image and the bytecode**
- The Dockerfile used Python 3.12 while the corpus ships Python 3.13 bytecode, and the strict check
  counts that as a skip: the first image build would have failed. The image and the main CI job now
  use 3.13; a separate CI job proves the harness on 3.11. The image is still unbuilt (no registry
  access from here), so a clean tagged build remains the outstanding proof.

**P1: reports and evidence disagreed about the gates**
- `tools/rebaseline.py` replaces an ad hoc script. Each run writes `gates-result.json`; SUMMARY.md
  and the bundle's `gates.md` are rendered from the same function; the docs check fails if a report
  directory and its bundle give different verdicts, or if a published report is report-only.

**Closing the items first reported as open (same day, same stamp)**
- **Container lane.** `bench.py run --scanner-image` runs the scanner in its own container: only the
  corpus (read-only) and an output directory, no network, no capabilities, read-only root. This is
  the answer to "system directories stay readable". QCI v2.3.4 scores identically in it.
- **The boundary inside a container is now tested, and was broken.** It depended on a `/mnt`
  directory; an image without one silently ran unconfined even with `SYS_ADMIN`. Fixed, and tested
  in three container configurations.
- **The release Dockerfile builds.** Registries are blocked here, so the official bases can't be
  pulled; the Dockerfile was built unmodified against stand-in bases with the same layout (strict
  corpus check included), and the release workflow's container steps were run against that image.
  Not yet proven: the real base images, the apt step, a digest from a tagged build.
- **The scanner workflow's steps were run locally** end to end (wheels, binary-only install, gated
  scoring with holdout and fix-and-rescan, bundle verify). Not yet proven: the workflow on GitHub.

**From the reviewer's "world class" list**
- The rubric now checks the value of a certificate's issuer and start date and a key's format,
  not just that the field is filled in.

## 2.1.0 (2026-11-11): real systems

Phase 3. Methodology 2.1. 26 new findings (330 in all), so every number moved a little; every
scanner was rescanned and rescored, the gates were rebaselined (the better of QCI v2.2 and v2.3 on
each metric, measured on 2.1), and the holdout was recalibrated over five seeds.

**A system, not a file**
- `corpus/system/payments-platform/`: a Go API, a Python worker and a Java service sharing one crypto
  wrapper (in three languages) and one config; lockfiles; a built JAR and a stripped Go binary;
  nginx TLS termination with its certificate and key; a Kubernetes TLS secret; KMS keys in Terraform
  (one relying on the AWS default, AES-256-GCM); a partner CA pasted into Python source; CODEOWNERS.
  `tools/build_system.py` rebuilds the keys and artifacts; `verify_corpus.py` runs all of it.
- Two new scores: **routable** (a reported location resolves through CODEOWNERS to the team that
  owns the fix; reporting only the shared wrapper or config doesn't) and **asset links** (the CBOM
  connects the nginx config to its certificate, and the certificate to its key).

**Fix and rescan**
- `remediation/`: ten reference migrations (RSA to ML-DSA-65, ECB/CBC/3DES to AES-256-GCM in five
  languages, nginx to TLS 1.3 with X25519MLKEM768, sshd to ML-KEM hybrid KEX), every after-file runs.
  `bench.py run --remediation` rescans and scores verified remediation per migration.

**Big trees**
- `bench.py perf`: a generated tree (600 / 3,000 / 12,000 code files plus large data files) with
  planted uses spread evenly, a time budget, and recall by quarter of the tree to catch scanners that
  give up partway. Wall time, CPU, peak memory and throughput are recorded; the bundle re-verifies.

**Holdout generator 1.1**
- Certificates, keys and keystores with random algorithms and containers, TLS/SSH configs with random
  suites and groups, ML-DSA certificates, and compiled `.pyc`/`.jar` artifacts. They feed the overfit
  gap where the published corpus has the same cell (Tier 4, Tier 5, PQC assets). Recalibrated:
  never significant for grep or any QCI release, interval width 9.0 to 10.2 points.

**Uncertainty and traceability**
- Every scorecard bucket has a 95% Wilson interval on recall; buckets under ten findings are marked
  thin, and comparison tables mark thin cells with †.
- Every result records the rule that decided it, and every false positive the rule that made it one.

**QCI v2.3.4 (added after release, same stamp)**
- The published QCI column, `reports/qci-pqc/` and its evidence bundles are now v2.3.4, which scores
  identically to v2.3.0 on every measure. Review in `integrations/qci-pqc/FINDINGS.md`.

**Fixes found on the way**
- A certificate embedded in source is judged on asset fields, not code fields; PKCS#1 private keys
  report their format.
- `reports/reference-names-only.cdx.json` now has a generator (`tools/make_names_only.py`).

## 2.0.0 (2026-11-11): reproducible runs

Phase 2. No scoring rule changed, so every number from 1.17 stands; the release and methodology are
now part of every stamp, so 1.17 scorecards and gates need a rescore (done for everything shipped).

**One command, one bundle**
- `tools/bench.py run`: scans in the sandbox, scores, and writes an evidence bundle (raw output,
  adapted CBOM, scorecards, manifest, `SHA256SUMS`). `bench.py verify` re-derives every number from
  the raw CBOM and names any file that differs from the release it was scored on; a doctored number
  fails even with recomputed checksums. `bench.py checks` runs the required checks.
- `evidence/` ships a bundle for every published scorecard, with the required-check results.

**Secure lane**
- `tools/sandbox.py`: scrubbed environment (no credentials, never the holdout seed), a private
  corpus copy hashed before and after (read-only mount where possible), no network (namespace or
  `--network none`), wall/CPU/memory/file-size limits, and exit status, time and peak memory
  recorded. Scanner runs (`bench.py`, `run_qci_pqc.py`), holdout scans and BYOC commands use it.
- The holdout seed stays in the process that generates the set; bundles carry a commitment to it.

**Methodology and environment**
- `METHODOLOGY.md`, versioned (2.0). Every scorecard and stamp records the version; `compare.py`
  and the gates refuse mismatches.
- `Dockerfile`: pinned toolchains, the whole corpus verified at build time, toolchain versions
  recorded into every bundle. Not built yet: the environment this release was prepared in can't
  reach Docker Hub, so the first tagged build on GitHub is the first build. The bundles in
  `evidence/` say "not containerized" for that reason.
- `.github/workflows/release.yml`: on a tag, build the image, run the checks inside it with no
  network, build reference bundles, attach the evidence to the release; push and cosign signing
  are switches. `testbench.yml` now runs the same check list (`bench.py checks`).
- The scanner-side workflow template uploads an evidence bundle and pins `v2.0.0`.

## 1.17.0 (2026-11-11): score integrity

Phase 1 of the response to the external review of 1.16.1. Every scanner was rescanned and rescored
on this release; older scorecards can't be compared with these (compare.py refuses them).

**Gates and comparisons can't pass silently any more**
- Gates carry a release stamp (`tools/release.py`: version, finding count, answer key, corpus,
  scorer, policy and adapter hashes) and are enforced only on that stamp. A stale or missing
  baseline exits **3**, not 0. `--report-only` (alias `--no-gate`) exits 0 and says so.
- `gates.json` rebaselined on 1.17: each ratchet floor is the better of QCI v2.2 and v2.3.
- Every scorecard has a manifest. `compare.py` refuses scorecards with different finding sets,
  corpus, answer key, scorer, policy or scope (exit 2); `--allow-scoped` labels each denominator.
- The scanner-side workflow template pins `TESTBENCH_REF: v1.17.0` and installs `requirements.txt`.

**Precision is counted per occurrence where the truth is per site**
- In mixed files, a report more than 3 lines from every site of its family is a false positive
  even if the file uses that family elsewhere. Import lines and a hash/MAC at another algorithm's
  site are neutral.
- Declared-scope exclusions by id no longer suppress a file's false positives; only glob rules do.
- The reviewer's three reproductions are regression tests in `test_scorer.py`.

**Provenance**
- NIST, CNSA 2.0 and EO 14412 policies cite primary sources with revision, publication date and a
  section on every rule; `test_policy.py` enforces it. SP 800-131A now links Rev. 2 (final), with
  the Rev. 3 draft listed separately; IR 8547 links CSRC. TLS 1.0/1.1 and secp256k1 are `review`;
  SSL 2/3 are not approved.
- Pre-standard PQC names (Kyber, Dilithium, SPHINCS+, Falcon, X25519Kyber768Draft00) keep discovery
  credit and fail the new **PQC by standard name** metric.

**Setup, verification and docs**
- `requirements.txt` / `requirements-verify.txt` pin dependencies; tools require Python 3.11+.
- `verify_corpus.py` reports pass/fail/skip per area; `--strict` exits 4 on any skip.
- `.github/workflows/testbench.yml` verifies the testbench itself: strict corpus run, reproducible
  answer key and generated corpora, every test suite, a 100% reference replay, and a docs check.
- `tools/render_docs.py` generates the README's result tables from the release scorecards
  (`--check` in CI). The grep 70.8% vs 70.4% mismatch is gone: every table is the 304-finding
  shipped corpus.
