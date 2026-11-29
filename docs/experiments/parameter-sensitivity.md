# Parameter sensitivity analysis

The current script performs one-at-a-time (OAT) perturbations for seven illustrative parameters. Each parameter is evaluated at its baseline value and at baseline × 0.8 and baseline × 1.2, under each of the four synthetic scenarios.

Run:

~~~bash
python -m models.sensitivity_analysis --out outputs/sensitivity.csv --steps 120 --seed 20261129 --revision "$(git rev-parse HEAD)"
~~~

## What the analysis does

- Holds the scenario, seed, and all other parameters fixed.
- Perturbs one parameter at a time.
- Reports final mean presentation, access, capacity, integrity, and stress.
- Writes model version and source revision into each row.

## What it does not do

- The ±20% range is not an empirical confidence interval or a justified prior.
- OAT does not detect interactions between parameters.
- It does not establish parameter identifiability.
- It does not estimate uncertainty in real populations.
- It does not select a best-fitting model because no empirical dataset is used.

## Next methodological step

Before interpreting any parameter ranking, run a preregistered global sensitivity design over defensible ranges, inspect parameter interactions, and test whether qualitative conclusions remain stable across alternative aggregation rules and nested model structures. Ranges must be justified independently rather than chosen to produce a preferred result.
