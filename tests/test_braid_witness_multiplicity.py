import importlib.util
import sys
import unittest
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "check_braid_witness_multiplicity.py"
)
SPEC = importlib.util.spec_from_file_location(
    "braid_witness_multiplicity",
    MODULE_PATH,
)
checker = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = checker
SPEC.loader.exec_module(checker)


class BraidWitnessMultiplicityTests(unittest.TestCase):
    def test_braid_generators_map_to_adjacent_transpositions(self):
        self.assertEqual(checker.permutation_endpoint((1,)), (1, 0, 2))
        self.assertEqual(checker.permutation_endpoint((-1,)), (1, 0, 2))
        self.assertEqual(checker.permutation_endpoint((2,)), (0, 2, 1))
        self.assertEqual(checker.permutation_endpoint((-2,)), (0, 2, 1))

    def test_inverse_pair_has_identity_endpoint(self):
        self.assertEqual(checker.permutation_endpoint((1, -1)), checker.IDENTITY)
        self.assertEqual(checker.permutation_endpoint((2, -2)), checker.IDENTITY)

    def test_length_two_pushforward_is_not_uniform(self):
        rows, summary = checker.enumerate_rows(2)
        counts = sorted(row["witness_count"] for row in rows)
        self.assertEqual(counts, [4, 4, 8])
        self.assertEqual(summary["word_count"], 16)
        self.assertEqual(summary["reachable_permutation_states"], 3)
        self.assertFalse(summary["uniform_words_imply_uniform_endpoints"])
        self.assertAlmostEqual(
            summary[
                "pushforward_total_variation_from_uniform_reachable_state"
            ],
            1.0 / 6.0,
        )

    def test_probability_rows_sum_to_one(self):
        for length in range(1, 7):
            rows, _ = checker.enumerate_rows(length)
            self.assertAlmostEqual(
                sum(row["word_probability"] for row in rows),
                1.0,
            )


if __name__ == "__main__":
    unittest.main()
