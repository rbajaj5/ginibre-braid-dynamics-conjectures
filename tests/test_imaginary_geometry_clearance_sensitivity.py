"""Tests for the CUDA clearance-sensitivity report statistics."""

from __future__ import annotations

import unittest

from gpu_imaginary_geometry_clearance_sensitivity import (
    rank_auc,
    stratified_rank_auc,
)


class ClearanceSensitivityStatisticsTests(unittest.TestCase):
    def test_rank_auc_handles_order_and_ties(self) -> None:
        self.assertEqual(rank_auc([0.0, 1.0], [False, True]), 1.0)
        self.assertEqual(rank_auc([1.0, 0.0], [False, True]), 0.0)
        self.assertEqual(rank_auc([1.0, 1.0], [False, True]), 0.5)

    def test_stratification_removes_regime_only_ranking(self) -> None:
        rows = []
        for label in (False, True, True, True):
            rows.append(
                {
                    "regime": "rough",
                    "integrated_frozen_path_angular_rate_bound": 10.0,
                    "descriptive_instability_probe": label,
                }
            )
        for label in (False, False, False, True):
            rows.append(
                {
                    "regime": "smooth",
                    "integrated_frozen_path_angular_rate_bound": 0.0,
                    "descriptive_instability_probe": label,
                }
            )
        pooled = rank_auc(
            [
                row["integrated_frozen_path_angular_rate_bound"]
                for row in rows
            ],
            [row["descriptive_instability_probe"] for row in rows],
        )
        stratified = stratified_rank_auc(rows, group_fields=("regime",))
        self.assertGreater(pooled, 0.5)
        self.assertEqual(stratified, 0.5)


if __name__ == "__main__":
    unittest.main()
