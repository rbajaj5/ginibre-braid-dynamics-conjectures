from __future__ import annotations

import csv
from pathlib import Path

import pytest

from scripts.audit_knot_idea_registry import (
    REGISTRY_FIELDS,
    audit_registry,
    load_registry,
)


def test_private_registry_is_cross_artifact_consistent() -> None:
    audit = audit_registry()
    assert audit["registry_ids_missing_from_long_form"] == []
    assert audit["long_form_ids_missing_from_registry"] == []
    assert audit["registry_ids_missing_from_proof_ledger"] == []
    assert audit["proof_ledger_ids_missing_from_registry"] == []
    assert audit["status_mismatches"] == []
    assert len(audit["rows"]) == 172
    assert len(audit["literature_rows"]) == 15
    ranks = {
        row["target_id"]: int(row["rank"])
        for row in audit["literature_rows"]
    }
    assert ranks["LQ3"] == 2
    assert ranks["LQ2"] == 4
    lq2 = next(
        row for row in audit["literature_rows"]
        if row["target_id"] == "LQ2"
    )
    assert "direction_ambiguity" in lq2["provenance"]


def test_registry_rejects_shifted_csv_fields(tmp_path: Path) -> None:
    path = tmp_path / "bad.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(REGISTRY_FIELDS)
        writer.writerow(
            [
                "T1",
                "comma",
                "shifted",
                "status",
                "object",
                "prediction",
                "route",
                "falsifier",
            ]
        )
    with pytest.raises(ValueError, match="overflow columns"):
        load_registry(path)


def test_registry_contains_latest_braid_claims() -> None:
    rows = {row["claim_id"]: row for row in load_registry()}
    assert rows["T91"]["status"] == "proved_exact_from_standard_results"
    assert rows["C66"]["status"] == "open"
    assert rows["T92"]["status"] == "proved_exact_from_published_result"
    assert rows["C67"]["status"] == "open"
    assert (
        rows["T101"]["status"]
        == "proved_exact_from_T58_and_standard_closure_conjugacy"
    )
    assert (
        rows["C68"]["status"]
        == "open_with_bounded_exact_no_counterexample"
    )
    assert rows["T102"]["status"] == "proved_exact_from_standard_results"
    assert rows["C69"]["status"] == "open_application_question"
