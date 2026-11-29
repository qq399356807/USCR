"""Exploratory numerical model of individual functional presentation.

Run: python -m models.presentation_model --outdir outputs --replicates 100
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict

DIMENSIONS = ("perception", "memory", "emotion", "relation", "self_model", "abstraction")
AGGREGATION_RULES = ("product", "additive", "minimum")
MODEL_VERSION = "0.4.0"


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def sigmoid(x):
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


def aggregate_presentation(capacity, integrity, access, rule="product"):
    """Combine three normalized factors under an explicit structural assumption."""
    values = (clamp(capacity), clamp(integrity), clamp(access))
    if rule == "product":
        return values[0] * values[1] * values[2]
    if rule == "additive":
        return sum(values) / 3.0
    if rule == "minimum":
        return min(values)
    raise ValueError(f"Unknown aggregation rule: {rule}")


@dataclass(frozen=True)
class Parameters:
    learning_rate: float = 0.025
    recovery_rate: float = 0.012
    damage_rate: float = 0.0025
    stress_memory: float = 0.72
    threat_sensitivity: float = 1.65
    curiosity_gain: float = 0.65
    social_gain: float = 0.35

    def __post_init__(self):
        values = (self.learning_rate, self.recovery_rate, self.damage_rate,
                  self.threat_sensitivity, self.curiosity_gain, self.social_gain)
        if not all(math.isfinite(x) and x >= 0 for x in values):
            raise ValueError("rate and gain parameters must be finite and nonnegative")
        if not math.isfinite(self.stress_memory) or not 0 <= self.stress_memory <= 1:
            raise ValueError("stress_memory must be finite and between 0 and 1")


@dataclass
class State:
    capacity: Dict[str, float]
    integrity: Dict[str, float]
    stress: float = 0.0


@dataclass(frozen=True)
class Environment:
    threat: float = 0.0
    curiosity: float = 0.35
    social_support: float = 0.4

    def __post_init__(self):
        values = (self.threat, self.curiosity, self.social_support)
        if not all(math.isfinite(x) for x in values):
            raise ValueError("environment inputs must be finite")


def initial_state(seed=0):
    rng = random.Random(seed)
    return State(
        {d: clamp(0.62 + rng.uniform(-0.025, 0.025)) for d in DIMENSIONS},
        {d: clamp(0.94 + rng.uniform(-0.015, 0.015)) for d in DIMENSIONS},
    )


def environment_for(scenario, t):
    if scenario == "balanced":
        threat = 0.12
    elif scenario == "acute_threat":
        threat = 0.95 if 20 <= t < 30 else 0.12
    elif scenario == "chronic_threat":
        threat = 0.72 if 10 <= t < 80 else 0.12
    elif scenario == "recovery_after_chronic":
        threat = 0.72 if 10 <= t < 55 else 0.08
    else:
        raise ValueError(f"Unknown scenario: {scenario}")
    curiosity = 0.35 if threat < 0.6 else 0.12
    support = 0.25 if scenario == "chronic_threat" else 0.45
    return Environment(threat, curiosity, support)


def step(state, env, t, params=Parameters(), aggregation="product"):
    if aggregation not in AGGREGATION_RULES:
        raise ValueError(f"Unknown aggregation rule: {aggregation}")
    threat, curiosity, support = map(clamp, (env.threat, env.curiosity, env.social_support))
    state.stress = clamp(params.stress_memory * state.stress +
                         (1.0 - params.stress_memory) * threat)
    presentation = {}
    accessibility = {}
    for index, d in enumerate(DIMENSIONS):
        sensitivity = params.threat_sensitivity * (0.82 + 0.09 * index)
        social_weight = 1.0 if d in ("emotion", "relation", "self_model") else 0.65
        drive = (1.45 - sensitivity * (0.8 * threat + 0.55 * state.stress)
                 + params.curiosity_gain * curiosity * (0.85 + 0.04 * index)
                 + params.social_gain * support * social_weight)
        access = sigmoid(drive)
        accessibility[d] = access
        value = aggregate_presentation(
            state.capacity[d], state.integrity[d], access, aggregation
        )
        presentation[d] = value
        learning = (params.learning_rate * (0.25 + curiosity + 0.5 * support)
                    * (1.0 - state.capacity[d]) * (0.25 + value))
        vulnerability = 0.75 + 0.08 * index
        damage = params.damage_rate * state.stress ** 2 * vulnerability
        recovery = params.recovery_rate * (1.0 - state.stress) * (1.0 - state.integrity[d])
        state.capacity[d] = clamp(state.capacity[d] + learning)
        state.integrity[d] = clamp(state.integrity[d] - damage + recovery)
    return {
        "time": t, "threat": threat, "stress": state.stress,
        "presentation": presentation.copy(), "access": accessibility.copy(),
        "capacity": state.capacity.copy(), "integrity": state.integrity.copy()
    }


def run_trajectory(scenario, steps=120, seed=0, params=Parameters(), aggregation="product"):
    if steps < 1:
        raise ValueError("steps must be positive")
    if aggregation not in AGGREGATION_RULES:
        raise ValueError(f"Unknown aggregation rule: {aggregation}")
    state = initial_state(seed)
    return [
        step(state, environment_for(scenario, t), t, params, aggregation)
        for t in range(steps)
    ]


def simulate(replicates=100, steps=120, seed=20261129, params=Parameters(),
             aggregation="product"):
    if replicates < 1 or steps < 1:
        raise ValueError("replicates and steps must be positive")
    scenarios = ("balanced", "acute_threat", "chronic_threat", "recovery_after_chronic")
    rows, summaries = [], []
    for si, scenario in enumerate(scenarios):
        trajectories = [
            run_trajectory(scenario, steps, seed + si * 100000 + r, params, aggregation)
            for r in range(replicates)
        ]
        for rep, trajectory in enumerate(trajectories):
            for result in trajectory:
                row = {"scenario": scenario, "replicate": rep, "time": result["time"],
                       "threat": result["threat"], "stress": result["stress"]}
                for d in DIMENSIONS:
                    for group in ("presentation", "access", "capacity", "integrity"):
                        row[group + "_" + d] = result[group][d]
                row["presentation_mean"] = sum(result["presentation"].values()) / len(DIMENSIONS)
                rows.append(row)
        finals = [trajectory[-1] for trajectory in trajectories]
        summary = {"scenario": scenario, "replicates": replicates, "steps": steps,
                   "aggregation": aggregation}
        for group in ("presentation", "access", "capacity", "integrity"):
            vals = [sum(x[group].values()) / len(DIMENSIONS) for x in finals]
            summary["final_" + group + "_mean"] = sum(vals) / len(vals)
            summary["final_" + group + "_min"] = min(vals)
            summary["final_" + group + "_max"] = max(vals)
        summaries.append(summary)
    return rows, summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outdir", default="outputs")
    parser.add_argument("--replicates", type=int, default=100)
    parser.add_argument("--steps", type=int, default=120)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--aggregation", choices=AGGREGATION_RULES, default="product")
    parser.add_argument("--revision", default="unspecified")
    args = parser.parse_args()
    if args.replicates < 1 or args.steps < 1:
        parser.error("replicates and steps must be positive")
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    rows, summaries = simulate(args.replicates, args.steps, args.seed,
                               aggregation=args.aggregation)
    with (outdir / "presentation_model_timeseries.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (outdir / "presentation_model_summary.json").write_text(
        json.dumps(summaries, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    manifest = {
        "model_version": MODEL_VERSION, "manifest_schema_version": "1.0.0",
        "revision": args.revision, "seed": args.seed, "steps": args.steps,
        "replicates_per_scenario": args.replicates,
        "parameters": asdict(Parameters()),
        "aggregation_rule": args.aggregation,
        "scenarios": ["balanced", "acute_threat", "chronic_threat", "recovery_after_chronic"],
        "dimensions": list(DIMENSIONS),
        "interpretation": "synthetic exploratory simulation; not empirical evidence",
    }
    (outdir / "run_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summaries, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
