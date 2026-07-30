from __future__ import annotations

import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.pardon_tropical_profiles import (  # noqa: E402
    cable_alexander_polynomial,
    expected_cable_alexander_span,
    newton_interval,
    pardon_cable_parameter_bound,
    polynomial_span,
    torus_alexander_polynomial,
    torus_b3_complexity_profile,
    two_block_complexity_profile,
)


class PardonTropicalProfileTests(unittest.TestCase):
    def test_torus_alexander_fixtures(self) -> None:
        self.assertEqual(torus_alexander_polynomial(2, 3), (1, -1, 1))
        self.assertEqual(
            torus_alexander_polynomial(3, 4),
            (1, -1, 0, 1, 0, -1, 1),
        )

    def test_positive_b3_complexity_identity(self) -> None:
        for a in range(8):
            for b in range(8):
                profile = two_block_complexity_profile(a, b)
                self.assertEqual(
                    profile["alexander_span"],
                    profile["rasmussen_s"],
                )
                self.assertEqual(
                    profile["rasmussen_s"],
                    profile["word_length_minus_two"],
                )
        for n in range(2, 31):
            if n % 3 == 0:
                continue
            profile = torus_b3_complexity_profile(n)
            self.assertEqual(
                profile["alexander_span"],
                profile["rasmussen_s"],
            )
            self.assertEqual(
                profile["rasmussen_s"],
                profile["word_length_minus_two"],
            )

    def test_pardon_torus_bound_loses_fixed_index_growth(self) -> None:
        profile_4 = torus_b3_complexity_profile(4)
        profile_10 = torus_b3_complexity_profile(10)
        self.assertEqual(profile_4["pardon_parameter_bound"], Fraction(3, 160))
        self.assertEqual(
            profile_10["pardon_parameter_bound"], Fraction(3, 160)
        )
        self.assertLess(
            profile_10["bound_to_alexander_span_ratio"],
            profile_4["bound_to_alexander_span_ratio"],
        )

    def test_cable_newton_span_is_minkowski_additive(self) -> None:
        bases = ((1, -1, 1), (1, -3, 1), (1, -1, 1, -1, 1))
        for base in bases:
            base_span = polynomial_span(base)
            for winding, meridional in ((2, 1), (2, 3), (3, 2), (4, 3)):
                cable = cable_alexander_polynomial(
                    base, winding, meridional
                )
                self.assertEqual(
                    polynomial_span(cable),
                    expected_cable_alexander_span(
                        base_span, winding, meridional
                    ),
                )
                self.assertEqual(newton_interval(cable)[0], 0)

    def test_pardon_cable_parameter_bound(self) -> None:
        self.assertEqual(pardon_cable_parameter_bound(2), Fraction(1, 80))
        self.assertEqual(pardon_cable_parameter_bound(7), Fraction(7, 160))


if __name__ == "__main__":
    unittest.main()
