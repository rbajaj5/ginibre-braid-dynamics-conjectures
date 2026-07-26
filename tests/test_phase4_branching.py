"""Focused Phase 4 tests.

Run:  python -m pytest test_phase4_branching.py -q   (or python test_phase4_branching.py)
"""
import itertools
import random
import unittest

from src.literature_diagram_automation import (
    canonical_gauss_form,
    dehn_transform,
    realizability_certificate,
    resolve_corridor_pairings,
    resolve_tangency_pairings,
    shortest_odd_cycle,
    transformed_interlacement_graph,
)

# Frozen Phase 1 PZ78 candidates (blind outputs; captions never consulted),
# loaded verbatim from pz78_frozen_candidates.json (exported from the frozen
# phase1_results.json, sha256 8190faa5...) rather than retyped literals.
import json as _json
from pathlib import Path as _Path

_frozen = _json.loads(
    (
        _Path(__file__).parent
        / "fixtures"
        / "literature_diagrams"
        / "pz78_frozen_candidates.json"
    ).read_text()
)
PZ78_C0 = _frozen["c0"]
PZ78_C1 = _frozen["c1"]


def _unit(dx, dy):
    import math

    n = math.hypot(dx, dy)
    return (dx / n, dy / n)


def _corridor_arms(pairs):
    """Build junction_arms with one corridor per (shared, ext1a, ext1b, ext2a, ext2b)."""
    arms = []
    for shared, a, b, c, d in pairs:
        arms.append({shared: _unit(1, 0), a: _unit(-1, 0.1), b: _unit(-1, -0.1)})
        arms.append({shared: _unit(-1, 0), c: _unit(1, 0.1), d: _unit(1, -0.1)})
    return arms


class CorridorEnumeration(unittest.TestCase):
    def _distinct_jumps(self, junction_arms, k):
        jumps = []
        for assignment in itertools.product(range(2), repeat=k):
            resolved = resolve_corridor_pairings(junction_arms, assignment)
            self.assertEqual(resolved["errors"], [])
            self.assertEqual(resolved["corridor_count"], k)
            jumps.append(frozenset(
                (a, b) for a, b in resolved["logical_jump"].items() if a < b
            ))
        return jumps

    def test_two_corridors_complete(self):
        arms = _corridor_arms(
            [(100, 1, 2, 3, 4), (200, 5, 6, 7, 8)]
        )
        jumps = self._distinct_jumps(arms, 2)
        self.assertEqual(len(jumps), 4)
        self.assertEqual(len(set(jumps)), 4, "2^2 assignments must differ")

    def test_three_corridors_complete(self):
        arms = _corridor_arms(
            [(100, 1, 2, 3, 4), (200, 5, 6, 7, 8), (300, 9, 10, 11, 12)]
        )
        jumps = self._distinct_jumps(arms, 3)
        self.assertEqual(len(jumps), 8)
        self.assertEqual(len(set(jumps)), 8, "2^3 assignments must differ")

    def test_choice_zero_is_continuity_preferred(self):
        arms = _corridor_arms([(100, 1, 2, 3, 4)])
        resolved = resolve_corridor_pairings(arms, (0,))
        scores = resolved["corridor_records"][0]["pairing_scores"]
        self.assertEqual(scores, sorted(scores))


class TangencyEnumeration(unittest.TestCase):
    def test_three_matchings_per_junction(self):
        arms = [{1: _unit(-1, 0), 2: _unit(1, 0), 3: _unit(0, -1), 4: _unit(0, 1)}]
        seen = set()
        for choice in range(3):
            resolved = resolve_tangency_pairings(arms, set(), (choice,))
            self.assertEqual(resolved["errors"], [])
            self.assertEqual(resolved["tangency_count"], 1)
            seen.add(frozenset(
                (a, b) for a, b in resolved["logical_jump"].items() if a < b
            ))
        self.assertEqual(len(seen), 3, "3 matchings must all be reachable")

    def test_two_junctions_nine_assignments(self):
        arms = [
            {1: _unit(-1, 0), 2: _unit(1, 0), 3: _unit(0, -1), 4: _unit(0, 1)},
            {5: _unit(-1, 0), 6: _unit(1, 0), 7: _unit(0, -1), 8: _unit(0, 1)},
        ]
        seen = set()
        for assignment in itertools.product(range(3), repeat=2):
            resolved = resolve_tangency_pairings(arms, set(), assignment)
            self.assertEqual(resolved["errors"], [])
            seen.add(frozenset(
                (a, b) for a, b in resolved["logical_jump"].items() if a < b
            ))
        self.assertEqual(len(seen), 9)

    def test_choice_zero_reproduces_phase1_heuristic(self):
        arms = [{1: _unit(-1, 0), 2: _unit(1, 0.05), 3: _unit(0, -1), 4: _unit(0.05, 1)}]
        resolved = resolve_tangency_pairings(arms, set(), (0,))
        scores = resolved["tangency_records"][0]["matching_scores"]
        self.assertEqual(scores, sorted(scores))


