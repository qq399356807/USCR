"""Compare alternative presentation aggregation assumptions under identical inputs."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path
from statistics import mean

try:
    from .presentation_model import AGGREGATION_RULES, DIMENSIONS, MODEL_VERSION, run_trajectory
except ImportError:
    from presentation_model import AGGREGATION_RULES, DIMENSIONS, MODEL_VERSION, run_trajectory

SCENARIOS = ("balanced", "acute_threat", "chronic_threat", "recovery_after_chronic")


def compare_aggregations(steps=120, seed=20261129, revision="unspecified"):
    if steps < 1:
        raise ValueError("steps must be positive")
    rows = []
    for scenario in SCENARIOS:
        for rule in AGGREGATION_RULES:
            trajectory = run_trajectory(scenario, steps, seed, aggregation=rule)
            final = trajectory[-1]
            rows.append({
                "model_version": MODEL_VERSION,
                "revision": revision,
                "scenario": scenario,
                "aggregation_rule": rule,
                "steps": steps,
                "seed": seed,
                "final_mean_presentation": mean(final["presentation"].values()),
                "final_mean_access": mean(final["access"].values()),
                "mean_presentation_over_time": mean(
                    mean(item["presentation"][d] for d in DIMENSIONS)
                    for item in trajectory
                ),
                "final_mean_capacity": mean(final["capacity"].values()),
                "final_mean_integrity": mean(final["integrity"].values()),
                "final_stress": final["stress"],
            })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/aggregation_comparison.csv")
    parser.add_argument("--steps", type=int, default=120)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--revision", default="unspecified")
    args = parser.parse_args()
    if args.steps < 1:
        parser.error("--steps must be positive")
    rows = compare_aggregations(args.steps, args.seed, args.revision)
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} aggregation-comparison rows to {path}")


if __name__ == "__main__":
    main()
