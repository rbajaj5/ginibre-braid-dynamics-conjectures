"""Certified winding comparisons for finite complex Fourier loops.

The central deterministic fact is elementary.  If two closed loops ``z`` and
``p`` satisfy

    sup_t |z(t) - p(t)| < inf_t |z(t)|,

then the straight-line homotopy between them avoids the origin, so their
winding numbers agree.  For finite Fourier series, coefficient sums give a
rigorous sup-norm truncation bound.  A sampled minimum, corrected by a
derivative bound, gives a rigorous lower bound on the continuous clearance.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import pi

import torch


@dataclass(frozen=True)
class FourierWindingComparison:
    """Tensor-valued diagnostics for a batch of Fourier loops."""

    original_winding: torch.Tensor
    truncated_winding: torch.Tensor
    winding_match: torch.Tensor
    tail_uniform_bound: torch.Tensor
    original_clearance_lower_bound: torch.Tensor
    truncated_clearance_lower_bound: torch.Tensor
    sampled_minimum_radius: torch.Tensor
    sampled_maximum_radius: torch.Tensor
    homotopy_certificate: torch.Tensor
    maximum_radius_heuristic: torch.Tensor
    original_sampling_certificate: torch.Tensor
    truncated_sampling_certificate: torch.Tensor


def integer_modes(max_mode: int, *, device: torch.device) -> torch.Tensor:
    """Return Fourier modes ``-max_mode,...,max_mode``."""

    if max_mode < 0:
        raise ValueError("max_mode must be nonnegative")
    return torch.arange(-max_mode, max_mode + 1, device=device)


def evaluate_fourier_series(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
    sample_count: int,
) -> torch.Tensor:
    """Evaluate batched complex Fourier series on an endpoint-free grid."""

    if coefficients.ndim != 2:
        raise ValueError("coefficients must have shape [batch,modes]")
    if modes.ndim != 1 or modes.shape[0] != coefficients.shape[1]:
        raise ValueError("modes must match the coefficient axis")
    if sample_count < 3:
        raise ValueError("sample_count must be at least three")
    if not coefficients.is_complex():
        raise ValueError("coefficients must be complex")

    real_dtype = coefficients.real.dtype
    times = torch.arange(
        sample_count,
        device=coefficients.device,
        dtype=real_dtype,
    ) / sample_count
    phase = 2 * pi * modes.to(real_dtype)[:, None] * times[None, :]
    basis = torch.polar(torch.ones_like(phase), phase).to(coefficients.dtype)
    return coefficients @ basis


def truncate_coefficients(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
    cutoff: int,
) -> torch.Tensor:
    """Zero all coefficients whose absolute mode exceeds ``cutoff``."""

    if cutoff < 0:
        raise ValueError("cutoff must be nonnegative")
    keep = modes.abs() <= cutoff
    return coefficients * keep.to(coefficients.dtype)


def derivative_bound(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
) -> torch.Tensor:
    """Return ``2*pi*sum |k c_k|``, a uniform bound on ``|z'|``."""

    weights = modes.abs().to(coefficients.real.dtype)
    return 2 * pi * (coefficients.abs() * weights).sum(dim=1)


def sampled_clearance_lower_bound(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
    values: torch.Tensor,
) -> torch.Tensor:
    """Certify a lower bound on ``inf_t |z(t)|`` from a uniform grid.

    Every point of the unit circle parameter is within ``1/(2N)`` of a
    sampled point.  The mean-value inequality and ``derivative_bound`` then
    give the returned lower bound.
    """

    if values.ndim != 2 or values.shape[0] != coefficients.shape[0]:
        raise ValueError("values must have shape [batch,samples]")
    sampled_minimum = values.abs().amin(dim=1)
    correction = derivative_bound(coefficients, modes) / (2 * values.shape[1])
    return sampled_minimum - correction


def tail_uniform_bound(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
    cutoff: int,
) -> torch.Tensor:
    """Bound Fourier truncation error by the discarded coefficient l1 norm."""

    discarded = modes.abs() > cutoff
    return (coefficients.abs() * discarded.to(coefficients.real.dtype)).sum(
        dim=1
    )


def winding_from_samples(values: torch.Tensor) -> torch.Tensor:
    """Compute integer winding from principal increments on a periodic grid."""

    if values.ndim != 2:
        raise ValueError("values must have shape [batch,samples]")
    increments = torch.angle(torch.roll(values, shifts=-1, dims=1) * values.conj())
    return torch.round(increments.sum(dim=1) / (2 * pi)).to(torch.int64)


