"""Daubechies multiresolution tools for braid-control signals.

The wavelet fingerprints in this module are sequence descriptors, not braid
or knot invariants. Algebraic equivalence is checked separately through a
braid-group representation.
"""

from __future__ import annotations

import cmath
from math import log2, pi, sqrt

import torch


BRAID_ALPHABET = (-2, -1, 1, 2)


def daubechies4_filters(
    *,
    device: torch.device,
    dtype: torch.dtype,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Return the four-tap, two-vanishing-moment Daubechies filters."""

    root_three = sqrt(3)
    denominator = 4 * sqrt(2)
    low = torch.tensor(
        (
            (1 + root_three) / denominator,
            (3 + root_three) / denominator,
            (3 - root_three) / denominator,
            (1 - root_three) / denominator,
        ),
        device=device,
        dtype=dtype,
    )
    signs = torch.tensor((1, -1, 1, -1), device=device, dtype=dtype)
    high = signs * torch.flip(low, dims=(0,))
    return low, high


def periodic_analysis_matrix(
    length: int,
    *,
    device: torch.device,
    dtype: torch.dtype,
) -> torch.Tensor:
    """Return the orthogonal one-level periodic D4 analysis matrix."""

    if length < 4 or length % 2:
        raise ValueError("length must be even and at least four")
    low, high = daubechies4_filters(device=device, dtype=dtype)
    matrix = torch.zeros((length, length), device=device, dtype=dtype)
    half = length // 2
    for output_index in range(half):
        for tap in range(4):
            input_index = (2 * output_index + tap) % length
            matrix[output_index, input_index] += low[tap]
            matrix[half + output_index, input_index] += high[tap]
    return matrix


def maximum_levels(length: int) -> int:
    if length < 4 or length & (length - 1):
        raise ValueError("length must be a power of two and at least four")
    return int(log2(length)) - 1


def periodic_d4_decompose(
    signal: torch.Tensor,
    *,
    levels: int | None = None,
) -> tuple[torch.Tensor, tuple[torch.Tensor, ...]]:
    """Apply a multilevel periodic orthogonal D4 transform.

    The final axis is treated as time. Details are returned fine-to-coarse.
    """

    length = signal.shape[-1]
    available = maximum_levels(length)
    if levels is None:
        levels = available
    if levels < 1 or levels > available:
        raise ValueError(f"levels must lie in [1,{available}]")
    current = signal
    details: list[torch.Tensor] = []
    for _ in range(levels):
        matrix = periodic_analysis_matrix(
            current.shape[-1],
            device=current.device,
            dtype=current.dtype,
        )
        coefficients = current @ matrix.T
        half = current.shape[-1] // 2
        current = coefficients[..., :half]
        details.append(coefficients[..., half:])
    return current, tuple(details)


def periodic_d4_reconstruct(
    approximation: torch.Tensor,
    details: tuple[torch.Tensor, ...],
) -> torch.Tensor:
    """Invert :func:`periodic_d4_decompose` exactly up to roundoff."""

    current = approximation
    for detail in reversed(details):
        if detail.shape != current.shape:
            raise ValueError("detail shapes do not match the decomposition")
        coefficients = torch.cat((current, detail), dim=-1)
        matrix = periodic_analysis_matrix(
            coefficients.shape[-1],
            device=coefficients.device,
            dtype=coefficients.dtype,
        )
        current = coefficients @ matrix
    return current


def braid_one_hot(words: torch.Tensor, *, dtype: torch.dtype) -> torch.Tensor:
    """Encode signed B3 generators as four signal channels."""

    if words.ndim != 2:
        raise ValueError("words must have shape [batch,time]")
    alphabet = torch.tensor(
        BRAID_ALPHABET, device=words.device, dtype=words.dtype
    )
    matches = words.unsqueeze(-1) == alphabet
    if not bool(matches.any(dim=-1).all().item()):
        raise ValueError("words contain values outside {-2,-1,1,2}")
    return matches.to(dtype)


def cycle_spun_wavelet_fingerprint(
    words: torch.Tensor,
    *,
    dtype: torch.dtype = torch.float64,
) -> torch.Tensor:
    """Return shift-invariant D4 scale-energy fingerprints.

    All circular shifts are averaged. The final column is the coarsest
    approximation energy; preceding columns are fine-to-coarse detail energy.
    The result is invariant to the chosen basepoint of the same word, but it
    is not invariant under braid relations or general conjugation.
    """

    length = words.shape[-1]
    levels = maximum_levels(length)
    channels = braid_one_hot(words, dtype=dtype)
    shifted = torch.stack(
        tuple(torch.roll(channels, shifts=shift, dims=1) for shift in range(length)),
        dim=1,
    )
    signal = shifted.permute(0, 1, 3, 2)
    approximation, details = periodic_d4_decompose(signal, levels=levels)
    energies = [
        detail.square().sum(dim=(-1, -2)).mean(dim=1)
        for detail in details
    ]
    energies.append(
        approximation.square().sum(dim=(-1, -2)).mean(dim=1)
    )
    fingerprint = torch.stack(energies, dim=-1)
    return fingerprint / fingerprint.sum(dim=-1, keepdim=True)


def wavelet_besov_multiwell_energy(
    relaxed_generators: torch.Tensor,
    *,
    epsilon: float,
    smoothness: float = 1.0,
    simplex_weight: float = 10.0,
    cycle_spin: bool = False,
) -> dict[str, torch.Tensor]:
    """Evaluate a discrete wavelet-Ginzburg-Landau braid-control energy.

    ``relaxed_generators`` has shape ``[batch,time,4]``. This is a finite
    variational analogue inspired by wavelet Ginzburg-Landau energies; no
    Gamma-convergence result is claimed for the braid-control setting.
    """

    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    if relaxed_generators.ndim != 3 or relaxed_generators.shape[-1] != 4:
        raise ValueError("relaxed_generators must have shape [batch,time,4]")
    if cycle_spin:
        batch, length, channels = relaxed_generators.shape
        shifted = torch.stack(
            tuple(
                torch.roll(relaxed_generators, shifts=shift, dims=1)
                for shift in range(length)
            ),
            dim=1,
        ).reshape(batch * length, length, channels)
        shifted_energy = wavelet_besov_multiwell_energy(
            shifted,
            epsilon=epsilon,
            smoothness=smoothness,
            simplex_weight=simplex_weight,
            cycle_spin=False,
        )
        return {
            key: value.reshape(batch, length).mean(dim=1)
            for key, value in shifted_energy.items()
        }
    signal = relaxed_generators.transpose(1, 2)
    _, details = periodic_d4_decompose(signal)
    level_count = len(details)
    weighted_terms = []
    for index, detail in enumerate(details):
        dyadic_frequency = 2 ** (level_count - index)
        weighted_terms.append(
            (dyadic_frequency ** (2 * smoothness))
            * detail.square().sum(dim=(-1, -2))
        )
    besov = torch.stack(weighted_terms, dim=-1).sum(dim=-1)
    potential = (
        relaxed_generators.square()
        * (1 - relaxed_generators).square()
    ).sum(dim=(-1, -2))
    simplex = (
        relaxed_generators.sum(dim=-1) - 1
    ).square().sum(dim=-1)
    total = (
        0.5 * epsilon * besov
        + potential / (4 * epsilon)
        + simplex_weight * simplex
    )
    return {
        "total": total,
        "besov": besov,
        "multiwell": potential,
        "simplex": simplex,
    }


def fibonacci_b3_generators(
    *,
    device: torch.device,
    dtype: torch.dtype = torch.complex128,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Return one conventional two-dimensional Fibonacci B3 representation."""

    if dtype not in (torch.complex64, torch.complex128):
        raise ValueError("Fibonacci generators require a complex dtype")
    real_dtype = torch.float32 if dtype == torch.complex64 else torch.float64
    phi = (1 + sqrt(5)) / 2
    fusion = torch.tensor(
        (
            (1 / phi, 1 / sqrt(phi)),
            (1 / sqrt(phi), -1 / phi),
        ),
        device=device,
        dtype=real_dtype,
    ).to(dtype)
    phases = torch.tensor(
        (
            cmath.exp(-4j * pi / 5),
            cmath.exp(3j * pi / 5),
        ),
        device=device,
        dtype=dtype,
    )
    sigma_one = torch.diag(phases)
    sigma_two = fusion @ sigma_one @ fusion
    return sigma_one, sigma_two


def fibonacci_word_unitaries(words: torch.Tensor) -> torch.Tensor:
    """Evaluate signed B3 words in the Fibonacci representation."""

    if words.ndim != 2:
        raise ValueError("words must have shape [batch,time]")
    dtype = torch.complex64 if words.is_cuda else torch.complex128
    sigma_one, sigma_two = fibonacci_b3_generators(
        device=words.device, dtype=dtype
    )
    generators = torch.stack(
        (
            torch.linalg.inv(sigma_two),
            torch.linalg.inv(sigma_one),
            sigma_one,
            sigma_two,
        )
    )
    alphabet = torch.tensor(
        BRAID_ALPHABET, device=words.device, dtype=words.dtype
    )
    matches = words.unsqueeze(-1) == alphabet
    if not bool(matches.any(dim=-1).all().item()):
        raise ValueError("words contain values outside {-2,-1,1,2}")
    indices = matches.to(torch.int64).argmax(-1)
    current = torch.eye(2, device=words.device, dtype=dtype).expand(
        words.shape[0], -1, -1
    ).clone()
    for position in range(words.shape[1]):
        current = current @ generators[indices[:, position]]
    return current


def projective_unitary_distance(
    observed: torch.Tensor,
    target: torch.Tensor,
) -> torch.Tensor:
    """Return a global-phase-insensitive normalized trace distance."""

    if observed.shape[-2:] != (2, 2) or target.shape[-2:] != (2, 2):
        raise ValueError("observed and target must end in shape [2,2]")
    overlap = torch.einsum(
        "...ij,...ij->...",
        observed.conj(),
        target.expand_as(observed),
    ).abs() / 2
    return torch.sqrt(torch.clamp(1 - overlap, min=0, max=1))
