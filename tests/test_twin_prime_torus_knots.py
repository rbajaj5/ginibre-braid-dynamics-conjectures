import unittest

from src.twin_prime_torus_knots import (
    evaluate_polynomial,
    is_prime,
    t2n_alexander_coefficients,
    t2n_crossing_number,
    t2n_determinant,
    twin_prime_pairs,
    twin_prime_torus_rows,
)


class TwinPrimeTorusKnotTests(unittest.TestCase):
    def test_primality_fixtures(self) -> None:
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(97))
        self.assertFalse(is_prime(99))

    def test_t2n_alexander_formula(self) -> None:
        coefficients = t2n_alexander_coefficients(5)
        self.assertEqual(coefficients, (1, -1, 1, -1, 1))
        self.assertEqual(evaluate_polynomial(coefficients, -1), 5)

    def test_determinant_and_crossing_number_equal_index(self) -> None:
        for n in (3, 5, 9, 15):
            self.assertEqual(t2n_determinant(n), n)
            self.assertEqual(t2n_crossing_number(n), n)

    def test_composite_index_still_has_valid_torus_knot_fixture(self) -> None:
        self.assertFalse(is_prime(9))
        self.assertEqual(t2n_determinant(9), 9)

    def test_twin_pairs_through_twenty(self) -> None:
        self.assertEqual(
            tuple(twin_prime_pairs(20)),
            ((3, 5), (5, 7), (11, 13), (17, 19)),
        )

    def test_torus_rows_preserve_twin_data(self) -> None:
        rows = twin_prime_torus_rows(5)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["lower_knot"], "T(2,3)")
        self.assertEqual(rows[0]["determinant_gap"], 2)
        self.assertTrue(rows[0]["both_topologically_prime"])

    def test_invalid_torus_indices_are_rejected(self) -> None:
        for n in (0, 1, 2, 4):
            with self.assertRaises(ValueError):
                t2n_alexander_coefficients(n)


if __name__ == "__main__":
    unittest.main()
