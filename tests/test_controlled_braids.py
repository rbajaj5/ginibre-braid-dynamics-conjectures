from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import (  # noqa: E402
    artin_word_point_path,
    generated_burau_subgroup_mod,
    induced_permutation,
    reduced_burau_mod,
)
from src.controlled_braids import (  # noqa: E402
    bridge_endpoint_error,
    brownian_bridge_fidelity_lower_bound,
    brownian_bridge_perturbations,
    burau_shortest_word_map,
    extract_artin_word_from_point_path,
    max_agent_perturbation,
    path_min_pair_distance,
    perturb_point_path,
    quotient_state_matches,
    shortest_burau_word_mod,
)


class ControlledBraidTests(unittest.TestCase):
    def test_canonical_paths_recover_their_words(self) -> None:
        fixtures = (
            (1,),
            (-2,),
            (1, 2),
            (1, 1, 2, 2),
            (1, -2, 1, -2),
            (-1, -1, -1, -2),
        )
        for word in fixtures:
            path = artin_word_point_path(word, steps_per_letter=15)
            self.assertEqual(extract_artin_word_from_point_path(path), word)
            self.assertAlmostEqual(path_min_pair_distance(path), 1.0)

    def test_shortest_control_words_cover_small_quotients(self) -> None:
        for prime in (2, 3, 5, 7):
            words = burau_shortest_word_map(prime)
            self.assertEqual(set(words), set(generated_burau_subgroup_mod(prime)))
            for state, word in words.items():
                self.assertEqual(reduced_burau_mod(word, prime), state)
                self.assertEqual(shortest_burau_word_mod(state, prime), word)

    def test_pure_fixture_is_endpoint_closed_and_nontrivial(self) -> None:
        word = (1, 1, 2, 2)
        path = artin_word_point_path(word, steps_per_letter=15)
        self.assertEqual(induced_permutation(word), (0, 1, 2))
        self.assertLess(
            max(abs(start - end) for start, end in zip(path[0], path[-1])),
            1e-12,
        )
        self.assertNotEqual(
            reduced_burau_mod(word, 3),
            ((1, 0), (0, 1)),
        )

    def test_discrete_bridge_is_pinned_and_reproducible(self) -> None:
        first = brownian_bridge_perturbations(
            sample_count=61,
            n_agents=3,
            sigma=0.1,
            horizon=1.0,
            seed=17,
        )
        second = brownian_bridge_perturbations(
            sample_count=61,
            n_agents=3,
            sigma=0.1,
            horizon=1.0,
            seed=17,
        )
        self.assertEqual(first, second)
        self.assertEqual(bridge_endpoint_error(first), 0.0)
        self.assertGreater(max_agent_perturbation(first), 0.0)

    def test_small_bridge_stays_in_tube_and_preserves_quotient(self) -> None:
        word = (1, 1, 2, 2)
        reference = artin_word_point_path(word, steps_per_letter=15)
        bridge = brownian_bridge_perturbations(
            sample_count=len(reference),
            n_agents=3,
            sigma=0.01,
            horizon=1.0,
            seed=23,
        )
        self.assertLess(
            max_agent_perturbation(bridge),
            path_min_pair_distance(reference) / 2.0,
        )
        perturbed = perturb_point_path(reference, bridge)
        extracted = extract_artin_word_from_point_path(perturbed)
        self.assertTrue(quotient_state_matches(word, extracted, 5))
        self.assertGreater(path_min_pair_distance(perturbed), 0.0)
        self.assertEqual(perturbed[0], reference[0])
        self.assertEqual(perturbed[-1], reference[-1])

    def test_bridge_fidelity_bound_has_expected_limits(self) -> None:
        self.assertEqual(
            brownian_bridge_fidelity_lower_bound(3, 1.0, 0.0, 1.0),
            1.0,
        )
        small_noise = brownian_bridge_fidelity_lower_bound(
            3,
            1.0,
            0.1,
            1.0,
        )
        large_noise = brownian_bridge_fidelity_lower_bound(
            3,
            1.0,
            0.25,
            1.0,
        )
        self.assertGreater(small_noise, large_noise)
        self.assertTrue(math.isclose(small_noise, 1.0, abs_tol=1e-8))
        self.assertGreaterEqual(large_noise, 0.0)


if __name__ == "__main__":
    unittest.main()
