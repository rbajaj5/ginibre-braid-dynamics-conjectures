from __future__ import annotations

import sys
import unittest
from math import cos, gcd, pi, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.arnold_action_distortion import (  # noqa: E402
    axis_action_distortion_bound,
    length_diameter_distortion_bound,
    standard_torus_action_distortion_bound,
    standard_torus_axis_action,
    standard_torus_diameter_upper_bound,
    standard_torus_uniform_action_bound,
)
from src.standard_torus_distortion import length_diameter_bound  # noqa: E402


class ArnoldActionDistortionTests(unittest.TestCase):
    def test_invalid_parameters_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            length_diameter_distortion_bound(0, 1)
        with self.assertRaises(ValueError):
            axis_action_distortion_bound(1, 0)
        with self.assertRaises(ValueError):
            standard_torus_axis_action(0, 3, 2, 1)
        with self.assertRaises(ValueError):
            standard_torus_axis_action(2, 0, 2, 1)
        with self.assertRaises(ValueError):
            standard_torus_axis_action(2, 3, 1, 1)
        with self.assertRaises(ValueError):
            standard_torus_axis_action(2, 4, 2, 1)

    def test_axis_action_bound_uses_absolute_orientation(self) -> None:
        self.assertEqual(axis_action_distortion_bound(0, 3), 0)
        self.assertAlmostEqual(
            axis_action_distortion_bound(12, 3),
            axis_action_distortion_bound(-12, 3),
        )
        self.assertAlmostEqual(axis_action_distortion_bound(12, 3), 2)

    def test_standard_torus_action_is_independent_of_meridional_winding(
        self,
    ) -> None:
        for p in (-7, -2, 1, 3, 8):
            self.assertAlmostEqual(
                standard_torus_axis_action(p, 11, 2.5, 0.4),
                2 * pi * 11 * 2.5,
            )

    def test_standard_bound_is_uniform_over_radii(self) -> None:
        for q in (-19, -5, 1, 4, 17):
            uniform = standard_torus_uniform_action_bound(q)
            for ratio in (1.0001, 1.01, 1.5, 3, 20, 1000):
                observed = standard_torus_action_distortion_bound(
                    3, q, ratio, 1
                )
                self.assertGreater(observed, uniform)

    def test_t3n_formula_recovers_t62_length_bound(self) -> None:
        for n in range(4, 50):
            if gcd(3, n) != 1:
                continue
            for radii in ((2, 1), (3.5, 0.2), (1.01, 1)):
                self.assertAlmostEqual(
                    standard_torus_action_distortion_bound(
                        3, n, *radii
                    ),
                    length_diameter_bound(n, *radii),
                )

    def test_action_and_speed_quadrature(self) -> None:
        p, q, major, minor = 5, 13, 2.4, 0.7
        steps = 20_000
        dt = 2 * pi / steps
        action = 0.0
        length = 0.0
        for index in range(steps):
            t = (index + 0.5) * dt
            rho = major + minor * cos(p * t)
            action += rho * q * dt
            speed = sqrt(
                (p * minor) ** 2
                + (q * rho) ** 2
            )
            length += speed * dt
        self.assertAlmostEqual(
            action,
            standard_torus_axis_action(p, q, major, minor),
            places=9,
        )
        self.assertGreaterEqual(length, abs(action))
        self.assertAlmostEqual(
            standard_torus_diameter_upper_bound(major, minor),
            2 * (major + minor),
        )


if __name__ == "__main__":
    unittest.main()
