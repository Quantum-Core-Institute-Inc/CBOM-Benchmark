# Graph and infrastructure attribution cases

This supplemental corpus measures evidence that the headline crypto detection score does not cover. It has seven application/library cases and ten infrastructure policy cases. It lives outside the primary `corpus/` and uses a separate answer key. The existing application and library-link benchmark sections continue to run independently.

## Running a scanner

Give the scanner only this directory's `corpus/`, and write outputs outside that directory. The expected results are in [expected/cases.json](expected/cases.json). These are static fixtures. Their external Terraform variables, undeployed hostnames, and missing references are intentional. No infrastructure is created.

```sh
python attribution/validate.py
qci-pqc scan attribution/corpus --reproducible --out /tmp/attribution-scan --json
python attribution/score.py /tmp/attribution-scan/cbom.json
```

## Evidence and scoring contract

Report the supplemental scores separately from headline detection and standard library-version accuracy. Use the supplemental scorer with a CycloneDX JSON report. For another labeled fixture set, pass its answer key with `--cases`.

- **Match the observation site.** Match scan-relative file and one-based line and, for graph cases, the stated algorithm family. A hit in a shared helper cannot substitute for the expected finding at a service's call site. For policies, also match the resource and field. A matching string elsewhere in the file receives no credit. Normalize optional leading `./` or corpus prefixes and use the documented family aliases when they represent the same primitive.
- **Application coverage and accuracy.** Use all cases with an expected application as the coverage denominator and count cases where the expected application is asserted. Accuracy uses distinct application assertions on those sites as its denominator and requires the exact scan-relative path. Unresolvable explicit references count as incorrect assertions.
- **Library-link coverage and precision.** Coverage counts correct links divided by all sites that expect a known provider, including sites the scanner missed. Precision counts correct links divided by all distinct asserted site-to-library links. A correct link must identify the package and the owning application. A link to the other application's instance of the same package is wrong. Any asserted provider on an ambiguous or standard-library site counts against precision. Verified CycloneDX reference edges can establish the link in either direction when their semantics are equivalent. Repeated representations of the same edge count once.
- **Version coverage and accuracy.** Use all known-version sites as the coverage denominator. Credit version coverage only when a version is reported on a correct application-specific link. Version accuracy is the share of those reported versions that match both the expected value and the evidence state. Verify the declared or resolved state and the version-source file. A manifest pin is declared evidence. Reporting an exact version on a range-only or ambiguous case is an overclaim, counted separately.
- **Wrapper evidence coverage.** On cases with a labeled implementation site, require a correct library link and the expected implementation path and line. The QCI evidence properties for that site are `qci:implementationPath` and `qci:implementationLine`.
- **Infrastructure policy resolution.** Use all positive policy sites as the denominator. A full match includes resource, field, state, and the available value or reference. Verify explicitly labeled source locations on resolved values. A declared reference can have an unknown target, and an unresolved policy carries no inferred minimum. Score missing, partial, correct, and incorrect assertions separately. Check negative cases for zero policy assertions.
- **Report counts.** Show numerators and denominators for every metric. Report precision or accuracy as unavailable if there are no qualifying assertions. Report any wrong or extra assertions even when a case also has a correct assertion.

The directly imported, wrapped, and version-ambiguous cases are intentionally distinct. Infrastructure fixtures cover named policies, checked-in sources, runtime input omissions, listener boundaries, and a checked-in CA reference.

Reviewer-only cases should be kept outside this public corpus and out of scanner inputs during implementation. The existing seeded [benchmark holdout process](../HOLDOUT.md) remains independent of this suite.

## Specification references

- [AWS Application Load Balancer policy protocol table](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html)
- [Kubernetes Ingress TLS](https://kubernetes.io/docs/concepts/services-networking/ingress/#tls)
- [Gateway API TLS configuration](https://gateway-api.sigs.k8s.io/guides/user-guides/tls/)
- [Envoy TLS parameter definitions](https://www.envoyproxy.io/docs/envoy/latest/api-v3/extensions/transport_sockets/tls/v3/common.proto.html)


## Published supplemental baseline

[QCI v2.8.0 baseline](baselines/qci-v2.8.0.md) includes the exact fixture run, CBOM, and scorecard. The primary Benchmark 2.6.8 regression results are reported separately.
