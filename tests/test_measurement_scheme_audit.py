import unittest

from models.measurement_scheme_audit import (
    audit, observation_jacobian, rank_three_columns,
)


class MeasurementSchemeAuditTests(unittest.TestCase):
    def test_one_composite_output_has_rank_one(self):
        rows = observation_jacobian("product", ("P",), 0.6, 0.4, 0.8)
        self.assertEqual(rank_three_columns(rows), 1)

    def test_one_independent_factor_indicator_has_rank_two(self):
        rows = observation_jacobian("product", ("P", "C"), 0.6, 0.4, 0.8)
        self.assertEqual(rank_three_columns(rows), 2)

    def test_two_independent_factor_indicators_restore_local_rank_for_product(self):
        rows = observation_jacobian("product", ("P", "C", "A"), 0.6, 0.4, 0.8)
        self.assertEqual(rank_three_columns(rows), 3)

    def test_additive_rule_has_full_local_rank_with_two_factor_indicators(self):
        rows = observation_jacobian("additive", ("P", "C", "A"), 0.6, 0.4, 0.8)
        self.assertEqual(rank_three_columns(rows), 3)

    def test_minimum_rule_rank_depends_on_which_factor_is_smallest(self):
        s_min = observation_jacobian("minimum", ("P", "C", "A"), 0.6, 0.4, 0.8)
        c_min = observation_jacobian("minimum", ("P", "C", "A"), 0.3, 0.6, 0.8)
        self.assertEqual(rank_three_columns(s_min), 3)
        self.assertEqual(rank_three_columns(c_min), 2)

    def test_minimum_tie_is_flagged_as_nondifferentiable(self):
        with self.assertRaises(ValueError):
            observation_jacobian("minimum", ("P",), 0.4, 0.4, 0.8)

    def test_report_is_explicitly_synthetic(self):
        result = audit()
        self.assertIn("not empirical evidence", result["status"])
        self.assertEqual(result["local_jacobian_ranks"]["product"]["P_only"], 1)


if __name__ == "__main__":
    unittest.main()
