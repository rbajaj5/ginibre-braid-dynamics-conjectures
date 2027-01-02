"""Exact small-prime and pure B3 calculations. Conventions in ARITHMETIC_LINKING.md."""

from functools import cache
from itertools import product
from math import gcd, isqrt

from .braid_stats import (
    IDENTITY_MATRIX_2, Matrix2, braid_inverse, matrix2_mod, matrix2_multiply_mod,
    pure_pair_winding_vector, reduced_burau_minus_one, reduced_burau_mod, validate_word,
)


def is_odd_prime(n: int) -> bool:
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


@cache
def square_roots(p: int) -> dict[int, int]:
    """One root per residue, by direct enumeration independent of Euler."""
    if not is_odd_prime(p):
        raise ValueError("expected an odd prime")
    return {t * t % p: t for t in range(p // 2 + 1)}


def residue_sign(a: int, p: int) -> int:
    roots = square_roots(p)
    return 0 if a % p == 0 else (1 if a % p in roots else -1)


def euler_sign(a: int, p: int) -> int:
    if not is_odd_prime(p):
        raise ValueError("expected an odd prime")
    value = pow(a, (p - 1) // 2, p)
    return -1 if value == p - 1 else value


@cache
def norm_witness(p: int, q: int, limit: int = 200) -> tuple[int, int, int]:
    """Find primitive x^2 - p y^2 = q z^2 with the dyadic normalization."""
    if (p == q or not is_odd_prime(p) or not is_odd_prime(q)
            or p % 4 != 1 or q % 4 != 1 or residue_sign(p, q) != 1):
        raise ValueError("expected distinct split primes 1 mod 4")
    # Search by max(y,z). Primitivity forces odd z when y is even.
    for m in range(2, limit + 1):
        for i in range(1 if m % 2 == 0 else 2, m, 2):
            y, z = (m, i) if m % 2 == 0 else (i, m)
            n = p*y*y + q*z*z
            x = isqrt(n)
            if x*x == n and gcd(y, z) == 1:
                return (x if (x - y) % 4 == 1 else -x), y, z
    raise LookupError(f"no normalized witness within {limit} for {(p, q)}")


def redei(p: int, q: int, r: int) -> int:
    """Classical prime case, Kim and Morishita, section on Redei symbols."""
    if r in (p, q) or not is_odd_prime(r) or r % 4 != 1:
        raise ValueError("third prime must be distinct and 1 mod 4")
    if residue_sign(p, r) != 1 or residue_sign(q, r) != 1:
        raise ValueError("both primes must split at the third prime")
    x, y, z = norm_witness(p, q)
    t = square_roots(r)[p % r]
    # If r divides z, one conjugate vanishes. The other is a local unit
    # representing the same square class since their product is q*z^2.
    units = {(x + y*s) % r for s in (t, -t)} - {0}
    if len(units) == 0 or (x*x - p*y*y) != q*z*z:
        raise ArithmeticError("invalid norm witness")
    signs = {residue_sign(u, r) for u in units}
    if len(signs) != 1 or any(euler_sign(u, r) not in signs for u in units):
        raise ArithmeticError("inconsistent splitting tests")
    return signs.pop()


def quartic_frobenius(p: int, q: int, r: int) -> int:
    """Second check on a split triple where the chosen quartic is separable mod r."""
    x, y, z = norm_witness(p, q)
    if not is_odd_prime(r) or r in (p, q) or y*z % r == 0:
        raise ValueError("singular quartic or invalid observer")
    # In F_r[T]/(T^4 - 2x T^2 + q z^2), multiply by T exactly r times.
    a, b, c, d = 1, 0, 0, 0
    for _ in range(r):
        a, b, c, d = -q*z*z*d % r, a, (b + 2*x*d) % r, c
    if (a, c, d) != (0, 0, 0) or b not in (1, r-1):
        raise ValueError("Frobenius does not act by a central sign")
    return 1 if b == 1 else -1


# The three generator words in the repository's labelled order 12, 13, 23.
GENERATORS = ((1, 1), (2, 1, 1, -2), (2, 2))


def encode(signs: tuple[int, int, int]) -> tuple[int, ...]:
    if len(signs) != 3 or any(s not in (-1, 1) for s in signs):
        raise ValueError("expected three quadratic signs")
    return tuple(g for s, block in zip(signs, GENERATORS) if s < 0 for g in block)


def fox_count(word: tuple[int, ...], prime: int = 5) -> int:
    """Count all fixed colors of the closure including constant colors."""
    validate_word(word)
    if prime != 2 and not is_odd_prime(prime):
        raise ValueError("expected a coloring prime")
    count = 0
    for initial in product(range(prime), repeat=3):
        colors = list(initial)
        for g in word:
            i = abs(g) - 1
            a, b = colors[i:i+2]
            colors[i:i+2] = ((2*a-b) % prime, a) if g > 0 else (b, (2*b-a) % prime)
        count += tuple(colors) == initial
    return count


# Magnus coefficients of X1, X2, X1 X2. Equivalently, coordinates on UT3(Z).
Triple = tuple[int, int, int]


def _multiply(u: Triple, v: Triple) -> Triple:
    a, b, c = u
    d, e, f = v
    return a+d, b+e, c+f+a*e


def _inverse(u: Triple) -> Triple:
    a, b, c = u
    return -a, -b, a*b-c


def milnor_123(word: tuple[int, ...]) -> int:
    """Signed triple coefficient, convention mu((1,-2)^3) = +1."""
    if pure_pair_winding_vector(word) != (0, 0, 0):
        raise ValueError("require zero integral pairwise linking")
    meridians = [(1, 0, 0), (0, 1, 0), (0, 0, 0)]
    longitudes = [(0, 0, 0)] * 3
    for g in word:
        over, under = (g-1, g) if g > 0 else (-g, -g-1)
        h = meridians[over] if g > 0 else _inverse(meridians[over])
        meridians[under] = _multiply(_multiply(h, meridians[under]), _inverse(h))
        longitudes[under] = _multiply(h, longitudes[under])
        for states in (meridians, longitudes):
            states[over], states[under] = states[under], states[over]
    a, b, c = longitudes[2]
    if a or b:
        raise ArithmeticError("longitude did not land in the center")
    return c


Word = tuple[int, ...]


def commutator(u: Word, v: Word) -> Word:
    return u + v + braid_inverse(u) + braid_inverse(v)


A, _, B = GENERATORS
C = commutator(A, B)
D, E = commutator(C, A), commutator(C, B)
F = commutator(D, B)


def retained_modulus(n: int) -> int:
    if n < 2:
        raise ValueError("matrix modulus must be at least 2")
    return max(1, gcd(n, 32) // 4)


@cache
def _decoder(level: int) -> dict[Matrix2, int]:
    """Image of C^t * D^i * E^j at the small power of two."""
    lookup = {}
    for t, i, j in product(range(8), range(2), range(2)):
        matrix = matrix2_mod(reduced_burau_minus_one(C*t + D*i + E*j), level)
        residue = t % retained_modulus(level)
        if lookup.setdefault(matrix, residue) != residue:
            raise ArithmeticError("ambiguous decoder")
    return lookup


def decode_mu(matrix: Matrix2, n: int) -> int:
    """For a promised zero-linking pure braid, recover mu modulo retained_modulus(n)."""
    if retained_modulus(n) == 1:
        return 0
    level = gcd(n, 32)
    return _decoder(level)[matrix2_mod(matrix, level)]


def collision_factors(n: int) -> list[tuple[Word, int]]:
    """Compressed pure word with matrix I mod n and mu = retained_modulus(n)."""
    d = retained_modulus(n)
    two = n & -n
    odd = n // two
    factors = [(C, d)]
    # CRT must act on an input of the commutator, not its output.
    # This A-power is I on the odd part and A on the binary part.
    e = two * pow(two, -1, odd) if odd > 1 else 0
    if two > 32:
        a = A*((1-e) % n)
        c = commutator(a, B)
        left, right = commutator(c, A), commutator(c, B)
        deep = commutator(left, B)
    # D^2, E^2, F span the trace-zero corrections at 32, then square to lift.
    level = 32
    while level < two:
        current = factor_matrix(factors, 2*level)
        basis = [(left, level//16), (right, level//16), (deep, level//32)]
        for bits in product(range(2), repeat=3):
            extra = [pair for bit, pair in zip(bits, basis) if bit]
            if matrix2_multiply_mod(current, factor_matrix(extra, 2*level), 2*level) == IDENTITY_MATRIX_2:
                factors.extend(extra)
                break
        else:
            raise ArithmeticError("no binary lift")
        level *= 2
    if odd > 1:
        # Modulo odd, G conjugates A to B. The inner commutator uses a
        # CRT exponent so this final adjustment is trivial modulo two.
        h = (odd+1)//2
        g = A*h + B*h + A*h
        correction = commutator(A, commutator(g, A*e))
        factors.append((correction, -d))
    return factors


def factor_matrix(factors: list[tuple[Word, int]], n: int) -> Matrix2:
    result = IDENTITY_MATRIX_2
    for word, power in factors:
        matrix = reduced_burau_mod(word if power >= 0 else braid_inverse(word), n)
        power = abs(power)
        while power:
            if power & 1:
                result = matrix2_multiply_mod(result, matrix, n)
            matrix = matrix2_multiply_mod(matrix, matrix, n)
            power //= 2
    return result
