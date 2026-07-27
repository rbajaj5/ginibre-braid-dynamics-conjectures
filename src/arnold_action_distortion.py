"""Action-diameter bounds for axis-adapted closed curves."""

from __future__ import annotations

from math import gcd, isfinite, pi


def _validate_positive(value: float, name: str) -> None:
    if not isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")


def _validate_standard_torus(
    meridional_winding: int,
    longitudinal_winding: int,
    major_radius: float,
    minor_radius: float,
) -> None:
    if meridional_winding == 0:
        raise ValueError("meridional_winding must be nonzero")
    if longitudinal_winding == 0:
        raise ValueError("longitudinal_winding must be nonzero")
    if gcd(abs(meridional_winding), abs(longitudinal_winding)) != 1:
        raise ValueError("winding numbers must be coprime")
    _validate_positive(minor_radius, "minor_radius")
    if major_radius <= minor_radius:
        raise ValueError("major_radius must exceed minor_radius")


def length_diameter_distortion_bound(length: float, diameter: float) -> float:
    """Bound distortion using an arclength-antipodal pair."""

    _validate_positive(length, "length")
    _validate_positive(diameter, "diameter")
    return length / (2 * diameter)


def axis_action_distortion_bound(axis_action: float, diameter: float) -> float:
    """Bound distortion when a unit-comass angular action is known."""

    _validate_positive(diameter, "diameter")
    if axis_action == 0:
        return 0.0
    if not isfinite(axis_action):
        raise ValueError("axis_action must be finite")
    return abs(axis_action) / (2 * diameter)


def standard_torus_axis_action(
    meridional_winding: int,
    longitudinal_winding: int,
    major_radius: float,
    minor_radius: float,
) -> float:
    """Return the signed integral of rho dtheta for a standard torus curve."""

    _validate_standard_torus(
        meridional_winding,
        longitudinal_winding,
        major_radius,
        minor_radius,
    )
    return 2 * pi * longitudinal_winding * major_radius


def standard_torus_diameter_upper_bound(
    major_radius: float, minor_radius: float
) -> float:
    """Return the containing-ball diameter bound 2(R+r)."""

    _validate_positive(minor_radius, "minor_radius")
    if major_radius <= minor_radius:
        raise ValueError("major_radius must exceed minor_radius")
    return 2 * (major_radius + minor_radius)


def standard_torus_action_distortion_bound(
    meridional_winding: int,
    longitudinal_winding: int,
    major_radius: float,
    minor_radius: float,
) -> float:
    """Return the action/diameter lower bound for standard T(p,q)."""

    action = standard_torus_axis_action(
        meridional_winding,
        longitudinal_winding,
        major_radius,
        minor_radius,
    )
    diameter = standard_torus_diameter_upper_bound(
        major_radius, minor_radius
    )
    return axis_action_distortion_bound(action, diameter)


def standard_torus_uniform_action_bound(longitudinal_winding: int) -> float:
    """Uniform consequence valid for every R>r>0."""

    if longitudinal_winding == 0:
        raise ValueError("longitudinal_winding must be nonzero")
    return pi * abs(longitudinal_winding) / 4
