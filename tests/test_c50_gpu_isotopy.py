from __future__ import annotations

import sys
import unittest
from math import pi
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.c50_gpu_isotopy import (  # noqa: E402
    apply_ambient_diffeomorphism,
    curve_diagnostics,
    sampled_distortion,
    standard_torus_points,
    standard_torus_points_from_gap,
)
from gpu_c50_arnold_action_search import restore_csv_types  # noqa: E402


class C50GpuIsotopyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.device = torch.device("cpu")
        self.dtype = torch.float64

    def test_identity_parameters_preserve_points(self) -> None:
        points = standard_torus_points(
            3, 4, 2, 1, 128, device=self.device, dtype=self.dtype
        ).unsqueeze(0)
        transformed = apply_ambient_diffeomorphism(
            points,
            torch.zeros((1, 3), dtype=self.dtype),
            torch.zeros((1, 2, 9), dtype=self.dtype),
            coordinate_scale=3,
        )
        self.assertTrue(torch.equal(points, transformed))

    def test_uniform_scale_does_not_change_sampled_distortion(self) -> None:
        points = standard_torus_points(
            3, 5, 2, 1, 128, device=self.device, dtype=self.dtype
        ).unsqueeze(0)
        baseline, _ = sampled_distortion(points, pair_chunk=32)
        scaled = 7.3 * points
        observed, _ = sampled_distortion(scaled, pair_chunk=32)
        self.assertTrue(torch.allclose(baseline, observed, atol=1e-11))

    def test_standard_action_recovers_longitudinal_winding(self) -> None:
        points = standard_torus_points(
            3, 7, 2, 1, 2048, device=self.device, dtype=self.dtype
        ).unsqueeze(0)
        diagnostics = curve_diagnostics(points)
        self.assertAlmostEqual(
            diagnostics["sampled_axis_winding"].item(), 7, places=10
        )
        self.assertAlmostEqual(
            diagnostics["sampled_axis_action"].item(),
            2 * pi * 7 * 2,
            places=3,
        )

    def test_batched_gap_matches_scalar_parameterization(self) -> None:
        gaps = torch.tensor([0.2, 1.0, 3.0], dtype=self.dtype)
        batched = standard_torus_points_from_gap(3, 7, gaps, 128)
        for index, gap in enumerate(gaps.tolist()):
            scalar = standard_torus_points(
                3,
                7,
                1 + gap,
                1,
                128,
                device=self.device,
                dtype=self.dtype,
            )
            self.assertTrue(torch.allclose(batched[index], scalar))

    def test_shear_parameters_preserve_finite_curve(self) -> None:
        points = standard_torus_points(
            3, 4, 2, 1, 128, device=self.device, dtype=self.dtype
        ).unsqueeze(0)
        params = torch.zeros((1, 2, 9), dtype=self.dtype)
        params[0, 0, 0] = 0.8
        params[0, 1, 5] = -0.4
        transformed = apply_ambient_diffeomorphism(
            points,
            torch.tensor([[0.2, -0.1, -0.1]], dtype=self.dtype),
            params,
            coordinate_scale=3,
        )
        self.assertTrue(torch.isfinite(transformed).all())
        self.assertFalse(torch.equal(points, transformed))
        distortion, smooth = sampled_distortion(
            transformed, pair_chunk=32, softmax_beta=8
        )
        self.assertTrue(torch.isfinite(distortion).all())
        self.assertTrue(torch.isfinite(smooth).all())

    def test_non_coprime_curve_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            standard_torus_points(
                3, 6, 2, 1, 128, device=self.device, dtype=self.dtype
            )

    def test_resume_csv_type_restoration_preserves_parameter_json(self) -> None:
        rows = restore_csv_types(
            [
                {
                    "q": "19",
                    "best_sampled_distortion": "42.5",
                    "analytic_isotopy_family": "True",
                    "mode": "extended_q",
                    "shear_parameters_json": "[[0.1, -0.2]]",
                }
            ]
        )
        self.assertEqual(rows[0]["q"], 19)
        self.assertEqual(rows[0]["best_sampled_distortion"], 42.5)
        self.assertIs(rows[0]["analytic_isotopy_family"], True)
        self.assertEqual(rows[0]["mode"], "extended_q")
        self.assertEqual(
            rows[0]["shear_parameters_json"], "[[0.1, -0.2]]"
        )


if __name__ == "__main__":
    unittest.main()
