"""Multiscale diagnostics for mollified Gaussian-free-field visualizations.

This module does not construct Miller--Sheffield imaginary-geometry flow
lines.  It integrates ordinary differential equations in smooth, finite
spectral truncations of a periodic Gaussian field.  The resulting paths are
discrete visualization probes whose stability under refinement can be
measured; they are not SLE curves, continuum braids, or knot invariants.
"""

from __future__ import annotations

from math import pi

import torch


PAIR_INDICES = ((0, 1), (0, 2), (1, 2))


def _frequency_radius(
    size: int,
    *,
    device: torch.device,
    dtype: torch.dtype,
) -> torch.Tensor:
    ky = torch.fft.fftfreq(size, device=device, dtype=dtype) * size
    kx = torch.fft.rfftfreq(size, device=device, dtype=dtype) * size
    return torch.sqrt(ky[:, None].square() + kx[None, :].square())


def nested_periodic_gff(
    white_noise: torch.Tensor,
    cutoffs: tuple[int, ...],
    *,
    target_fine_std: float = 1.0,
) -> dict[int, torch.Tensor]:
    """Build nested smooth periodic GFF proxies from shared white noise.

    The inverse square-root Laplacian multiplier is applied in Fourier space.
    Every cutoff uses the same Fourier coefficients.  A single per-sample
    scale factor normalizes the finest field, so lower cutoffs retain their
    relative variance instead of being separately standardized.
    """

    if white_noise.ndim != 3:
        raise ValueError("white_noise must have shape [batch,size,size]")
    if white_noise.shape[-2] != white_noise.shape[-1]:
        raise ValueError("white_noise grids must be square")
    if not cutoffs or tuple(sorted(set(cutoffs))) != cutoffs:
        raise ValueError("cutoffs must be a nonempty strictly increasing tuple")
    size = white_noise.shape[-1]
    if cutoffs[0] < 1 or cutoffs[-1] > size // 2:
        raise ValueError("cutoffs must lie between one and the Nyquist scale")
    if target_fine_std <= 0:
        raise ValueError("target_fine_std must be positive")

    frequencies = torch.fft.rfft2(white_noise, norm="ortho")
    radius = _frequency_radius(
        size, device=white_noise.device, dtype=white_noise.dtype
    )
    inverse_root_laplacian = torch.where(
        radius > 0,
        radius.reciprocal(),
        torch.zeros_like(radius),
    )

    raw_fields: dict[int, torch.Tensor] = {}
    for cutoff in cutoffs:
        mask = (radius <= cutoff).to(white_noise.dtype)
        coefficients = frequencies * inverse_root_laplacian * mask
        raw_fields[cutoff] = torch.fft.irfft2(
            coefficients,
            s=(size, size),
            norm="ortho",
        )

    fine = raw_fields[cutoffs[-1]]
    fine_std = fine.std(dim=(-2, -1), keepdim=True).clamp_min(
        torch.finfo(fine.dtype).eps
    )
    scale = target_fine_std / fine_std
    return {
        cutoff: field * scale
        for cutoff, field in raw_fields.items()
    }


def sample_periodic_bilinear(
    field: torch.Tensor,
    positions: torch.Tensor,
) -> torch.Tensor:
    """Sample a periodic scalar field at positions in unit-square coordinates."""

    if field.ndim != 3:
        raise ValueError("field must have shape [batch,height,width]")
    if positions.ndim != 3 or positions.shape[-1] != 2:
        raise ValueError("positions must have shape [batch,points,2]")
    if field.shape[0] != positions.shape[0]:
        raise ValueError("field and positions batch sizes must agree")
    height, width = field.shape[-2:]
    wrapped = positions.remainder(1.0)
    x = wrapped[..., 0] * width
    y = wrapped[..., 1] * height
    x0 = torch.floor(x).to(torch.int64).remainder(width)
    y0 = torch.floor(y).to(torch.int64).remainder(height)
    x1 = (x0 + 1).remainder(width)
    y1 = (y0 + 1).remainder(height)
    wx = x - torch.floor(x)
    wy = y - torch.floor(y)

    flat = field.reshape(field.shape[0], height * width)

    def gather(y_index: torch.Tensor, x_index: torch.Tensor) -> torch.Tensor:
        return flat.gather(1, y_index * width + x_index)

    f00 = gather(y0, x0)
    f10 = gather(y0, x1)
    f01 = gather(y1, x0)
    f11 = gather(y1, x1)
    return (
        (1 - wx) * (1 - wy) * f00
        + wx * (1 - wy) * f10
        + (1 - wx) * wy * f01
        + wx * wy * f11
    )


