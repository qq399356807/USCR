"""Compare nested model variants under identical synthetic scenarios.

This is a structural comparison of model behavior, not a fit test: there are no
empirical observations in this repository against which to score predictive accuracy.
"""
from __future__ import annotations
import argparse, csv
from dataclasses import replace
from pathlib import Path
from statistics import mean
try:
    from .presentation_model import MODEL_VERSION, Parameters, run_trajectory
except ImportError:
    from presentation_model import MODEL_VERSION, Parameters, run_trajectory

SCENARIOS = ("balanced", "acute_threat", "chronic_threat", "recovery_after_chronic")

def variants():
    base = Parameters()
    return {
        "M0_state_only": replace(base, learning_rate=0.0, damage_rate=0.0, recovery_rate=0.0),
        "M1_state_capacity": replace(base, damage_rate=0.0, recovery_rate=0.0),
        "M2_state_structure": replace(base, learning_rate=0.0),
        "M3_full_three_layer": base,
    }

def compare(steps=120, seed=20261129, revision="unspecified"):
    if steps < 1:
        raise ValueError("steps must be positive")
    rows = []
    for scenario in SCENARIOS:
        for name, params in variants().items():
            trajectory = run_trajectory(scenario, steps, seed, params)
            final = trajectory[-1]
            rows.append({
                "model_version": MODEL_VERSION,
                "revision": revision,
                "scenario": scenario,
                "model": name,
                "steps": steps,
                "seed": seed,
                "final_mean_presentation": mean(final["presentation"].values()),
                "final_mean_access": mean(final["access"].values()),
                "final_mean_capacity": mean(final["capacity"].values()),
                "final_mean_integrity": mean(final["integrity"].values()),
                "final_stress": final["stress"],
                "mean_presentation_over_time": mean(
                    mean(item["presentation"].values()) for item in trajectory
                ),
            })
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/model_comparison.csv")
    parser.add_argument("--steps", type=int, default=120)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--revision", default="unspecified")
    args = parser.parse_args()
    if args.steps < 1:
        parser.error("--steps must be positive")
    rows = compare(args.steps, args.seed, args.revision)
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} descriptive model-comparison rows to {path}")

if __name__ == "__main__":
    main()
