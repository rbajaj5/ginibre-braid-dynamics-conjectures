"""Twist-block winding laws and rational-projection fingerprints.

The module treats a positive rational-tangle projection as an ordered list of
integer two-braid twist blocks.  It keeps three logically separate layers:

* exact continued-fraction equivalence of rational projections;
* stochastic winding weights used as descriptive priors; and
* Monte Carlo sampling from declared Skellam-proxy and Yor-lace models.

Neither a probability score nor a Monte Carlo match is a knot-equivalence
certificate.  The exact continued-fraction calculation supplies ground truth
for the bounded fixtures used here.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from collections.abc import Callable, Iterable, Sequence
from fractions import Fraction

from src.winding_bridge_laws import modified_bessel_i_integer
from src.winding_perturbation_bounds import cauchy_winding_cell_probability

IntegerWeight = Callable[[int], float]


def _positive_float(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result) or result <= 0.0:
        raise ValueError(f"{name} must be finite and positive")
    return result


def validate_positive_twist_blocks(blocks: Sequence[int]) -> tuple[int, ...]:
    """Return a validated nonempty positive twist-block tuple."""
    result = tuple(blocks)
    if not result:
        raise ValueError("twist blocks must be nonempty")
    if any(not isinstance(value, int) or value <= 0 for value in result):
        raise ValueError("this rational fixture model requires positive integers")
    return result


def continued_fraction_value(blocks: Sequence[int]) -> Fraction:
    """Evaluate the regular continued fraction ``[a0,...,an]`` exactly."""
    values = validate_positive_twist_blocks(blocks)
    result = Fraction(values[-1], 1)
    for value in reversed(values[:-1]):
        result = Fraction(value, 1) + Fraction(1, 1) / result
    return result


def canonical_positive_continued_fraction(value: Fraction) -> tuple[int, ...]:
    """Return the canonical positive regular continued fraction of ``value``.

    The input must exceed one.  The Euclidean expansion has a final
    coefficient greater than one unless it consists of a single integer.
    This removes the standard terminal ambiguity ``[...,a]=[...,a-1,1]``.
    """
    rational = Fraction(value)
    if rational <= 1:
        raise ValueError("the rational-tangle fixture value must exceed one")

    numerator = rational.numerator
    denominator = rational.denominator
    coefficients: list[int] = []
    while denominator:
        quotient, remainder = divmod(numerator, denominator)
        if quotient <= 0:
            raise AssertionError("positive continued-fraction quotient failed")
        coefficients.append(quotient)
        if remainder == 0:
            break
        numerator, denominator = denominator, remainder

    if len(coefficients) > 1 and coefficients[-1] == 1:
        coefficients[-2] += 1
        coefficients.pop()
    return tuple(coefficients)


def canonicalize_twist_blocks(blocks: Sequence[int]) -> tuple[int, ...]:
    """Canonicalize a positive rational twist-block presentation."""
    return canonical_positive_continued_fraction(
        continued_fraction_value(blocks)
    )


def refine_terminal_twist_block(blocks: Sequence[int]) -> tuple[int, ...]:
    """Apply the exact projection identity ``[...,a]=[...,a-1,1]``."""
    values = validate_positive_twist_blocks(blocks)
    if values[-1] < 2:
        raise ValueError("the terminal block must be at least two")
    return values[:-1] + (values[-1] - 1, 1)


def symmetric_skellam_proxy_pmf(winding: int, rate: float) -> float:
    """Return the symmetric Skellam mass with Poisson parameter ``rate``.

    This is retained as an angular-mode or declared phase-slip proxy.  It is
    not labelled as the planar Brownian-loop winding law.
    """
    if not isinstance(winding, int):
        raise TypeError("winding must be an integer")
    mu = _positive_float(rate, "rate")
    argument = 2.0 * mu
    return (
        math.exp(-argument)
        * modified_bessel_i_integer(abs(winding), argument)
    )


def _yor_random_time_from_uniform(uniform: float, radial_ratio: float) -> float:
    """Invert Yor's random-time survival function.

    For ``r=|z0|^2/T``, the random time has survival
    ``exp(r-r*cosh(u))``.  If ``U`` is uniform on ``(0,1)``, then
    ``S=acosh(1-log(U)/r)`` has the required law.
    """
    r = _positive_float(radial_ratio, "radial_ratio")
    if not 0.0 < uniform < 1.0:
        raise ValueError("uniform must lie strictly between zero and one")
    return math.acosh(1.0 - math.log(uniform) / r)


def yor_lace_winding_pmf(
    winding: int,
    radial_ratio: float,
    *,
    quadrature_steps: int = 4096,
) -> float:
    """Approximate Yor's Brownian-lace winding PMF deterministically.

    The expectation over Yor's random Cauchy time is integrated by midpoint
    quadrature after inverse-transforming the time law to a uniform variable.
    The Bernoulli atom at zero is included exactly.
    """
    if not isinstance(winding, int):
        raise TypeError("winding must be an integer")
    r = _positive_float(radial_ratio, "radial_ratio")
    if quadrature_steps < 16:
        raise ValueError("quadrature_steps must be at least 16")

    conditional_total = 0.0
    for index in range(quadrature_steps):
        uniform = (index + 0.5) / quadrature_steps
        scale = _yor_random_time_from_uniform(uniform, r)
        conditional_total += cauchy_winding_cell_probability(
            winding,
            scale,
        )
    conditional_mass = conditional_total / quadrature_steps
    lace_probability = math.exp(-2.0 * r)
    atom = 1.0 - lace_probability if winding == 0 else 0.0
    return atom + lace_probability * conditional_mass


def independent_twist_log_score(
    blocks: Sequence[int],
    weight: IntegerWeight,
    *,
    canonicalize: bool = False,
) -> float:
    """Return the independent product log-score of signed twist blocks."""
    values = validate_positive_twist_blocks(blocks)
    if canonicalize:
        values = canonicalize_twist_blocks(values)
    result = 0.0
    for value in values:
        mass = float(weight(value))
        if not math.isfinite(mass) or mass < 0.0:
            raise ValueError("weight must return finite nonnegative values")
        if mass == 0.0:
            return -math.inf
        result += math.log(mass)
    return result


def refinement_log_defect(
    terminal_twist: int,
    weight: IntegerWeight,
) -> float:
    """Return the log failure of independent weights under terminal refinement.

    Projection invariance of the raw product score under
    ``[a]=[a-1,1]`` would require this value to vanish:

    ``log w(a)-log w(a-1)-log w(1)``.
    """
    if not isinstance(terminal_twist, int) or terminal_twist < 2:
        raise ValueError("terminal_twist must be an integer at least two")
    masses = (
        float(weight(terminal_twist)),
        float(weight(terminal_twist - 1)),
        float(weight(1)),
    )
    if any(not math.isfinite(value) or value <= 0.0 for value in masses):
        raise ValueError("weight masses must be finite and positive")
    return math.log(masses[0]) - math.log(masses[1]) - math.log(masses[2])


def sample_poisson(rate: float, rng: random.Random) -> int:
    """Sample a bounded-rate Poisson variable by Knuth's exact algorithm."""
    mu = _positive_float(rate, "rate")
    if mu > 30.0:
        raise ValueError("the fixture sampler supports rates at most 30")
    threshold = math.exp(-mu)
    product = 1.0
    count = 0
    while product > threshold:
        count += 1
        product *= rng.random()
    return count - 1


