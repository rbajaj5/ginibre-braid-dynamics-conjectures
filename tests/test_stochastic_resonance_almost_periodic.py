from __future__ import annotations

import math
import unittest

from src.stochastic_resonance_almost_periodic import (
    ForcingMode,
    input_mean_square,
    response_mean_square,
    response_ode_residual,
    single_mode_critical_balance,
    single_mode_log_power_derivative,
    single_mode_optimal_noise,
)


class StochasticResonanceAlmostPeriodicTests(unittest.TestCase):
    def test_mode_formula_solves_linear_response_ode(self) -> None:
        modes = (
            ForcingMode(1.0, 1.0, 0.2),
            ForcingMode(0.4, math.sqrt(2.0), -0.7),
            ForcingMode(0.25, math.sqrt(3.0), 1.1),
        )
        for time in (0.0, 0.3, 1.7, 8.2):
            self.assertAlmostEqual(
                response_ode_residual(
                    time,
                    modes,
                    noise=0.6,
                    forcing_scale=0.08,
                    prefactor=1.2,
                    barrier=1.0,
                ),
                0.0,
                places=14,
            )

    def test_single_mode_has_unique_interior_optimum(self) -> None:
        optimum = single_mode_optimal_noise(
            frequency=0.4,
            prefactor=1.0,
            barrier=1.0,
        )
        self.assertGreater(optimum, 0.0)
        self.assertLess(optimum, 1.0)
        self.assertAlmostEqual(
            single_mode_critical_balance(
                optimum,
                frequency=0.4,
                prefactor=1.0,
                barrier=1.0,
            ),
            0.0,
            places=12,
        )
        self.assertGreater(
            single_mode_log_power_derivative(
                0.8 * optimum,
                frequency=0.4,
                prefactor=1.0,
                barrier=1.0,
            ),
            0.0,
        )
        self.assertLess(
            single_mode_log_power_derivative(
                1.2 * optimum,
                frequency=0.4,
                prefactor=1.0,
                barrier=1.0,
            ),
            0.0,
        )

    def test_response_power_vanishes_in_small_and_large_noise_limits(self) -> None:
        mode = (ForcingMode(1.0, 0.4),)
        middle = response_mean_square(
            mode,
            noise=single_mode_optimal_noise(
                frequency=0.4,
                prefactor=1.0,
                barrier=1.0,
            ),
            forcing_scale=0.1,
            prefactor=1.0,
            barrier=1.0,
        )
        small = response_mean_square(
            mode,
            noise=0.01,
            forcing_scale=0.1,
            prefactor=1.0,
            barrier=1.0,
        )
        large = response_mean_square(
            mode,
            noise=1e5,
            forcing_scale=0.1,
            prefactor=1.0,
            barrier=1.0,
        )
        self.assertGreater(middle, small)
        self.assertGreater(middle, large)

    def test_multifrequency_power_is_phase_independent(self) -> None:
        modes_a = (
            ForcingMode(1.0, 1.0, 0.0),
            ForcingMode(0.5, math.sqrt(2.0), 0.0),
        )
        modes_b = (
            ForcingMode(1.0, 1.0, 1.3),
            ForcingMode(0.5, math.sqrt(2.0), -0.8),
        )
        self.assertEqual(input_mean_square(modes_a), input_mean_square(modes_b))
        self.assertAlmostEqual(
            response_mean_square(
                modes_a,
                noise=0.7,
                forcing_scale=0.1,
                prefactor=1.0,
                barrier=1.0,
            ),
            response_mean_square(
                modes_b,
                noise=0.7,
                forcing_scale=0.1,
                prefactor=1.0,
                barrier=1.0,
            ),
            places=15,
        )

    def test_duplicate_frequency_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            input_mean_square(
                (
                    ForcingMode(1.0, 1.0),
                    ForcingMode(0.5, 1.0),
                )
            )


if __name__ == "__main__":
    unittest.main()
