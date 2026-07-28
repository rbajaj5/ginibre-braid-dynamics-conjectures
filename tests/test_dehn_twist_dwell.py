from __future__ import annotations

from math import isclose
import unittest

import torch

from src.dehn_twist_actors import (
    BatchedDehnTwistActorSystem,
    python_braid_word_matrix,
)
from src.dehn_twist_dwell import (
    matrix_determinant,
    opposite_sign_fixed_budget_optimum,
    two_block_dilatation,
    two_block_entropy,
    two_block_mapping_class_shadow,
    two_block_matrix,
    two_block_trace,
)


def block_word(a: int, b: int) -> tuple[int, ...]:
    return (
        (1 if a > 0 else -1,) * abs(a)
        + (2 if b > 0 else -2,) * abs(b)
    )


class DehnTwistDwellTests(unittest.TestCase):
    def test_closed_formula_matches_exact_word_and_actor(self) -> None:
        exponents = [
            (-8, -5),
            (-4, 3),
            (-1, 7),
            (1, 1),
            (2, 2),
            (3, -6),
            (9, 4),
        ]
        for a, b in exponents:
            word = block_word(a, b)
            expected = two_block_matrix(a, b)
            self.assertEqual(expected, python_braid_word_matrix(word))
            actor = BatchedDehnTwistActorSystem.from_braid_words(
                torch.tensor((word,), dtype=torch.int64)
            )
            observed = actor.run()[0].tolist()
            self.assertEqual(
                expected,
                (
                    (observed[0][0], observed[0][1]),
                    (observed[1][0], observed[1][1]),
                ),
            )

    def test_trace_and_determinant(self) -> None:
        for a in range(-12, 13):
            for b in range(-12, 13):
                matrix = two_block_matrix(a, b)
                self.assertEqual(matrix_determinant(matrix), 1)
                self.assertEqual(
                    matrix[0][0] + matrix[1][1],
                    two_block_trace(a, b),
                )

    def test_exact_phase_diagram(self) -> None:
        for product in (1, 2, 3):
            self.assertEqual(
                two_block_mapping_class_shadow(1, product),
                "elliptic_periodic_shadow",
            )
        self.assertEqual(
            two_block_mapping_class_shadow(1, 4),
            "parabolic_reducible_shadow",
        )
        self.assertEqual(
            two_block_mapping_class_shadow(1, 5),
            "hyperbolic_pseudo_anosov_shadow",
        )
        self.assertEqual(
            two_block_mapping_class_shadow(2, -1),
            "hyperbolic_pseudo_anosov_shadow",
        )

    def test_repository_motif_types(self) -> None:
        self.assertEqual(
            two_block_mapping_class_shadow(2, 2),
            "parabolic_reducible_shadow",
        )
        for exponents in ((1, 3), (-3, -1), (-1, -3)):
            self.assertEqual(
                two_block_mapping_class_shadow(*exponents),
                "elliptic_periodic_shadow",
            )
        self.assertGreater(two_block_dilatation(2, -2), 1)
        self.assertGreater(two_block_entropy(2, -2), 0)

    def test_balanced_opposite_sign_split_is_optimal(self) -> None:
        for length in range(2, 25):
            optimum = opposite_sign_fixed_budget_optimum(length)
            observed = max(
                two_block_dilatation(a, -(length - a))
                for a in range(1, length)
            )
            self.assertTrue(
                isclose(
                    observed,
                    float(optimum["optimal_dilatation"]),
                    rel_tol=1e-13,
                )
            )

    def test_invalid_budget(self) -> None:
        with self.assertRaises(ValueError):
            opposite_sign_fixed_budget_optimum(1)


if __name__ == "__main__":
    unittest.main()
