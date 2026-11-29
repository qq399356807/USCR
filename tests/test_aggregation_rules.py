import unittest

from models.presentation_model import (
    aggregate_presentation,
    run_trajectory,
    simulate,
)


class AggregationTests(unittest.TestCase):
    def test_rules_encode_distinct_explicit_assumptions(self):
        self.assertAlmostEqual(aggregate_presentation(0.5, 0.8, 0.4, "product"), 0.16)
        self.assertAlmostEqual(aggregate_presentation(0.5, 0.8, 0.4, "additive"), 0.5666666667)
        self.assertAlmostEqual(aggregate_presentation(0.5, 0.8, 0.4, "minimum"), 0.4)

    def test_unknown_rule_is_rejected(self):
        with self.assertRaises(ValueError):
            aggregate_presentation(0.5, 0.5, 0.5, "mystery")

    def test_nonpositive_steps_are_rejected(self):
        with self.assertRaises(ValueError):
            run_trajectory("balanced", steps=0)
        with self.assertRaises(ValueError):
            simulate(replicates=1, steps=0)

    def test_alternative_rules_are_recorded_in_trajectory_outputs(self):
        product = run_trajectory("balanced", steps=5, seed=2, aggregation="product")
        additive = run_trajectory("balanced", steps=5, seed=2, aggregation="additive")
        self.assertNotEqual(product[-1]["presentation"], additive[-1]["presentation"])


if __name__ == "__main__":
    unittest.main()
