from __future__ import annotations

import unittest

import torch

from src.braid_stats import BURAU_MINUS_ONE, reduced_burau_minus_one
from src.dehn_twist_actors import (
    BatchedDehnTwistActorSystem,
    braid_words_to_mailboxes,
    dehn_twist_matrices,
    matrix_multiply_2x2,
    python_braid_word_matrix,
    python_dehn_twist_matrix,
    torus_mapping_class_type,
)


class DehnTwistActorTests(unittest.TestCase):
    def test_generator_convention(self) -> None:
        self.assertEqual(
            python_dehn_twist_matrix((1, 0)),
            ((1, 1), (0, 1)),
        )
        self.assertEqual(
            python_dehn_twist_matrix((0, 1)),
            ((1, 0), (-1, 1)),
        )

    def test_braid_relation(self) -> None:
        self.assertEqual(
            python_braid_word_matrix((1, 2, 1)),
            python_braid_word_matrix((2, 1, 2)),
        )

    def test_generator_and_word_actions_match_existing_burau_layer(self) -> None:
        for letter, matrix in BURAU_MINUS_ONE.items():
            self.assertEqual(python_braid_word_matrix((letter,)), matrix)
        word = (1, -2, 1, 2, -1, -2, 2)
        self.assertEqual(
            python_braid_word_matrix(word),
            reduced_burau_minus_one(word),
        )

    def test_center_and_kernel_fixture(self) -> None:
        self.assertEqual(
            python_braid_word_matrix((1, 2) * 3),
            ((-1, 0), (0, -1)),
        )
        self.assertEqual(
            python_braid_word_matrix((1, 2) * 6),
            ((1, 0), (0, 1)),
        )
        self.assertEqual(
            torus_mapping_class_type(python_braid_word_matrix((1, 2) * 3)),
            "central_minus_identity",
        )

    def test_message_order_is_not_abelianized(self) -> None:
        self.assertNotEqual(
            python_braid_word_matrix((1, 1, 2, 2)),
            python_braid_word_matrix((1, 2, 1, 2)),
        )

    def test_batched_actor_matches_python_oracle(self) -> None:
        words = torch.tensor(
            (
                (1, 2, 1, -2, -1, 2),
                (-1, -2, 1, 2, 2, -1),
                (1, 2, 1, 2, 1, 2),
            ),
            dtype=torch.int64,
        )
        observed = BatchedDehnTwistActorSystem.from_braid_words(words).run()
        expected = torch.tensor(
            [python_braid_word_matrix(word) for word in words.tolist()],
            dtype=torch.int64,
        )
        self.assertTrue(torch.equal(observed, expected))

    def test_round_state_is_persistent(self) -> None:
        words = torch.tensor(((1, 2, -1),), dtype=torch.int64)
        actor = BatchedDehnTwistActorSystem.from_braid_words(words)
        first = actor.react_round().clone()
        self.assertEqual(actor.round_index, 1)
        self.assertTrue(
            torch.equal(first, torch.tensor([[[1, 1], [0, 1]]]))
        )
        actor.run()
        self.assertEqual(actor.round_index, 3)
        self.assertTrue(
            torch.equal(
                actor.state,
                torch.tensor([python_braid_word_matrix((1, 2, -1))]),
            )
        )

    def test_twist_power_addition(self) -> None:
        curve = torch.tensor(((2, 1),), dtype=torch.int64)
        first = dehn_twist_matrices(curve, torch.tensor((3,)))
        second = dehn_twist_matrices(curve, torch.tensor((-5,)))
        product = matrix_multiply_2x2(first, second)
        expected = dehn_twist_matrices(curve, torch.tensor((-2,)))
        self.assertTrue(torch.equal(product, expected))

    def test_naturality_fixture(self) -> None:
        # M T_v M^{-1} = T_{Mv} for M=A and v=b.
        a = torch.tensor([python_braid_word_matrix((1,))])
        a_inverse = torch.tensor([python_braid_word_matrix((-1,))])
        b_curve = torch.tensor(((0, 1),), dtype=torch.int64)
        twist_b = dehn_twist_matrices(b_curve, torch.tensor((1,)))
        conjugated = matrix_multiply_2x2(
            matrix_multiply_2x2(a, twist_b), a_inverse
        )
        image_curve = torch.tensor(((1, 1),), dtype=torch.int64)
        expected = dehn_twist_matrices(image_curve, torch.tensor((1,)))
        self.assertTrue(torch.equal(conjugated, expected))

    def test_rejects_nonprimitive_curve_and_invalid_word(self) -> None:
        with self.assertRaises(ValueError):
            dehn_twist_matrices(
                torch.tensor(((2, 2),)),
                torch.tensor((1,)),
            )
        with self.assertRaises(ValueError):
            braid_words_to_mailboxes(torch.tensor(((1, 0, 2),)))

    def test_overflow_guard_runs_before_unsafe_growth(self) -> None:
        actor = BatchedDehnTwistActorSystem.from_braid_words(
            torch.tensor(((1, 1, 1),)),
            overflow_limit=2,
        )
        actor.react_round()
        actor.react_round()
        with self.assertRaises(OverflowError):
            actor.react_round()


if __name__ == "__main__":
    unittest.main()
