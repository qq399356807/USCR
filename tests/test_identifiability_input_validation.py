import unittest

from models.identifiability_audit import scale_equivalent_triplet


class ScaleEquivalentTripletValidationTests(unittest.TestCase):
    def test_valid_in_range_transformation_preserves_product(self):
        original = (0.60, 0.80, 0.50)
        transformed = scale_equivalent_triplet(*original, 1.10, 0.90)
        self.assertAlmostEqual(
            original[0] * original[1] * original[2],
            transformed[0] * transformed[1] * transformed[2],
        )
        self.assertNotEqual(original, transformed)

    def test_non_finite_inputs_are_rejected(self):
        for args in (
            (float("nan"), 0.8, 0.5, 1.1, 0.9),
            (0.6, float("inf"), 0.5, 1.1, 0.9),
            (0.6, 0.8, 0.5, float("nan"), 0.9),
            (0.6, 0.8, 0.5, 1.1, float("inf")),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    scale_equivalent_triplet(*args)

    def test_input_factors_must_be_in_unit_interval(self):
        for factors in ((-0.1, 0.8, 0.5), (0.6, 1.1, 0.5)):
            with self.subTest(factors=factors):
                with self.assertRaises(ValueError):
                    scale_equivalent_triplet(*factors, 1.0, 1.0)

    def test_overflowing_or_out_of_range_transform_is_rejected(self):
        with self.assertRaises(ValueError):
            scale_equivalent_triplet(0.9, 0.9, 0.9, 2.0, 1.0)


if __name__ == "__main__":
    unittest.main()
