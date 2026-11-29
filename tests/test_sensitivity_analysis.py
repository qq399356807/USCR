import unittest
from models.sensitivity_analysis import analyze

class SensitivityTests(unittest.TestCase):
    def test_sensitivity_output_is_deterministic_and_complete(self):
        first = analyze(steps=20, seed=12)
        second = analyze(steps=20, seed=12)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 4 * (1 + 7 * 2))
        self.assertTrue(all(0.0 <= row["metric_presentation"] <= 1.0 for row in first))
        self.assertTrue(all(0.0 <= row["metric_access"] <= 1.0 for row in first))
        self.assertTrue(all(row["model_version"] == "0.4.0" for row in first))

    def test_invalid_relative_change_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze(steps=10, relative_change=1.0)

if __name__ == "__main__":
    unittest.main()
