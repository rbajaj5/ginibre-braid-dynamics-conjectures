from __future__ import annotations

import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.controlled_braids import (  # noqa: E402
    braid_safe_tube_exit_action,
    canonical_word_energy_pi_squared_coefficient,
    optimal_canonical_durations,
    optimal_canonical_energy_pi_squared_coefficient,
    pinned_bridge_tent_action,
    pinned_bridge_tube_exit_action,
    scheduled_canonical_energy_pi_squared_coefficient,
)


class ControlEnergyTests(unittest.TestCase):
    def test_equal_spacing_word_energy_depends_only_on_length(self) -> None:
        words = (
            (1, 1, 2, 2),
            (1, 2, 2, 2),
            (-1, -1, -1, -2),
            (1, -2, 1, -2),
        )
        energies = {
            canonical_word_energy_pi_squared_coefficient(word, 1)
            for word in words
        }
        self.assertEqual(energies, {Fraction(8)})

    def test_optimal_durations_are_proportional_to_distance(self) -> None:
        distances = (1, 2, 2, 2)
        durations = optimal_canonical_durations(distances, 1)
        self.assertEqual(
            durations,
            (
                Fraction(1, 7),
                Fraction(2, 7),
                Fraction(2, 7),
                Fraction(2, 7),
            ),
        )
        self.assertEqual(
            scheduled_canonical_energy_pi_squared_coefficient(
                distances,
                durations,
            ),
            Fraction(49, 2),
        )

    def test_optimal_schedule_beats_unequal_schedule(self) -> None:
        distances = (1, 1, 1, 1)
        optimum = optimal_canonical_energy_pi_squared_coefficient(
            distances,
            1,
        )
        unequal = scheduled_canonical_energy_pi_squared_coefficient(
            distances,
            (
                Fraction(1, 10),
                Fraction(1, 5),
                Fraction(3, 10),
                Fraction(2, 5),
            ),
        )
        self.assertEqual(optimum, Fraction(8))
        self.assertGreater(unequal, optimum)

    def test_empty_word_has_zero_energy(self) -> None:
        self.assertEqual(
            canonical_word_energy_pi_squared_coefficient((), 3),
            0,
        )

    def test_bridge_tent_action_is_minimized_at_midpoint(self) -> None:
        midpoint = pinned_bridge_tent_action(1, 1, Fraction(1, 2))
        early = pinned_bridge_tent_action(1, 1, Fraction(1, 3))
        late = pinned_bridge_tent_action(1, 1, Fraction(2, 3))
        self.assertEqual(midpoint, Fraction(2))
        self.assertEqual(midpoint, pinned_bridge_tube_exit_action(1, 1))
        self.assertEqual(early, late)
        self.assertGreater(early, midpoint)

    def test_half_clearance_tube_action(self) -> None:
        self.assertEqual(
            braid_safe_tube_exit_action(clearance=1, horizon=1),
            Fraction(1, 2),
        )
        self.assertEqual(
            braid_safe_tube_exit_action(clearance=2, horizon=4),
            Fraction(1, 2),
        )


if __name__ == "__main__":
    unittest.main()
