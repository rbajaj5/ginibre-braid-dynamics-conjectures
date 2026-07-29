from __future__ import annotations

import sys
import unittest
from itertools import product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import closure_component_count  # noqa: E402
from src.positive_b3_alexander import (  # noqa: E402
    conway_u_polynomial_to_trace_coordinate,
    cyclic_positive_syllables,
    dunfield_tiozzo_h_coefficients,
    four_odd_block_positive_b3_h_coefficients,
    four_odd_block_product_gap_coefficients,
    h_coefficients_from_conway_u,
    low_syllable_two_block_parameters,
    positive_fibonacci_polynomial,
    positive_lucas_polynomial,
    positive_burau_determinant_minus_identity,
    positive_burau_matrix,
    symmetric_trace_coordinate_polynomial,
    trefoil_sum_h_coefficients,
    torus_three_braid_h_coefficients,
    two_block_positive_b3_h_coefficients,
)


class PositiveB3AlexanderTests(unittest.TestCase):
    def test_polynomial_burau_obeys_braid_relation(self) -> None:
        self.assertEqual(
            positive_burau_matrix((1, 2, 1)),
            positive_burau_matrix((2, 1, 2)),
        )

    def test_unknot_fixture(self) -> None:
        word = (1, 2)
        determinant = positive_burau_determinant_minus_identity(word)
        self.assertEqual(determinant, (1, 1, 1))
        self.assertEqual(
            symmetric_trace_coordinate_polynomial(determinant, len(word)),
            (1, 1),
        )
        self.assertEqual(dunfield_tiozzo_h_coefficients(word), (1,))

    def test_positive_knot_words_have_symmetric_determinant(self) -> None:
        for length in range(2, 11, 2):
            for word in product((1, 2), repeat=length):
                if closure_component_count(word) != 1:
                    continue
                determinant = positive_burau_determinant_minus_identity(word)
                self.assertEqual(determinant, tuple(reversed(determinant)))

    def test_conjecture_7_10_has_no_short_counterexample(self) -> None:
        checked = 0
        for length in range(2, 13, 2):
            for word in product((1, 2), repeat=length):
                if closure_component_count(word) != 1:
                    continue
                checked += 1
                self.assertTrue(
                    all(
                        coefficient > 0
                        for coefficient in dunfield_tiozzo_h_coefficients(word)
                    )
                )
        self.assertGreater(checked, 0)

    def test_conway_transform_matches_trefoil(self) -> None:
        self.assertEqual(
            conway_u_polynomial_to_trace_coordinate((1, 1)),
            (-1, 0, 1),
        )
        self.assertEqual(h_coefficients_from_conway_u((1, 1)), (1, 1))

    def test_general_positive_braid_conway_bounds_do_not_force_c47(self) -> None:
        for q in range(1, 10):
            conway = tuple(comb(q, degree) for degree in range(q + 1))
            self.assertEqual(
                h_coefficients_from_conway_u(conway),
                trefoil_sum_h_coefficients(q),
            )
        self.assertEqual(trefoil_sum_h_coefficients(3), (1, 0, -1))
        for q in range(4, 10):
            self.assertLess(trefoil_sum_h_coefficients(q)[1], 0)

    def test_positive_fibonacci_polynomial(self) -> None:
        self.assertEqual(positive_fibonacci_polynomial(0), (1,))
        self.assertEqual(positive_fibonacci_polynomial(1), (0, 1))
        self.assertEqual(positive_fibonacci_polynomial(6), (1, 0, 6, 0, 5, 0, 1))

    def test_two_block_closed_formula_matches_exact_burau(self) -> None:
        for a in range(7):
            for b in range(7):
                word = (1,) * (2 * a + 1) + (2,) * (2 * b + 1)
                expected = dunfield_tiozzo_h_coefficients(word)
                actual = two_block_positive_b3_h_coefficients(a, b)
                self.assertEqual(actual, expected)
                self.assertTrue(all(coefficient > 0 for coefficient in actual))

    def test_three_linear_syllables_reduce_to_two_cyclic_syllables(self) -> None:
        word = (1,) * 3 + (2,) * 5 + (1,) * 7
        self.assertEqual(cyclic_positive_syllables(word), ((1, 10), (2, 5)))
        with self.assertRaisesRegex(ValueError, "not a knot"):
            low_syllable_two_block_parameters(word)

        knot_word = (1,) * 3 + (2,) * 5 + (1,) * 6
        self.assertEqual(cyclic_positive_syllables(knot_word), ((1, 9), (2, 5)))
        self.assertEqual(low_syllable_two_block_parameters(knot_word), (4, 2))
        self.assertEqual(
            dunfield_tiozzo_h_coefficients(knot_word),
            two_block_positive_b3_h_coefficients(4, 2),
        )
        for first, middle, last in product(range(1, 8), repeat=3):
            for first_generator in (1, 2):
                second_generator = 3 - first_generator
                candidate = (
                    (first_generator,) * first
                    + (second_generator,) * middle
                    + (first_generator,) * last
                )
                if closure_component_count(candidate) != 1:
                    continue
                a, b = low_syllable_two_block_parameters(candidate)
                self.assertEqual(
                    dunfield_tiozzo_h_coefficients(candidate),
                    two_block_positive_b3_h_coefficients(a, b),
                )

    def test_four_odd_block_product_gap_has_no_small_counterexample(self) -> None:
        for a, b, c, d in product(range(4), repeat=4):
            direct = four_odd_block_positive_b3_h_coefficients(a, b, c, d)
            gap = four_odd_block_product_gap_coefficients(a, b, c, d)
            self.assertTrue(all(coefficient > 0 for coefficient in direct))
            self.assertTrue(all(coefficient >= 0 for coefficient in gap))

    def test_positive_lucas_polynomial(self) -> None:
        self.assertEqual(positive_lucas_polynomial(0), (2,))
        self.assertEqual(positive_lucas_polynomial(1), (0, 1))
        self.assertEqual(positive_lucas_polynomial(6), (2, 0, 9, 0, 6, 0, 1))

    def test_torus_three_braid_formula_matches_exact_burau(self) -> None:
        for power in range(1, 31):
            if power % 3 == 0:
                continue
            word = (1, 2) * power
            expected = dunfield_tiozzo_h_coefficients(word)
            actual = torus_three_braid_h_coefficients(power)
            self.assertEqual(actual, expected)
            self.assertTrue(all(coefficient > 0 for coefficient in actual))


if __name__ == "__main__":
    unittest.main()
