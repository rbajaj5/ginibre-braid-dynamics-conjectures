import math
import unittest

from src.overlap_angular_clock import (
    angular_clock_cap,
    clock_capped_excursion_bound,
    relative_overlap_intensity,
    winding_bound_under_caps,
)


class OverlapAngularClockTests(unittest.TestCase):
    def test_relative_intensity_fixtures(self):
        self.assertEqual(relative_overlap_intensity(1, 1, 0j), 2)
        self.assertEqual(relative_overlap_intensity(1, 1, 1 + 0j), 0)
        self.assertEqual(relative_overlap_intensity(4, 3, 1 + 2j), 5)

    def test_clock_cap(self):
        self.assertAlmostEqual(
            angular_clock_cap(
                matrix_size=20,
                diagonal_overlap_cap=3,
                gap_floor=0.5,
                horizon=2,
            ),
            2.4,
        )

    def test_excursion_bound_matches_formula(self):
        actual = clock_capped_excursion_bound(
            angle_threshold=2 * math.pi,
            clock_cap=0.5,
        )
        expected = 2 * math.exp(-4 * math.pi**2)
        self.assertAlmostEqual(actual, expected)

    def test_winding_bound_decreases_with_turns_and_gap(self):
        common = {
            "matrix_size": 20,
            "diagonal_overlap_cap": 2,
            "horizon": 1,
        }
        one_turn = winding_bound_under_caps(
            winding_turns=1,
            gap_floor=0.4,
            **common,
        )
        two_turns = winding_bound_under_caps(
            winding_turns=2,
            gap_floor=0.4,
            **common,
        )
        larger_gap = winding_bound_under_caps(
            winding_turns=1,
            gap_floor=0.8,
            **common,
        )
        self.assertLess(two_turns, one_turn)
        self.assertLess(larger_gap, one_turn)

    def test_zero_clock_cannot_cross_positive_angle(self):
        self.assertEqual(
            clock_capped_excursion_bound(
                angle_threshold=1,
                clock_cap=0,
            ),
            0,
        )


if __name__ == "__main__":
    unittest.main()

