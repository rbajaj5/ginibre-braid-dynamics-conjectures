from __future__ import annotations

import csv
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "braid_wavelet_quantum_pilot"


def read_csv(name: str) -> list[dict[str, str]]:
    with (RESULTS / name).open(newline="", encoding="utf-8") as handle:
        return [dict(row) for row in csv.DictReader(handle)]


class BraidWaveletPilotTests(unittest.TestCase):
    def test_declared_exhaustive_corpora_are_complete(self) -> None:
        rows = {
            row["corpus"]: row
            for row in read_csv("wavelet_collision_summary.csv")
        }
        self.assertEqual(int(rows["signed_exhaustive"]["word_count"]), 4**8)
        self.assertEqual(
            int(rows["positive_exhaustive"]["word_count"]), 2**16
        )
        self.assertEqual(
            rows["signed_exhaustive"][
                "wavelet_fingerprint_is_braid_invariant"
            ],
            "False",
        )

    def test_relation_fixture_has_equal_unitary_and_distinct_descriptor(
        self,
    ) -> None:
        rows = {
            row["fixture"]: row
            for row in read_csv("braid_wavelet_motif_fixtures.csv")
        }
        left = rows["braid_relation_left"]
        right = rows["braid_relation_right"]
        self.assertLess(
            float(left["relation_pair_unitary_max_error"]), 1e-12
        )
        self.assertEqual(
            left["relation_pair_unitary_max_error"],
            right["relation_pair_unitary_max_error"],
        )
        self.assertNotEqual(
            json.loads(left["d4_cycle_spun_fingerprint"]),
            json.loads(right["d4_cycle_spun_fingerprint"]),
        )

    def test_compilation_rows_remain_probe_only(self) -> None:
        rows = read_csv("fibonacci_target_compilation.csv")
        self.assertTrue(rows)
        self.assertTrue(all(row["probe_only"] == "True" for row in rows))
        self.assertEqual(
            {row["target_gate"] for row in rows},
            {"identity", "pauli_x", "hadamard", "phase_t"},
        )


if __name__ == "__main__":
    unittest.main()
