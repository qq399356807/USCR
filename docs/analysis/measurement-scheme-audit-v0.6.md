# Measurement-scheme and local-rank audit — v0.6

**Status:** synthetic local-Jacobian design analysis; no validated indicators or empirical observations.

## 1. Purpose

The v0.5 audit established that a single scalar presentation output cannot independently identify three unrestricted factors C, S, and A. This increment asks a narrower design question: what additional independent information would be required for the local observation map to have enough rank to distinguish the three factors?

The answer is conditional on the assumed observation map and does not establish that suitable real-world indicators exist.

## 2. Local rank results

At an interior synthetic point (C,S,A)=(0.60,0.40,0.80), the analytic Jacobian audit reports:

| Aggregation | Observation scheme | Local Jacobian rank | Interpretation |
|---|---|---:|---|
| Product | P | 1 | One composite gives one local constraint |
| Product | P, C | 2 | One independent factor indicator adds one constraint |
| Product | P, C, A | 3 | Full local rank if C and A are independently observed and nonzero |
| Product | P, S, A | 3 | Full local rank if S and A are independently observed and nonzero |
| Additive mean | P | 1 | One composite gives one local constraint |
| Additive mean | P, C, A | 3 | Full local rank with two independent factor indicators |
| Minimum | P, C, A; S is unique minimum | 3 | P identifies the unmeasured bottleneck locally |
| Minimum | P, C, A; C is unique minimum | 2 | P duplicates the already observed C constraint; S remains locally invisible |
| Minimum | P, C, A; A is unique minimum | 2 | P duplicates the already observed A constraint; S remains locally invisible |

For the product rule, if P, C, and A are observed and C,A are nonzero, then S=P/(C A). This algebraic inversion is not a claim that any current USCR indicator validly measures C or A.

## 3. Interpretation of rank

A full column rank Jacobian is a necessary local information condition for locally distinguishing three continuously varying factors under the stated smooth observation map. It is not, by itself, sufficient for:
- global uniqueness;
- practical estimation from finite noisy data;
- correct specification of the transition equations;
- valid construct measurement;
- causal interpretation;
- or any claim about phenomenal consciousness.

The minimum rule is piecewise smooth and nondifferentiable at ties. Its local information depends on which factor is smallest. A reported full-rank result at one synthetic point must not be generalized across the state space.

## 4. Research design implications

1. Define the target construct independently of the model equation.
2. Identify candidate indicators for two factors before estimating the third from P.
3. Demonstrate that the indicators have independent information and acceptable reliability.
4. Test convergent and discriminant validity, measurement invariance, and measurement error.
5. Report when the required indicators do not exist; simplify the model rather than treating latent factors as observed.
6. For minimum aggregation, record the active bottleneck and tie behavior; do not use a single local rank calculation as a global claim.
7. Validate predictive performance on held-out observations only after the observation model and measurement assumptions are justified.

## 5. Reproducibility

```bash
python -m models.measurement_scheme_audit --out outputs/measurement_scheme_audit.json
python -m unittest discover -s tests -v
```

The script uses analytic gradients and a deterministic synthetic point. It does not fit parameters or use participant data.

## 6. Limits and next step

This is a local observation-map audit, not a full observability analysis of the nonlinear time-evolving simulator. A complete dynamic analysis would require a formal state-space observation model, parameter and initial-state specification, and suitable symbolic or numerical observability-identifiability methods. It must not be inferred from the present algebraic rank table.

The universe-level ontological hypothesis remains outside this functional model and is not tested by this work.
