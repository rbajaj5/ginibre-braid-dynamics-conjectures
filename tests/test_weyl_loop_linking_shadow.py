from __future__ import annotations

from scripts.check_weyl_loop_linking_shadow import evaluate_rows


def rows_by_name() -> dict[str, dict[str, object]]:
    return {row["fixture"]: row for row in evaluate_rows()}


def test_central_t36_calibration_has_222_pair_shadow() -> None:
    row = rows_by_name()["central_torus_link_representative"]
    assert row["closure_component_count"] == 3
    assert row["pure_pair_winding_vector"] == "[2, 2, 2]"
    assert row["same_sl2z_shadow_as_central"] is True


def test_commutator_is_nontrivial_but_pair_winding_invisible() -> None:
    row = rows_by_name()["zero_pair_winding_commutator"]
    assert row["pure_pair_winding_vector"] == "[0, 0, 0]"
    assert row["sl2z_shadow"] != "[[1, 0], [0, 1]]"


def test_same_222_shadow_does_not_determine_braid() -> None:
    row = rows_by_name()["same_linking_shadow_noncentral_braid"]
    assert row["pure_pair_winding_vector"] == "[2, 2, 2]"
    assert row["same_pair_shadow_as_222"] is True
    assert row["same_sl2z_shadow_as_central"] is False
