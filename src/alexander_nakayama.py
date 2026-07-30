"""Finite-field fixtures for Alexander-module Nakayama support.

Polynomials use low-to-high coefficient order. Laurent polynomials may first
be shifted by a power of ``t`` because that power is a unit in the Alexander
ring.
"""

from __future__ import annotations

from itertools import product
from typing import Iterable, Sequence

from src.braid_padic_sofic import require_prime


Polynomial = tuple[int, ...]


def _trim(coefficients: Sequence[int], *, prime: int | None = None) -> Polynomial:
    values = [int(value) for value in coefficients]
    if prime is not None:
        values = [value % prime for value in values]
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values or [0])


def polynomial_value_mod_prime(
    coefficients: Sequence[int],
    value: int,
    *,
    prime: int,
) -> int:
    """Evaluate a polynomial over ``F_p`` by Horner's rule."""

    p = require_prime(prime)
    result = 0
    for coefficient in reversed(_trim(coefficients, prime=p)):
        result = (result * int(value) + coefficient) % p
    return result


def polynomial_divmod_mod_prime(
    dividend: Sequence[int],
    divisor: Sequence[int],
    *,
    prime: int,
) -> tuple[Polynomial, Polynomial]:
    """Return quotient and remainder in ``F_p[t]``."""

    p = require_prime(prime)
    numerator = list(_trim(dividend, prime=p))
    denominator = _trim(divisor, prime=p)
    if denominator == (0,):
        raise ZeroDivisionError("polynomial divisor must be nonzero")
    if len(numerator) < len(denominator):
        return (0,), tuple(numerator)

    quotient = [0] * (len(numerator) - len(denominator) + 1)
    inverse_lead = pow(denominator[-1], -1, p)
    while len(numerator) >= len(denominator) and numerator != [0]:
        shift = len(numerator) - len(denominator)
        factor = numerator[-1] * inverse_lead % p
        quotient[shift] = factor
        for index, coefficient in enumerate(denominator):
            numerator[index + shift] = (
                numerator[index + shift] - factor * coefficient
            ) % p
        numerator = list(_trim(numerator, prime=p))
    return _trim(quotient, prime=p), _trim(numerator, prime=p)


def polynomial_divisible_mod_prime(
    dividend: Sequence[int],
    divisor: Sequence[int],
    *,
    prime: int,
) -> bool:
    """Return whether ``divisor`` divides ``dividend`` in ``F_p[t]``."""

    _, remainder = polynomial_divmod_mod_prime(
        dividend,
        divisor,
        prime=prime,
    )
    return remainder == (0,)


def is_irreducible_mod_prime(
    coefficients: Sequence[int],
    *,
    prime: int,
) -> bool:
    """Brute-force irreducibility for the small fixture polynomials."""

    p = require_prime(prime)
    polynomial = _trim(coefficients, prime=p)
    degree = len(polynomial) - 1
    if degree < 1 or polynomial[-1] == 0:
        return False
    inverse_lead = pow(polynomial[-1], -1, p)
    monic = tuple(coefficient * inverse_lead % p for coefficient in polynomial)
    for divisor_degree in range(1, degree // 2 + 1):
        for lower in product(range(p), repeat=divisor_degree):
            divisor = tuple(lower) + (1,)
            if polynomial_divisible_mod_prime(monic, divisor, prime=p):
                return False
    return True


def augmentation_is_unit(
    alexander_polynomial: Sequence[int],
    *,
    prime: int,
) -> bool:
    """Return whether ``Delta(1)`` is nonzero modulo ``p``."""

    return polynomial_value_mod_prime(
        alexander_polynomial,
        1,
        prime=prime,
    ) != 0


def nakayama_local_support(
    alexander_polynomial: Sequence[int],
    residue_polynomial: Sequence[int],
    *,
    prime: int,
) -> bool:
    """Detect support at ``(p,f)`` from a square Alexander presentation.

    The caller supplies an irreducible ``f`` with nonzero constant term, so
    ``F_p[t]/(f)`` is a residue field compatible with Laurent inversion.
    """

    p = require_prime(prime)
    residue = _trim(residue_polynomial, prime=p)
    if not is_irreducible_mod_prime(residue, prime=p):
        raise ValueError("residue polynomial must be irreducible modulo prime")
    if residue[0] == 0:
        raise ValueError("residue polynomial must not be associated to t")
    return polynomial_divisible_mod_prime(
        alexander_polynomial,
        residue,
        prime=p,
    )


def cyclic_residue_dimension(
    alexander_polynomial: Sequence[int],
    residue_polynomial: Sequence[int],
    *,
    prime: int,
) -> int:
    """Return the first Nakayama-fiber dimension for ``Lambda/(Delta)``."""

    return int(
        nakayama_local_support(
            alexander_polynomial,
            residue_polynomial,
            prime=prime,
        )
    )


def connected_sum_cyclic_residue_dimension(
    factor_polynomials: Iterable[Sequence[int]],
    residue_polynomial: Sequence[int],
    *,
    prime: int,
) -> int:
    """Add cyclic residue dimensions across a declared connected sum."""

    return sum(
        cyclic_residue_dimension(
            polynomial,
            residue_polynomial,
            prime=prime,
        )
        for polynomial in factor_polynomials
    )
