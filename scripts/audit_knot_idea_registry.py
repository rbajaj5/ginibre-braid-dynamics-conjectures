"""Audit consistency and evidence boundaries across the research idea registry."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "results" / "knot_idea_registry_audit"
REGISTRY_FIELDS = (
    "claim_id",
    "title",
    "status",
    "primary_object",
    "testable_prediction",
    "proposed_proof_route",
    "falsifier",
)


def load_registry(path: Path = ROOT / "conjectures.csv") -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != REGISTRY_FIELDS:
            raise ValueError("conjecture registry header does not match schema")
        rows = list(reader)
    for line_number, row in enumerate(rows, start=2):
        if None in row:
            raise ValueError(
                f"registry row {line_number} has overflow columns: {row[None]}"
            )
        missing = [field for field in REGISTRY_FIELDS if not row[field].strip()]
        if missing:
            raise ValueError(
                f"registry row {line_number} has blank fields: {missing}"
            )
    ids = [row["claim_id"] for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError("conjecture registry contains duplicate claim IDs")
    return rows


def parse_conjecture_headings(
    path: Path = ROOT / "CONJECTURES.md",
) -> dict[str, str]:
    pattern = re.compile(r"^## ([TC]\d+)\. (.+)$", re.MULTILINE)
    headings = dict(pattern.findall(path.read_text(encoding="utf-8")))
    if not headings:
        raise ValueError("no theorem or conjecture headings found")
    return headings


def parse_proof_status(
    path: Path = ROOT / "PROOF_STATUS.md",
) -> dict[str, str]:
    rows: dict[str, str] = {}
    line_pattern = re.compile(r"^\| ([TC]\d+) \|")
    status_pattern = re.compile(r"\| `([^`]+)` \| [^|]*\|$")
    for line in path.read_text(encoding="utf-8").splitlines():
        match = line_pattern.match(line)
        if not match:
            continue
        status_match = status_pattern.search(line)
        if status_match is None:
            raise ValueError(f"cannot parse proof status row: {line}")
        claim_id = match.group(1)
        if claim_id in rows:
            raise ValueError(f"duplicate proof status row: {claim_id}")
        rows[claim_id] = status_match.group(1)
    if not rows:
        raise ValueError("no theorem or conjecture proof-status rows found")
    return rows


def load_literature_queue(
    path: Path = ROOT / "references" / "conjecture_source_index_v2.csv",
) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    ranks = [int(row["rank"]) for row in rows]
    if ranks != list(range(1, len(rows) + 1)):
        raise ValueError("literature queue ranks are not contiguous and ordered")
    target_ids = [row["target_id"] for row in rows]
    if len(target_ids) != len(set(target_ids)):
        raise ValueError("literature queue contains duplicate target IDs")
    return rows


def status_class(status: str) -> str:
    if (
        status.startswith("open")
        or status.startswith("published_open")
        or status.startswith("research_question")
        or status.startswith("equivalent_to_")
    ):
        return "open_or_research"
    if status.startswith("standard_theorem"):
        return "standard"
    if status.startswith("empirically_") or status.startswith("verified_bounded"):
        return "bounded_or_empirical"
    if status.startswith("correction_"):
        return "correction"
    if status.startswith("proved_exact"):
        return "proved_or_derived"
    return "other"


def audit_registry() -> dict[str, Any]:
    registry = load_registry()
    headings = parse_conjecture_headings()
    proof_status = parse_proof_status()
    literature = load_literature_queue()
    registry_by_id = {row["claim_id"]: row for row in registry}

    registry_ids = set(registry_by_id)
    heading_ids = set(headings)
    proof_ids = set(proof_status)
    status_mismatches = [
        {
            "claim_id": claim_id,
            "registry_status": registry_by_id[claim_id]["status"],
            "proof_status": proof_status[claim_id],
        }
        for claim_id in sorted(registry_ids & proof_ids)
        if registry_by_id[claim_id]["status"] != proof_status[claim_id]
    ]
    rows = [
        {
            **row,
            "claim_family": (
                "theorem_or_derived_result"
                if row["claim_id"].startswith("T")
                else "conjecture_or_question"
            ),
            "status_class": status_class(row["status"]),
            "has_long_form_section": row["claim_id"] in headings,
            "has_proof_status_row": row["claim_id"] in proof_status,
            "status_matches_proof_ledger": (
                row["claim_id"] in proof_status
                and row["status"] == proof_status[row["claim_id"]]
            ),
        }
        for row in registry
    ]
    return {
        "rows": rows,
        "literature_rows": literature,
        "registry_ids_missing_from_long_form": sorted(
            registry_ids - heading_ids
        ),
        "long_form_ids_missing_from_registry": sorted(
            heading_ids - registry_ids
        ),
        "registry_ids_missing_from_proof_ledger": sorted(
            registry_ids - proof_ids
        ),
        "proof_ledger_ids_missing_from_registry": sorted(
            proof_ids - registry_ids
        ),
        "status_mismatches": status_mismatches,
    }


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def report_text(audit: dict[str, Any]) -> str:
    rows = audit["rows"]
    literature = audit["literature_rows"]
    status_counts: dict[str, int] = {}
    for row in rows:
        status_counts[row["status_class"]] = (
            status_counts.get(row["status_class"], 0) + 1
        )
    consistency_passed = not any(
        (
            audit["registry_ids_missing_from_long_form"],
            audit["long_form_ids_missing_from_registry"],
            audit["registry_ids_missing_from_proof_ledger"],
            audit["proof_ledger_ids_missing_from_registry"],
            audit["status_mismatches"],
        )
    )
    top_targets = "\n".join(
        f"| {row['rank']} | `{row['target_id']}` | "
        f"{row['short_name']} | `{row['current_status']}` |"
        for row in literature[:5]
    )
    return f"""# Knot-Idea Registry Audit

