from __future__ import annotations

import math
import unittest

from src.polygonal_distortion_stability import (
    far_pair_ratio_error_bound,
    near_pair_ratio_upper_bound,
    polygonal_distortion_envelope,
    unit_circle_envelope,
)


class PolygonalDistortionStabilityTests(unittest.TestCase):
    def test_far_pair_bound_matches_elementary_formula(self) -> None:
        observed = far_pair_ratio_error_bound(
            maximum_intrinsic_distance=5.0,
            intrinsic_error=0.1,
            minimum_source_chord=2.0,
            chord_error=0.25,
        )
        expected = 0.1 / 1.75 + 5.0 * 0.25 / (2.0 * 1.75)
        self.assertAlmostEqual(observed, expected, places=15)

    def test_envelope_errors_vanish_with_mesh_modulus(self) -> None:
        coarse = polygonal_distortion_envelope(
            length=10.0,
            mesh=0.02,
            tangent_modulus_at_mesh=0.02,
            minimum_far_chord=1.0,
            near_tangent_variation=0.1,
        )
        fine = polygonal_distortion_envelope(
            length=10.0,
            mesh=0.01,
            tangent_modulus_at_mesh=0.01,
            minimum_far_chord=1.0,
            near_tangent_variation=0.1,
        )
        self.assertLess(fine.position_error, coarse.position_error)
        self.assertLess(fine.intrinsic_error, coarse.intrinsic_error)
        self.assertLess(fine.far_pair_ratio_error, coarse.far_pair_ratio_error)

    def test_circle_far_error_converges_to_zero(self) -> None:
        values = [
            unit_circle_envelope(count).far_pair_ratio_error
            for count in (128, 256, 512, 1024, 2048)
        ]
        self.assertTrue(all(right < left for left, right in zip(values, values[1:])))
        self.assertLess(values[-1], 0.2)

    def test_near_pair_bound(self) -> None:
        self.assertEqual(near_pair_ratio_upper_bound(0.0), 1.0)
        self.assertAlmostEqual(near_pair_ratio_upper_bound(0.2), 1.25)

    def test_invalid_denominator_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            far_pair_ratio_error_bound(
                maximum_intrinsic_distance=1.0,
                intrinsic_error=0.1,
                minimum_source_chord=0.2,
                chord_error=0.2,
            )
        with self.assertRaises(ValueError):
            near_pair_ratio_upper_bound(1.0)

    def test_circle_geometry_is_declared(self) -> None:
        envelope = unit_circle_envelope(256)
        self.assertAlmostEqual(envelope.length, 2.0 * math.pi)
        self.assertAlmostEqual(envelope.mesh, 2.0 * math.pi / 256)


if __name__ == "__main__":
    unittest.main()
