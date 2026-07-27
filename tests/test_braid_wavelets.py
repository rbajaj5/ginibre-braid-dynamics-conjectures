from __future__ import annotations

import sys
import unittest
from math import pi
from pathlib import Path

import torch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_wavelets import (  # noqa: E402
    braid_one_hot,
    cycle_spun_wavelet_fingerprint,
    fibonacci_b3_generators,
    fibonacci_word_unitaries,
    periodic_analysis_matrix,
    periodic_d4_decompose,
    periodic_d4_reconstruct,
    projective_unitary_distance,
    wavelet_besov_multiwell_energy,
)


class BraidWaveletTests(unittest.TestCase):
    def setUp(self) -> None:
        self.device = torch.device("cpu")

    def test_periodic_d4_matrix_is_orthogonal(self) -> None:
        for length in (4, 8, 16, 32):
            matrix = periodic_analysis_matrix(
                length, device=self.device, dtype=torch.float64
            )
            identity = torch.eye(length, dtype=torch.float64)
            self.assertTrue(
                torch.allclose(
                    matrix @ matrix.T, identity, atol=1e-12, rtol=0
                )
            )

    def test_multilevel_reconstruction_and_parseval(self) -> None:
        generator = torch.Generator().manual_seed(20260727)
        signal = torch.randn(
            (5, 4, 32), generator=generator, dtype=torch.float64
        )
        approximation, details = periodic_d4_decompose(signal)
        reconstructed = periodic_d4_reconstruct(approximation, details)
        transformed_energy = approximation.square().sum() + sum(
            detail.square().sum() for detail in details
        )
        self.assertTrue(
            torch.allclose(reconstructed, signal, atol=1e-12, rtol=0)
        )
        self.assertAlmostEqual(
            transformed_energy.item(), signal.square().sum().item(), places=10
        )

    def test_cycle_spinning_removes_basepoint_dependence(self) -> None:
        word = torch.tensor([[1, 1, 2, -1, -2, 2, 1, -2]])
        shifted = torch.roll(word, shifts=3, dims=1)
        observed = cycle_spun_wavelet_fingerprint(word)
        comparison = cycle_spun_wavelet_fingerprint(shifted)
        self.assertTrue(torch.allclose(observed, comparison, atol=1e-14))

    def test_wavelet_fingerprint_detects_generator_order(self) -> None:
        words = torch.tensor(
            [
                [1, 1, 1, 1, 2, 2, 2, 2],
                [1, 2, 1, 2, 1, 2, 1, 2],
            ]
        )
        fingerprints = cycle_spun_wavelet_fingerprint(words)
        self.assertFalse(
            torch.allclose(fingerprints[0], fingerprints[1], atol=1e-8)
        )

    def test_fibonacci_generators_are_unitary_and_obey_braid_relation(
        self,
    ) -> None:
        sigma_one, sigma_two = fibonacci_b3_generators(device=self.device)
        identity = torch.eye(2, dtype=torch.complex128)
        self.assertTrue(
            torch.allclose(
                sigma_one.conj().T @ sigma_one,
                identity,
                atol=1e-12,
                rtol=0,
            )
        )
        self.assertTrue(
            torch.allclose(
                sigma_two.conj().T @ sigma_two,
                identity,
                atol=1e-12,
                rtol=0,
            )
        )
        self.assertTrue(
            torch.allclose(
                sigma_one @ sigma_two @ sigma_one,
                sigma_two @ sigma_one @ sigma_two,
                atol=1e-12,
                rtol=0,
            )
        )

    def test_braid_relation_equal_unitaries_but_not_sequence_invariance(
        self,
    ) -> None:
        words = torch.tensor([[1, 2, 1], [2, 1, 2]])
        unitaries = fibonacci_word_unitaries(words)
        self.assertTrue(
            torch.allclose(unitaries[0], unitaries[1], atol=1e-12, rtol=0)
        )

    def test_projective_distance_ignores_global_phase(self) -> None:
        identity = torch.eye(2, dtype=torch.complex128)
        phase = torch.exp(torch.tensor(0.37j, dtype=torch.complex128))
        distance = projective_unitary_distance(
            (phase * identity).unsqueeze(0), identity
        )
        self.assertAlmostEqual(distance.item(), 0, places=7)

    def test_wavelet_multiwell_energy_separates_dwell_and_relaxation(
        self,
    ) -> None:
        words = torch.tensor(
            [
                [1] * 8,
                [1, 2] * 4,
            ]
        )
        one_hot = braid_one_hot(words, dtype=torch.float64)
        discrete = wavelet_besov_multiwell_energy(
            one_hot, epsilon=0.1, cycle_spin=True
        )
        self.assertTrue(torch.equal(discrete["multiwell"], torch.zeros(2)))
        self.assertLess(discrete["besov"][0], discrete["besov"][1])

        relaxed = one_hot.clone()
        relaxed[:, :, :] = 0.25
        relaxed_energy = wavelet_besov_multiwell_energy(
            relaxed, epsilon=0.1, cycle_spin=True
        )
        self.assertTrue(torch.all(relaxed_energy["multiwell"] > 0))
        self.assertTrue(torch.all(relaxed_energy["simplex"] == 0))

    def test_cycle_spun_multiwell_energy_is_basepoint_invariant(self) -> None:
        word = torch.tensor([[1, 1, 1, 2, 1, 1, 1, 2]])
        shifted = torch.roll(word, shifts=3, dims=1)
        signals = braid_one_hot(
            torch.cat((word, shifted)), dtype=torch.float64
        )
        energy = wavelet_besov_multiwell_energy(
            signals, epsilon=0.1, cycle_spin=True
        )
        self.assertTrue(
            torch.allclose(
                energy["total"][0],
                energy["total"][1],
                atol=1e-12,
                rtol=0,
            )
        )

    def test_invalid_generator_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            fibonacci_word_unitaries(torch.tensor([[1, 0, 2]]))


if __name__ == "__main__":
    unittest.main()
