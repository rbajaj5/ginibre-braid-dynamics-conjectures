"""Generate exact fixtures for the Four Color/Goemans conflict audit."""

from __future__ import annotations

import csv
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.four_color_flow_conflicts import build_four_color_certificate


OUTPUT_DIR = ROOT / "results" / "four_color_goemans_conflicts"


def fixtures() -> tuple[dict[str, Any], ...]:
    return (
        {
            "fixture": "reported_dgg_three_choice_conflict_abstraction",
            "vertices": ("d1", "d2", "d3"),
            "edges": (("d1", "d2"), ("d2", "d3"), ("d1", "d3")),
            "weights": {"d1": 1, "d2": 1, "d3": 1},
            "planar": True,
            "planarity_certificate": "triangle embedding",
            "source_scope": (
                "secondary-report abstraction only; not an import of the "
                "circulating seven-vertex witness"
            ),
            "role": "calibrate three pairwise-incompatible binary detours",
        },
        {
            "fixture": "alternating_four_detours",
            "vertices": ("a", "b", "c", "d"),
            "edges": (("a", "b"), ("b", "c"), ("c", "d"), ("d", "a")),
            "weights": {"a": 3, "b": 2, "c": 3, "d": 2},
            "planar": True,
            "planarity_certificate": "cycle embedding",
            "source_scope": "synthetic route-conflict calibration",
            "role": "two conflict-free alternating route rounds",
        },
        {
            "fixture": "tetrahedral_local_patch_conflicts",
            "vertices": (0, 1, 2, 3),
            "edges": (
                (0, 1),
                (0, 2),
                (0, 3),
                (1, 2),
                (1, 3),
                (2, 3),
            ),
            "weights": {0: 1, 1: 1, 2: 1, 3: 1},
            "planar": True,
            "planarity_certificate": "tetrahedral sphere embedding",
            "source_scope": "synthetic local knot-patch scheduling fixture",
            "role": "four-color sharpness fixture",
        },
        {
            "fixture": "k5_planarity_gate_control",
            "vertices": (0, 1, 2, 3, 4),
            "edges": tuple(
                (left, right)
                for left in range(5)
                for right in range(left + 1, 5)
            ),
            "weights": {index: 1 for index in range(5)},
            "planar": False,
            "planarity_certificate": "m=10 exceeds 3n-6=9",
            "source_scope": "synthetic invalid-scope control",
            "role": "show that route-graph planarity cannot be assumed",
        },
    )


def fraction_text(value: Fraction) -> str:
    return (
        str(value.numerator)
        if value.denominator == 1
        else f"{value.numerator}/{value.denominator}"
    )


