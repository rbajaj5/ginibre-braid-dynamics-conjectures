from __future__ import annotations

from pathlib import Path
import unittest

from scripts.check_gq2_style_braid_verifier import (
    SHADOWS,
    evaluate_fixtures,
    proof_artifact_ledger,
)


class GQ2StyleBraidVerifierTests(unittest.TestCase):
    def setUp(self) -> None:
        self.summaries, self.shadows = evaluate_fixtures()

    def test_exact_fixture_expectations(self) -> None:
        self.assertTrue(
            all(row["exact_expectation_passed"] for row in self.summaries)
        )

    def test_finite_mismatch_never_refutes_exact_equality(self) -> None:
        self.assertTrue(all(row["soundness_check"] for row in self.shadows))
        for row in self.summaries:
            if row["exact_b3_equal"]:
                self.assertEqual(row["finite_mismatch_count"], 0)

    def test_each_inequality_has_a_finite_witness(self) -> None:
        for row in self.summaries:
            if not row["exact_b3_equal"]:
                self.assertGreater(row["finite_mismatch_count"], 0)

    def test_central_fixture_exposes_low_level_collision(self) -> None:
        central = next(
            row for row in self.summaries
            if row["fixture"] == "central_matrix_collision"
        )
        self.assertTrue(central["matrix_only_equal"])
        self.assertFalse(central["exact_b3_equal"])

        rows = {
            (row["prime"], row["level"]): row
            for row in self.shadows
            if row["fixture"] == "central_matrix_collision"
        }
        self.assertTrue(rows[(2, 1)]["finite_shadow_equal"])
        self.assertTrue(rows[(2, 2)]["finite_shadow_equal"])
        self.assertFalse(rows[(2, 3)]["finite_shadow_equal"])

    def test_unequal_braids_do_not_imply_unequal_closures(self) -> None:
        for row in self.summaries:
            if not row["exact_b3_equal"]:
                self.assertEqual(
                    row["closure_conclusion"],
                    "no_conclusion_about_closure_equivalence",
                )

    def test_shadow_grid_and_formalization_gate(self) -> None:
        self.assertEqual(len(SHADOWS), 12)
        self.assertEqual(
            len(self.shadows),
            len(self.summaries) * len(SHADOWS),
        )
        ledger = proof_artifact_ledger()
        self.assertTrue(ledger)
        self.assertTrue(
            all(row["lean_formalization"] == "not_started" for row in ledger)
        )
        c50 = next(row for row in ledger if row["claim_id"] == "C50")
        self.assertEqual(c50["release_gate"], "no_theorem_claim")

    def test_ledger_artifact_paths_exist(self) -> None:
        root = Path(__file__).resolve().parents[1]
        for row in proof_artifact_ledger():
            self.assertTrue(
                (root / row["statement_or_proof_note"]).is_file(),
                row["statement_or_proof_note"],
            )
            self.assertTrue(
                (root / row["executable_checker"]).is_file(),
                row["executable_checker"],
            )


if __name__ == "__main__":
    unittest.main()
