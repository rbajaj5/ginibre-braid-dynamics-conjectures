from fractions import Fraction
import unittest

from src.berkovich_alexander import (
    augmentation_disc_gauss_norm,
    augmentation_disc_unit_certificate,
    p_adic_absolute_integer,
    shifted_coefficients_at_one,
)


class BerkovichAlexanderTests(unittest.TestCase):
    def test_exact_p_adic_absolute_value(self) -> None:
        self.assertEqual(p_adic_absolute_integer(72, 3), Fraction(1, 9))
        self.assertEqual(p_adic_absolute_integer(0, 5), 0)

    def test_laurent_shift_and_expansion(self) -> None:
        # t^(-1)-1+t becomes 1-t+t^2 after multiplication by t.
        self.assertEqual(
            shifted_coefficients_at_one({-1: 1, 0: -1, 1: 1}),
            (1, 1, 1),
        )

    def test_trefoil_is_unit_on_open_subdiscs(self) -> None:
        coefficients = {-1: 1, 0: -1, 1: 1}
        for prime in (2, 3, 5, 7):
            certificate = augmentation_disc_unit_certificate(
                coefficients,
                prime=prime,
                radius=Fraction(9, 10),
            )
            self.assertTrue(certificate["unit_on_closed_subdisc"])
            self.assertEqual(certificate["gauss_norm"], 1)

    def test_figure_eight_is_unit_on_open_subdiscs(self) -> None:
        coefficients = {-1: -1, 0: 3, 1: -1}
        self.assertEqual(
            augmentation_disc_gauss_norm(
                coefficients,
                prime=2,
                radius=Fraction(3, 4),
            ),
            1,
        )

    def test_nonunit_augmentation_does_not_receive_knot_certificate(self) -> None:
        certificate = augmentation_disc_unit_certificate(
            {0: 1, 1: 1},
            prime=2,
            radius=Fraction(1, 2),
        )
        self.assertFalse(certificate["knot_normalized"])
        self.assertFalse(certificate["unit_on_closed_subdisc"])

    def test_radius_boundary_is_excluded(self) -> None:
        with self.assertRaises(ValueError):
            augmentation_disc_gauss_norm(
                {0: 1},
                prime=2,
                radius=Fraction(1),
            )

    def test_composite_prime_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            p_adic_absolute_integer(1, 4)


if __name__ == "__main__":
    unittest.main()