def integrate_mollified_flow(
    field: torch.Tensor,
    starting_points: torch.Tensor,
    angle_offsets: torch.Tensor,
    *,
    chi: float,
    steps: int,
    step_size: float,
) -> torch.Tensor:
    """Integrate smooth proxy flow lines with a midpoint method.

    Returned coordinates are unwrapped.  The field itself is sampled
    periodically, which avoids artificial boundary termination in this
    visualization-only diagnostic.
    """

    if chi <= 0:
        raise ValueError("chi must be positive")
    if steps < 1 or step_size <= 0:
        raise ValueError("steps and step_size must be positive")
    if starting_points.ndim == 2:
        starting_points = starting_points.unsqueeze(0).expand(
            field.shape[0], -1, -1
        )
    if starting_points.ndim != 3 or starting_points.shape[-1] != 2:
        raise ValueError(
            "starting_points must have shape [points,2] or [batch,points,2]"
        )
    if starting_points.shape[0] != field.shape[0]:
        raise ValueError("field and starting_points batch sizes must agree")
    if angle_offsets.ndim != 1:
        raise ValueError("angle_offsets must have shape [points]")
    if angle_offsets.shape[0] != starting_points.shape[1]:
        raise ValueError("one angle offset is required per starting point")

    offsets = angle_offsets.reshape(1, -1)
    positions = starting_points.clone()
    path = [positions]
    for _ in range(steps):
        phase = sample_periodic_bilinear(field, positions) / chi + offsets
        velocity = torch.stack((torch.cos(phase), torch.sin(phase)), dim=-1)
        midpoint = positions + 0.5 * step_size * velocity
        midpoint_phase = (
            sample_periodic_bilinear(field, midpoint) / chi + offsets
        )
        midpoint_velocity = torch.stack(
            (torch.cos(midpoint_phase), torch.sin(midpoint_phase)),
            dim=-1,
        )
        positions = positions + step_size * midpoint_velocity
        path.append(positions)
    return torch.stack(path, dim=1)


def pairwise_winding_diagnostics(paths: torch.Tensor) -> dict[str, torch.Tensor]:
    """Return open-path pair-angle changes and clearance diagnostics."""

    if paths.ndim != 4 or paths.shape[-1] != 2:
        raise ValueError("paths must have shape [batch,time,points,2]")
    if paths.shape[2] != 3:
        raise ValueError("exactly three paths are required")

    windings = []
    minimum_distances = []
    for first, second in PAIR_INDICES:
        relative = paths[:, :, first] - paths[:, :, second]
        before = relative[:, :-1]
        after = relative[:, 1:]
        cross = before[..., 0] * after[..., 1] - before[..., 1] * after[..., 0]
        dot = (before * after).sum(dim=-1)
        angle_increment = torch.atan2(cross, dot)
        windings.append(angle_increment.sum(dim=1) / (2 * pi))
        minimum_distances.append(torch.linalg.vector_norm(relative, dim=-1).amin(1))
    winding = torch.stack(windings, dim=-1)
    minimum_distance = torch.stack(minimum_distances, dim=-1)
    return {
        "pair_winding": winding,
        "total_absolute_pair_winding": winding.abs().sum(dim=-1),
        "minimum_pair_distance": minimum_distance,
        "minimum_clearance": minimum_distance.amin(dim=-1),
        "finite": torch.isfinite(paths).all(dim=(1, 2, 3)),
    }


def adjacent_scale_diagnostics(
    coarse_paths: torch.Tensor,
    fine_paths: torch.Tensor,
) -> dict[str, torch.Tensor]:
    """Compare two nested regularizations of the same Gaussian realization."""

    if coarse_paths.shape != fine_paths.shape:
        raise ValueError("coarse_paths and fine_paths must have identical shapes")
    coarse = pairwise_winding_diagnostics(coarse_paths)["pair_winding"]
    fine = pairwise_winding_diagnostics(fine_paths)["pair_winding"]
    difference = fine_paths - coarse_paths
    trajectory_rms = torch.sqrt(difference.square().mean(dim=(1, 2, 3)))
    endpoint_rms = torch.sqrt(difference[:, -1].square().mean(dim=(1, 2)))
    winding_delta = (fine - coarse).abs()

    relative_deviations = []
    coarse_clearances = []
    for first, second in PAIR_INDICES:
        coarse_relative = coarse_paths[:, :, first] - coarse_paths[:, :, second]
        fine_relative = fine_paths[:, :, first] - fine_paths[:, :, second]
        relative_deviations.append(
            torch.linalg.vector_norm(
                fine_relative - coarse_relative, dim=-1
            ).amax(dim=1)
        )
        coarse_clearances.append(
            torch.linalg.vector_norm(coarse_relative, dim=-1).amin(dim=1)
        )
    maximum_relative_deviation = torch.stack(
        relative_deviations, dim=-1
    ).amax(dim=-1)
    coarse_minimum_clearance = torch.stack(
        coarse_clearances, dim=-1
    ).amin(dim=-1)
    ratio = maximum_relative_deviation / coarse_minimum_clearance.clamp_min(
        torch.finfo(coarse_paths.dtype).eps
    )
    clearance_certificate = ratio < 1
    certified_open_winding_bound = torch.where(
        clearance_certificate,
        torch.asin(ratio.clamp(min=0, max=1)) / pi,
        torch.full_like(ratio, torch.inf),
    )
    return {
        "maximum_pair_winding_delta": winding_delta.amax(dim=-1),
        "mean_pair_winding_delta": winding_delta.mean(dim=-1),
        "trajectory_rms_delta": trajectory_rms,
        "endpoint_rms_delta": endpoint_rms,
        "maximum_relative_pair_deviation": maximum_relative_deviation,
        "coarse_minimum_pair_clearance": coarse_minimum_clearance,
        "clearance_homotopy_certificate": clearance_certificate,
        "certified_open_winding_bound_turns": certified_open_winding_bound,
    }


