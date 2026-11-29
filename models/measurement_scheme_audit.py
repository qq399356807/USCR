"""Local observation-scheme rank audit for the C/S/A presentation factors.

Uses exact-form analytic Jacobians evaluated at synthetic interior points.
It is a design diagnostic, not an empirical measurement model.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


def _det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def rank_three_columns(rows, tol=1e-12):
    """Numerical rank for a small matrix with exactly three columns."""
    rows = [tuple(float(v) for v in row) for row in rows]
    if not rows:
        return 0
    if any(len(row) != 3 for row in rows):
        raise ValueError("every Jacobian row must have three columns")
    for indices in itertools.combinations(range(len(rows)), 3):
        if abs(_det3([rows[i] for i in indices])) > tol:
            return 3
    for r1, r2 in itertools.combinations(rows, 2):
        for i, j in itertools.combinations(range(3), 2):
            if abs(r1[i] * r2[j] - r1[j] * r2[i]) > tol:
                return 2
    return 1 if any(abs(v) > tol for row in rows for v in row) else 0


def presentation_gradient(rule, c, s, a):
    if rule == "product":
        return (s * a, c * a, c * s)
    if rule == "additive":
        return (1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0)
    if rule == "minimum":
        values = (c, s, a)
        minimum = min(values)
        if sum(abs(v - minimum) <= 1e-12 for v in values) != 1:
            raise ValueError("minimum aggregation is nondifferentiable at a tie")
        index = values.index(minimum)
        return tuple(1.0 if i == index else 0.0 for i in range(3))
    raise ValueError(f"unknown aggregation rule: {rule}")


def observation_jacobian(rule, observations, c, s, a):
    rows = []
    for observed in observations:
        if observed == "P":
            rows.append(presentation_gradient(rule, c, s, a))
        elif observed == "C":
            rows.append((1.0, 0.0, 0.0))
        elif observed == "S":
            rows.append((0.0, 1.0, 0.0))
        elif observed == "A":
            rows.append((0.0, 0.0, 1.0))
        else:
            raise ValueError(f"unknown observation: {observed}")
    return rows


def audit():
    schemes = {
        "P_only": ("P",),
        "P_and_C": ("P", "C"),
        "P_and_C_and_A": ("P", "C", "A"),
        "P_and_S_and_A": ("P", "S", "A"),
    }
    report = {}
    for rule in ("product", "additive"):
        report[rule] = {
            name: rank_three_columns(observation_jacobian(rule, obs, 0.60, 0.40, 0.80))
            for name, obs in schemes.items()
        }
    report["minimum"] = {
        "S_is_unique_minimum__P_C_A": rank_three_columns(
            observation_jacobian("minimum", ("P", "C", "A"), 0.60, 0.40, 0.80)
        ),
        "C_is_unique_minimum__P_C_A": rank_three_columns(
            observation_jacobian("minimum", ("P", "C", "A"), 0.30, 0.60, 0.80)
        ),
        "A_is_unique_minimum__P_C_A": rank_three_columns(
            observation_jacobian("minimum", ("P", "C", "A"), 0.60, 0.80, 0.30)
        ),
    }
    return {
        "status": "synthetic local Jacobian design audit; not empirical evidence",
        "latent_factors": ["C", "S", "A"],
        "rank_interpretation": "rank 3 is a necessary local information condition for three-factor local identification under the stated observation map; it is not sufficient for global or practical identification",
        "synthetic_evaluation_point": {"C": 0.60, "S": 0.40, "A": 0.80},
        "local_jacobian_ranks": report,
        "design_conclusion": [
            "P alone provides at most one local constraint for three factors.",
            "Adding only one independent factor indicator raises the maximum rank to two.",
            "For product and additive rules, observing P plus two independent factor indicators yields local rank three at interior points.",
            "For minimum aggregation, the same nominal scheme only yields rank three when the unmeasured factor is the unique minimum; if a directly observed factor is already the minimum, P supplies no local information about the remaining factor.",
            "Rank three is not proof that real-world indicators validly measure C, S, or A, nor does it establish phenomenal consciousness.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/measurement_scheme_audit.json")
    args = parser.parse_args()
    result = audit()
    target = Path(args.out)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