## Result

- Registry claims: **{len(rows)}**
- Theorem/result rows: **{sum(
    row["claim_id"].startswith("T") for row in rows
)}**
- Conjecture/question rows: **{sum(
    row["claim_id"].startswith("C") for row in rows
)}**
- Ranked literature targets: **{len(literature)}**
- Cross-artifact ID and status consistency: **{consistency_passed}**

The audit compares `conjectures.csv`, `CONJECTURES.md`, `PROOF_STATUS.md`, and
the ranked primary-source index. It rejects overflow columns, blank schema
fields, duplicate IDs, missing ledger entries, status drift, and broken rank
sequences.

## Status Boundary

| Class | Count |
| --- | ---: |
{chr(10).join(
    f"| `{name}` | {count} |"
    for name, count in sorted(status_counts.items())
)}

These classes are bookkeeping categories, not novelty claims. In particular,
`proved_or_derived` includes elementary deductions and specializations of
published results. It does not mean the literature has been exhaustively
searched for prior occurrence.

## Highest-Ranked Literature Targets

| Rank | ID | Target | Current state |
| ---: | --- | --- | --- |
{top_targets}

The queue remains ordered toward exact or symbolic work. `LQ1` has bounded
exhaustive evidence, two proved infinite families, the low-syllable corollary
T101, and the explicit four-odd-block target C68. `LQ3` is the highest-ranked
unimplemented symbolic target, but its first new layer begins at order four:
the `c2` and `v3` moment calculations are already published. `C50` has a
restricted embedding-family bound but lacks an ambient-isotopy-stable
lower-bound mechanism. `LQ2` is held behind a formulation gate because its
printed direction is immediate while the surrounding paragraph asks for the
converse.

## Repairs In This Pass

- Quoted comma-bearing `T83`, `T84`, and `C61` fields so their CSV columns no
  longer shift.
- Added `T91` through `T100` and `C66` through `C67`, which were present in
  both Markdown ledgers but absent from the CSV registry.
- Synchronized `C49`'s still-open status with its declared regular-regime
  progress; this does not close Pardon's polygonal-approximation question.
- Added T101's exact cyclic-syllable reduction and C68's falsifiable
  four-odd-block product-domination target.
- Added T102's standard four-color weighted-selection corollary and C69's
  explicit planarity gate for route-conflict applications.
- Corrected LQ3's protocol so known `c2` and `v3` moments are calibration,
  while new symbolic work starts with a frozen order-four basis.
- Added this regression gate so future ledger additions cannot silently omit
  the machine-readable registry.

## Mathematical Decision

No published conjecture was promoted to proved. T101 records an elementary
corollary of T58, T102 records a standard Four Color Theorem corollary, and
C68-C69 remain open.
The ranking did change: `LQ3` now precedes `LQ2`. The meander source must be
disambiguated before enumeration. Its literal printed direction has
`c(L)<=m(L)` by definition, while the preceding paragraph motivates the
converse. See `MEANDER_CROSSING_DIRECTION_AUDIT.md`. The strongest next
unimplemented Petaluma target is an order-four basis calculation, not a repeat
of the published `c2` and `v3` moments. See
`PETALUMA_FINITE_TYPE_SCOPE_AUDIT.md`.

## Claim Boundary

- New knot theorem from this audit: `false`
- New Four Color proof: `false`
- Registry integrity gate: `passed`
"""


def main() -> None:
    audit = audit_registry()
    consistency_passed = not any(
        (
            audit["registry_ids_missing_from_long_form"],
            audit["long_form_ids_missing_from_registry"],
            audit["registry_ids_missing_from_proof_ledger"],
            audit["proof_ledger_ids_missing_from_registry"],
            audit["status_mismatches"],
        )
    )
    if not consistency_passed:
        raise SystemExit("registry consistency audit failed")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUTPUT_DIR / "knot_idea_registry_rows.csv", audit["rows"])
    payload = {
        "registry_claims": len(audit["rows"]),
        "theorem_or_result_rows": sum(
            row["claim_id"].startswith("T") for row in audit["rows"]
        ),
        "conjecture_or_question_rows": sum(
            row["claim_id"].startswith("C") for row in audit["rows"]
        ),
        "ranked_literature_targets": len(audit["literature_rows"]),
        "cross_artifact_consistency_passed": consistency_passed,
        "new_knot_theorem": False,
        "ranking_changed": True,
    }
    (OUTPUT_DIR / "knot_idea_registry_audit.json").write_text(
        json.dumps(payload, indent=2) + "\n",
        encoding="utf-8",
    )
    (OUTPUT_DIR / "KNOT_IDEA_REGISTRY_AUDIT.md").write_text(
        report_text(audit),
        encoding="utf-8",
    )
    print(
        f"audited {payload['registry_claims']} claims and "
        f"{payload['ranked_literature_targets']} literature targets"
    )


if __name__ == "__main__":
    main()
