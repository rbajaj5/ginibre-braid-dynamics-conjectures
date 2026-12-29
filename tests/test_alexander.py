from __future__ import annotations

import unittest

from scripts.check_alexander_closures import WORDS, audit, check_pair
from src.alexander import _burau_row, three_braid_alexander
from src.braid_stats import (
    IDENTITY_MATRIX_2,
    all_words,
    artin_word_point_path,
    braid_inverse,
    closure_component_count,
    matrix2_multiply,
    mirror,
    pure_pair_winding_vector,
    swap_generators,
    three_braid_determinant_shadow,
    truncated_pair_log_signature,
)


class AlexanderTests(unittest.TestCase):
    def test_standard_closures(self) -> None:
        fixtures = {
            (1, 2): (1,),  # unknot
            (1, 2) * 2: (1, -1, 1),  # trefoil
            (1, -2) * 2: (-1, 3, -1),  # figure-eight
            (1, 2) * 4: (1, -1, 0, 1, 0, -1, 1),  # T(3,4)
            (1, 1, 1, -2, -2, -2): (1, -2, 3, -2, 1),  # square knot
        }
        for word, expected in fixtures.items():
            with self.subTest(word=word):
                self.assertEqual(three_braid_alexander(word), expected)

    def test_both_stabilizations_of_two_strand_torus_knots(self) -> None:
        # For odd m the Alexander polynomial of T(2,m) has m alternating terms.
        for m in range(1, 24, 2):
            expected = tuple((-1) ** j for j in range(m))
            for stabilization in (2, -2):
                word = (1,) * m + (stabilization,)
                self.assertEqual(three_braid_alexander(word), expected)
                self.assertEqual(three_braid_alexander(mirror(word)), expected)

    def test_braid_relation_cancellation_and_conjugation(self) -> None:
        tail = (1, 1, -2, -2, 1)
        word = (1, 2, 1) + tail
        expected = three_braid_alexander(word)
        self.assertEqual(three_braid_alexander((2, 1, 2) + tail), expected)
        self.assertEqual(three_braid_alexander((1, -1) + word), expected)
        prefix = (-1, 2, 2)
        conjugate = prefix + word + braid_inverse(prefix)
        self.assertEqual(three_braid_alexander(conjugate), expected)

    def test_knot_domain(self) -> None:
        for word in ((), (1,), (1, 2) * 3):
            with self.assertRaisesRegex(ValueError, "one-component"):
                three_braid_alexander(word)
        with self.assertRaises(ValueError):
            three_braid_alexander((1, 3))

    def test_matched_paths_separate_after_closure(self) -> None:
        pair = check_pair()
        self.assertEqual(pair["shared"]["determinant"], 25)
        self.assertEqual(pair["shared"]["pair_crossing_sums_01_02_12"], (-1, -3, 4))
        self.assertEqual(pair["examples"]["A"]["span"], 8)
        self.assertEqual(pair["examples"]["B"]["span"], 6)

    def test_relative_loop_first_appears_at_second_order(self) -> None:
        loop = WORDS["A"] + braid_inverse(WORDS["B"])
        self.assertEqual(pure_pair_winding_vector(loop), (0, 0, 0))
        rows = (_burau_row(loop, {0: 1}, {}), _burau_row(loop, {}, {0: 1}))
        # Expand Laurent monomials (1+h)^k, including negative powers.
        expected = ((8, -16), (16, -8))
        for i, row in enumerate(rows):
            for j, entry in enumerate(row):
                self.assertEqual(sum(entry.values()), IDENTITY_MATRIX_2[i][j])
                self.assertEqual(sum(k * c for k, c in entry.items()), 0)
                quadratic = sum(k * (k - 1) // 2 * c for k, c in entry.items())
                self.assertEqual(quadratic, expected[i][j])

        # KZ residues I - S_ij in channel order (01, 02, 12).
        residues = (((2, -1), (0, 0)), ((1, 1), (1, 1)), ((0, 0), (-1, 2)))
        for steps in (15, 32, 63):
            path = artin_word_point_path(loop, steps_per_letter=steps)
            first, second = truncated_pair_log_signature(path)
            self.assertLess(max(map(abs, first)), 1e-10)
            for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)):
                coefficient = sum(
                    second[a][b] * matrix2_multiply(left, right)[i][j]
                    for a, left in enumerate(residues)
                    for b, right in enumerate(residues)
                )
                self.assertLess(abs(coefficient - expected[i][j]), 1e-10)

    def test_short_word_audit_counts_words_including_cancellations(self) -> None:
        result = audit(6)
        self.assertEqual(result["signed_words"], 5461)
        self.assertEqual(result["words_with_knot_closure"], 2856)
        self.assertEqual(result["distinct_determinants"], 7)
        self.assertEqual(result["distinct_polynomials"], 8)
        self.assertEqual(result["polynomials_per_determinant"]["5"], 2)

    def test_symmetry_and_existing_determinant_through_six_letters(self) -> None:
        for length in range(7):
            for word in all_words(length):
                if closure_component_count(word) != 1:
                    continue
                coefficients = three_braid_alexander(word)
                self.assertEqual(sum(coefficients), 1)
                self.assertEqual(coefficients, coefficients[::-1])
                self.assertEqual(coefficients, three_braid_alexander(mirror(word)))
                self.assertEqual(coefficients, three_braid_alexander(swap_generators(word)))
                value = sum(coefficients[::2]) - sum(coefficients[1::2])
                self.assertEqual(abs(value), three_braid_determinant_shadow(word))


if __name__ == "__main__":
    unittest.main()
