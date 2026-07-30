"""Exact certificates for the Alexander augmentation disc."""

from __future__ import annotations

from fractions import Fraction
from math import comb
from typing import Mapping


LaurentPolynomial = Mapping[int, int]


def _validate_prime(prime: int) -> None:
    if prime < 2:
        raise ValueError("prime must be at least two")
    for divisor in range(2, int(prime**0.5) + 1):
        if prime % divisor == 0:
            raise ValueError("prime must be prime")


def p_adic_absolute_integer(value: int, prime: int) -> Fraction:
    """Return the exact p-adic absolute value of an integer."""

    _validate_prime(prime)
    value = int(value)
    if value == 0:
        return Fraction(0)
    valuation = 0
    magnitude = abs(value)
    while magnitude % prime == 0:
        magnitude //= prime
        valuation += 1
    return Fraction(1, prime**valuation)


def shifted_coefficients_at_one(
    coefficients: LaurentPolynomial,
) -> tuple[int, ...]:
    """Expand a Laurent polynomial at t=1 after clearing negative powers.

    If ``m=-min exponent`` when needed, this returns the coefficients of
    ``t^m Delta(t)`` after substituting ``t=1+u``.
    """

    cleaned = {int(exponent): int(value) for exponent, value in coefficients.items()}
    cleaned = {exponent: value for exponent, value in cleaned.items() if value}
    if not cleaned:
        raise ValueError("polynomial must be nonzero")
    shift = max(0, -min(cleaned))
    polynomial = {
        exponent + shift: value for exponent, value in cleaned.items()
    }
    degree = max(polynomial)
    shifted = [0] * (degree + 1)
    for exponent, value in polynomial.items():
        for order in range(exponent + 1):
            shifted[order] += value * comb(exponent, order)
    while len(shifted) > 1 and shifted[-1] == 0:
        shifted.pop()
    return tuple(shifted)


def augmentation_disc_gauss_norm(
    coefficients: LaurentPolynomial,
    *,
    prime: int,
    radius: Fraction,
) -> Fraction:
    """Return the Gauss norm of the cleared expansion on radius ``r<1``."""

    _validate_prime(prime)
    radius = Fraction(radius)
    if radius < 0 or radius >= 1:
        raise ValueError("radius must lie in [0,1)")
    shifted = shifted_coefficients_at_one(coefficients)
    return max(
        p_adic_absolute_integer(value, prime) * radius**order
        for order, value in enumerate(shifted)
    )


def augmentation_disc_unit_certificate(
    coefficients: LaurentPolynomial,
    *,
    prime: int,
    radius: Fraction,
) -> dict[str, object]:
    """Certify the standard Alexander unit argument on an open p-adic disc."""

    shifted = shifted_coefficients_at_one(coefficients)
    augmentation = shifted[0]
    knot_normalized = abs(augmentation) == 1
    gauss_norm = augmentation_disc_gauss_norm(
        coefficients,
        prime=prime,
        radius=radius,
    )
    return {
        "prime": prime,
        "radius": str(Fraction(radius)),
        "augmentation": augmentation,
        "knot_normalized": knot_normalized,
        "shifted_coefficients": shifted,
        "gauss_norm": gauss_norm,
        "unit_on_closed_subdisc": knot_normalized and gauss_norm == 1,
    }