def frozen_path_increment_sensitivity(
    coarse_field: torch.Tensor,
    fine_field: torch.Tensor,
    coarse_paths: torch.Tensor,
    angle_offsets: torch.Tensor,
    *,
    chi: float,
    step_size: float,
    clearance_floor: float = 1e-6,
) -> dict[str, torch.Tensor]:
    """Measure fine-scale velocity perturbations along the coarse paths.

    This is a local sensitivity diagnostic.  It bounds the change in
    pair-angle velocity when both vector fields are evaluated on the same
    coarse path; it does not account for the subsequent divergence between
    coarse and fine trajectories and is not a topological certificate.
    """

    if coarse_field.shape != fine_field.shape:
        raise ValueError("coarse_field and fine_field must have equal shapes")
    if coarse_paths.ndim != 4 or coarse_paths.shape[-2:] != (3, 2):
        raise ValueError("coarse_paths must have shape [batch,time,3,2]")
    if coarse_field.shape[0] != coarse_paths.shape[0]:
        raise ValueError("field and path batch sizes must agree")
    if angle_offsets.shape != (3,):
        raise ValueError("angle_offsets must have shape [3]")
    if chi <= 0 or step_size <= 0 or clearance_floor <= 0:
        raise ValueError("chi, step_size, and clearance_floor must be positive")

    batch, time_count, _, _ = coarse_paths.shape
    flattened = coarse_paths.reshape(batch, time_count * 3, 2)
    coarse_values = sample_periodic_bilinear(
        coarse_field, flattened
    ).reshape(batch, time_count, 3)
    fine_values = sample_periodic_bilinear(
        fine_field, flattened
    ).reshape(batch, time_count, 3)
    offsets = angle_offsets.reshape(1, 1, 3)
    coarse_phase = coarse_values / chi + offsets
    fine_phase = fine_values / chi + offsets
    coarse_velocity = torch.stack(
        (torch.cos(coarse_phase), torch.sin(coarse_phase)), dim=-1
    )
    fine_velocity = torch.stack(
        (torch.cos(fine_phase), torch.sin(fine_phase)), dim=-1
    )
    velocity_increment = fine_velocity - coarse_velocity
    phase_increment = (fine_values - coarse_values) / chi

    angular_rate_bounds = []
    pair_clearances = []
    for first, second in PAIR_INDICES:
        relative_position = (
            coarse_paths[:, :, first] - coarse_paths[:, :, second]
        )
        clearance = torch.linalg.vector_norm(relative_position, dim=-1)
        relative_velocity_increment = (
            velocity_increment[:, :, first]
            - velocity_increment[:, :, second]
        )
        increment_norm = torch.linalg.vector_norm(
            relative_velocity_increment, dim=-1
        )
        angular_rate_bounds.append(
            increment_norm / clearance.clamp_min(clearance_floor)
        )
        pair_clearances.append(clearance)

    rate_bound = torch.stack(angular_rate_bounds, dim=-1)
    clearance = torch.stack(pair_clearances, dim=-1)
    maximum_rate = rate_bound.amax(dim=-1)
    return {
        "mean_absolute_phase_increment": phase_increment.abs().mean(
            dim=(1, 2)
        ),
        "maximum_absolute_phase_increment": phase_increment.abs().amax(
            dim=(1, 2)
        ),
        "mean_phase_increment_energy": phase_increment.square().mean(
            dim=(1, 2)
        ),
        "integrated_frozen_path_angular_rate_bound": (
            step_size * maximum_rate[:, :-1].sum(dim=1)
        ),
        "maximum_frozen_path_angular_rate_bound": maximum_rate.amax(dim=1),
        "mean_inverse_pair_clearance": clearance.clamp_min(
            clearance_floor
        ).reciprocal().mean(dim=(1, 2)),
    }
