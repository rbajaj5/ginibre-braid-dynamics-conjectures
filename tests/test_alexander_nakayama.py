import unittest

from src.alexander_nakayama import (
    augmentation_is_unit,
    connected_sum_cyclic_residue_dimension,
    cyclic_residue_dimension,
    is_irreducible_mod_prime,
    nakayama_local_support,
    polynomial_divisible_mod_prime,
    polynomial_divmod_mod_prime,
    polynomial_value_mod_prime,
)


UNKNOT = (1,)
TREFOIL = (1, -1, 1)
FIGURE_EIGHT = (1, -3, 1)
CONNECTED_SUM = (1, -4, 5, -4, 1)


class AlexanderNakayamaTests(unittest.TestCase):
    def test_knot_augmentation_is_a_unit_at_every_fixture_prime(self) -> None:
        for polynomial in (UNKNOT, TREFOIL, FIGURE_EIGHT, CONNECTED_SUM):
            for prime in (2, 3, 5, 7, 11):
                self.assertTrue(
                    augmentation_is_unit(polynomial, prime=prime)
                )

    def test_polynomial_division_over_finite_field(self) -> None:
        quotient, remainder = polynomial_divmod_mod_prime(
            CONNECTED_SUM,
            (1, 1, 1),
            prime=2,
        )
        self.assertEqual(quotient, (1, 1, 1))
        self.assertEqual(remainder, (0,))

    def test_shared_quadratic_support_mod_two(self) -> None:
        residue = (1, 1, 1)
        self.assertTrue(is_irreducible_mod_prime(residue, prime=2))
        self.assertTrue(
            nakayama_local_support(TREFOIL, residue, prime=2)
        )
        self.assertTrue(
            nakayama_local_support(FIGURE_EIGHT, residue, prime=2)
        )
        self.assertEqual(
            connected_sum_cyclic_residue_dimension(
                (TREFOIL, FIGURE_EIGHT),
                residue,
                prime=2,
            ),
            2,
        )

    def test_repeated_linear_factor_has_first_fiber_dimension_one(self) -> None:
        self.assertEqual(
            cyclic_residue_dimension(TREFOIL, (1, 1), prime=3),
            1,
        )
        self.assertEqual(
            cyclic_residue_dimension(FIGURE_EIGHT, (1, 1), prime=5),
            1,
        )

    def test_augmentation_factor_never_divides_knot_polynomial(self) -> None:
        for polynomial in (TREFOIL, FIGURE_EIGHT, CONNECTED_SUM):
            for prime in (2, 3, 5, 7):
                self.assertFalse(
                    polynomial_divisible_mod_prime(
                        polynomial,
                        (-1, 1),
                        prime=prime,
                    )
                )

    def test_evaluation_matches_linear_divisibility(self) -> None:
        for prime in (3, 5, 7):
            for root in range(prime):
                factor = (-root, 1)
                self.assertEqual(
                    polynomial_value_mod_prime(
                        TREFOIL,
                        root,
                        prime=prime,
                    )
                    == 0,
                    polynomial_divisible_mod_prime(
                        TREFOIL,
                        factor,
                        prime=prime,
                    ),
                )

    def test_invalid_residue_polynomial_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            nakayama_local_support(TREFOIL, (1, 0, 1), prime=2)
        with self.assertRaises(ValueError):
            nakayama_local_support(TREFOIL, (0, 1), prime=3)


if __name__ == "__main__":
    unittest.main()
