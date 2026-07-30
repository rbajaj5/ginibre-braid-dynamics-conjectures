"""GPU helpers for topology-preserving sampled-distortion searches."""

from __future__ import annotations

from math import gcd, pi

import torch


def validate_torus_parameters(
    meridional_winding: int,
    longitudinal_winding: int,
    major_radius: float,
    minor_radius: float,
) -> None:
    if meridional_winding == 0 or longitudinal_winding == 0:
        raise ValueError("winding numbers must be nonzero")
    if gcd(abs(meridional_winding), abs(longitudinal_winding)) != 1:
        raise ValueError("winding numbers must be coprime")
    if minor_radius <= 0 or major_radius <= minor_radius:
        raise ValueError("radii must satisfy major_radius > minor_radius > 0")


def standard_torus_points(
    meridional_winding: int,
    longitudinal_winding: int,
    major_radius: float,
    minor_radius: float,
    samples: int,
    *,
    device: torch.device,
    dtype: torch.dtype,
) -> torch.Tensor:
    """Sample one standard torus knot at equally spaced parameters."""

    validate_torus_parameters(
        meridional_winding,
        longitudinal_winding,
        major_radius,
        minor_radius,
    )
    if samples < 16:
        raise ValueError("samples must be at least 16")
    t = torch.arange(samples, device=device, dtype=dtype)
    t = t * (2 * pi / samples)
    rho = major_radius + minor_radius * torch.cos(
        meridional_winding * t
    )
    return torch.stack(
        (
            rho * torch.cos(longitudinal_winding * t),
            rho * torch.sin(longitudinal_winding * t),
            minor_radius * torch.sin(meridional_winding * t),
        ),
        dim=-1,
    )


def standard_torus_points_from_gap(
    meridional_winding: int,
    longitudinal_winding: int,
    major_minor_gap: torch.Tensor,
    samples: int,
) -> torch.Tensor:
    """Sample a batch with minor radius one and learned positive gaps."""

    if meridional_winding == 0 or longitudinal_winding == 0:
        raise ValueError("winding numbers must be nonzero")
    if gcd(abs(meridional_winding), abs(longitudinal_winding)) != 1:
        raise ValueError("winding numbers must be coprime")
    if samples < 16:
        raise ValueError("samples must be at least 16")
    if major_minor_gap.ndim != 1:
        raise ValueError("major_minor_gap must have shape [batch]")
    if not bool(torch.all(major_minor_gap > 0).item()):
        raise ValueError("major_minor_gap must be positive")

    t = torch.arange(
        samples,
        device=major_minor_gap.device,
        dtype=major_minor_gap.dtype,
    )
    t = t * (2 * pi / samples)
    minor_phase = meridional_winding * t
    major_phase = longitudinal_winding * t
    major_radius = 1 + major_minor_gap[:, None]
    rho = major_radius + torch.cos(minor_phase)[None, :]
    return torch.stack(
        (
            rho * torch.cos(major_phase)[None, :],
            rho * torch.sin(major_phase)[None, :],
            torch.sin(minor_phase).expand(major_minor_gap.shape[0], -1),
        ),
        dim=-1,
    )


def apply_ambient_diffeomorphism(
    points: torch.Tensor,
    log_scales: torch.Tensor,
    shear_parameters: torch.Tensor,
    *,
    coordinate_scale: float,
) -> torch.Tensor:
    """Apply positive diagonal scaling and triangular ambient shears.

    Shapes:
      points: [batch, samples, 3]
      log_scales: [batch, 3]
      shear_parameters: [batch, layers, 9]

    Each three-parameter block defines one shear in x, y, or z. A shear
    changes one coordinate by a smooth function of the other two, so it is
    a global diffeomorphism with an explicit reverse shear. Their composition
    is therefore ambient-isotopic to the identity.
    """

    if points.ndim != 3 or points.shape[-1] != 3:
        raise ValueError("points must have shape [batch, samples, 3]")
    batch = points.shape[0]
    if log_scales.shape != (batch, 3):
        raise ValueError("log_scales must have shape [batch, 3]")
    if (
        shear_parameters.ndim != 3
        or shear_parameters.shape[0] != batch
        or shear_parameters.shape[2] != 9
    ):
        raise ValueError(
            "shear_parameters must have shape [batch, layers, 9]"
        )
    if coordinate_scale <= 0:
        raise ValueError("coordinate_scale must be positive")

    centered_logs = log_scales - log_scales.mean(dim=-1, keepdim=True)
    transformed = points * torch.exp(centered_logs).unsqueeze(1)
    scale = torch.as_tensor(
        coordinate_scale,
        device=points.device,
        dtype=points.dtype,
    )

    for layer in range(shear_parameters.shape[1]):
        params = shear_parameters[:, layer, :]
        x, y, z = transformed.unbind(dim=-1)

        ty = torch.tanh(y / scale)
        tz = torch.tanh(z / scale)
        x = x + scale * (
            params[:, 0, None] * ty
            + params[:, 1, None] * tz
            + params[:, 2, None] * ty * tz
        )

        tx = torch.tanh(x / scale)
        y = y + scale * (
            params[:, 3, None] * tx
            + params[:, 4, None] * tz
            + params[:, 5, None] * tx * tz
        )

        ty = torch.tanh(y / scale)
        z = z + scale * (
            params[:, 6, None] * tx
            + params[:, 7, None] * ty
            + params[:, 8, None] * tx * ty
        )
        transformed = torch.stack((x, y, z), dim=-1)
    return transformed