def sampling_certificate(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
    clearance_lower_bound: torch.Tensor,
    sample_count: int,
) -> torch.Tensor:
    """Certify that every sampled phase increment has magnitude below pi."""

    positive = clearance_lower_bound > 0
    denominator = clearance_lower_bound.clamp_min(
        torch.finfo(coefficients.real.dtype).tiny
    )
    phase_step_bound = derivative_bound(coefficients, modes) / (
        sample_count * denominator
    )
    return positive & (phase_step_bound < pi)


def compare_truncation(
    coefficients: torch.Tensor,
    modes: torch.Tensor,
    cutoff: int,
    sample_count: int,
) -> FourierWindingComparison:
    """Compare full and truncated loops with deterministic certificates."""

    original_values = evaluate_fourier_series(
        coefficients,
        modes,
        sample_count,
    )
    truncated_coefficients = truncate_coefficients(
        coefficients,
        modes,
        cutoff,
    )
    truncated_values = evaluate_fourier_series(
        truncated_coefficients,
        modes,
        sample_count,
    )

    original_clearance = sampled_clearance_lower_bound(
        coefficients,
        modes,
        original_values,
    )
    truncated_clearance = sampled_clearance_lower_bound(
        truncated_coefficients,
        modes,
        truncated_values,
    )
    tail = tail_uniform_bound(coefficients, modes, cutoff)
    original_winding = winding_from_samples(original_values)
    truncated_winding = winding_from_samples(truncated_values)
    original_sampling = sampling_certificate(
        coefficients,
        modes,
        original_clearance,
        sample_count,
    )
    truncated_sampling = sampling_certificate(
        truncated_coefficients,
        modes,
        truncated_clearance,
        sample_count,
    )

    sampled_maximum = original_values.abs().amax(dim=1)
    return FourierWindingComparison(
        original_winding=original_winding,
        truncated_winding=truncated_winding,
        winding_match=original_winding == truncated_winding,
        tail_uniform_bound=tail,
        original_clearance_lower_bound=original_clearance,
        truncated_clearance_lower_bound=truncated_clearance,
        sampled_minimum_radius=original_values.abs().amin(dim=1),
        sampled_maximum_radius=sampled_maximum,
        homotopy_certificate=(
            (original_clearance > 0)
            & (tail < original_clearance)
            & original_sampling
            & truncated_sampling
        ),
        maximum_radius_heuristic=tail < sampled_maximum,
        original_sampling_certificate=original_sampling,
        truncated_sampling_certificate=truncated_sampling,
    )


def random_perturbed_mode_loops(
    batch_size: int,
    max_mode: int,
    target_winding: int,
    roughness: float,
    *,
    generator: torch.Generator,
    device: torch.device,
    dtype: torch.dtype = torch.complex64,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate finite random loops around a dominant winding mode.

    A random constant offset makes origin clearance vary across the batch.
    Decaying random harmonics create truncation-sensitive but smooth loops.
    The construction is a numerical stress family, not a stochastic model of
    Ginibre eigenvalue dynamics.
    """

    if batch_size < 1:
        raise ValueError("batch_size must be positive")
    if abs(target_winding) > max_mode or target_winding == 0:
        raise ValueError("target_winding must be a nonzero represented mode")
    if roughness < 0:
        raise ValueError("roughness must be nonnegative")
    if dtype not in (torch.complex64, torch.complex128):
        raise ValueError("dtype must be complex64 or complex128")

    modes = integer_modes(max_mode, device=device)
    real_dtype = torch.float32 if dtype == torch.complex64 else torch.float64
    real = torch.randn(
        (batch_size, modes.numel()),
        generator=generator,
        device=device,
        dtype=real_dtype,
    )
    imag = torch.randn(
        (batch_size, modes.numel()),
        generator=generator,
        device=device,
        dtype=real_dtype,
    )
    decay = (1 + modes.abs()).to(real_dtype).pow(-1.75)
    coefficients = (
        roughness
        * torch.complex(real, imag)
        * decay[None, :]
        / (2**0.5)
    ).to(dtype)

    target_index = int(target_winding + max_mode)
    target_phase = 2 * pi * torch.rand(
        batch_size,
        generator=generator,
        device=device,
        dtype=real_dtype,
    )
    coefficients[:, target_index] += torch.polar(
        torch.ones_like(target_phase),
        target_phase,
    ).to(dtype)

    offset_radius = 1.4 * torch.rand(
        batch_size,
        generator=generator,
        device=device,
        dtype=real_dtype,
    )
    offset_phase = 2 * pi * torch.rand(
        batch_size,
        generator=generator,
        device=device,
        dtype=real_dtype,
    )
    zero_index = max_mode
    coefficients[:, zero_index] += torch.polar(
        offset_radius,
        offset_phase,
    ).to(dtype)
    return coefficients, modes
