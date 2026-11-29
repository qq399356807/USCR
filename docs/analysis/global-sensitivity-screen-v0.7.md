# Randomized parameter-sensitivity screening — v0.7

**Status:** synthetic sensitivity screening over illustrative parameter ranges; not empirical inference or parameter identification.

## 1. Motivation

The existing v0.2 OAT analysis perturbs one parameter around the default while holding all others fixed. It is transparent but does not explore how effects change across different combinations of the other parameters. This increment adds randomized one-factor-at-a-time trajectories through a bounded parameter region.

## 2. Design

- Seven parameters are varied: learning rate, recovery rate, damage rate, stress memory, threat sensitivity, curiosity gain, and social gain.
- Each parameter range is baseline × (1 ± 0.20).
- Each trajectory begins at a seeded random point inside the hyper-rectangle.
- Parameters are changed one at a time in a seeded random order; the remaining parameters are held at their current trajectory values.
- The same initial-state seed is reused for paired parameter evaluations to reduce variation unrelated to the parameter perturbation.
- The analysis is repeated for all four synthetic scenarios.
- Each elementary effect is normalized by the fraction of the selected parameter range traversed.

The ±20% range is retained for continuity with the earlier OAT diagnostic. It is not a confidence interval, prior distribution, or empirically justified plausible range.

## 3. Reported summaries

For each scenario, parameter, and outcome metric, the script reports:

- μ: mean signed elementary effect;
- μ*: mean absolute elementary effect;
- σ: population standard deviation of elementary effects;
- number of trajectories and the parameter range used.

A larger μ* indicates greater output sensitivity within this particular design region. A larger σ can reflect nonlinearity or dependence of the effect on the other parameters along the sampled trajectories. These summaries are conditional on the equations, default values, selected range, scenario, seed, and output metric.

## 4. Interpretation limits

This is not a formal Sobol variance decomposition and should not be labelled as one. It does not:
- estimate a posterior distribution or real-world parameter uncertainty;
- establish structural or practical identifiability;
- validate the chosen ±20% ranges;
- establish causal effects in biological systems;
- compare predictive accuracy against empirical observations;
- measure consciousness or subjective experience.

A parameter may be highly influential in this simulator yet impossible to estimate from available observations. Sensitivity and identifiability are distinct.

## 5. Reproducibility

```bash
python -m models.global_sensitivity_screen --out outputs/global_sensitivity_screen.csv --steps 120 --trajectories 20 --seed 20261129 --relative-range 0.2 --revision "$(git rev-parse HEAD)"
python -m unittest discover -s tests -v
```

The output is deterministic for a fixed code revision and seed. Each row records the model version, source revision, seed, step count, parameter range, and interpretation. It does not use empirical participant or clinical data.

## 6. Next step

Before treating any ranking as scientifically relevant, justify parameter ranges from independent sources, define an empirical observation model, and assess identifiability. Only then should practical uncertainty and held-out predictive performance be evaluated. If the model cannot identify a parameter, report the identifiable combination or simplify the model rather than interpreting a sensitivity ranking as an estimate.
