"""Rebuild Dot's checks, the split-prime census, and the Burau controls."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
from math import comb
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.arithmetic_linking import (
    A, B, C, GENERATORS, collision_factors, commutator, decode_mu, encode,
    euler_sign, factor_matrix, fox_count, is_odd_prime, milnor_123, norm_witness,
    quartic_frobenius, redei, residue_sign, retained_modulus, square_roots,
)
from src.braid_stats import (
    IDENTITY_MATRIX_2, braid_inverse, pure_pair_winding_vector, reduced_burau_mod,
)

OUTPUT = ROOT / "results" / "arithmetic_linking"


def check(ok, context):
    if not ok:
        raise AssertionError(context)


def rectangle(edges):
    """A nonzero minor on four mutually split labels, with observer fixed."""
    vertices = sorted({p for edge in edges for p in edge})
    for a, b in sorted(edges):
        common = [v for v in vertices if tuple(sorted((a, v))) in edges
                  and tuple(sorted((b, v))) in edges]
        for c, d in combinations(common, 2):
            if (c, d) not in edges:
                continue
            u, v, w, t = (edges[tuple(sorted(pair))] for pair in product((a, b), (c, d)))
            if u*t != v*w:
                return [a, b, c, d, u, v, w, t]
    return None


def census():
    primes = [p for p in range(3, 1000, 2) if is_odd_prime(p)]
    directed = {}
    for p, q in permutations(primes, 2):
        s = euler_sign(p, q)
        check(s == residue_sign(p, q), (p, q))
        directed[p, q] = s
    pairs = Counter()
    for p, q in combinations(primes, 2):
        a, b = directed[p, q], directed[q, p]
        check(a*b == (-1 if p % 4 == q % 4 == 3 else 1), (p, q))
        pairs[f"{a:+d},{b:+d}"] += 1

    patterns = Counter()
    signs = Counter()
    by_period = defaultdict(Counter)
    by_pair = defaultdict(Counter)
    slices = defaultdict(dict)
    witnesses = set()
    zero_root_cases = 0
    visited = quartics = 0
    for p, q, r in combinations(primes, 3):
        visited += 1
        forward = directed[p, q], directed[p, r], directed[q, r]
        if forward != (directed[q, p], directed[r, p], directed[r, q]):
            continue
        bits = "".join("1" if s == -1 else "0" for s in forward)
        patterns[bits] += 1
        if bits != "000" or any(x % 4 != 1 for x in (p, q, r)):
            continue
        symbol = redei(p, q, r)
        check(quartic_frobenius(p, q, r) == symbol, ("quartic", p, q, r))
        quartics += 1
        signs[symbol] += 1
        for a, b, c in permutations((p, q, r)):
            check(redei(a, b, c) == symbol, (a, b, c))
            witnesses.add((a, b))
            zero_root_cases += norm_witness(a, b)[2] % c == 0
            if a < b:
                by_period[c][symbol] += 1
                by_pair[a, b][symbol] += 1
                slices[c][a, b] = symbol

    check(visited == comb(len(primes), 3), visited)
    check(set(by_period) == {r for r in primes if r % 4 == 1}, "missing prime")
    pointed = sum(sum(row.values()) for row in by_period.values())
    check(pointed == 3 * sum(signs.values()), "wrong pointed count")
    minors = {r: rectangle(edges) for r, edges in sorted(slices.items())}
    check(all(minors.values()), "missing nonzero minor")
    controls = []
    for q, r in ((41, 61), (449, 61), (241, 29), (821, 29)):
        x, y, z = norm_witness(5, q)
        t = square_roots(r)[5]
        controls.append(dict(p=5, q=q, r=r, xyz=[x, y, z], root=t,
                             units=[(x+y*t) % r, (x-y*t) % r], sign=redei(5, q, r)))
    check([row["sign"] for row in controls] == [-1, 1, -1, 1], controls)
    return dict(
        odd_primes=len(primes), directed_comparisons=len(directed),
        pairs=sum(pairs.values()), pair_signs=dict(sorted(pairs.items())),
        asymmetric=pairs["-1,+1"] + pairs["+1,-1"], triples=visited,
        symmetric=sum(patterns.values()), patterns=dict(sorted(patterns.items())),
        redei=dict(negative=signs[-1], positive=signs[1], total=sum(signs.values()),
                   quartic_checks=quartics, permutation_checks=6*sum(signs.values()),
                   one_zero_root=zero_root_cases,
                   ordered_witnesses=len(witnesses),
                   max_y_or_z=max(max(norm_witness(*ab)[1:]) for ab in witnesses),
                   fixed_pairs=len(by_pair),
                   fixed_pairs_both_signs=sum(len(row) == 2 for row in by_pair.values()),
                   observed_primes=len(by_period),
                   observed_primes_both_signs=sum(len(row) == 2 for row in by_period.values()),
                   pointed_count=pointed,
                   minimum_period_only_errors=sum(min(row[1], row[-1]) for row in by_period.values()),
                   matched=controls,
                   nonzero_minors=minors,
                   by_observed_prime={r: [row[-1], row[1]] for r, row in sorted(by_period.items())}),
    )


def braid_controls():
    encodings = {}
    for signs in product((1, -1), repeat=3):
        word = encode(signs)
        expected = tuple(int(s == -1) for s in signs)
        check(pure_pair_winding_vector(word) == expected, word)
        encodings["".join(map(str, expected))] = word
    chain = tuple(euler_sign(p, q) for p, q in combinations((3, 5, 13), 2))
    check(encode(chain) == A+B, chain)
    borromean = (1, -2)*3
    words = {
        "unlink": (), "borromean": borromean, "commutator": C,
        "double": borromean*2, "inverse": braid_inverse(borromean),
        "fox_invisible": commutator(A*5, B),
    }
    rows = {}
    for name, w in words.items():
        mu = milnor_123(w)
        matrix = reduced_burau_mod(w, 32)
        check(decode_mu(matrix, 32) == mu % 8, name)
        rows[name] = dict(word=w, pair_linking=pure_pair_winding_vector(w), mu=mu,
                          mod32=matrix, fox5=fox_count(w))
    check([rows[name]["fox5"] for name in words] == [125, 5, 5, 25, 5, 125], rows)
    return dict(encodings=encodings, zero_linking=rows)


def burau_checks():
    alphabet = GENERATORS + tuple(braid_inverse(g) for g in GENERATORS)
    # A six-letter word has zero linking iff the counts cancel on every pair.
    counts = Counter()
    for indices in product(range(6), repeat=6):
        if any(indices.count(i) != indices.count(i+3) for i in range(3)):
            continue
        w = sum((alphabet[i] for i in indices), ())
        mu = milnor_123(w)
        counts[mu] += 1
        matrix = reduced_burau_mod(w, 32)
        for n in (8, 16, 32):
            check(decode_mu(matrix, n) == mu % retained_modulus(n), (w, n))
    levels = [*range(2, 65), 96, 128, 192, 256, 384, 448, 512, 768, 1024, 1280, 2048, 4096]
    for n in levels:
        f = collision_factors(n)
        check(factor_matrix(f, n) == IDENTITY_MATRIX_2, ("matrix", n))
        check(sum(milnor_123(w)*e for w, e in f) == retained_modulus(n), ("mu", n))
    return dict(balanced_six_letter_words=sum(counts.values()),
                mu_histogram=dict(sorted(counts.items())), collision_moduli=levels)


def main():
    data = dict(baseline="Dot", arithmetic=census(), braids=braid_controls(),
                congruences=burau_checks())
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / "checks.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
