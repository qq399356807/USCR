"""Deterministic algebraic audit of presentation aggregation identifiability.

This script uses synthetic values only. It is not fitted to observations.
Run: python -m models.identifiability_audit --out outputs/identifiability_audit.json
"""
from __future__ import annotations

import argparse
import math
import json
from pathlib import Path


def product(c: float, s: float, a: float) -> float:
    return c * s * a


def additive(c: float, s: float, a: float) -> float:
    return (c + s + a) / 3.0


def minimum(c: float, s: float, a: float) -> float:
    return min(c, s, a)


def scale_equivalent_triplet(c: float, s: float, a: float,
                             scale_c: float, scale_s: float):
    """Return a distinct in-range triplet with exactly the same product."""
    inputs = (c, s, a, scale_c, scale_s)
    if not all(math.isfinite(x) for x in inputs):
        raise ValueError("factors and scales must be finite")
    if not all(0.0 <= x <= 1.0 for x in (c, s, a)):
        raise ValueError("input factors must be in [0, 1]")
    if scale_c <= 0 or scale_s <= 0:
        raise ValueError("scales must be positive")
    candidate = (c * scale_c, s * scale_s, a / (scale_c * scale_s))
    if not all(math.isfinite(x) and 0.0 <= x <= 1.0 for x in candidate):
        raise ValueError("transformed factors must remain finite and in [0, 1]")
    return candidate


def audit():
    original = (0.60, 0.80, 0.50)
    equivalent = scale_equivalent_triplet(*original, 1.10, 0.90)
    product_values = {
        "original": product(*original),
        "alternative": product(*equivalent),
    }
    return {
        "status": "synthetic algebraic diagnostic; not empirical evidence",
        "observation_scheme": "one scalar presentation output P",
        "original_factors": dict(zip(("C", "S", "A"), original)),
        "alternative_factors": dict(zip(("C", "S", "A"), equivalent)),
        "product_output": product_values,
        "product_difference": abs(product_values["original"] - product_values["alternative"]),
        "single_output_jacobian_rank_upper_bound": 1,
        "number_of_latent_factors": 3,
        "aggregation_examples": {
            "product": product(*original),
            "additive_mean": additive(*original),
            "minimum": minimum(*original),
        },
        "interpretation": [
            "A single scalar P cannot independently identify three unrestricted latent factors.",
            "The product rule admits a continuum of scale-equivalent C/S/A decompositions within the unit cube.",
            "A scalar additive or minimum output also cannot identify three unrestricted factors from one observation.",
            "Repeated observations only help when transition equations, known inputs, initial conditions, and observation mappings impose independently justified constraints.",
            "This algebraic result does not establish that any factor corresponds to phenomenal consciousness.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/identifiability_audit.json")
    args = parser.parse_args()
    result = audit()
    target = Path(args.out)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
