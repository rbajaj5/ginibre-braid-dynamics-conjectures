"""Symbolic formulas and bounds for nonlinear bridge-winding perturbations.

The central object is a bridge path measure ``P0`` with integer winding
``N``.  A nonlinear path energy ``A`` defines

    dP_epsilon / dP0 = exp(-epsilon A) / E0[exp(-epsilon A)].

The functions below encode exact consequences that do not require a closed
form for the unperturbed winding law.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


def _finite_float(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


def _nonnegative_float(value: float, name: str) -> float:
    result = _finite_float(value, name)
    if result < 0.0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def _positive_float(value: float, name: str) -> float:
    result = _finite_float(value, name)
    if result <= 0.0:
        raise ValueError(f"{name} must be positive")
    return result


@dataclass(frozen=True)
class BoundedGibbsBounds:
    """Uniform consequences of a bounded Gibbs path reweighting."""

    log_likelihood_radius: float
    likelihood_ratio_lower: float
    likelihood_ratio_upper: float
    path_kl_upper: float
    winding_tv_upper: float
    log_pmf_linearization_remainder: float


def bounded_gibbs_bounds(
    epsilon: float,
    energy_oscillation: float,
) -> BoundedGibbsBounds:
    """Return exact uniform bounds for bounded nonlinear reweighting.

    If ``osc(A)=sup(A)-inf(A)=R``, then every winding sector obeys

    ``exp(-|epsilon|R) <= p_epsilon(k)/p_0(k)
                         <= exp(|epsilon|R)``.

    The path-space KL divergence is at most ``epsilon^2 R^2 / 8``.
    Data processing and Pinsker give winding total variation at most
    ``|epsilon|R/4``.  The first-order log-PMF remainder is at most
    ``epsilon^2 R^2/4``.
    """
    strength = abs(_finite_float(epsilon, "epsilon"))
    oscillation = _nonnegative_float(
        energy_oscillation,
        "energy_oscillation",
    )
    delta = strength * oscillation
    return BoundedGibbsBounds(
        log_likelihood_radius=delta,
        likelihood_ratio_lower=math.exp(-delta),
        likelihood_ratio_upper=math.exp(delta),
        path_kl_upper=delta * delta / 8.0,
        winding_tv_upper=min(1.0, delta / 4.0),
        log_pmf_linearization_remainder=delta * delta / 4.0,
    )


def first_order_sector_log_ratio(
    epsilon: float,
    conditional_energy_mean: float,
    unconditional_energy_mean: float,
) -> float:
    """Return the linear term in ``log(p_epsilon(k)/p_0(k))``."""
    strength = _finite_float(epsilon, "epsilon")
    conditional = _finite_float(
        conditional_energy_mean,
        "conditional_energy_mean",
    )
    unconditional = _finite_float(
        unconditional_energy_mean,
        "unconditional_energy_mean",
    )
    return -strength * (conditional - unconditional)


def cauchy_winding_cell_probability(
    winding: int,
    cauchy_scale: float,
) -> float:
    """Return a Cauchy process cell probability from Yor's representation.

    For ``C_u`` with density ``u/(pi*(u^2+x^2))``, this is

    ``P((2k-1)pi <= C_u <= (2k+1)pi)``.
    """
    if not isinstance(winding, int):
        raise TypeError("winding must be an integer")
    scale = _positive_float(cauchy_scale, "cauchy_scale")
    lower = (2 * winding - 1) * math.pi
    upper = (2 * winding + 1) * math.pi
    return (
        math.atan(upper / scale) - math.atan(lower / scale)
    ) / math.pi


def cauchy_winding_cell_tail_constant(cauchy_scale: float) -> float:
    """Return ``lim |k|^2 P(C_u in winding cell k)``."""
    scale = _positive_float(cauchy_scale, "cauchy_scale")
    return scale / (2.0 * math.pi * math.pi)


def quartic_ou_bridge_score_integrand(
    radius: float,
    mass: float,
    quartic_strength: float = 1.0,
) -> float:
    """Return the first-order Girsanov score density for quartic drift.

    Use the reference SDE in two dimensions

    ``dX = -mass*X dt + dB``

    and perturb it by ``-epsilon*kappa*|X|^2 X dt``.  For a bridge with
    fixed endpoints, the order-epsilon log-density contribution is

    ``kappa * integral(2|X|^2 - mass|X|^4) dt``.
    """
    radial = _nonnegative_float(radius, "radius")
    mean_reversion = _nonnegative_float(mass, "mass")
    kappa = _finite_float(quartic_strength, "quartic_strength")
    radius_squared = radial * radial
    return kappa * (
        2.0 * radius_squared
        - mean_reversion * radius_squared * radius_squared
    )


def quartic_ou_bridge_log_weight(
    epsilon: float,
    mass: float,
    quartic_strength: float,
    integral_radius_squared: float,
    integral_radius_fourth: float,
    integral_radius_sixth: float,
) -> float:
    """Return the exact Girsanov log weight up to bridge normalization.

    The formula assumes equal fixed endpoints, unit diffusion coefficient,
    and perturbing drift ``-epsilon*kappa*|X|^2 X``:

    ``epsilon*kappa*(2 I2 - mass I4)
      - epsilon^2*kappa^2*I6/2``.
    """
    strength = _finite_float(epsilon, "epsilon")
    mean_reversion = _nonnegative_float(mass, "mass")
    kappa = _finite_float(quartic_strength, "quartic_strength")
    i2 = _nonnegative_float(
        integral_radius_squared,
        "integral_radius_squared",
    )
    i4 = _nonnegative_float(
        integral_radius_fourth,
        "integral_radius_fourth",
    )
    i6 = _nonnegative_float(
        integral_radius_sixth,
        "integral_radius_sixth",
    )
    return (
        strength * kappa * (2.0 * i2 - mean_reversion * i4)
        - 0.5 * strength * strength * kappa * kappa * i6
    )
