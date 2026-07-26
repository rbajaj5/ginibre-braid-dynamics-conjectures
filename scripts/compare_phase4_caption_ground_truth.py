"""Compare frozen Phase 4 candidates with the paper's caption Gauss codes."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(SCRIPT_DIR))

from check_literature_diagram_fixtures import sha256  # noqa: E402
from src.literature_diagram_automation import (  # noqa: E402
    compare_gauss_codes,
    parse_caption_texttt_code_from_tex,
)


def load_index(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def classify(row: dict) -> str:
    if row["runner_status"] != "success":
        return "runner_error"
    if not row["full_crossing_count_match"]:
        return "incomplete_crossing_reconstruction"
    if row["reconstruction_skipped_reason"] == "ambiguous_contacts_present":
        return "ambiguous_contact_reconstruction_skipped"
    if row["candidate_count"] == 0:
        return "no_structurally_valid_candidate"
    if (
        row["reference_equivalent_candidate_count"] == 1
        and row["candidate_count"] == 1
    ):
        return "unique_reference_equivalent"
    if (
        row["regina_success_count"] == 1
        and row["regina_reference_equivalent_count"] == 1
    ):
        return "unique_reference_after_regina"
    if row["reference_equivalent_candidate_count"] > 0:
        return "reference_present_but_ambiguous"
    if row["global_sign_flip_only_count"] > 0:
        return "global_sign_flip_only"
    return "valid_candidates_without_reference"


def write_report(rows: list[dict], candidate_rows: list[dict], output: Path) -> None:
    classifications: dict[str, int] = {}
    for row in rows:
        classifications[row["classification"]] = (
            classifications.get(row["classification"], 0) + 1
        )
    pz78 = next(row for row in rows if row["fixture_id"] == "PZ78")
    pz120 = next(row for row in rows if row["fixture_id"] == "PZ120")
    lines = [
        "# Improved Diagram Reconstruction Report",
        "",
        "## Scope",
        "",
        "This is a CPU Phase 4 audit of the 21 vector figures. Image-derived",
        "candidates were generated and checkpointed before the caption source",
        "was opened. Caption codes are used only in this post-freeze comparison.",
        "Every structurally valid candidate was passed directly to Regina.",
        "Complement recognition was deliberately omitted because it is unrelated",
        "to reconstruction completeness and caused an unbounded PZ78 smoke test.",
        "",
        "## Aggregate",
        "",
        f"- Figures processed: **{len(rows)}**.",
        f"- Candidate rows tested with Regina: **{len(candidate_rows)}**.",
        f"- Unique reference-equivalent full reconstructions: "
        f"**{classifications.get('unique_reference_equivalent', 0)}**.",
        f"- Unique reference after Regina filtering: "
        f"**{classifications.get('unique_reference_after_regina', 0)}**.",
        f"- Incomplete crossing reconstructions: "
        f"**{classifications.get('incomplete_crossing_reconstruction', 0)}**.",
        f"- Full-count figures with no valid candidate: "
        f"**{classifications.get('no_structurally_valid_candidate', 0)}**.",
        f"- Full-count figures conservatively skipped for ambiguous contacts: "
        f"**{classifications.get('ambiguous_contact_reconstruction_skipped', 0)}**.",
        "",
        "## Per Figure",
        "",
        "| Figure | Expected | Detected | Decodable | Assignments | Candidates | "
        "Regina success | Reference candidates | Classification |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['fixture_id']} | {row['expected_crossings']} | "
            f"{row['detected_intersection_count']} | "
            f"{row['decodable_crossing_count']} | "
            f"{row['assignments_evaluated']} | {row['candidate_count']} | "
            f"{row['regina_success_count']} | "
            f"{row['reference_equivalent_candidate_count']} | "
            f"{row['classification']} |"
        )
    lines.extend(
        [
            "",
            "## Branch-sensitive findings",
            "",
            f"- PZ78 emitted {pz78['candidate_count']} candidates. The caption-"
            "equivalent candidate is the only Regina-importable candidate; the",
            "competing branch has a transformed-interlacement odd-cycle",
            "certificate on vertices `{1, 2, 5}`.",
            f"- PZ120 emitted {pz120['candidate_count']} candidates from only "
            f"{pz120['decodable_crossing_count']} decodable crossings, versus "
            f"{pz120['expected_crossings']} expected crossings. Reconstruction",
            "was therefore stopped before branching; no partial-word Regina",
            "result is treated as evidence about the complete PZ120 projection.",
            "",
            "## Corrected validation language",
            "",
            "The transformed-interlacement certificate is one-sided. An odd",
            "cycle certifies Regina's non-bipartite rejection. A bipartite",
            "transformed graph does not prove that the original signed sequence",
            "passes Regina's other input checks. Randomized tests therefore count",
            "only successful imports and explicit non-bipartite rejections as",
            "comparable cases; other Regina exceptions are reported separately.",
            "",
            "## Claim boundary",
            "",
            "These are computational reconstruction results within a narrow",
            "orthogonal-raster model. They do not establish theorem-level",
            "uniqueness, Reidemeister height, or a general knot-diagram parser.",
        ]
    )
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    materials = REPO_ROOT / "audit_materials" / "fable_phase4"
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--fixture-index",
        type=Path,
        default=materials / "figure_index.csv",
    )
    parser.add_argument(
        "--caption-tex",
        type=Path,
        default=materials / "caption_ground_truth_locked" / "main.tex",
    )
    parser.add_argument(
        "--results-dir",
        type=Path,
        default=REPO_ROOT / "results" / "phase4_improved_reconstruction",
    )
    args = parser.parse_args()

    tex = args.caption_tex.read_text(encoding="utf-8")
    rows = []
    candidate_rows = []
    for fixture in load_index(args.fixture_index):
        fixture_id = fixture["figure_id"]
        reference = parse_caption_texttt_code_from_tex(tex, fixture_id)
        checkpoint_path = args.results_dir / "checkpoints" / f"{fixture_id}.json"
        checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
        expected_crossings = len(reference) // 2
        comparisons = []
        for candidate_rank, candidate in enumerate(
            checkpoint["unique_candidates"]
        ):
            comparison = compare_gauss_codes(
                candidate["gauss_code"],
                reference,
            )
            regina = candidate["regina_result"]
            record = {
                "fixture_id": fixture_id,
                "candidate_rank": candidate_rank,
                "candidate_crossings": len(candidate["gauss_code"]) // 2,
                "reference_equivalent": comparison["equivalent"],
                "orientation_reversed": comparison["orientation_reversed"],
                "rotation": comparison["rotation"],
                "global_sign_flip_only": (
                    comparison["global_sign_flip"]
                    and not comparison["equivalent"]
                ),
                "regina_import_status": regina.get("import_status"),
                "regina_error": regina.get("error", ""),
                "has_obstruction_certificate": (
                    candidate["obstruction_certificate"] is not None
                ),
            }
            candidate_rows.append(record)
            comparisons.append(record)

        row = {
            "fixture_id": fixture_id,
            "runner_status": checkpoint["status"],
            "runner_error": checkpoint["error"],
            "reconstruction_skipped_reason": checkpoint.get(
                "reconstruction_skipped_reason", ""
            ),
            "expected_crossings": expected_crossings,
            "detected_intersection_count": checkpoint.get(
                "detected_intersection_count", 0
            ),
            "decodable_crossing_count": checkpoint.get(
                "decodable_crossing_count", 0
            ),
            "full_crossing_count_match": (
                checkpoint.get("decodable_crossing_count")
                == expected_crossings
            ),
            "assignment_space_size": checkpoint.get(
                "assignment_space_size", 0
            ),
            "assignments_evaluated": checkpoint.get(
                "assignments_evaluated", 0
            ),
            "enumeration_complete": checkpoint.get(
                "enumeration_complete", False
            ),
            "candidate_count": len(comparisons),
            "regina_success_count": sum(
                record["regina_import_status"] == "success"
                for record in comparisons
            ),
            "reference_equivalent_candidate_count": sum(
                record["reference_equivalent"] for record in comparisons
            ),
            "regina_reference_equivalent_count": sum(
                record["reference_equivalent"]
                and record["regina_import_status"] == "success"
                for record in comparisons
            ),
            "global_sign_flip_only_count": sum(
                record["global_sign_flip_only"] for record in comparisons
            ),
        }
        row["classification"] = classify(row)
        rows.append(row)

    summary_path = args.results_dir / "caption_equivalence_results.csv"
    with summary_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    candidate_path = args.results_dir / "caption_candidate_comparisons.csv"
    with candidate_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(candidate_rows[0]),
        )
        writer.writeheader()
        writer.writerows(candidate_rows)

    write_report(
        rows,
        candidate_rows,
        args.results_dir / "IMPROVED_DIAGRAM_RECONSTRUCTION_REPORT.md",
    )
    manifest = {
        path.relative_to(args.results_dir).as_posix(): sha256(path)
        for path in sorted(args.results_dir.rglob("*"))
        if path.is_file() and path.name != "phase4_output_manifest.json"
    }
    (args.results_dir / "phase4_output_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({row["fixture_id"]: row["classification"] for row in rows}, indent=2))


if __name__ == "__main__":
    main()
