from __future__ import annotations

from fractions import Fraction

import pytest

from scripts.check_four_color_goemans_conflicts import evaluate_rows
from src.four_color_flow_conflicts import (
    adjacency_map,
    build_four_color_certificate,
    verify_coloring,
)


def rows_by_fixture() -> dict[str, dict[str, object]]:
    return {row["fixture"]: row for row in evaluate_rows()}


def test_reported_triangle_abstraction_is_exactly_three_colorable() -> None:
    row = rows_by_fixture()[
        "reported_dgg_three_choice_conflict_abstraction"
    ]
    assert row["chromatic_number_exact"] == 3
    assert row["maximum_independent_set_weight"] == "1"
    assert row["source_scope"].startswith("secondary-report abstraction")


def test_k4_is_planar_four_color_sharp_fixture() -> None:
    row = rows_by_fixture()["tetrahedral_local_patch_conflicts"]
    assert row["planar_declared"] is True
    assert row["chromatic_number_exact"] == 4
    assert row["four_color_weight_lower_bound"] == "1"
    assert row["maximum_independent_set_weight"] == "1"


def test_k5_control_blocks_unconditional_four_color_transfer() -> None:
    row = rows_by_fixture()["k5_planarity_gate_control"]
    assert row["planar_declared"] is False
    assert row["chromatic_number_exact"] == 5
    assert row["four_color_scope_passed"] is False


def test_weighted_cycle_has_stronger_independent_selection() -> None:
    row = rows_by_fixture()["alternating_four_detours"]
    assert row["chromatic_number_exact"] == 2
    assert row["best_color_class_weight"] == "6"
    assert row["maximum_independent_set_weight"] == "6"


def test_coloring_certificate_and_nonnegative_weight_gate() -> None:
    vertices = ("x", "y")
    edges = (("x", "y"),)
    certificate = build_four_color_certificate(
        vertices,
        edges,
        {"x": Fraction(3, 2), "y": 1},
    )
    adjacency = adjacency_map(vertices, edges)
    assert verify_coloring(adjacency, certificate.coloring)
    assert certificate.four_color_lower_bound == Fraction(5, 8)
    with pytest.raises(ValueError, match="nonnegative"):
        build_four_color_certificate(vertices, edges, {"x": -1, "y": 1})
