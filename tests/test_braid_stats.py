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
    artin_word_point_path,
    braid_inverse,
    closure_component_count,
    discriminant_winding,
    exponent_sums,
    free_reduce,
    generator_balance,
    induced_permutation,
    mirror,
    pair_switch_count,
    swap_generators,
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


if __name__ == "__main__":
    unittest.main()
