"""Exact helpers for nonlinear moving-well and clock-braid models."""

from __future__ import annotations

import cmath
import math
from collections.abc import Sequence
from fractions import Fraction

from src.braid_stats import artin_word_point_path, validate_word

PointPath = tuple[tuple[complex, ...], ...]
RationalInput = int | Fraction


def _positive_float(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result) or result <= 0.0:
        raise ValueError(f"{name} must be finite and positive")
    return result


def _nonnegative_float(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result) or result < 0.0:
        raise ValueError(f"{name} must be finite and nonnegative")
    return result


def quartic_well_potential(
    displacement: complex,
    linear_strength: float,
    quartic_strength: float,
) -> float:
    """Return ``a|y|^2/2 + b|y|^4/4`` for ``a>0`` and ``b>=0``."""
    a = _positive_float(linear_strength, "linear_strength")
    b = _nonnegative_float(quartic_strength, "quartic_strength")
    radius_squared = abs(displacement) ** 2
    return 0.5 * a * radius_squared + 0.25 * b * radius_squared**2


def quartic_well_gradient(
    displacement: complex,
    linear_strength: float,
    quartic_strength: float,
) -> complex:
    """Return the planar gradient of the radial quartic well."""
    a = _positive_float(linear_strength, "linear_strength")
    b = _nonnegative_float(quartic_strength, "quartic_strength")
    return (a + b * abs(displacement) ** 2) * displacement


def feedforward_lab_drift(
    displacement: complex,
    center_velocity: complex,
    linear_strength: float,
    quartic_strength: float,
) -> complex:
    """Return the lab-frame drift for an exactly transported moving well."""
    return center_velocity - quartic_well_gradient(
        displacement,
        linear_strength,
        quartic_strength,
    )


def feedforward_comoving_drift(
    displacement: complex,
    center_velocity: complex,
    linear_strength: float,
    quartic_strength: float,
) -> complex:
    """Subtract center motion and return the autonomous co-moving drift."""
    return feedforward_lab_drift(
        displacement,
        center_velocity,
        linear_strength,
        quartic_strength,
    ) - center_velocity


def passive_comoving_drift(
    displacement: complex,
    center_velocity: complex,
    linear_strength: float,
    quartic_strength: float,
) -> complex:
    """Return the co-moving drift when the center velocity is not fed forward."""
    return (
        -quartic_well_gradient(
            displacement,
            linear_strength,
            quartic_strength,
        )
        - center_velocity
    )


def quartic_deterministic_radius_bound(
    initial_radius: float,
    linear_strength: float,
    time: float,
) -> float:
    """Bound deterministic gradient-flow tracking error by ``r0 exp(-at)``."""
    radius = _nonnegative_float(initial_radius, "initial_radius")
    a = _positive_float(linear_strength, "linear_strength")
    elapsed = _nonnegative_float(time, "time")
    return radius * math.exp(-a * elapsed)


def quartic_mean_square_upper_bound(
    initial_squared_radius: float,
    linear_strength: float,
    diffusion: float,
    time: float,
    dimension: int = 2,
) -> float:
    """Return the strong-convexity second-moment bound for Langevin motion.

    The diffusion convention is ``dY=-grad(V)dt+sqrt(2D)dW``.
    """
    initial = _nonnegative_float(
        initial_squared_radius,
        "initial_squared_radius",
    )
    a = _positive_float(linear_strength, "linear_strength")
    noise = _nonnegative_float(diffusion, "diffusion")
    elapsed = _nonnegative_float(time, "time")
    if dimension < 1:
        raise ValueError("dimension must be positive")
    decay = math.exp(-2.0 * a * elapsed)
    equilibrium_bound = dimension * noise / a
    return decay * initial + (1.0 - decay) * equilibrium_bound


def quartic_stationary_normalization(
    linear_strength: float,
    quartic_strength: float,
    diffusion: float,
) -> float:
    """Return the planar normalizer of ``exp(-V/D)``.

    For ``b>0`` the closed form is

    ``pi^(3/2) sqrt(D/b) exp(a^2/(4bD)) erfc(a/(2sqrt(bD)))``.
    """
    a = _positive_float(linear_strength, "linear_strength")
    b = _nonnegative_float(quartic_strength, "quartic_strength")
    noise = _positive_float(diffusion, "diffusion")
    if b == 0.0:
        return 2.0 * math.pi * noise / a
    exponent = a * a / (4.0 * b * noise)
    argument = a / (2.0 * math.sqrt(b * noise))
    return (
        math.pi ** 1.5
        * math.sqrt(noise / b)
        * math.exp(exponent)
        * math.erfc(argument)
    )


def quartic_stationary_density(
    displacement: complex,
    linear_strength: float,
    quartic_strength: float,
    diffusion: float,
) -> float:
    """Evaluate the normalized Gibbs density of the co-moving diffusion."""
    noise = _positive_float(diffusion, "diffusion")
    normalizer = quartic_stationary_normalization(
        linear_strength,
        quartic_strength,
        noise,
    )
    potential = quartic_well_potential(
        displacement,
        linear_strength,
        quartic_strength,
    )
    return math.exp(-potential / noise) / normalizer


