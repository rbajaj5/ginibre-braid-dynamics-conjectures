from __future__ import annotations

import math
import sys
import unittest
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import (  # noqa: E402
    BURAU_MINUS_ONE,
    IDENTITY_MATRIX_2,
    artin_word_point_path,
    braid_inverse,
    closure_component_count,
    discriminant_winding,
    exponent_sums,
    free_reduce,
    generated_burau_subgroup_mod,
    generator_balance,
    induced_permutation,
    labeled_pair_crossing_sums,
    matrix2_determinant,
    matrix2_multiply,
    matrix2_multiply_mod,
    matrix2_power,
    matrix2_trace,
    mirror,
    pair_switch_count,
    pure_pair_winding_vector,
    reduced_burau_minus_one,
    reduced_burau_mod,
    signature_level_two_distance,
    sl2_trace_power_sequence,
    sl2_matrices_mod_prime,
    swap_generators,
    three_braid_determinant_shadow,
    truncated_pair_log_signature,
)


class BraidStatsTests(unittest.TestCase):
    def test_free_reduction(self) -> None:
        self.assertEqual(free_reduce([1, -1, 2, 2, -2]), (2,))
        self.assertEqual(free_reduce([1, 2, -2, -1]), ())
        self.assertEqual(free_reduce([1, 2, 1]), (1, 2, 1))

    def test_reduction_invariants(self) -> None:
        word = (1, -1, 2, 1, -2, -1, 2)
        reduced = free_reduce(word)
        self.assertEqual(exponent_sums(word), exponent_sums(reduced))
        self.assertEqual(induced_permutation(word), induced_permutation(reduced))
        self.assertEqual(free_reduce(reduced), reduced)

    def test_closure_component_examples(self) -> None:
        self.assertEqual(closure_component_count([]), 3)
        self.assertEqual(closure_component_count([1]), 2)
        self.assertEqual(closure_component_count([1, 1]), 3)
        self.assertEqual(closure_component_count([1, 2]), 1)
        self.assertEqual(closure_component_count([1, -2, 1, -2]), 1)

    def test_symmetries(self) -> None:
        word = (1, -2, -2, 1, 2, -1)
        self.assertEqual(braid_inverse(word), (1, -2, -1, 2, 2, -1))
        self.assertEqual(free_reduce(mirror(word)), mirror(free_reduce(word)))
        self.assertEqual(
            free_reduce(swap_generators(word)),
            swap_generators(free_reduce(word)),
        )
        self.assertEqual(pair_switch_count(word), pair_switch_count(mirror(word)))
        self.assertEqual(
            pair_switch_count(word),
            pair_switch_count(swap_generators(word)),
        )
        self.assertEqual(generator_balance(word), generator_balance(mirror(word)))

    def test_discriminant_winding_matches_exponent_sum(self) -> None:
        for word in ((1,), (-2,), (1, 2, -1, 2), (1, 1, -2, -2)):
            path = artin_word_point_path(word)
            expected = sum(1 if letter > 0 else -1 for letter in word)
            self.assertAlmostEqual(discriminant_winding(path), expected)

    def test_exact_switch_distribution(self) -> None:
        for length in range(1, 9):
            counts = Counter(
                sum(a != b for a, b in zip(word, word[1:]))
                for word in product((1, 2), repeat=length)
            )
            expected = {
                switches: 2 * math.comb(length - 1, switches)
                for switches in range(length)
            }
            self.assertEqual(dict(counts), expected)

    def test_pair_log_signature_detects_packet_order(self) -> None:
        left_path = artin_word_point_path((1, 1, 2, 2), steps_per_letter=32)
        right_path = artin_word_point_path((2, 2, 1, 1), steps_per_letter=32)
        left_level_one, left_level_two = truncated_pair_log_signature(left_path)
        right_level_one, right_level_two = truncated_pair_log_signature(right_path)

        for left, right in zip(left_level_one, right_level_one):
            self.assertAlmostEqual(left.real, right.real, places=10)
            self.assertAlmostEqual(left.imag, right.imag, places=10)
        self.assertGreater(
            signature_level_two_distance(left_level_two, right_level_two),
            0.1,
        )

    def test_exact_pure_pair_winding_fixtures(self) -> None:
        fixtures = {
            (1, 1): (1, 0, 0),
            (2, 2): (0, 0, 1),
            (1, 2) * 3: (1, 1, 1),
            (-2, -1) * 3: (-1, -1, -1),
        }
        for word, expected in fixtures.items():
            self.assertEqual(pure_pair_winding_vector(word), expected)
            self.assertEqual(
                labeled_pair_crossing_sums(word),
                tuple(2 * value for value in expected),
            )
        with self.assertRaises(ValueError):
            pure_pair_winding_vector((1,))

    def test_pair_winding_is_additive_but_order_blind(self) -> None:
        first = (1, 1)
        second = (2, 2)
        expected = tuple(
            left + right
            for left, right in zip(
                pure_pair_winding_vector(first),
                pure_pair_winding_vector(second),
            )
        )
        self.assertEqual(pure_pair_winding_vector(first + second), expected)
        self.assertEqual(pure_pair_winding_vector(second + first), expected)
        self.assertNotEqual(
            reduced_burau_minus_one(first + second),
            reduced_burau_minus_one(second + first),
        )

    def test_burau_minus_one_is_an_sl2_braid_representation(self) -> None:
        sigma1 = BURAU_MINUS_ONE[1]
        sigma2 = BURAU_MINUS_ONE[2]
        self.assertEqual(matrix2_determinant(sigma1), 1)
        self.assertEqual(matrix2_determinant(sigma2), 1)
        self.assertEqual(
            reduced_burau_minus_one((1, 2, 1)),
            reduced_burau_minus_one((2, 1, 2)),
        )
        self.assertEqual(
            matrix2_multiply(BURAU_MINUS_ONE[1], BURAU_MINUS_ONE[-1]),
            IDENTITY_MATRIX_2,
        )
        self.assertEqual(
            matrix2_multiply(BURAU_MINUS_ONE[2], BURAU_MINUS_ONE[-2]),
            IDENTITY_MATRIX_2,
        )

    def test_full_twist_maps_to_minus_identity(self) -> None:
        self.assertEqual(
            reduced_burau_minus_one((1, 2, 1, 2, 1, 2)),
            ((-1, 0), (0, -1)),
        )

    def test_known_three_braid_determinants(self) -> None:
        fixtures = {
            (1, 2): 1,  # unknot
            (1, 2, 1, 2): 3,  # trefoil T(3,2)
            (1, -2, 1, -2): 5,  # figure-eight
            (1, 2, 1, 2, 1, 2, 1, 2): 3,  # T(3,4) = 8_19
        }
        for word, expected in fixtures.items():
            self.assertEqual(closure_component_count(word), 1)
            self.assertEqual(three_braid_determinant_shadow(word), expected)

    def test_knot_closure_determinant_shadow_is_odd_bounded(self) -> None:
        for length in range(9):
            for word in product((-2, -1, 1, 2), repeat=length):
                if closure_component_count(word) == 1:
                    self.assertEqual(three_braid_determinant_shadow(word) % 2, 1)

    def test_sl2_trace_power_recurrence(self) -> None:
        words = ((), (1,), (1, 2), (1, -2, 1), (2, 2, -1, 2))
        for word in words:
            matrix = reduced_burau_minus_one(word)
            expected = tuple(
                matrix2_trace(matrix2_power(matrix, exponent))
                for exponent in range(9)
            )
            self.assertEqual(
                sl2_trace_power_sequence(matrix2_trace(matrix), 8),
                expected,
            )

    def test_burau_reductions_generate_small_sl2_groups(self) -> None:
        for prime in (2, 3, 5, 7):
            generated = generated_burau_subgroup_mod(prime)
            expected = sl2_matrices_mod_prime(prime)
            self.assertEqual(generated, expected)
            self.assertEqual(len(generated), prime * (prime * prime - 1))

    def test_modular_burau_is_a_representation(self) -> None:
        word = (1, -2, 1, 2, -1, 2)
        for prime in (2, 3, 5, 7, 11):
            self.assertEqual(
                reduced_burau_mod(word, prime),
                tuple(
                    tuple(value % prime for value in row)
                    for row in reduced_burau_minus_one(word)
                ),
            )
            self.assertEqual(
                matrix2_multiply_mod(
                    reduced_burau_mod(word, prime),
                    reduced_burau_mod(braid_inverse(word), prime),
                    prime,
                ),
                ((1, 0), (0, 1)),
            )


if __name__ == "__main__":
    unittest.main()
