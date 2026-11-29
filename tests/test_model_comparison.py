import unittest
from models.model_comparison import compare, variants

class ModelComparisonTests(unittest.TestCase):
    def test_four_nested_variants_are_defined(self):
        self.assertEqual(set(variants()), {
            "M0_state_only", "M1_state_capacity",
            "M2_state_structure", "M3_full_three_layer"
        })

    def test_comparison_is_reproducible_and_complete(self):
        a = compare(steps=25, seed=99)
        b = compare(steps=25, seed=99)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 16)
        self.assertTrue(all(0 <= x["final_mean_presentation"] <= 1 for x in a))
        self.assertTrue(all(0 <= x["final_mean_access"] <= 1 for x in a))
        self.assertTrue(all(x["model_version"] == "0.4.0" for x in a))

if __name__ == "__main__":
    unittest.main()
