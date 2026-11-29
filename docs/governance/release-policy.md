# Release policy

## Release classes

1. **Development snapshot:** work in progress; may contain incomplete validation.
2. **Reproducible software release:** source, tests, documented commands, version metadata, and CI results are available and reproducible. This does not imply empirical validity.
3. **Empirically evaluated model:** requires preregistered data, measurement validity, held-out evaluation, uncertainty analysis, and independent replication.
4. **Substantive theory claim:** requires evidence that distinguishes the claim from serious competing explanations. Software release status alone is irrelevant.

## Required checks for a reproducible software release

- All unit tests pass on the declared Python support matrix.
- CI is observed to complete successfully on the release commit.
- README, package metadata, manifest, changelog, and release tag agree on version.
- Default run and all analysis commands complete from a clean checkout.
- Outputs identify seed, steps, replicate count, parameters, scenario list, dimension list, aggregation rule, model version, and revision when supplied.
- Documentation distinguishes assumptions, simulated consequences, and empirical evidence.
- Limitations, risks, and prohibited interpretations are visible.
- No generated outputs, private data, secrets, or unverified references are committed.
- A release candidate is reviewed before publication.

## Scientific status

The current model is a synthetic exploratory functional proxy. It is not a consciousness detector, clinical instrument, validated psychological model, or test of the universe-level consciousness hypothesis. A reproducible software release must state this plainly.

## Publication and citation hygiene

Any external factual or scientific claim added to the theory documentation must be supported by a verified primary or authoritative source. Record full bibliographic metadata and distinguish review articles from primary studies. Do not add citations merely to make a document look scholarly.
