"""Exact scalar laws and generator identities for bridge windings.

The functions in this module keep three mechanisms separate:

* planar Brownian winding around a puncture (the Cotler/Edwards law);
* Brownian winding on the universal cover of a circle; and
* a Poisson phase-slip approximation for a deep periodic well.

Only the first two are exact diffusion laws here.  The Poisson model is
included to expose, rather than hide, the assumption behind a Skellam
phase-slip approximation.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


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


def _finite_float(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


def modified_bessel_i_integer(
    order: int,
    argument: float,
    *,
    tolerance: float = 1e-16,
    max_terms: int = 10000,
) -> float:
    """Evaluate ``I_order(argument)`` from its nonnegative integer series.

    This standard-library implementation is intended for bounded theorem
    fixtures, not as a replacement for a special-functions library.
    """
    if not isinstance(order, int):
        raise TypeError("order must be an integer")
    n = abs(order)
    x = _nonnegative_float(argument, "argument")
    tol = _positive_float(tolerance, "tolerance")
    if max_terms < 1:
        raise ValueError("max_terms must be positive")
    if x == 0.0:
        return 1.0 if n == 0 else 0.0

    term = (0.5 * x) ** n / math.factorial(n)
    total = term
    quarter_square = 0.25 * x * x
    for index in range(1, max_terms + 1):
        term *= quarter_square / (index * (index + n))
        total_next = total + term
        if term <= tol * max(1.0, total_next):
            return total_next
        total = total_next
    raise ArithmeticError("modified Bessel series did not converge")


def cotler_skellam_parameter(
    initial_radius: float,
    final_radius: float,
    horizon: float,
) -> float:
    """Return each Poisson parameter in the planar bridge winding law."""
    r0 = _positive_float(initial_radius, "initial_radius")
    r1 = _positive_float(final_radius, "final_radius")
    time = _positive_float(horizon, "horizon")
    return r0 * r1 / (2.0 * time)


def planar_bridge_winding_pmf(
    winding: int,
    initial_radius: float,
    final_radius: float,
    horizon: float,
) -> float:
    """Return the Cotler/Edwards fixed-winding probability.

    For coincident initial and final angles, the law is symmetric Skellam:

    ``P(N=k) = exp(-a) I_|k|(a)``, where ``a=r0*r1/T``.
    """
    if not isinstance(winding, int):
        raise TypeError("winding must be an integer")
    mu = cotler_skellam_parameter(
        initial_radius,
        final_radius,
        horizon,
    )
    argument = 2.0 * mu
    return math.exp(-argument) * modified_bessel_i_integer(
        abs(winding),
        argument,
    )


def planar_bridge_winding_mgf(
    tilt: float,
    initial_radius: float,
    final_radius: float,
    horizon: float,
) -> float:
    """Return ``E[exp(tilt*N)]`` for the planar bridge winding law."""
    s = _finite_float(tilt, "tilt")
    mu = cotler_skellam_parameter(
        initial_radius,
        final_radius,
        horizon,
    )
    return math.exp(2.0 * mu * (math.cosh(s) - 1.0))


def circle_bridge_log_sector_weight(
    winding: int,
    diffusion: float,
    horizon: float,
    drift: float = 0.0,
) -> float:
    """Return the unnormalized log weight of a circle bridge sector.

    The lifted process is

    ``Theta_T = Theta_0 + drift*T + sqrt(2*D) W_T``.

    Conditioning only on return modulo ``2*pi`` leaves sectors
    ``Theta_T-Theta_0=2*pi*winding`` with Gaussian image weights.
    """
    if not isinstance(winding, int):
        raise TypeError("winding must be an integer")
    noise = _positive_float(diffusion, "diffusion")
    time = _positive_float(horizon, "horizon")
    velocity = _finite_float(drift, "drift")
    displacement = 2.0 * math.pi * winding - velocity * time
    return -(displacement * displacement) / (4.0 * noise * time)


def _circle_bridge_log_normalizer(
    diffusion: float,
    horizon: float,
    drift: float,
    tolerance: float,
) -> float:
    noise = _positive_float(diffusion, "diffusion")
    time = _positive_float(horizon, "horizon")
    velocity = _finite_float(drift, "drift")
    tol = _positive_float(tolerance, "tolerance")
    center = int(round(velocity * time / (2.0 * math.pi)))
    peak = circle_bridge_log_sector_weight(center, noise, time, velocity)
    scaled_total = 1.0

    for radius in range(1, 100000):
        left = math.exp(
            circle_bridge_log_sector_weight(
                center - radius,
                noise,
                time,
                velocity,
            )
            - peak
        )
        right = math.exp(
            circle_bridge_log_sector_weight(
                center + radius,
                noise,
                time,
                velocity,
            )
            - peak
        )
        scaled_total += left + right
        if max(left, right) <= tol * scaled_total:
            return peak + math.log(scaled_total)
    raise ArithmeticError("circle bridge image sum did not converge")


def circle_bridge_winding_pmf(
    winding: int,
    diffusion: float,
    horizon: float,
    drift: float = 0.0,
    *,
    tolerance: float = 1e-16,
) -> float:
    """Return the normalized discrete-Gaussian circle bridge law."""
    log_weight = circle_bridge_log_sector_weight(
        winding,
        diffusion,
        horizon,
        drift,
    )
    log_normalizer = _circle_bridge_log_normalizer(
        diffusion,
        horizon,
        drift,
        tolerance,
    )
    return math.exp(log_weight - log_normalizer)


def circle_zero_drift_log_ratio(
    winding: int,
    diffusion: float,
    horizon: float,
) -> float:
    """Return ``log(P(N=m)/P(N=0))`` for a driftless circle bridge."""
    if not isinstance(winding, int):
        raise TypeError("winding must be an integer")
    noise = _positive_float(diffusion, "diffusion")
    time = _positive_float(horizon, "horizon")
    return -(math.pi**2) * winding * winding / (noise * time)


def poisson_slip_log_mgf(
    tilt: float,
    positive_rate: float,
    negative_rate: float,
    horizon: float,
) -> float:
    """Return the log MGF for independent positive/negative Poisson slips."""
    s = _finite_float(tilt, "tilt")
    rate_plus = _nonnegative_float(positive_rate, "positive_rate")
    rate_minus = _nonnegative_float(negative_rate, "negative_rate")
    time = _positive_float(horizon, "horizon")
    return time * (
        rate_plus * (math.exp(s) - 1.0)
        + rate_minus * (math.exp(-s) - 1.0)
    )


def cotler_effective_homogeneous_slip_rate(
    initial_radius: float,
    final_radius: float,
    horizon: float,
) -> float:
    """Return the rate needed to match one Cotler marginal at one horizon.

    A symmetric homogeneous Poisson-slip process has each Skellam parameter
    equal to ``rate*T``.  Cotler's parameter is ``r0*r1/(2T)``, so matching
    at one horizon requires ``rate=r0*r1/(2T^2)``.  The dependence on ``T``
    rules out one constant rate matching all fixed-endpoint horizons.
    """
    mu = cotler_skellam_parameter(
        initial_radius,
        final_radius,
        horizon,
    )
    time = _positive_float(horizon, "horizon")
    return mu / time


@dataclass(frozen=True)
class TwistedGeneratorCoefficients:
    """Coefficients of a scalar tilted diffusion generator."""

    second_derivative: float
    first_derivative: float
    zeroth_order: float
    gauge_rate: float


def twisted_periodic_generator_coefficients(
    diffusion: float,
    drift_value: float,
    winding_tilt: float,
    circumference: float = 2.0 * math.pi,
) -> TwistedGeneratorCoefficients:
    """Conjugate ``L=D d2+b d`` by the winding character.

    With ``q=winding_tilt/circumference``,

    ``exp(-q*x) L exp(q*x)``

    has coefficients ``D``, ``b+2Dq``, and ``Dq^2+bq``.  For a nonconstant
    periodic drift, ``drift_value`` is interpreted pointwise.
    """
    noise = _positive_float(diffusion, "diffusion")
    drift = _finite_float(drift_value, "drift_value")
    tilt = _finite_float(winding_tilt, "winding_tilt")
    period = _positive_float(circumference, "circumference")
    gauge = tilt / period
    return TwistedGeneratorCoefficients(
        second_derivative=noise,
        first_derivative=drift + 2.0 * noise * gauge,
        zeroth_order=noise * gauge * gauge + drift * gauge,
        gauge_rate=gauge,
    )