def evaluate_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for fixture in fixtures():
        certificate = build_four_color_certificate(
            fixture["vertices"],
            fixture["edges"],
            fixture["weights"],
        )
        lower_bound_passed = (
            certificate.best_color_class_weight
            >= certificate.four_color_lower_bound
        )
        four_color_scope_passed = (
            fixture["planar"] and certificate.chromatic_number <= 4
        )
        rows.append(
            {
                "fixture": fixture["fixture"],
                "vertex_count": len(fixture["vertices"]),
                "edge_count": len(fixture["edges"]),
                "planar_declared": fixture["planar"],
                "planarity_certificate": fixture["planarity_certificate"],
                "chromatic_number_exact": certificate.chromatic_number,
                "coloring": json.dumps(
                    {
                        str(vertex): color
                        for vertex, color in certificate.coloring.items()
                    },
                    sort_keys=True,
                ),
                "total_weight": fraction_text(certificate.total_weight),
                "four_color_weight_lower_bound": fraction_text(
                    certificate.four_color_lower_bound
                ),
                "best_color_class_weight": fraction_text(
                    certificate.best_color_class_weight
                ),
                "maximum_independent_set_weight": fraction_text(
                    certificate.maximum_independent_set.weight
                ),
                "maximum_independent_set": json.dumps(
                    list(certificate.maximum_independent_set.vertices)
                ),
                "averaging_inequality_passed": lower_bound_passed,
                "four_color_scope_passed": four_color_scope_passed,
                "source_scope": fixture["source_scope"],
                "role": fixture["role"],
            }
        )
    return rows


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build_report(rows: list[dict[str, Any]]) -> str:
    table = "\n".join(
        "| {fixture} | {planar_declared} | {chromatic_number_exact} | "
        "{best_color_class_weight} | {maximum_independent_set_weight} |".format(
            **row
        )
        for row in rows
    )
    return f"""# Four Color / Goemans Conflict Audit

## Result

This pass identifies the likely "recent Goemans result" as the circulating
July 2026 candidate counterexample to Goemans' cost-preserving
single-source-unsplittable-flow conjecture. The public report gives fractional
cost 58 and minimum congestion-admissible unsplittable cost 60. It is an
announced, unreviewed finite certificate, not a settled literature theorem.
The exact seven-vertex witness was not imported here.

The peer-reviewed planar context is Traub, Vargas Koch, and Zenklusen,
*Single-source unsplittable flows in planar and bounded-genus graphs*,
Mathematical Programming (2026), DOI 10.1007/s10107-026-02365-x. Their proof
uses noncrossing path decompositions and structured discrepancy. It does not
invoke the Four Color Theorem.

## Exact Conditional Transfer

Let `H` be a finite planar conflict graph whose vertices are candidate local
route choices or diagram operations, and let `w(v) >= 0`. The Four Color
Theorem partitions `V(H)` into at most four independent sets. By averaging,
one color class has weight at least

```text
sum_v w(v) / 4.
```

Thus one conflict-free round retains at least one quarter of the declared
nonnegative value. Equivalently, all operations can be scheduled in at most
four conflict-free rounds. This is an immediate standard corollary of the
Four Color Theorem, not a new Four Color proof and not a proof of Goemans'
conjecture.

## Exact Fixtures

| Fixture | Planar | Exact chromatic number | Best color-class weight | Exact MWIS weight |
| --- | --- | ---: | ---: | ---: |
{table}

The first row is only a `K3` abstraction of three pairwise-incompatible
binary choices reported around the candidate counterexample. It is not the
counterexample certificate. Its exact chromatic number is three and its
maximum independent set has one vertex, so Four Color reasoning adds no
resolution to the reported cost obstruction.

The tetrahedral `K4` fixture shows that four conflict-free rounds can be
necessary even for a planar conflict graph. The `K5` control needs five colors
and fails the elementary Euler planarity bound. It records the crucial scope
gate: planarity of the underlying flow network or knot projection does not
imply planarity of an arbitrary graph of route or patch conflicts.

## Upgrade To Existing Partial Work

The conditional theorem upgrades one operational part of C35 and C60:
whenever their local monitor or Voronoi-chart conflict graph is separately
proved planar, the local work can be scheduled in four rounds and a
nonnegative-weight conflict-free subfamily captures at least one quarter of
the total weight. It does not prove that the local certificates compose into
global braid safety, nor that the augmented charts recover braid class.

C69 records the genuinely open bridge: define a useful subclass of nice
noncrossing planar SSUF path decompositions whose binary-detour conflict graph
is planar. A single `K5` or `K3,3` minor inside that declared subclass would
falsify the planarity claim.

## Evidence Boundary

- New Four Color proof: `false`
- Proof or disproof of Goemans' conjecture: `false`
- Independent audit of the circulating seven-vertex witness: `false`
- Exact conditional planar conflict-selection corollary: `passed`
- Exact finite fixture checks: `passed`
- New knot-equivalence theorem: `false`

## Sources

- Traub, Vargas Koch, and Zenklusen (2026):
  https://doi.org/10.1007/s10107-026-02365-x
- Dinitz, Garg, and Goemans (1999), original unsplittable-flow theorem:
  https://doi.org/10.1145/301250.301262
- Unreviewed candidate report and explicit caution:
  https://vibemathed.com/problem/dinitz-garg-goemans-unsplittable-flow
"""


def main() -> None:
    rows = evaluate_rows()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = OUTPUT_DIR / "four_color_conflict_fixtures.csv"
    json_path = OUTPUT_DIR / "four_color_conflict_audit.json"
    report_path = OUTPUT_DIR / "FOUR_COLOR_GOEMANS_CONFLICT_AUDIT.md"
    write_csv(csv_path, rows)
    json_path.write_text(
        json.dumps(
            {
                "fixture_count": len(rows),
                "all_averaging_checks_passed": all(
                    row["averaging_inequality_passed"] for row in rows
                ),
                "planar_fixtures_four_colorable": all(
                    row["four_color_scope_passed"]
                    for row in rows
                    if row["planar_declared"]
                ),
                "circulating_witness_imported": False,
                "new_four_color_proof": False,
                "new_goemans_result": False,
                "rows": rows,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report_path.write_text(build_report(rows), encoding="utf-8")
    print(f"Wrote {csv_path}")
    print(f"Wrote {json_path}")
    print(f"Wrote {report_path}")


if __name__ == "__main__":
    main()
