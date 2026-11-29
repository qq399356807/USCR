"""Randomized OAT trajectory screening for illustrative model parameters.

This is a synthetic sensitivity diagnostic, not empirical inference.
"""
from __future__ import annotations

import argparse
import csv
import random
from dataclasses import replace
from pathlib import Path
from statistics import mean, pstdev

from .presentation_model import MODEL_VERSION, Parameters, run_trajectory

PARAMETERS = (
    "learning_rate", "recovery_rate", "damage_rate", "stress_memory",
    "threat_sensitivity", "curiosity_gain", "social_gain",
)
SCENARIOS = ("balanced", "acute_threat", "chronic_threat", "recovery_after_chronic")
METRICS = ("presentation", "access", "capacity", "integrity", "stress")


def _metrics(final):
    return {
        "presentation": mean(final["presentation"].values()),
        "access": mean(final["access"].values()),
        "capacity": mean(final["capacity"].values()),
        "integrity": mean(final["integrity"].values()),
        "stress": final["stress"],
    }


def analyze(steps=120, trajectories=20, seed=20261129, relative_range=0.2, revision="unspecified"):
    if steps < 1 or trajectories < 2:
        raise ValueError("steps must be positive and trajectories must be at least 2")
    if not 0 < relative_range < 1:
        raise ValueError("relative_range must be between 0 and 1")
    baseline = Parameters()
    bounds = {
        name: (getattr(baseline, name) * (1-relative_range),
               getattr(baseline, name) * (1+relative_range))
        for name in PARAMETERS
    }
    if bounds["stress_memory"][1] > 1.0:
        raise ValueError("relative_range would place stress_memory above its allowed maximum")
    effects = {
        (scenario, parameter, metric): []
        for scenario in SCENARIOS for parameter in PARAMETERS for metric in METRICS
    }
    for scenario_index, scenario in enumerate(SCENARIOS):
        for trajectory_index in range(trajectories):
            rng = random.Random(seed + scenario_index * 100000 + trajectory_index)
            values = {
                name: rng.uniform(*bounds[name]) for name in PARAMETERS
            }
            params = replace(baseline, **values)
            run_seed = seed + scenario_index * 100000 + trajectory_index
            current = _metrics(run_trajectory(scenario, steps, run_seed, params)[-1])
            for parameter in rng.sample(list(PARAMETERS), len(PARAMETERS)):
                low, high = bounds[parameter]
                old = values[parameter]
                new = rng.uniform(low, high)
                if abs(new-old) < 0.2 * (high-low):
                    new = high if old < (low+high)/2 else low
                changed = replace(params, **{parameter: new})
                next_metrics = _metrics(
                    run_trajectory(scenario, steps, run_seed, changed)[-1]
                )
                normalized_step = (new-old)/(high-low)
                for metric in METRICS:
                    effects[(scenario, parameter, metric)].append(
                        (next_metrics[metric]-current[metric])/normalized_step
                    )
                values[parameter] = new
                params = changed
                current = next_metrics
    rows = []
    for scenario in SCENARIOS:
        for parameter in PARAMETERS:
            for metric in METRICS:
                values = effects[(scenario, parameter, metric)]
                rows.append({
                    "model_version": MODEL_VERSION,
                    "revision": revision,
                    "seed": seed,
                    "steps": steps,
                    "scenario": scenario,
                    "parameter": parameter,
                    "metric": metric,
                    "trajectories": len(values),
                    "range_low": bounds[parameter][0],
                    "range_high": bounds[parameter][1],
                    "relative_range": relative_range,
                    "mu": mean(values),
                    "mu_star": mean(abs(x) for x in values),
                    "sigma": pstdev(values),
                    "interpretation": "synthetic randomized OAT screening; conditional on illustrative range",
                })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/global_sensitivity_screen.csv")
    parser.add_argument("--steps", type=int, default=120)
    parser.add_argument("--trajectories", type=int, default=20)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--relative-range", type=float, default=0.2)
    parser.add_argument("--revision", default="unspecified")
    args = parser.parse_args()
    rows = analyze(args.steps, args.trajectories, args.seed, args.relative_range, args.revision)
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} synthetic sensitivity summaries to {path}")


if __name__ == "__main__":
    main()
