from __future__ import annotations

import sys
import unittest
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import closure_component_count  # noqa: E402
from src.positive_b3_alexander import (  # noqa: E402
    dunfield_tiozzo_h_coefficients,
    positive_burau_determinant_minus_identity,
    positive_burau_matrix,
    symmetric_trace_coordinate_polynomial,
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


if __name__ == "__main__":
    unittest.main()

