from fractions import Fraction
import unittest

from src.winding_superconcentration import (
    exchangeable_mean_variance_from_covariance,
    exchangeable_mean_variance_from_pair_difference,
    exchangeable_moment_bounds,
    exchangeable_pair_difference,
)


class WindingSuperconcentrationTests(unittest.TestCase):
    def test_pair_difference_identity(self) -> None:
        self.assertEqual(
            exchangeable_pair_difference(Fraction(3, 2), Fraction(1, 2)),
            2,
        )

    def test_covariance_and_pair_difference_forms_agree(self) -> None:
        count = 7
        variance = Fraction(5, 3)
        covariance = Fraction(2, 9)
        difference = exchangeable_pair_difference(variance, covariance)
        self.assertEqual(
            exchangeable_mean_variance_from_covariance(
                count,
                variance,
                covariance,
            ),
            exchangeable_mean_variance_from_pair_difference(
                count,
                variance,
                difference,
            ),
        )

    def test_perfect_synchronization_preserves_variance(self) -> None:
        self.assertEqual(
            exchangeable_mean_variance_from_pair_difference(8, 3, 0),
            3,
        )

    def test_independence_gives_inverse_count_variance(self) -> None:
        self.assertEqual(
            exchangeable_mean_variance_from_pair_difference(8, 3, 6),
            Fraction(3, 8),
        )

    def test_zero_sum_boundary_gives_zero_mean_variance(self) -> None:
        count = 5
        variance = Fraction(4, 3)
        lower_covariance, upper_covariance = exchangeable_moment_bounds(
            count,
            variance,
        )
        self.assertEqual(lower_covariance, -Fraction(1, 3))
        self.assertEqual(upper_covariance, variance)
        self.assertEqual(
            exchangeable_mean_variance_from_covariance(
                count,
                variance,
                lower_covariance,
            ),
            0,
        )

    def test_inconsistent_moments_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            exchangeable_mean_variance_from_pair_difference(3, 1, 4)

    def test_count_must_be_positive(self) -> None:
        with self.assertRaises(ValueError):
            exchangeable_mean_variance_from_covariance(0, 1, 0)


if __name__ == "__main__":
    unittest.main()
