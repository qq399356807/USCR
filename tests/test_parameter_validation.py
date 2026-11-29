import unittest

from models.presentation_model import Environment, Parameters


class ParameterValidationTests(unittest.TestCase):
    def test_negative_rates_and_gains_are_rejected(self):
        for field in (
            "learning_rate", "recovery_rate", "damage_rate",
            "threat_sensitivity", "curiosity_gain", "social_gain",
        ):
            with self.subTest(field=field):
                with self.assertRaises(ValueError):
                    Parameters(**{field: -0.01})

    def test_stress_memory_must_be_bounded(self):
        for value in (-0.01, 1.01):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    Parameters(stress_memory=value)

    def test_nonfinite_environment_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            Environment(threat=float("nan"))
        with self.assertRaises(ValueError):
            Environment(social_support=float("inf"))

    def test_nonfinite_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            Parameters(learning_rate=float("nan"))
        with self.assertRaises(ValueError):
            Parameters(stress_memory=float("inf"))


if __name__ == "__main__":
    unittest.main()