def regular_polygon_clock_path(
    n_agents: int,
    radius: float,
    turns: int,
    sample_count: int,
    phase_offset: float = 0.173,
) -> PointPath:
    """Return labelled regular-polygon wells rotated through integer turns."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    orbit_radius = _positive_float(radius, "radius")
    if not isinstance(turns, int):
        raise TypeError("turns must be an integer")
    if sample_count < 2:
        raise ValueError("sample_count must be at least two")
    if not math.isfinite(phase_offset):
        raise ValueError("phase_offset must be finite")

    path = [
        tuple(
            orbit_radius
            * cmath.exp(
                1j
                * (
                    phase_offset
                    + 2.0 * math.pi * turns * sample / (sample_count - 1)
                    + 2.0 * math.pi * agent / n_agents
                )
            )
            for agent in range(n_agents)
        )
        for sample in range(sample_count)
    ]
    # Integer turns close exactly; copying avoids scale-dependent roundoff in
    # downstream discriminant closure checks.
    path[-1] = path[0]
    return tuple(path)


def moving_well_reference_path_b3(
    word: Sequence[int],
    steps_per_letter: int = 16,
) -> PointPath:
    """Compile a signed B3 word into moving nonlinear-well centers."""
    validate_word(word)
    return artin_word_point_path(
        word,
        n_strands=3,
        steps_per_letter=steps_per_letter,
    )


def clock_minimum_clearance(n_agents: int, radius: float) -> float:
    """Return the minimum chord distance of a regular ``n_agents``-gon."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    orbit_radius = _positive_float(radius, "radius")
    return 2.0 * orbit_radius * math.sin(math.pi / n_agents)


def clock_pair_winding_vector(
    n_agents: int,
    turns: int,
) -> tuple[int, ...]:
    """Return the labelled pair-winding vector of a rigid clock rotation."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    if not isinstance(turns, int):
        raise TypeError("turns must be an integer")
    return (turns,) * (n_agents * (n_agents - 1) // 2)


def clock_discriminant_winding(n_agents: int, turns: int) -> int:
    """Return the discriminant winding of a rigid clock rotation."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    if not isinstance(turns, int):
        raise TypeError("turns must be an integer")
    return n_agents * (n_agents - 1) * turns


def clock_full_twist_word_b3(turns: int) -> tuple[int, ...]:
    """Return a canonical B3 word for ``turns`` central full twists."""
    if not isinstance(turns, int):
        raise TypeError("turns must be an integer")
    if turns >= 0:
        return (1, 2) * (3 * turns)
    return (-2, -1) * (3 * abs(turns))


def clock_energy_pi_squared_coefficient(
    n_agents: int,
    radius: RationalInput,
    turns: int,
    horizon: RationalInput,
) -> Fraction:
    """Return the minimum coefficient of ``pi^2`` for rigid clock rotation."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    if not isinstance(turns, int):
        raise TypeError("turns must be an integer")
    orbit_radius = Fraction(radius)
    total_horizon = Fraction(horizon)
    if orbit_radius <= 0:
        raise ValueError("radius must be positive")
    if total_horizon <= 0:
        raise ValueError("horizon must be positive")
    return (
        2
        * n_agents
        * orbit_radius
        * orbit_radius
        * turns
        * turns
        / total_horizon
    )


def splay_hessian_matrix(
    n_agents: int,
    coupling: RationalInput,
) -> tuple[tuple[Fraction, ...], ...]:
    """Return ``K(nI-J)``, the Hessian at a complete-graph splay state."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    strength = Fraction(coupling)
    if strength <= 0:
        raise ValueError("coupling must be positive")
    return tuple(
        tuple(
            strength * (n_agents - 1) if row == column else -strength
            for column in range(n_agents)
        )
        for row in range(n_agents)
    )


def splay_relative_linear_rate(
    n_agents: int,
    coupling: RationalInput,
) -> Fraction:
    """Return the repeated nonzero Hessian eigenvalue ``nK``."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    strength = Fraction(coupling)
    if strength <= 0:
        raise ValueError("coupling must be positive")
    return n_agents * strength


def splay_clearance_lower_bound(
    n_agents: int,
    radius: float,
    maximum_phase_error: float,
) -> float:
    """Bound clearance when every phase stays near its regular-polygon offset."""
    if n_agents < 2:
        raise ValueError("n_agents must be at least two")
    orbit_radius = _positive_float(radius, "radius")
    error = _nonnegative_float(maximum_phase_error, "maximum_phase_error")
    if error >= math.pi / n_agents:
        raise ValueError("maximum_phase_error must be less than pi/n_agents")
    return 2.0 * orbit_radius * math.sin(math.pi / n_agents - error)


def apply_matrix(
    matrix: Sequence[Sequence[Fraction]],
    vector: Sequence[Fraction],
) -> tuple[Fraction, ...]:
    """Multiply a rational matrix and vector for exact fixture checks."""
    if not matrix or any(len(row) != len(matrix) for row in matrix):
        raise ValueError("matrix must be nonempty and square")
    if len(vector) != len(matrix):
        raise ValueError("matrix and vector dimensions must agree")
    return tuple(
        sum(
            (entry * coordinate for entry, coordinate in zip(row, vector)),
            Fraction(),
        )
        for row in matrix
    )
