"""Linear-response stochastic resonance for finite Bohr spectra.

The reduced two-state response is

    m'(t) + 2 r(D) m(t) = 2 r(D) (epsilon / D) f(t),

with Kramers ansatz ``r(D)=r0 exp(-barrier/D)``.  This module evaluates the
exact mode transfer formulas.  It does not simulate an SPDE or infer a braid
law from the scalar two-state model.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Iterable


@dataclass(frozen=True)
class ForcingMode:
    """One real forcing mode ``amplitude*cos(frequency*t+phase)``."""

    amplitude: float
    frequency: float
    phase: float = 0.0

    def __post_init__(self) -> None:
        if not math.isfinite(self.amplitude):
            raise ValueError("mode amplitude must be finite")
        if not math.isfinite(self.frequency) or self.frequency <= 0:
            raise ValueError("mode frequency must be positive and finite")
        if not math.isfinite(self.phase):
            raise ValueError("mode phase must be finite")


def _validated_positive(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result) or result <= 0:
        raise ValueError(f"{name} must be positive and finite")
    return result


def validate_distinct_modes(
    modes: Iterable[ForcingMode],
) -> tuple[ForcingMode, ...]:
    """Materialize modes and reject duplicate frequencies."""

    values = tuple(modes)
    if not values:
        raise ValueError("at least one forcing mode is required")
    frequencies = [mode.frequency for mode in values]
    if len(set(frequencies)) != len(frequencies):
        raise ValueError("forcing frequencies must be distinct")
    return values


def kramers_rate(
    noise: float,
    *,
    prefactor: float,
    barrier: float,
) -> float:
    """Return ``r0*exp(-barrier/noise)``."""

    d = _validated_positive(noise, "noise")
    r0 = _validated_positive(prefactor, "prefactor")
    delta = _validated_positive(barrier, "barrier")
    return r0 * math.exp(-delta / d)


def mode_gain_and_lag(
    mode: ForcingMode,
    *,
    noise: float,
    forcing_scale: float,
    prefactor: float,
    barrier: float,
) -> tuple[float, float]:
    """Return output amplitude and phase lag for one forcing mode."""

    d = _validated_positive(noise, "noise")
    epsilon = float(forcing_scale)
    if not math.isfinite(epsilon):
        raise ValueError("forcing_scale must be finite")
    rate = kramers_rate(d, prefactor=prefactor, barrier=barrier)
    denominator = math.hypot(2.0 * rate, mode.frequency)
    output_amplitude = (
        mode.amplitude * (epsilon / d) * (2.0 * rate / denominator)
    )
    phase_lag = math.atan2(mode.frequency, 2.0 * rate)
    return output_amplitude, phase_lag


def response_value(
    time: float,
    modes: Iterable[ForcingMode],
    *,
    noise: float,
    forcing_scale: float,
    prefactor: float,
    barrier: float,
) -> float:
    """Evaluate the unique bounded linear response at ``time``."""

    values = validate_distinct_modes(modes)
    return sum(
        amplitude
        * math.cos(mode.frequency * time + mode.phase - phase_lag)
        for mode in values
        for amplitude, phase_lag in (
            mode_gain_and_lag(
                mode,
                noise=noise,
                forcing_scale=forcing_scale,
                prefactor=prefactor,
                barrier=barrier,
            ),
        )
    )


def response_derivative(
    time: float,
    modes: Iterable[ForcingMode],
    *,
    noise: float,
    forcing_scale: float,
    prefactor: float,
    barrier: float,
) -> float:
    """Evaluate the derivative of the bounded linear response."""

    values = validate_distinct_modes(modes)
    return sum(
        -mode.frequency
        * amplitude
        * math.sin(mode.frequency * time + mode.phase - phase_lag)
        for mode in values
        for amplitude, phase_lag in (
            mode_gain_and_lag(
                mode,
                noise=noise,
                forcing_scale=forcing_scale,
                prefactor=prefactor,
                barrier=barrier,
            ),
        )
    )


def forcing_value(time: float, modes: Iterable[ForcingMode]) -> float:
    """Evaluate the declared trigonometric-polynomial forcing."""

    values = validate_distinct_modes(modes)
    return sum(
        mode.amplitude * math.cos(mode.frequency * time + mode.phase)
        for mode in values
    )


def response_ode_residual(
    time: float,
    modes: Iterable[ForcingMode],
    *,
    noise: float,
    forcing_scale: float,
    prefactor: float,
    barrier: float,
) -> float:
    """Return the residual of the linearized two-state master equation."""

    values = validate_distinct_modes(modes)
    rate = kramers_rate(noise, prefactor=prefactor, barrier=barrier)
    return (
        response_derivative(
            time,
            values,
            noise=noise,
            forcing_scale=forcing_scale,
            prefactor=prefactor,
            barrier=barrier,
        )
        + 2.0
        * rate
        * response_value(
            time,
            values,
            noise=noise,
            forcing_scale=forcing_scale,
            prefactor=prefactor,
            barrier=barrier,
        )
        - 2.0
        * rate
        * (forcing_scale / noise)
        * forcing_value(time, values)
    )


def response_mean_square(
    modes: Iterable[ForcingMode],
    *,
    noise: float,
    forcing_scale: float,
    prefactor: float,
    barrier: float,
) -> float:
    """Return the Bohr mean-square response for distinct frequencies."""

    values = validate_distinct_modes(modes)
    return 0.5 * sum(
        mode_gain_and_lag(
            mode,
            noise=noise,
            forcing_scale=forcing_scale,
            prefactor=prefactor,
            barrier=barrier,
        )[0]
        ** 2
        for mode in values
    )


def input_mean_square(modes: Iterable[ForcingMode]) -> float:
    """Return the Bohr mean square of distinct positive-frequency modes."""

    values = validate_distinct_modes(modes)
    return 0.5 * sum(mode.amplitude**2 for mode in values)


def single_mode_critical_balance(
    noise: float,
    *,
    frequency: float,
    prefactor: float,
    barrier: float,
) -> float:
    """Return the strictly increasing critical-balance function.

    The unique response-power optimum is the zero of

        D * (4 r(D)^2 + omega^2) - barrier * omega^2.
    """

    d = _validated_positive(noise, "noise")
    omega = _validated_positive(frequency, "frequency")
    delta = _validated_positive(barrier, "barrier")
    rate = kramers_rate(d, prefactor=prefactor, barrier=delta)
    return d * (4.0 * rate * rate + omega * omega) - delta * omega * omega


def single_mode_log_power_derivative(
    noise: float,
    *,
    frequency: float,
    prefactor: float,
    barrier: float,
) -> float:
    """Return the logarithmic derivative of single-mode response power."""

    d = _validated_positive(noise, "noise")
    omega = _validated_positive(frequency, "frequency")
    delta = _validated_positive(barrier, "barrier")
    rate = kramers_rate(d, prefactor=prefactor, barrier=delta)
    denominator = d * d * (4.0 * rate * rate + omega * omega)
    return (
        2.0
        * (
            delta * omega * omega
            - d * (4.0 * rate * rate + omega * omega)
        )
        / denominator
    )


def single_mode_optimal_noise(
    *,
    frequency: float,
    prefactor: float,
    barrier: float,
    tolerance: float = 1e-13,
) -> float:
    """Solve the unique single-mode optimum by a certified monotone bracket."""

    omega = _validated_positive(frequency, "frequency")
    r0 = _validated_positive(prefactor, "prefactor")
    delta = _validated_positive(barrier, "barrier")
    tol = _validated_positive(tolerance, "tolerance")
    lower = max(delta * 1e-15, 1e-300)
    upper = delta
    if single_mode_critical_balance(
        lower,
        frequency=omega,
        prefactor=r0,
        barrier=delta,
    ) >= 0:
        raise ArithmeticError("failed to establish lower optimum bracket")
    if single_mode_critical_balance(
        upper,
        frequency=omega,
        prefactor=r0,
        barrier=delta,
    ) <= 0:
        raise ArithmeticError("failed to establish upper optimum bracket")
    while upper - lower > tol * max(1.0, delta):
        middle = 0.5 * (lower + upper)
        if single_mode_critical_balance(
            middle,
            frequency=omega,
            prefactor=r0,
            barrier=delta,
        ) < 0:
            lower = middle
        else:
            upper = middle
    return 0.5 * (lower + upper)
