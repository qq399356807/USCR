# Validation and acceptance checklist

This checklist defines what must be true before a model release is described as reproducible or scientifically mature.

## Software quality

- [ ] Unit tests pass on supported Python versions.
- [ ] CI runs for pull requests and pushes.
- [ ] Simulation output is deterministic for a fixed seed.
- [ ] Inputs are validated and outputs include run configuration.
- [ ] Sensitivity analysis is run and archived.
- [ ] No external dependency is required unless pinned and justified.

## Mathematical quality

- [ ] Every variable has a definition, range, and interpretation.
- [ ] Every equation has a stated rationale and alternative form.
- [ ] State, capacity, structure, and measurement proxy are not conflated.
- [ ] Parameter identifiability and sensitivity are assessed.
- [ ] Competing baseline models are implemented.
- [ ] Boundary cases and numerical stability are tested.

## Empirical quality

- [ ] Observable measures are specified before data collection.
- [ ] Reliability and construct validity are evaluated.
- [ ] Confounds and alternative explanations are addressed.
- [ ] Out-of-sample prediction is evaluated.
- [ ] Replication and null findings are documented.
- [ ] Ethics review and participant protections are satisfied.

## Ontological claims

- [ ] Cosmic-basis claims remain explicitly hypothetical.
- [ ] A measurable variable and unique prediction are required before quantitative inclusion.
- [ ] Neural correlates are not treated as proof of or against every metaphysical position.
- [ ] No inference about post-mortem consciousness is made from this simulation.

A release can pass software quality while failing empirical quality. Label these outcomes separately.
