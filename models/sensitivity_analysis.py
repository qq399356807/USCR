"""One-at-a-time parameter sensitivity analysis for the current presentation model."""
from __future__ import annotations
import argparse
import csv
from dataclasses import replace
from pathlib import Path
from statistics import mean
try:
    from .presentation_model import MODEL_VERSION, Parameters, run_trajectory
except ImportError:  # direct script execution
    from presentation_model import MODEL_VERSION, Parameters, run_trajectory

PARAMETERS = (
    "learning_rate", "recovery_rate", "damage_rate", "stress_memory",
    "threat_sensitivity", "curiosity_gain", "social_gain",
)
SCENARIOS = ("balanced", "acute_threat", "chronic_threat", "recovery_after_chronic")

def analyze(steps=120, seed=20261129, relative_change=0.2, revision="unspecified"):
    if steps < 1:
        raise ValueError("steps must be positive")
    if not 0 < relative_change < 1:
        raise ValueError("relative_change must be between 0 and 1")
    baseline = Parameters()
    rows = []
    for scenario in SCENARIOS:
        base = run_trajectory(scenario, steps, seed, baseline)[-1]
        base_metrics = {
            "presentation": mean(base["presentation"].values()),
            "access": mean(base["access"].values()),
            "capacity": mean(base["capacity"].values()),
            "integrity": mean(base["integrity"].values()),
            "stress": base["stress"],
        }
        rows.append({"model_version": MODEL_VERSION, "revision": revision,
                     "scenario": scenario, "parameter": "BASELINE", "multiplier": 1.0,
                     **{"metric_" + k: v for k, v in base_metrics.items()}})
        for parameter in PARAMETERS:
            center = getattr(baseline, parameter)
            for multiplier in (1.0-relative_change, 1.0+relative_change):
                varied = replace(baseline, **{parameter: center * multiplier})
                result = run_trajectory(scenario, steps, seed, varied)[-1]
                metrics = {
                    "presentation": mean(result["presentation"].values()),
                    "access": mean(result["access"].values()),
                    "capacity": mean(result["capacity"].values()),
                    "integrity": mean(result["integrity"].values()),
                    "stress": result["stress"],
                }
                rows.append({"model_version": MODEL_VERSION, "revision": revision,
                             "scenario": scenario, "parameter": parameter,
                             "multiplier": multiplier,
                             **{"metric_" + k: v for k, v in metrics.items()}})
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/sensitivity.csv")
    parser.add_argument("--steps", type=int, default=120)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--relative-change", type=float, default=0.2)
    parser.add_argument("--revision", default="unspecified")
    args = parser.parse_args()
    if args.steps < 1:
        parser.error("--steps must be positive")
    rows = analyze(args.steps, args.seed, args.relative_change, args.revision)
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} sensitivity rows to {path}")

if __name__ == "__main__":
    main()
