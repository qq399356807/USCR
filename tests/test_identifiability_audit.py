import unittest

from models.identifiability_audit import (
    additive, audit, minimum, product, scale_equivalent_triplet,
)


class IdentifiabilityAuditTests(unittest.TestCase):
    def test_product_scale_symmetry_produces_same_observation(self):
        original = (0.60, 0.80, 0.50)
        alternative = scale_equivalent_triplet(*original, 1.10, 0.90)
        self.assertNotEqual(original, alternative)
        self.assertAlmostEqual(product(*original), product(*alternative), places=14)

    def test_transformed_factors_must_remain_in_unit_interval(self):
        with self.assertRaises(ValueError):
            scale_equivalent_triplet(0.9, 0.9, 0.9, 2.0, 1.0)

    def test_aggregation_rules_have_distinct_semantics(self):
        values = (0.60, 0.80, 0.50)
        self.assertAlmostEqual(product(*values), 0.24)
        self.assertAlmostEqual(additive(*values), 0.6333333333333333)
        self.assertAlmostEqual(minimum(*values), 0.50)

    def test_audit_reports_synthetic_non_identification(self):
        result = audit()
        self.assertEqual(result["single_output_jacobian_rank_upper_bound"], 1)
        self.assertEqual(result["number_of_latent_factors"], 3)
        self.assertLess(result["product_difference"], 1e-14)
        self.assertIn("not empirical evidence", result["status"])


if __name__ == "__main__":
    unittest.main()
