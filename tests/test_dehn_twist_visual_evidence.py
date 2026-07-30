from __future__ import annotations

from math import isclose, pi, sqrt
import unittest

import numpy as np

from src.dehn_twist_visual_evidence import (
    HYPERBOLIC_11_NEG22_MATRIX,
    PARABOLIC_1122_MATRIX,
    closed_polyline_length,
    homology_iterates,
    hyperbolic_l1_recurrence,
    parabolic_1122_closed_form,
    principal_turn_angles,
    torus_curve,
)


class DehnTwistVisualEvidenceTests(unittest.TestCase):
    def test_parabolic_closed_form_and_linear_growth(self) -> None:
        observed = homology_iterates(
            PARABOLIC_1122_MATRIX,
            max_iteration=20,
        )
        for iteration, vector in enumerate(observed):
            self.assertEqual(vector, parabolic_1122_closed_form(iteration))
            self.assertEqual(sum(map(abs, vector)), 4 * iteration + 1)

    def test_hyperbolic_norm_recurrence_and_rate(self) -> None:
        observed = homology_iterates(
            HYPERBOLIC_11_NEG22_MATRIX,
            max_iteration=14,
        )
        norms = [sum(map(abs, vector)) for vector in observed]
        self.assertEqual(norms, hyperbolic_l1_recurrence(14))
        self.assertTrue(
            isclose(
                norms[-1] / norms[-2],
                3 + 2 * sqrt(2),
                rel_tol=1e-10,
            )
        )

    def test_torus_curve_closes_and_has_bounded_principal_angles(self) -> None:
        curve = torus_curve(5, 2, samples=1024)
        self.assertTrue(np.allclose(curve[0], curve[-1]))
        self.assertGreater(closed_polyline_length(curve), 0)
        angles = principal_turn_angles(curve)
        self.assertTrue(np.all(angles >= 0))
        self.assertTrue(np.all(angles <= pi))

    def test_torus_curve_requires_primitive_homology(self) -> None:
        with self.assertRaises(ValueError):
            torus_curve(2, 2)


if __name__ == "__main__":
    unittest.main()

