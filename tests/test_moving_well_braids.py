from __future__ import annotations

import math
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import (  # noqa: E402
    discriminant_winding,
    pure_pair_winding_vector,
    reduced_burau_minus_one,
)
from src.controlled_braids import (  # noqa: E402
    extract_artin_word_from_point_path,
    path_min_pair_distance,
)
from src.moving_well_braids import (  # noqa: E402
    apply_matrix,
    clock_discriminant_winding,
    clock_energy_pi_squared_coefficient,
    clock_full_twist_word_b3,
    clock_minimum_clearance,
    clock_pair_winding_vector,
    feedforward_comoving_drift,
    moving_well_reference_path_b3,
    passive_comoving_drift,
    quartic_deterministic_radius_bound,
    quartic_mean_square_upper_bound,
    quartic_stationary_normalization,
    quartic_well_gradient,
    regular_polygon_clock_path,
    splay_clearance_lower_bound,
    splay_hessian_matrix,
    splay_relative_linear_rate,
)


class MovingWellBraidTests(unittest.TestCase):
    def test_feedforward_removes_center_velocity_exactly(self) -> None:
        displacement = 0.4 - 0.3j
        velocity = 1.2 + 0.7j
        expected = -quartic_well_gradient(displacement, 2.0, 0.5)
        self.assertEqual(
            feedforward_comoving_drift(
                displacement,
                velocity,
                2.0,
                0.5,
            ),
            expected,
        )
        self.assertEqual(
            passive_comoving_drift(
                displacement,
                velocity,
                2.0,
                0.5,
            ),
            expected - velocity,
        )

    def test_quartic_localization_bounds(self) -> None:
        self.assertAlmostEqual(
            quartic_deterministic_radius_bound(2.0, 0.5, 4.0),
            2.0 * math.exp(-2.0),
        )
        self.assertAlmostEqual(
            quartic_mean_square_upper_bound(9.0, 2.0, 0.5, 0.0),
            9.0,
        )
        long_time = quartic_mean_square_upper_bound(
            9.0,
            2.0,
            0.5,
            100.0,
        )
        self.assertAlmostEqual(long_time, 0.5)

    def test_quartic_stationary_normalization_harmonic_limit(self) -> None:
        self.assertAlmostEqual(
            quartic_stationary_normalization(2.0, 0.0, 0.5),
            math.pi / 2.0,
        )
        self.assertGreater(
            quartic_stationary_normalization(1.0, 1.0, 1.0),
            0.0,
        )

    def test_clock_clearance_and_discriminant_winding(self) -> None:
        for n_agents in (3, 4, 5):
            path = regular_polygon_clock_path(
                n_agents=n_agents,
                radius=1.5,
                turns=2,
                sample_count=1441,
            )
            self.assertAlmostEqual(
                path_min_pair_distance(path),
                clock_minimum_clearance(n_agents, 1.5),
                places=10,
            )
            self.assertAlmostEqual(
                discriminant_winding(path),
                clock_discriminant_winding(n_agents, 2),
                places=9,
            )

    def test_b3_clock_extracts_central_full_twist(self) -> None:
        for turns in (-2, -1, 0, 1, 2):
            path = regular_polygon_clock_path(
                n_agents=3,
                radius=1.0,
                turns=turns,
                sample_count=max(3, 720 * abs(turns) + 1),
            )
            observed = extract_artin_word_from_point_path(path)
            canonical = clock_full_twist_word_b3(turns)
            self.assertEqual(
                pure_pair_winding_vector(observed),
                clock_pair_winding_vector(3, turns),
            )
            self.assertEqual(
                reduced_burau_minus_one(observed),
                reduced_burau_minus_one(canonical),
            )

    def test_clock_energy(self) -> None:
        self.assertEqual(
            clock_energy_pi_squared_coefficient(
                n_agents=3,
                radius=Fraction(2),
                turns=2,
                horizon=Fraction(5),
            ),
            Fraction(96, 5),
        )
        self.assertEqual(
            clock_energy_pi_squared_coefficient(3, 2, 0, 5),
            Fraction(),
        )

    def test_moving_well_compiles_arbitrary_b3_words(self) -> None:
        for word in (
            (1, 1, 2, 2),
            (1, -2, 1, -2),
            (-1, -1, -1, -2),
        ):
            centers = moving_well_reference_path_b3(
                word,
                steps_per_letter=17,
            )
            self.assertEqual(
                extract_artin_word_from_point_path(centers),
                word,
            )
            self.assertGreater(path_min_pair_distance(centers), 0.0)

    def test_splay_hessian_exact_modes(self) -> None:
        n_agents = 4
        coupling = Fraction(3, 2)
        hessian = splay_hessian_matrix(n_agents, coupling)
        zero_mode = (Fraction(1),) * n_agents
        self.assertEqual(
            apply_matrix(hessian, zero_mode),
            (Fraction(),) * n_agents,
        )
        rate = splay_relative_linear_rate(n_agents, coupling)
        for index in range(n_agents - 1):
            vector = [Fraction() for _ in range(n_agents)]
            vector[index] = Fraction(1)
            vector[-1] = Fraction(-1)
            self.assertEqual(
                apply_matrix(hessian, tuple(vector)),
                tuple(rate * value for value in vector),
            )

    def test_splay_error_has_positive_clearance(self) -> None:
        bound = splay_clearance_lower_bound(
            n_agents=3,
            radius=2.0,
            maximum_phase_error=0.2,
        )
        self.assertGreater(bound, 0.0)
        self.assertLess(bound, clock_minimum_clearance(3, 2.0))


if __name__ == "__main__":
    unittest.main()