def arclength_coordinates(points: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """Return vertex arclength coordinates and total polygonal length."""

    edges = torch.roll(points, shifts=-1, dims=1) - points
    edge_lengths = torch.linalg.vector_norm(edges, dim=-1)
    zeros = torch.zeros(
        (points.shape[0], 1),
        device=points.device,
        dtype=points.dtype,
    )
    coordinates = torch.cat(
        (zeros, torch.cumsum(edge_lengths[:, :-1], dim=1)),
        dim=1,
    )
    return coordinates, edge_lengths.sum(dim=1)


def sampled_distortion(
    points: torch.Tensor,
    *,
    pair_chunk: int = 64,
    softmax_beta: float | None = None,
) -> tuple[torch.Tensor, torch.Tensor | None]:
    """Return vertex-pair distortion and an optional smooth maximum.

    The exact output is the maximum over sampled vertices, not over every
    pair of points on the continuous or polygonal curve.
    """

    if pair_chunk < 1:
        raise ValueError("pair_chunk must be positive")
    coordinates, total_length = arclength_coordinates(points)
    batch, samples, _ = points.shape
    all_indices = torch.arange(samples, device=points.device)
    exact = torch.zeros(batch, device=points.device, dtype=points.dtype)
    logsumexp_total: torch.Tensor | None = None

    for start in range(0, samples, pair_chunk):
        stop = min(samples, start + pair_chunk)
        chord = torch.cdist(points[:, start:stop, :], points)
        arc_delta = torch.abs(
            coordinates[:, start:stop, None] - coordinates[:, None, :]
        )
        intrinsic = torch.minimum(
            arc_delta,
            total_length[:, None, None] - arc_delta,
        )
        row_indices = all_indices[start:stop]
        diagonal = row_indices[:, None] == all_indices[None, :]
        valid = ~diagonal
        ratio = intrinsic / chord.clamp_min(
            torch.finfo(points.dtype).eps
        )
        ratio = ratio.masked_fill(~valid.unsqueeze(0), 0)
        exact = torch.maximum(
            exact, ratio.detach().amax(dim=(1, 2))
        )

        if softmax_beta is not None:
            if softmax_beta <= 0:
                raise ValueError("softmax_beta must be positive")
            smooth_values = (softmax_beta * ratio).masked_fill(
                ~valid.unsqueeze(0),
                -torch.inf,
            )
            chunk_lse = torch.logsumexp(
                smooth_values.flatten(start_dim=1), dim=1
            )
            if logsumexp_total is None:
                logsumexp_total = chunk_lse
            else:
                logsumexp_total = torch.logaddexp(
                    logsumexp_total, chunk_lse
                )

    smooth = (
        None
        if logsumexp_total is None
        else logsumexp_total / softmax_beta
    )
    return exact, smooth


def curve_diagnostics(
    points: torch.Tensor,
    *,
    nonlocal_separation: int = 4,
) -> dict[str, torch.Tensor]:
    """Compute dense geometric diagnostics for a batch of sampled curves."""

    coordinates, total_length = arclength_coordinates(points)
    del coordinates
    diameter = torch.cdist(points, points).amax(dim=(1, 2))

    next_points = torch.roll(points, shifts=-1, dims=1)
    x0, y0 = points[..., 0], points[..., 1]
    x1, y1 = next_points[..., 0], next_points[..., 1]
    angle_increment = torch.atan2(
        x0 * y1 - y0 * x1,
        x0 * x1 + y0 * y1,
    )
    rho0 = torch.sqrt(x0.square() + y0.square())
    rho1 = torch.sqrt(x1.square() + y1.square())
    sampled_action = (
        0.5 * (rho0 + rho1) * angle_increment
    ).sum(dim=1)
    sampled_winding = angle_increment.sum(dim=1) / (2 * pi)
    min_axis_radius = rho0.amin(dim=1)
    action_bound = sampled_action.abs() / (2 * diameter)

    batch, samples, _ = points.shape
    all_indices = torch.arange(samples, device=points.device)
    index_delta = torch.abs(
        all_indices[:, None] - all_indices[None, :]
    )
    circular_delta = torch.minimum(index_delta, samples - index_delta)
    nonlocal_mask = circular_delta >= nonlocal_separation
    pair_distance = torch.cdist(points, points)
    pair_distance = pair_distance.masked_fill(
        ~nonlocal_mask.unsqueeze(0), torch.inf
    )
    min_nonlocal_chord = pair_distance.amin(dim=(1, 2))

    return {
        "total_length": total_length,
        "diameter": diameter,
        "sampled_axis_action": sampled_action,
        "sampled_axis_winding": sampled_winding,
        "sampled_action_bound": action_bound,
        "min_axis_radius": min_axis_radius,
        "min_nonlocal_chord": min_nonlocal_chord,
    }