class CanonicalDedup(unittest.TestCase):
    TREFOIL = [1, -2, 3, -1, 2, -3]

    def test_rotation_reversal_relabel_invariance(self):
        base = canonical_gauss_form(self.TREFOIL)
        for rotation in range(6):
            shifted = self.TREFOIL[rotation:] + self.TREFOIL[:rotation]
            self.assertEqual(canonical_gauss_form(shifted), base)
            self.assertEqual(canonical_gauss_form(list(reversed(shifted))), base)
        relabeled = [{1: 3, 2: 1, 3: 2}[abs(v)] * (1 if v > 0 else -1)
                     for v in self.TREFOIL]
        self.assertEqual(canonical_gauss_form(relabeled), base)

    def test_sign_flip_tracked_separately(self):
        # Documented handling: flip classes are computed separately and are
        # NOT force-merged.  They may legitimately coincide (the trefoil's
        # alternating code is flip-invariant under rotation+reversal) or
        # differ (witness below).
        trefoil_base = canonical_gauss_form(self.TREFOIL)
        trefoil_flip = canonical_gauss_form([-v for v in self.TREFOIL])
        self.assertEqual(trefoil_base, trefoil_flip)
        witness = [2, 1, -1, 3, -2, -3]
        self.assertNotEqual(
            canonical_gauss_form(witness),
            canonical_gauss_form([-v for v in witness]),
        )


class Certificates(unittest.TestCase):
    def test_trefoil_realizable_despite_k3_raw_interlacement(self):
        result = realizability_certificate([1, -2, 3, -1, 2, -3])
        self.assertFalse(result["obstruction_found"])
        self.assertTrue(result["dehn_graph_bipartite"])

    def test_figure_eight_realizable(self):
        result = realizability_certificate([1, -2, 3, -4, 2, -1, 4, -3])
        self.assertFalse(result["obstruction_found"])
        self.assertTrue(result["dehn_graph_bipartite"])

    def test_pz78_rejected_branch_has_odd_triangle(self):
        result = realizability_certificate(PZ78_C0)
        self.assertTrue(result["obstruction_found"])
        self.assertTrue(result["classical_nonrealizability_certified"])
        self.assertEqual(result["odd_cycle_length"] % 2, 1)
        self.assertEqual(len(result["odd_cycle"]), 3)
        # verify each edge witness by hand from the transformed word
        word = result["transformed_word"]
        for witness in result["edge_witnesses"]:
            (i, j) = witness["edge"]
            ai, bi = [p for p, w in enumerate(word) if w == i]
            aj, bj = [p for p, w in enumerate(word) if w == j]
            self.assertTrue(ai < aj < bi < bj or aj < ai < bj < bi)

    def test_dehn_transform_is_double_occurrence(self):
        word = dehn_transform(PZ78_C0)["transformed_word"]
        from collections import Counter

        self.assertTrue(all(c == 2 for c in Counter(word).values()))

    def test_agreement_with_regina_when_available(self):
        try:
            import regina
        except ImportError:
            self.skipTest("regina unavailable")
        random.seed(7)
        comparable = 0
        other_rejections = 0
        for _ in range(60):
            n = random.randint(3, 8)
            word = []
            for label in range(1, n + 1):
                word += [label, -label]
            random.shuffle(word)
            certificate = realizability_certificate(word)
            try:
                regina.Link.fromGauss(word)
                self.assertFalse(certificate["obstruction_found"], word)
                comparable += 1
            except Exception as exc:
                if "non-bipartite" in str(exc):
                    self.assertTrue(certificate["obstruction_found"], word)
                    comparable += 1
                else:
                    other_rejections += 1
        self.assertGreater(comparable, 0)
        self.assertGreater(other_rejections, 0)

    def test_shortest_odd_cycle_on_known_graphs(self):
        triangle = {1: {2, 3}, 2: {1, 3}, 3: {1, 2}}
        self.assertEqual(len(shortest_odd_cycle(triangle)), 3)
        square = {1: {2, 4}, 2: {1, 3}, 3: {2, 4}, 4: {1, 3}}
        self.assertIsNone(shortest_odd_cycle(square))
        pentagon = {i: {(i % 5) + 1, ((i - 2) % 5) + 1} for i in range(1, 6)}
        self.assertEqual(len(shortest_odd_cycle(pentagon)), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