def sample_symmetric_skellam_proxy(
    rate: float,
    rng: random.Random,
) -> int:
    """Sample the difference of two independent Poisson variables."""
    return sample_poisson(rate, rng) - sample_poisson(rate, rng)


def sample_yor_lace_winding(
    radial_ratio: float,
    rng: random.Random,
) -> int:
    """Sample the integer winding in Yor's Brownian-lace representation."""
    r = _positive_float(radial_ratio, "radial_ratio")
    if rng.random() >= math.exp(-2.0 * r):
        return 0
    uniform = min(max(rng.random(), 1e-15), 1.0 - 1e-15)
    scale = _yor_random_time_from_uniform(uniform, r)
    cauchy = scale * math.tan(math.pi * (rng.random() - 0.5))
    return math.floor(cauchy / (2.0 * math.pi) + 0.5)


def empirical_integer_distribution(
    samples: Iterable[int],
) -> dict[int, float]:
    """Normalize a finite integer sample into an empirical PMF."""
    counts = Counter(samples)
    total = sum(counts.values())
    if total == 0:
        raise ValueError("at least one sample is required")
    return {
        value: count / total
        for value, count in sorted(counts.items())
    }


def empirical_tail_probability(
    samples: Sequence[int],
    threshold: int,
) -> float:
    """Return the empirical probability of ``|W| >= threshold``."""
    if threshold < 0:
        raise ValueError("threshold must be nonnegative")
    if not samples:
        raise ValueError("at least one sample is required")
    return sum(abs(value) >= threshold for value in samples) / len(samples)
