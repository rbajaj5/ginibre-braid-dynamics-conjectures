import unittest

from src.braid_language_learning import (
    braid_shadow_state,
    enumerate_shadow_image,
)
from src.zdd_braid_families import (
    FALSE,
    TRUE,
    ZDDManager,
    decode_word,
    encode_word,
    fixed_length_dfa_zdd,
)


ALPHABET = (1, -1, 2, -2)


class ZDDBraidFamilyTests(unittest.TestCase):
    def test_empty_and_unit_families(self) -> None:
        manager = ZDDManager()
        self.assertEqual(manager.from_family(()), FALSE)
        self.assertEqual(manager.from_family(((),)), TRUE)

    def test_family_round_trip_and_count(self) -> None:
        family = ({1}, {2}, {1, 3}, set())
        manager = ZDDManager()
        root = manager.from_family(family)
        self.assertEqual(manager.count(root), 4)
        self.assertEqual(
            set(manager.enumerate_sets(root)),
            {frozenset(member) for member in family},
        )

    def test_canonical_reduction_is_input_order_independent(self) -> None:
        family = ({1, 4}, {2}, {1, 3})
        left = ZDDManager()
        right = ZDDManager()
        left_root = left.from_family(family)
        right_root = right.from_family(reversed(family))
        self.assertEqual(
            set(left.enumerate_sets(left_root)),
            set(right.enumerate_sets(right_root)),
        )
        self.assertEqual(
            left.reachable_node_count(left_root),
            right.reachable_node_count(right_root),
        )

    def test_exact_family_operations(self) -> None:
        manager = ZDDManager()
        left = manager.from_family(({1}, {2}, {1, 3}))
        right = manager.from_family(({2}, {3}, {1, 3}))
        expected = {
            "union": {
                frozenset({1}),
                frozenset({2}),
                frozenset({3}),
                frozenset({1, 3}),
            },
            "intersection": {
                frozenset({2}),
                frozenset({1, 3}),
            },
            "difference": {frozenset({1})},
        }
        roots = {
            "union": manager.union(left, right),
            "intersection": manager.intersection(left, right),
            "difference": manager.difference(left, right),
        }
        for operation, root in roots.items():
            self.assertEqual(
                set(manager.enumerate_sets(root)),
                expected[operation],
            )

    def test_unrank_is_a_bijection_onto_family(self) -> None:
        family = ({1}, {2}, {1, 3}, set())
        manager = ZDDManager()
        root = manager.from_family(family)
        unranked = {
            manager.unrank_set(root, rank)
            for rank in range(manager.count(root))
        }
        self.assertEqual(
            unranked,
            {frozenset(member) for member in family},
        )
        with self.assertRaises(IndexError):
            manager.unrank_set(root, manager.count(root))

    def test_word_encoding_round_trip(self) -> None:
        word = (1, -2, -1, 2)
        encoded = encode_word(word, ALPHABET)
        self.assertEqual(
            decode_word(encoded, alphabet=ALPHABET, length=len(word)),
            word,
        )

    def test_fixed_length_shadow_language_matches_brute_force(self) -> None:
        prime = 2
        level = 1
        length = 4
        representatives = enumerate_shadow_image(prime=prime, level=level)
        identity = braid_shadow_state((), prime=prime, level=level)

        def transition(state, letter):
            representative = representatives[state]
            return braid_shadow_state(
                representative + (letter,),
                prime=prime,
                level=level,
            )

        manager = ZDDManager()
        root = fixed_length_dfa_zdd(
            manager,
            alphabet=ALPHABET,
            length=length,
            start_state=identity,
            transition=transition,
            accepting_states=(identity,),
        )
        decoded = {
            decode_word(member, alphabet=ALPHABET, length=length)
            for member in manager.enumerate_sets(root)
        }
        brute_force = set()
        for a in ALPHABET:
            for b in ALPHABET:
                for c in ALPHABET:
                    for d in ALPHABET:
                        word = (a, b, c, d)
                        if (
                            braid_shadow_state(
                                word,
                                prime=prime,
                                level=level,
                            )
                            == identity
                        ):
                            brute_force.add(word)
        self.assertEqual(decoded, brute_force)
        self.assertEqual(manager.count(root), len(brute_force))

    def test_dfa_node_bound(self) -> None:
        prime = 2
        level = 1
        length = 7
        representatives = enumerate_shadow_image(prime=prime, level=level)
        identity = braid_shadow_state((), prime=prime, level=level)

        def transition(state, letter):
            return braid_shadow_state(
                representatives[state] + (letter,),
                prime=prime,
                level=level,
            )

        manager = ZDDManager()
        root = fixed_length_dfa_zdd(
            manager,
            alphabet=ALPHABET,
            length=length,
            start_state=identity,
            transition=transition,
            accepting_states=(identity,),
        )
        self.assertLessEqual(
            manager.reachable_node_count(root),
            length * len(ALPHABET) * len(representatives),
        )


if __name__ == "__main__":
    unittest.main()
