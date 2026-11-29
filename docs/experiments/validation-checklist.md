# Validation and acceptance checklist

This checklist defines what must be true before a model release is described as reproducible or scientifically mature.

## Software quality
- [ ] Unit tests pass on all supported Python versions (3.10–3.12).
- [ ] Source distribution and wheel build successfully.
- [ ] The built wheel installs and runs from outside the source tree.
- [ ] Build artifacts and reproducibility outputs are archived for the exact release commit.
- [ ] CI is observed to complete successfully for the exact release commit.
- [ ] Simulation output is deterministic for a fixed seed and configuration.
- [ ] Per-dimension access, capacity, integrity, and presentation are all present in the v0.4.0 trajectory/CSV schema and bounded in [0,1].
- [ ] Inputs are validated and outputs include run configuration, version, revision, and aggregation rule.
- [ ] Main simulation, sensitivity analysis, nested comparison, and aggregation comparison complete from a clean checkout.
- [ ] Sensitivity outputs and manifests are archived.
- [ ] No unnecessary runtime dependency is introduced.
- [ ] README, package metadata, changelog, manifest, and release tag agree on version.

## Mathematical and structural quality
- [ ] Every variable has a definition, range, and interpretation.
- [ ] Every equation has a stated rationale and alternative form.
- [ ] State, capacity, structure, and measurement proxy are not conflated.
- [ ] Parameter identifiability and sensitivity are assessed.
- [ ] Competing baseline models are implemented.
- [ ] Product, additive, and minimum aggregation assumptions are compared.
- [ ] Boundary cases and numerical stability are tested.
- [ ] Conclusions that reverse across plausible structures are reported as structurally fragile.

## Empirical quality
- [ ] Observable measures are specified before data collection.
- [ ] Reliability and construct validity are evaluated.
- [ ] Confounds and alternative explanations are addressed.
- [ ] Out-of-sample prediction is evaluated.
- [ ] Replication and null findings are documented.
- [ ] Ethics review and participant protections are satisfied.

## Ontological claims
- [ ] Universe-level consciousness-basis claims remain explicitly hypothetical.
- [ ] A measurable variable and unique prediction are required before quantitative inclusion.
- [ ] Neural correlates are not treated as proof of or against every metaphysical position.
- [ ] No inference about post-mortem consciousness is made from this simulation.

A release can pass software quality while failing empirical quality. Label these outcomes separately. The current repository has no project-generated empirical dataset, so empirical-quality items remain unmet.
