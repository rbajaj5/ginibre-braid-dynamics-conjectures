"""Tests for the mollified-GFF multiscale diagnostic layer."""

from __future__ import annotations

import unittest

import torch

from src.imaginary_geometry_multiscale import (
    adjacent_scale_diagnostics,
    integrate_mollified_flow,
    nested_periodic_gff,
    pairwise_winding_diagnostics,
    sample_periodic_bilinear,
)


class ImaginaryGeometryMultiscaleTests(unittest.TestCase):
    def test_nested_fields_share_low_frequency_content(self) -> None:
        generator = torch.Generator().manual_seed(17)
        white = torch.randn((2, 32, 32), generator=generator)
        fields = nested_periodic_gff(white, (4, 8, 12))
        self.assertEqual(set(fields), {4, 8, 12})
        self.assertEqual(fields[4].shape, (2, 32, 32))
        fine_std = fields[12].std(dim=(-2, -1))
        self.assertTrue(torch.allclose(fine_std, torch.ones(2), atol=1e-5))

    def test_periodic_bilinear_sampling_wraps(self) -> None:
        field = torch.arange(16, dtype=torch.float64).reshape(1, 4, 4)
        positions = torch.tensor(
            [[[0.0, 0.0], [1.0, 1.0], [0.25, 0.0]]],
            dtype=torch.float64,
        )
        sampled = sample_periodic_bilinear(field, positions)
        self.assertTrue(
            torch.allclose(
                sampled,
                torch.tensor([[0.0, 0.0, 1.0]], dtype=torch.float64),
            )
        )

    def test_constant_field_produces_straight_parallel_paths(self) -> None:
        field = torch.zeros((1, 16, 16), dtype=torch.float64)
        starts = torch.tensor(
            ((0.4, 0.4), (0.5, 0.4), (0.6, 0.4)),
            dtype=torch.float64,
        )
        offsets = torch.zeros(3, dtype=torch.float64)
        paths = integrate_mollified_flow(
            field,
            starts,
            offsets,
            chi=1.0,
            steps=20,
            step_size=0.01,
        )
        diagnostics = pairwise_winding_diagnostics(paths)
        self.assertTrue(
            torch.allclose(
                diagnostics["pair_winding"],
                torch.zeros((1, 3), dtype=torch.float64),
                atol=1e-10,
            )
        )
        self.assertAlmostEqual(
            float(diagnostics["minimum_clearance"][0]), 0.1, places=10
        )

    def test_identical_paths_have_zero_scale_delta(self) -> None:
        paths = torch.zeros((3, 5, 3, 2), dtype=torch.float64)
        paths[:, :, 0, 0] = 0.0
        paths[:, :, 1, 0] = 0.2
        paths[:, :, 2, 0] = 0.4
        diagnostics = adjacent_scale_diagnostics(paths, paths.clone())
        self.assertTrue(
            torch.equal(
                diagnostics["maximum_pair_winding_delta"],
                torch.zeros(3, dtype=torch.float64),
            )
        )
        self.assertTrue(
            bool(diagnostics["clearance_homotopy_certificate"].all())
        )
        self.assertTrue(
            torch.equal(
                diagnostics["certified_open_winding_bound_turns"],
                torch.zeros(3, dtype=torch.float64),
            )
        )

    def test_clearance_certificate_bounds_open_winding_change(self) -> None:
        time = torch.linspace(0, 1, 101, dtype=torch.float64)
        coarse = torch.zeros((1, 101, 3, 2), dtype=torch.float64)
        coarse[0, :, 0, 0] = -0.5
        coarse[0, :, 1, 0] = 0.5
        coarse[0, :, 2, 1] = 1.0
        fine = coarse.clone()
        fine[0, :, 1, 1] = 0.05 * torch.sin(2 * torch.pi * time)
        diagnostics = adjacent_scale_diagnostics(coarse, fine)
        self.assertTrue(
            bool(diagnostics["clearance_homotopy_certificate"][0])
        )
        self.assertLessEqual(
            float(diagnostics["maximum_pair_winding_delta"][0]),
            float(diagnostics["certified_open_winding_bound_turns"][0])
            + 1e-12,
        )


if __name__ == "__main__":
    unittest.main()
