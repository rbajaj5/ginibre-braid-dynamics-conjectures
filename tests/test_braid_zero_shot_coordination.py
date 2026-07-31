"""Tests for the finite braid zero-shot coordination gate."""

from __future__ import annotations

import unittest

import torch

from src.braid_zero_shot_coordination import (
    coverage_only_success_rate,
    cross_play_success_rate,
    decoder_for,
    exact_cross_play_rows,
    exact_mean_cross_play_rate,
    ordered_elimination_failure_bound,
    simulate_online_protocol_learning,
)


class BraidZeroShotCoordinationTests(unittest.TestCase):
    def test_decoder_inverts_convention(self) -> None:
        convention = (2, 0, 3, 1)
        decoder = decoder_for(convention)
        for action, signal in enumerate(convention):
            self.assertEqual(decoder[signal], action)

    def test_same_convention_has_perfect_cross_play(self) -> None:
        convention = (3, 1, 0, 2)
        self.assertEqual(
            cross_play_success_rate(convention, convention),
            1.0,
        )

    def test_independent_uniform_conventions_have_mean_one_over_q(self) -> None:
        rows = exact_cross_play_rows(4)
        self.assertEqual(len(rows), 24**2)
        self.assertAlmostEqual(exact_mean_cross_play_rate(4), 0.25)

    def test_state_coverage_fixture(self) -> None:
        self.assertEqual(coverage_only_success_rate(0), 0.0)
        self.assertEqual(coverage_only_success_rate(2), 0.5)
        self.assertEqual(coverage_only_success_rate(4), 1.0)

    def test_online_elimination_respects_sharp_six_failure_bound(self) -> None:
        simulation = simulate_online_protocol_learning(
            pair_count=2048,
            episodes=128,
            action_count=4,
            seed=19,
            device=torch.device("cpu"),
        )
        self.assertEqual(ordered_elimination_failure_bound(4), 6)
        self.assertLessEqual(
            int(simulation.adaptive_total_failures.max()),
            6,
        )
        self.assertGreater(
            float(simulation.adaptive_success[-1]),
            0.99,
        )
        self.assertAlmostEqual(
            float(simulation.fixed_cross_play_success.mean()),
            0.25,
            delta=0.02,
        )

    def test_invalid_convention_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            decoder_for((0, 0, 1, 2))


if __name__ == "__main__":
    unittest.main()
