import unittest

from models.aggregation_analysis import compare_aggregations


class AggregationAnalysisTests(unittest.TestCase):
    def test_comparison_is_complete_and_deterministic(self):
        first = compare_aggregations(steps=20, seed=17)
        second = compare_aggregations(steps=20, seed=17)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 4 * 3)
        self.assertEqual(
            {row["aggregation_rule"] for row in first},
            {"product", "additive", "minimum"},
        )
        self.assertTrue(all(0 <= row["final_mean_presentation"] <= 1 for row in first))
        self.assertTrue(all(0 <= row["final_mean_access"] <= 1 for row in first))
        self.assertTrue(all(row["model_version"] == "0.4.0" for row in first))

    def test_invalid_steps_are_rejected(self):
        with self.assertRaises(ValueError):
            compare_aggregations(steps=0)


if __name__ == "__main__":
    unittest.main()
