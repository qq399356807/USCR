import unittest
from models.presentation_model import DIMENSIONS, Environment, initial_state, run_trajectory, simulate, step

class PresentationModelTests(unittest.TestCase):
    def test_all_state_variables_remain_bounded(self):
        state = initial_state(7)
        for t in range(250):
            result = step(state, Environment(1.0, 0.0, 0.0), t)
            self.assertTrue(0 <= state.stress <= 1)
            for d in DIMENSIONS:
                self.assertTrue(0 <= result["presentation"][d] <= 1)
                self.assertTrue(0 <= result["access"][d] <= 1)
                self.assertTrue(0 <= result["capacity"][d] <= 1)
                self.assertTrue(0 <= result["integrity"][d] <= 1)

    def test_access_is_exported_in_simulation_rows_and_summaries(self):
        rows, summaries = simulate(replicates=1, steps=2, seed=11)
        self.assertIn("access_perception", rows[0])
        self.assertIn("final_access_mean", summaries[0])
        self.assertTrue(0 <= rows[0]["access_perception"] <= 1)

    def test_access_is_independent_of_aggregation_rule(self):
        product = run_trajectory("chronic_threat", 20, 5, aggregation="product")
        additive = run_trajectory("chronic_threat", 20, 5, aggregation="additive")
        for left, right in zip(product, additive):
            self.assertEqual(left["access"], right["access"])

    def test_reproducibility(self):
        self.assertEqual(run_trajectory("chronic_threat", 30, 123),
                         run_trajectory("chronic_threat", 30, 123))

    def test_acute_threat_reduces_current_presentation(self):
        trajectory = run_trajectory("acute_threat", 40, 4)
        before, during = trajectory[19], trajectory[24]
        mean_before = sum(before["presentation"].values()) / len(DIMENSIONS)
        mean_during = sum(during["presentation"].values()) / len(DIMENSIONS)
        self.assertLess(mean_during, mean_before)

    def test_recovery_schedule_reduces_final_stress(self):
        chronic = run_trajectory("chronic_threat", 120, 10)[-1]
        recovery = run_trajectory("recovery_after_chronic", 120, 10)[-1]
        self.assertLess(recovery["stress"], chronic["stress"])

if __name__ == "__main__":
    unittest.main()
