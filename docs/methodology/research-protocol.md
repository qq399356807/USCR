# Research protocol and model governance

**Applies to:** USCR numerical functional-presentation model  
**Current executable model version:** 0.3.0
**Current research-document milestone:** 0.4.0  
**Status:** protocol proposal, not an empirical study registration.

## 1. Claim hierarchy

Every project statement must be assigned to one of four levels:

1. **Definition:** a stipulated meaning used for bookkeeping.
2. **Model assumption:** an equation or parameterization chosen to explore consequences.
3. **Simulation result:** a consequence of code, inputs, and random seed.
4. **Empirical claim:** a statement about the world supported by independently collected observations.

A result at one level must never be silently promoted to the next. Simulations cannot verify their own assumptions.

## 2. Current scope

The model studies functional-presentation proxies under changing synthetic exposure conditions. It does not operationalize phenomenal consciousness, establish a universal substrate, or determine whether consciousness can exist without a biological brain.

The universe-level consciousness-basis proposal remains a separate ontological hypothesis. It may enter a quantitative model only after a measurement rule and a prediction that differs from competing accounts have been specified.

## 3. Operationalization and theory comparison resources

The v0.4 [operationalization matrix](../experiments/operationalization-matrix-v0.4.md) separates observed indicators, construct estimates, model states, and phenomenal claims. The [theory-comparison protocol](theory-comparison-protocol-v0.4.md) requires a common explanandum, divergent predictions, null alternatives, and claim-specific evidence grades. The [preregistration template](preregistration-template-v0.4.md) is a planning scaffold only; it is not a registered study or ethics approval.

## 4. Minimum design for future empirical work

Before data collection, register target population, inclusion/exclusion criteria, construct definitions, validated measures, outcomes, exposure and comparison conditions, sampling and power rationale, confounders, missing-data handling, analysis code, model-comparison criteria, stopping rules, adverse-event safeguards, ethics approval, and consent process where applicable.

No deliberate induction of severe fear or trauma is justified by this exploratory model. Initial work should use low-risk naturally occurring variation or benign tasks under appropriate oversight.

## 5. Model comparison

The repository provides state-only, state+capacity, state+structure, and full three-layer variants, as well as product, additive, and minimum presentation aggregation rules.

Current scripts compare synthetic behavior only. They do not establish empirical superiority. A later empirical comparison must use preregistered measures, held-out observations, calibration/residual checks, and complexity-aware criteria. Prefer the simpler model when predictive performance is indistinguishable.

## 6. Sensitivity and uncertainty

All coefficients are illustrative and unfitted. Before interpreting magnitudes:
- run one-at-a-time parameter sensitivity;
- test broad parameter ranges and alternative functional forms;
- report qualitative conclusion reversals across settings;
- distinguish parameter uncertainty from random initial-condition variation;
- do not report synthetic replicate ranges as population confidence intervals;
- record the aggregation rule in every run manifest.

The ±20% parameter perturbation is a software diagnostic, not a scientifically justified uncertainty interval.

## 7. Falsification and revision triggers

Revise or reject a model component if preregistered observable predictions repeatedly fail in independent data; a simpler competing model predicts held-out observations as well or better; parameter estimates are unstable or unidentifiable; the six-dimension taxonomy fails reliability or discriminant-validity checks; measures primarily reflect language, education, motor ability, or reporting style; or qualitative conclusions depend entirely on an unvalidated aggregation rule.

The phrase "the medium filtered it" is not an acceptable rescue explanation unless the filter is independently specified and measured before observing the result.

## 8. Version control and audit trail

- Preserve original hypotheses unchanged.
- Put substantive changes on named branches and submit pull requests.
- Every model version must list equations, parameter defaults, assumptions, known defects, and reproducible commands.
- Archive outputs with commit/revision, seed, run configuration, and manifest.
- Never overwrite a failed result; retain logs and outputs with commit SHA and seed.
- Keep empirical datasets separate from generated synthetic data.
- Do not publish personal or sensitive participant data in the repository.

## 9. Publication language

Use "the model represents", "the simulation implies under its assumptions", and "the data are consistent with". Avoid "proves consciousness", "measures the cosmic mind", or "demonstrates survival after death".
