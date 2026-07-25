from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.winding_bridge_laws import (  # noqa: E402
    circle_bridge_winding_pmf,
    circle_zero_drift_log_ratio,
    cotler_angular_mode_mgf,
    cotler_angular_mode_pmf,
    cotler_angular_mode_skellam_parameter,
    cotler_proxy_effective_homogeneous_slip_rate,
    modified_bessel_i_integer,
    poisson_slip_log_mgf,
    twisted_periodic_generator_coefficients,
)
from src.winding_perturbation_bounds import (  # noqa: E402
    bounded_gibbs_bounds,
    cauchy_winding_cell_probability,
    cauchy_winding_cell_tail_constant,
    first_order_sector_log_ratio,
    quartic_ou_bridge_log_weight,
    quartic_ou_bridge_score_integrand,
)


class WindingBridgeLawTests(unittest.TestCase):
    def test_integer_bessel_base_values(self) -> None:
        self.assertEqual(modified_bessel_i_integer(0, 0.0), 1.0)
        self.assertEqual(modified_bessel_i_integer(3, 0.0), 0.0)
        self.assertAlmostEqual(
            modified_bessel_i_integer(0, 1.0),
            1.2660658777520082,
            places=14,
        )
        self.assertAlmostEqual(
            modified_bessel_i_integer(1, 1.0),
            0.565159103992485,
            places=14,
        )

    def test_cotler_angular_modes_are_symmetric_and_normalized(self) -> None:
        probabilities = [
            cotler_angular_mode_pmf(k, 2.0, 1.5, 3.0)
            for k in range(-30, 31)
        ]
        self.assertAlmostEqual(sum(probabilities), 1.0, places=14)
        for k in range(1, 10):
            self.assertAlmostEqual(
                cotler_angular_mode_pmf(k, 2.0, 1.5, 3.0),
                cotler_angular_mode_pmf(-k, 2.0, 1.5, 3.0),
                places=15,
            )

    def test_angular_mode_mgf_matches_bounded_direct_sum(self) -> None:
        tilt = 0.35
        direct = sum(
            math.exp(tilt * k)
            * cotler_angular_mode_pmf(k, 1.5, 2.0, 2.5)
            for k in range(-40, 41)
        )
        self.assertAlmostEqual(
            direct,
            cotler_angular_mode_mgf(tilt, 1.5, 2.0, 2.5),
            places=13,
        )

    def test_circle_bridge_is_discrete_gaussian(self) -> None:
        probabilities = [
            circle_bridge_winding_pmf(k, 1.0, 5.0)
            for k in range(-20, 21)
        ]
        self.assertAlmostEqual(sum(probabilities), 1.0, places=14)
        for k in range(1, 6):
            observed = math.log(
                circle_bridge_winding_pmf(k, 1.0, 5.0)
                / circle_bridge_winding_pmf(0, 1.0, 5.0)
            )
            self.assertAlmostEqual(
                observed,
                circle_zero_drift_log_ratio(k, 1.0, 5.0),
                places=13,
            )

    def test_cotler_family_is_not_one_constant_rate_in_time(self) -> None:
        self.assertEqual(
            cotler_angular_mode_skellam_parameter(2.0, 3.0, 1.0),
            3.0,
        )
        rates = [
            cotler_proxy_effective_homogeneous_slip_rate(
                2.0,
                3.0,
                time,
            )
            for time in (1.0, 2.0, 4.0)
        ]
        self.assertEqual(rates, [3.0, 0.75, 0.1875])
        self.assertAlmostEqual(
            poisson_slip_log_mgf(0.4, rates[0], rates[0], 1.0),
            math.log(cotler_angular_mode_mgf(0.4, 2.0, 3.0, 1.0)),
        )

    def test_twisted_generator_coefficients(self) -> None:
        coefficients = twisted_periodic_generator_coefficients(
            diffusion=0.75,
            drift_value=-0.2,
            winding_tilt=0.4,
        )
        q = 0.4 / (2.0 * math.pi)
        self.assertEqual(coefficients.second_derivative, 0.75)
        self.assertAlmostEqual(
            coefficients.first_derivative,
            -0.2 + 1.5 * q,
        )
        self.assertAlmostEqual(
            coefficients.zeroth_order,
            0.75 * q * q - 0.2 * q,
        )
        untwisted = twisted_periodic_generator_coefficients(
            diffusion=0.75,
            drift_value=-0.2,
            winding_tilt=0.0,
        )
        self.assertEqual(untwisted.first_derivative, -0.2)
        self.assertEqual(untwisted.zeroth_order, 0.0)

    def test_validation_rejects_invalid_parameters(self) -> None:
        with self.assertRaises(ValueError):
            cotler_angular_mode_pmf(0, 1.0, 1.0, 0.0)
        with self.assertRaises(ValueError):
            circle_bridge_winding_pmf(0, -1.0, 1.0)
        with self.assertRaises(TypeError):
            circle_bridge_winding_pmf(0.5, 1.0, 1.0)  # type: ignore[arg-type]

    def test_bounded_gibbs_bounds(self) -> None:
        bounds = bounded_gibbs_bounds(0.2, 3.0)
        self.assertAlmostEqual(bounds.log_likelihood_radius, 0.6)
        self.assertAlmostEqual(
            bounds.likelihood_ratio_lower,
            math.exp(-0.6),
        )
        self.assertAlmostEqual(
            bounds.likelihood_ratio_upper,
            math.exp(0.6),
        )
        self.assertAlmostEqual(bounds.path_kl_upper, 0.045)
        self.assertAlmostEqual(bounds.winding_tv_upper, 0.15)
        self.assertAlmostEqual(
            bounds.log_pmf_linearization_remainder,
            0.09,
        )
        self.assertAlmostEqual(
            first_order_sector_log_ratio(0.2, 5.0, 3.0),
            -0.4,
        )

    def test_cauchy_cell_has_inverse_square_tail(self) -> None:
        scale = 1.7
        expected = cauchy_winding_cell_tail_constant(scale)
        for winding in (500, 1000, 2000):
            scaled = (
                winding
                * winding
                * cauchy_winding_cell_probability(winding, scale)
            )
            self.assertAlmostEqual(
                scaled,
                expected,
                delta=expected * 2e-5,
            )

    def test_quartic_ou_girsanov_formula(self) -> None:
        self.assertAlmostEqual(
            quartic_ou_bridge_score_integrand(
                radius=2.0,
                mass=0.5,
                quartic_strength=1.25,
            ),
            0.0,
        )
        observed = quartic_ou_bridge_log_weight(
            epsilon=0.1,
            mass=0.3,
            quartic_strength=2.0,
            integral_radius_squared=4.0,
            integral_radius_fourth=6.0,
            integral_radius_sixth=10.0,
        )
        expected = 0.1 * 2.0 * (8.0 - 1.8) - 0.5 * 0.01 * 4.0 * 10.0
        self.assertAlmostEqual(observed, expected)


if __name__ == "__main__":
    unittest.main()
