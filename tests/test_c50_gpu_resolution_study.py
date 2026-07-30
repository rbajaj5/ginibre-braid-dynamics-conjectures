from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.assemble_c50_gpu_resolution_study import (  # noqa: E402
    EXPECTED_Q,
    assemble,
    log_log_slope,
)


class C50GpuResolutionStudyTests(unittest.TestCase):
    def test_adaptive_selection_is_complete_and_resolution_ordered(
        self,
    ) -> None:
        rows = assemble()
        self.assertEqual(tuple(row["q"] for row in rows), EXPECTED_Q)
        for row in rows:
            self.assertGreaterEqual(
                row["validation_samples"], row["optimization_samples"]
            )
            self.assertLess(
                row["candidate_sampled_distortion"],
                row["standard_sampled_distortion"],
            )
            self.assertTrue(row["analytic_isotopy_family"])
            self.assertTrue(row["sampled_only_not_certified_distortion"])

    def test_improvement_peaks_at_q25_and_q49_remains_sensitive(
        self,
    ) -> None:
        rows = assemble()
        best = max(
            rows, key=lambda row: row["standard_over_candidate_ratio"]
        )
        self.assertEqual(best["q"], 25)
        q49 = next(row for row in rows if row["q"] == 49)
        self.assertEqual(q49["resolution_label"], "sensitive_over_5pct")

    def test_finite_slopes_do_not_imply_bounded_distortion(self) -> None:
        rows = assemble()
        candidate_slope = log_log_slope(
            rows, "candidate_sampled_distortion"
        )
        self.assertGreater(candidate_slope, 0)
        self.assertGreater(
            rows[-1]["candidate_sampled_distortion"],
            rows[0]["candidate_sampled_distortion"],
        )


if __name__ == "__main__":
    unittest.main()
