import json
from itertools import combinations
from math import gcd
import unittest

from scripts.check_arithmetic_linking import OUTPUT, braid_controls, burau_checks, census
from src.arithmetic_linking import (
    A, B, C, D, E, F, collision_factors, commutator, decode_mu, euler_sign,
    factor_matrix, fox_count, milnor_123, norm_witness, quartic_frobenius, redei, residue_sign,
)
from src.braid_stats import (
    IDENTITY_MATRIX_2, braid_inverse, pure_pair_winding_vector, reduced_burau_mod,
)


class ArithmeticLinkingTests(unittest.TestCase):
    def test_directed_and_diagonal(self):
        self.assertEqual((euler_sign(3, 7), euler_sign(7, 3)), (-1, 1))
        self.assertEqual(residue_sign(0, 5), 0)
        for p in (3, 5, 13, 41, 61):
            for a in range(-p, p+1):
                self.assertEqual(euler_sign(a, p), residue_sign(a, p))

    def test_norm_and_nonunit(self):
        for p, q in [(5, 41), (29, 241), (5, 449), (5, 821)]:
            x, y, z = norm_witness(p, q)
            self.assertEqual((x*x-p*y*y, (x-y) % 4, y % 2, gcd(y, z)), (q*z*z, 1, 0, 1))
        self.assertEqual(norm_witness(29, 241)[2] % 5, 0)
        self.assertEqual(redei(29, 241, 5), -1)
        with self.assertRaises(ValueError):
            quartic_frobenius(29, 241, 5)
        with self.assertRaises(LookupError):
            norm_witness(5, 41, 2)
        for triple in [(3, 5, 13), (5, 5, 41), (5, 41, 5), (5, 41, 13), (5, 41, 49)]:
            with self.assertRaises(ValueError):
                redei(*triple)

    def test_same_prime_controls(self):
        self.assertEqual([redei(5, q, 61) for q in (41, 449)], [-1, 1])
        self.assertEqual((821-241) % (4*5*29), 0)
        self.assertEqual([redei(5, q, 29) for q in (241, 821)], [-1, 1])
        self.assertEqual([quartic_frobenius(5, q, 29) for q in (241, 821)], [-1, 1])

    def test_census_and_minors(self):
        data = census()
        self.assertEqual((data["odd_primes"], data["pairs"], data["asymmetric"]),
                         (167, 13861, 3741))
        self.assertEqual((data["triples"], data["symmetric"], data["patterns"]["101"]),
                         (762355, 357080, 46326))
        r = data["redei"]
        self.assertEqual((r["negative"], r["positive"], r["permutation_checks"]),
                         (4684, 4416, 54600))
        self.assertEqual(len(r["nonzero_minors"]), 80)
        for obs, (a,b,c,d,u,v,w,t) in r["nonzero_minors"].items():
            self.assertEqual(len({a,b,c,d,obs}), 5)
            self.assertTrue(all(residue_sign(i, j) == 1 for i,j in combinations((a,b,c,d,obs), 2)))
            self.assertEqual([redei(i,j,obs) for i in (a,b) for j in (c,d)], [u,v,w,t])
            self.assertEqual(abs(u*t-v*w), 2)
        saved = json.loads((OUTPUT / "checks.json").read_text(encoding="utf-8"))
        current = dict(baseline="Dot", arithmetic=data, braids=braid_controls(),
                       congruences=burau_checks())
        self.assertEqual(saved, json.loads(json.dumps(current)))

    def test_fox_and_magnus(self):
        w = (1, -2)*3
        self.assertEqual([fox_count(v) for v in (w, (), commutator(A*5, B))], [5, 125, 125])
        for p in (2, 3, 5, 7):
            self.assertEqual(fox_count((1, -1, -2, 2), p), p**3)
        with self.assertRaises(ValueError):
            fox_count((), 4)
        self.assertEqual([milnor_123(v) for v in (w, braid_inverse(w), C, D, E, F)], [1,-1,1,0,0,0])
        self.assertEqual(milnor_123((1,2,1,-2,-1,-2)+w), 1)
        self.assertEqual(milnor_123(A+w+braid_inverse(A)), 1)
        self.assertEqual(milnor_123(commutator(A*5, B)), 5)
        for v in [(1,), A, A*2]:
            with self.assertRaises(ValueError):
                milnor_123(v)

    def test_decoder_and_binary_lifts(self):
        self.assertEqual([reduced_burau_mod(v, 64) for v in (D*2, E*2, F)],
                         [((33,32),(0,33)), ((33,0),(32,33)), ((33,0),(0,33))])
        for n, d in [(3,1),(4,1),(8,2),(16,4),(20,1),(24,2),(32,8),(64,8),(192,8)]:
            for k in range(16):
                matrix = reduced_burau_mod(D + C*k + E, n)
                self.assertEqual(decode_mu(matrix, n), k % d)
            factors = collision_factors(n)
            self.assertEqual(factor_matrix(factors, n), IDENTITY_MATRIX_2)
            self.assertTrue(all(pure_pair_winding_vector(v) == (0,0,0) for v,_ in factors))
            self.assertEqual(sum(milnor_123(v)*e for v,e in factors), d)
