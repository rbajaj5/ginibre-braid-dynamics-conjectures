"""Exact one-dimensional HJB shock and distributional residual fixture."""

from __future__ import annotations


def value_function(time: float, position: float) -> float:
    """Viscosity solution of V_t + (V_x)^2/2 = 0 for V(0,x)=-|x|."""

    if time < 0.0:
        raise ValueError("time must be nonnegative")
    return -abs(position) - 0.5 * time


def classical_gradient(position: float) -> float:
    """Return V_x away from the shock; reject the nondifferentiable point."""

    if position < 0.0:
        return 1.0
    if position > 0.0:
        return -1.0
    raise ValueError("the classical gradient is undefined at the shock")


def classical_hjb_residual(position: float) -> float:
    gradient = classical_gradient(position)
    return -0.5 + 0.5 * gradient * gradient


def burgers_flux(value: float) -> float:
    return 0.5 * value * value


def rankine_hugoniot_speed(left_state: float, right_state: float) -> float:
    if left_state == right_state:
        raise ValueError("shock states must be distinct")
    return (
        burgers_flux(left_state) - burgers_flux(right_state)
    ) / (left_state - right_state)


def is_lax_entropy_shock(left_state: float, right_state: float) -> bool:
    speed = rankine_hugoniot_speed(left_state, right_state)
    return left_state > speed > right_state


def distributional_flux_jump(
    left_state: float,
    right_state: float,
) -> float:
    """Coefficient of the Dirac mass in d_x f(u) at a stationary jump."""

    return burgers_flux(right_state) - burgers_flux(left_state)
