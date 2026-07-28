"""Quantitative bounds used in polygonal distortion approximation.

The bounds isolate the elementary analytic part of the regularity argument:
uniform control of tangent directions gives uniform control of polygonal
position and intrinsic distance, while a positive far-pair chord bound makes
the distortion quotient stable away from the diagonal.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import math


@dataclass(frozen=True)
class PolygonalDistortionEnvelope:
    """Error terms for one polygonal interpolation scale."""

    length: float
    mesh: float
    tangent_modulus_at_mesh: float
    minimum_far_chord: float
    near_tangent_variation: float
    position_error: float
    chord_error: float
    intrinsic_error: float
    far_pair_ratio_error: float
    near_pair_ratio_upper_bound: float

    def as_dict(self) -> dict[str, float]:
        return asdict(self)


def far_pair_ratio_error_bound(
    *,
    maximum_intrinsic_distance: float,
    intrinsic_error: float,
    minimum_source_chord: float,
    chord_error: float,
) -> float:
    """Bound the change in ``intrinsic_distance / chord_distance``.

    If ``d <= D``, ``|d_h-d| <= a``, ``c >= c_0``, and
    ``|c_h-c| <= b < c_0``, then

    ``|d_h/c_h-d/c| <= a/(c_0-b) + D*b/(c_0*(c_0-b))``.
    """

    values = (
        maximum_intrinsic_distance,
        intrinsic_error,
        minimum_source_chord,
        chord_error,
    )
    if any(not math.isfinite(value) for value in values):
        raise ValueError("all inputs must be finite")
    if maximum_intrinsic_distance < 0 or intrinsic_error < 0:
        raise ValueError("intrinsic distances and errors must be nonnegative")
    if minimum_source_chord <= 0:
        raise ValueError("minimum_source_chord must be positive")
    if chord_error < 0 or chord_error >= minimum_source_chord:
        raise ValueError("chord_error must lie in [0, minimum_source_chord)")
    denominator = minimum_source_chord - chord_error
    return (
        intrinsic_error / denominator
        + maximum_intrinsic_distance
        * chord_error
        / (minimum_source_chord * denominator)
    )


def near_pair_ratio_upper_bound(tangent_variation: float) -> float:
    """Bound local distortion when all tangents stay in one unit-vector ball."""

    if not math.isfinite(tangent_variation):
        raise ValueError("tangent_variation must be finite")
    if tangent_variation < 0 or tangent_variation >= 1:
        raise ValueError("tangent_variation must lie in [0,1)")
    return 1.0 / (1.0 - tangent_variation)


def polygonal_distortion_envelope(
    *,
    length: float,
    mesh: float,
    tangent_modulus_at_mesh: float,
    minimum_far_chord: float,
    near_tangent_variation: float,
) -> PolygonalDistortionEnvelope:
    """Return the interpolation bounds used in the two-scale proof."""

    values = (
        length,
        mesh,
        tangent_modulus_at_mesh,
        minimum_far_chord,
        near_tangent_variation,
    )
    if any(not math.isfinite(value) for value in values):
        raise ValueError("all inputs must be finite")
    if length <= 0 or mesh <= 0:
        raise ValueError("length and mesh must be positive")
    if tangent_modulus_at_mesh < 0 or tangent_modulus_at_mesh >= 1:
        raise ValueError("mesh tangent modulus must lie in [0,1)")

    position_error = mesh * tangent_modulus_at_mesh
    chord_error = 2.0 * position_error
    intrinsic_error = 0.5 * length * tangent_modulus_at_mesh
    far_error = far_pair_ratio_error_bound(
        maximum_intrinsic_distance=0.5 * length,
        intrinsic_error=intrinsic_error,
        minimum_source_chord=minimum_far_chord,
        chord_error=chord_error,
    )
    near_bound = near_pair_ratio_upper_bound(near_tangent_variation)
    return PolygonalDistortionEnvelope(
        length=length,
        mesh=mesh,
        tangent_modulus_at_mesh=tangent_modulus_at_mesh,
        minimum_far_chord=minimum_far_chord,
        near_tangent_variation=near_tangent_variation,
        position_error=position_error,
        chord_error=chord_error,
        intrinsic_error=intrinsic_error,
        far_pair_ratio_error=far_error,
        near_pair_ratio_upper_bound=near_bound,
    )


def unit_circle_envelope(
    vertex_count: int,
    *,
    near_far_split: float = 0.15,
) -> PolygonalDistortionEnvelope:
    """Evaluate the analytic envelope for an inscribed unit-circle polygon."""

    if vertex_count < 3:
        raise ValueError("vertex_count must be at least three")
    if near_far_split <= 0 or near_far_split >= math.pi:
        raise ValueError("near_far_split must lie in (0, pi)")
    length = 2.0 * math.pi
    mesh = length / vertex_count
    tangent_modulus = 2.0 * math.sin(mesh / 2.0)
    minimum_far_chord = 2.0 * math.sin(near_far_split / 2.0)
    near_variation = 2.0 * math.sin(
        min(math.pi, near_far_split + 2.0 * mesh) / 2.0
    )
    return polygonal_distortion_envelope(
        length=length,
        mesh=mesh,
        tangent_modulus_at_mesh=tangent_modulus,
        minimum_far_chord=minimum_far_chord,
        near_tangent_variation=near_variation,
    )
