# Nested model comparison (v0.2)

Four nested variants are provided to expose which mechanisms generate which simulated patterns:

| Variant | Current state/access | Learned capacity | Structural integrity |
|---|---:|---:|---:|
| M0 state-only | Yes | Fixed | Fixed |
| M1 state + capacity | Yes | Adaptive | Fixed |
| M2 state + structure | Yes | Fixed | Adaptive |
| M3 full model | Yes | Adaptive | Adaptive |

Run:

~~~bash
python -m models.model_comparison --out outputs/model_comparison.csv --steps 120
~~~

All variants receive the same scenario schedule and random initial seed, enabling descriptive comparison of their trajectories and endpoints. The v0.4.0 output also reports final mean access A alongside presentation, capacity, and integrity.

**Critical limitation:** this script does not establish which model is empirically best. Without observed data, there is no legitimate predictive score, likelihood comparison, or model-selection conclusion. A later empirical comparison must use preregistered measures and held-out observations, and must account for model complexity.
