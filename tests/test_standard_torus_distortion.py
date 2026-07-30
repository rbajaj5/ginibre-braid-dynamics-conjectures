from __future__ import annotations

import sys
import unittest
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.standard_torus_distortion import (  # noqa: E402
    balanced_aspect_ratio,
    combined_standard_embedding_bound,
    inner_equator_bound,
    length_diameter_bound,
    linear_uniform_bound,
    longitudinal_sector_bound,
    square_root_corollary_bound,
    two_witness_uniform_bound,
    uniform_standard_embedding_bound,
)


class StandardTorusDistortionTests(unittest.TestCase):
    def test_invalid_parameters_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            uniform_standard_embedding_bound(3)
        with self.assertRaises(ValueError):
            uniform_standard_embedding_bound(6)
        with self.assertRaises(ValueError):
            combined_standard_embedding_bound(4, 1, 1)

    def test_balanced_ratio_equalizes_witness_bounds(self) -> None:
        for n in range(4, 101):
            if gcd(3, n) != 1:
                continue
            x_star = balanced_aspect_ratio(n)
            sector = longitudinal_sector_bound(n, 1 + x_star, 1)
            inner = inner_equator_bound(n, 1 + x_star, 1)
            self.assertAlmostEqual(sector, inner, places=11)
            self.assertAlmostEqual(
                sector, two_witness_uniform_bound(n), places=11
            )

    def test_uniform_bound_holds_for_varied_aspect_ratios(self) -> None:
        for n in (4, 5, 7, 10, 25, 100):
            uniform = uniform_standard_embedding_bound(n)
            for x in (0.01, 0.1, 0.5, 1, 3, 10):
                observed = combined_standard_embedding_bound(n, 1 + x, 1)
                self.assertGreaterEqual(observed + 1e-12, uniform)

    def test_length_diameter_bound_is_uniformly_linear(self) -> None:
        for n in (4, 5, 7, 10, 25, 100):
            uniform = linear_uniform_bound(n)
            for x in (0.0001, 0.01, 0.1, 1, 10, 100):
                observed = length_diameter_bound(n, 1 + x, 1)
                self.assertGreater(observed, uniform)

    def test_declared_uniform_bound_uses_stronger_ingredient(self) -> None:
        for n in range(4, 501):
            if gcd(3, n) == 1:
                self.assertEqual(
                    uniform_standard_embedding_bound(n),
                    max(
                        linear_uniform_bound(n),
                        two_witness_uniform_bound(n),
                    ),
                )

    def test_square_root_corollary(self) -> None:
        for n in range(4, 501):
            if gcd(3, n) == 1:
                self.assertGreaterEqual(
                    two_witness_uniform_bound(n),
                    square_root_corollary_bound(n),
                )


if __name__ == "__main__":
    unittest.main()
