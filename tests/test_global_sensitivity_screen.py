import unittest

from models.global_sensitivity_screen import analyze


class GlobalSensitivityScreenTests(unittest.TestCase):
    def test_output_shape_and_nonnegative_dispersion(self):
        rows = analyze(steps=12, trajectories=2, seed=42)
        self.assertEqual(len(rows), 4 * 7 * 5)
        self.assertTrue(all(row["trajectories"] == 2 for row in rows))
        self.assertTrue(all(row["mu_star"] >= 0 for row in rows))
        self.assertIn("access", {row["metric"] for row in rows})
        self.assertTrue(all(row["sigma"] >= 0 for row in rows))
        self.assertTrue(all(row["model_version"] == "0.4.0" for row in rows))
        self.assertTrue(all(row["revision"] == "unspecified" for row in rows))

    def test_deterministic_for_fixed_seed(self):
        self.assertEqual(
            analyze(steps=12, trajectories=2, seed=123, revision="abc123"),
            analyze(steps=12, trajectories=2, seed=123, revision="abc123"),
        )
        rows = analyze(steps=12, trajectories=2, seed=123, revision="abc123")
        self.assertTrue(all(row["revision"] == "abc123" for row in rows))

    def test_invalid_design_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze(steps=0, trajectories=2)
        with self.assertRaises(ValueError):
            analyze(steps=12, trajectories=1)
        with self.assertRaises(ValueError):
            analyze(steps=12, trajectories=2, relative_range=1.0)
        with self.assertRaises(ValueError):
            analyze(steps=12, trajectories=2, relative_range=0.5)


if __name__ == "__main__":
    unittest.main()
