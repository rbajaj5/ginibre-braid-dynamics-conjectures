from __future__ import annotations

import math
import random
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.twist_block_fingerprints import (  # noqa: E402
    canonicalize_twist_blocks,
    continued_fraction_value,
    empirical_tail_probability,
    independent_twist_log_score,
    refine_terminal_twist_block,
    refinement_log_defect,
    sample_symmetric_skellam_proxy,
    sample_yor_lace_winding,
    symmetric_skellam_proxy_pmf,
    yor_lace_winding_pmf,
)


class TwistBlockFingerprintTests(unittest.TestCase):
    def test_terminal_refinement_preserves_rational_projection(self) -> None:
        fixtures = ((3,), (2, 3), (3, 2, 2), (4, 3, 5))
        for blocks in fixtures:
            refined = refine_terminal_twist_block(blocks)
            self.assertEqual(
                continued_fraction_value(blocks),
                continued_fraction_value(refined),
            )
            self.assertEqual(
                canonicalize_twist_blocks(blocks),
                canonicalize_twist_blocks(refined),
            )

    def test_known_continued_fraction_values(self) -> None:
        self.assertEqual(continued_fraction_value((3,)), Fraction(3, 1))
        self.assertEqual(continued_fraction_value((2, 2)), Fraction(5, 2))
        self.assertEqual(continued_fraction_value((2, 3)), Fraction(7, 3))
        self.assertEqual(canonicalize_twist_blocks((2, 1, 1)), (2, 2))

    def test_raw_skellam_product_is_not_refinement_invariant(self) -> None:
        weight = lambda winding: symmetric_skellam_proxy_pmf(winding, 2.0)
        original = (2, 3)
        refined = refine_terminal_twist_block(original)
        self.assertNotAlmostEqual(
            independent_twist_log_score(original, weight),
            independent_twist_log_score(refined, weight),
        )
        self.assertNotAlmostEqual(refinement_log_defect(3, weight), 0.0)
        self.assertAlmostEqual(
            independent_twist_log_score(
                original,
                weight,
                canonicalize=True,
            ),
            independent_twist_log_score(
                refined,
                weight,
                canonicalize=True,
            ),
        )

    def test_raw_yor_product_is_not_refinement_invariant(self) -> None:
        cache: dict[int, float] = {}

        def weight(winding: int) -> float:
            if winding not in cache:
                cache[winding] = yor_lace_winding_pmf(
                    winding,
                    0.5,
                    quadrature_steps=1024,
                )
            return cache[winding]

        self.assertGreater(abs(refinement_log_defect(3, weight)), 1e-4)

    def test_yor_quadrature_is_symmetric_and_nearly_normalized(self) -> None:
        masses = {
            winding: yor_lace_winding_pmf(
                winding,
                0.75,
                quadrature_steps=1024,
            )
            for winding in range(-100, 101)
        }
        for winding in range(1, 20):
            self.assertAlmostEqual(masses[winding], masses[-winding])
        self.assertGreater(sum(masses.values()), 0.999)
        self.assertLess(sum(masses.values()), 1.0)

    def test_declared_samplers_are_reproducible(self) -> None:
        first = random.Random(8128)
        second = random.Random(8128)
        skellam_first = [
            sample_symmetric_skellam_proxy(2.0, first)
            for _ in range(100)
        ]
        skellam_second = [
            sample_symmetric_skellam_proxy(2.0, second)
            for _ in range(100)
        ]
        self.assertEqual(skellam_first, skellam_second)

        first = random.Random(1729)
        second = random.Random(1729)
        yor_first = [sample_yor_lace_winding(0.5, first) for _ in range(100)]
        yor_second = [sample_yor_lace_winding(0.5, second) for _ in range(100)]
        self.assertEqual(yor_first, yor_second)

    def test_yor_sample_exhibits_heavier_far_tail(self) -> None:
        rng = random.Random(20260726)
        skellam = [
            sample_symmetric_skellam_proxy(2.0, rng)
            for _ in range(20000)
        ]
        yor = [sample_yor_lace_winding(0.5, rng) for _ in range(20000)]
        self.assertEqual(empirical_tail_probability(skellam, 20), 0.0)
        self.assertGreater(empirical_tail_probability(yor, 20), 0.0)
        self.assertTrue(all(math.isfinite(value) for value in yor))


if __name__ == "__main__":
    unittest.main()
