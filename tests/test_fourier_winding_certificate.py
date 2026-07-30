"""Tests for certified Fourier winding comparisons."""

from __future__ import annotations

import math
import unittest

import torch

from src.fourier_winding_certificate import (
    compare_truncation,
    evaluate_fourier_series,
    integer_modes,
    random_perturbed_mode_loops,
    sampled_clearance_lower_bound,
)


class FourierWindingCertificateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.device = torch.device("cpu")
        self.modes = integer_modes(6, device=self.device)

    def coefficients(self) -> torch.Tensor:
        return torch.zeros((1, self.modes.numel()), dtype=torch.complex128)

    def test_pure_mode_has_its_mode_as_winding(self) -> None:
        coefficients = self.coefficients()
        coefficients[0, 6 + 3] = 1
        comparison = compare_truncation(
            coefficients,
            self.modes,
            cutoff=3,
            sample_count=512,
        )
        self.assertEqual(int(comparison.original_winding[0]), 3)
        self.assertEqual(int(comparison.truncated_winding[0]), 3)
        self.assertTrue(bool(comparison.homotopy_certificate[0]))

    def test_small_tail_is_certified_and_preserves_winding(self) -> None:
        coefficients = self.coefficients()
        coefficients[0, 6 + 1] = 1
        coefficients[0, 6 + 5] = 0.1
        comparison = compare_truncation(
            coefficients,
            self.modes,
            cutoff=1,
            sample_count=1024,
        )
        self.assertTrue(bool(comparison.homotopy_certificate[0]))
        self.assertTrue(bool(comparison.winding_match[0]))
        self.assertEqual(int(comparison.original_winding[0]), 1)

    def test_maximum_radius_shortcut_can_certify_a_mismatch(self) -> None:
        coefficients = self.coefficients()
        coefficients[0, 6] = 0.2
        coefficients[0, 6 + 3] = 1
        comparison = compare_truncation(
            coefficients,
            self.modes,
            cutoff=2,
            sample_count=1024,
        )
        self.assertEqual(int(comparison.original_winding[0]), 3)
        self.assertEqual(int(comparison.truncated_winding[0]), 0)
        self.assertFalse(bool(comparison.homotopy_certificate[0]))
        self.assertTrue(bool(comparison.maximum_radius_heuristic[0]))

    def test_sampled_clearance_bound_is_conservative(self) -> None:
        coefficients = self.coefficients()
        coefficients[0, 6] = 0.25
        coefficients[0, 6 + 1] = 1
        values = evaluate_fourier_series(coefficients, self.modes, 512)
        lower = sampled_clearance_lower_bound(
            coefficients,
            self.modes,
            values,
        )
        self.assertGreater(float(lower[0]), 0)
        self.assertLessEqual(float(lower[0]), 0.75 + 1e-12)
        self.assertGreater(float(lower[0]), 0.75 - math.pi / 512 - 1e-12)

    def test_random_certified_cases_never_mismatch(self) -> None:
        generator = torch.Generator().manual_seed(47)
        coefficients, modes = random_perturbed_mode_loops(
            batch_size=128,
            max_mode=12,
            target_winding=2,
            roughness=0.05,
            generator=generator,
            device=self.device,
            dtype=torch.complex128,
        )
        comparison = compare_truncation(
            coefficients,
            modes,
            cutoff=4,
            sample_count=1024,
        )
        violations = comparison.homotopy_certificate & ~comparison.winding_match
        self.assertFalse(bool(violations.any()))
        self.assertTrue(bool(comparison.homotopy_certificate.any()))


if __name__ == "__main__":
    unittest.main()
