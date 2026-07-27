"""Closed-form distortion bounds for standard T(3,n) torus embeddings."""

from __future__ import annotations

from math import pi, sin, sqrt


def _validate_n(n: int) -> None:
    if n < 4:
        raise ValueError("n must be at least four")
    if n % 3 == 0:
        raise ValueError("T(3,n) must be a knot")


def _validate_radii(major_radius: float, minor_radius: float) -> None:
    if minor_radius <= 0:
        raise ValueError("minor_radius must be positive")
    if major_radius <= minor_radius:
        raise ValueError("major_radius must exceed minor_radius")


def aspect_ratio(major_radius: float, minor_radius: float) -> float:
    """Return x=(R-r)/r, the scale-free inner-radius ratio."""

    _validate_radii(major_radius, minor_radius)
    return (major_radius - minor_radius) / minor_radius


def longitudinal_sector_bound(
    n: int, major_radius: float, minor_radius: float
) -> float:
    """Lower bound from one shortest major-angle sector."""

    _validate_n(n)
    x = aspect_ratio(major_radius, minor_radius)
    return pi * x / sin(3 * pi / n)


def inner_equator_bound(
    n: int, major_radius: float, minor_radius: float
) -> float:
    """Lower bound from one shortest arc between inner-equator points."""

    _validate_n(n)
    x = aspect_ratio(major_radius, minor_radius)
    return 2 * pi / (sqrt(3) * x)


def combined_standard_embedding_bound(
    n: int, major_radius: float, minor_radius: float
) -> float:
    """Return the stronger of the two explicit witness-pair bounds."""

    return max(
        longitudinal_sector_bound(n, major_radius, minor_radius),
        inner_equator_bound(n, major_radius, minor_radius),
    )


def balanced_aspect_ratio(n: int) -> float:
    """Aspect ratio at which the two closed-form bounds are equal."""

    _validate_n(n)
    return sqrt(2 * sin(3 * pi / n) / sqrt(3))


def uniform_standard_embedding_bound(n: int) -> float:
    """Uniform lower bound over every R>r>0 in the standard family."""

    _validate_n(n)
    return pi * sqrt(2 / (sqrt(3) * sin(3 * pi / n)))


def square_root_corollary_bound(n: int) -> float:
    """Simpler Omega(sqrt(n)) consequence of sin(x)<=x."""

    _validate_n(n)
    return sqrt(2 * pi * n / (3 * sqrt(3)))
