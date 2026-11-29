# Contributing to USCR

## Scientific conduct

- Keep philosophical hypotheses, model assumptions, simulation outputs, and empirical claims explicitly separate.
- Do not present synthetic data as participant data or empirical evidence.
- Document alternative explanations and negative results.
- Do not add a new parameter solely to explain away an inconvenient result after seeing it; state the rationale and predictions first.
- Never describe a proxy score as a direct measurement of subjective experience.

## Code changes

1. Create a focused feature branch.
2. Add or update tests with every behavior change.
3. Update the model documentation, assumptions, and changelog.
4. Preserve deterministic seeds in reproducibility examples.
5. Run unit tests and all smoke simulations.
6. Open a pull request describing changes, limitations, and any known unverified behavior.

## Data and ethics

Do not commit personal, confidential, or sensitive participant data. Empirical studies involving people require appropriate ethics review, informed consent, and data minimization. This model does not justify deliberate severe fear or trauma exposure.

## Review standard

Reviewers should assess mathematical correctness, reproducibility, scope of inference, alternative models, and whether the evidence supports the language used in the documentation. Passing CI is necessary for software quality but is not evidence that the theory is true.
