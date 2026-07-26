"""Benchmark image-to-Gauss extraction on all coded figures in one paper."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import re
import sys
import tempfile

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(SCRIPT_DIR))

from check_literature_diagram_fixtures import (  # noqa: E402
    PAPER_URL,
    find_pdftoppm,
    obtain_source,
    render_figure,
    sha256,
)
from src.literature_diagram_automation import (  # noqa: E402
    compare_gauss_codes,
    detect_orthogonal_crossings,
    parse_caption_texttt_code_from_tex,
    reconstruct_orthogonal_gauss_code,
    validate_gauss_code,
)


def coded_figure_names(tex: str) -> list[str]:
    names = []
    pattern = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")
    for include in pattern.finditer(tex):
        figure_end = tex.find(r"\end{figure}", include.end())
        if figure_end < 0:
            continue
        block = tex[include.end() : figure_end]
        if r"\texttt{" in block or "Gauss code:" in block:
            names.append(include.group(1))
    return names


def write_report(rows: list[dict], output: Path) -> None:
    count_pass = sum(row["crossing_count_matches"] for row in rows)
    reconstruction_ready = sum(
        row["successful_reconstruction_count"] > 0 for row in rows
    )
    unique_match = sum(row["unique_reference_match"] for row in rows)
    candidate_match = sum(row["reference_in_candidate_set"] for row in rows)
    ambiguous = [
        row["figure_id"]
        for row in rows
        if row["candidate_count"] > 1
    ]
    failed_counts = [
        row["figure_id"]
        for row in rows
        if not row["crossing_count_matches"]
    ]
    lines = [
        "# Literature Diagram Extraction Benchmark",
        "",
        "## Scope",
        "",
        f"All coded vector figures in [Hard Diagrams of the Unknot]({PAPER_URL})",
        "were rendered at 300 DPI and processed without using caption text as",
        "the image input or as a reconstruction gate. Caption Gauss codes serve",
        "as fixture answers after image reconstruction.",
        "",
        "This is an in-sample supervised calibration benchmark: the traversal",
        "logic and this fixture set were developed together. It is not an",
        "independent generalization test or a Reidemeister-height computation.",
        "",
        "## Aggregate",
        "",
        f"- Coded figures processed: **{len(rows)}**.",
        f"- Provisional decodable-crossing count matches: **{count_pass}/{len(rows)}**.",
        "- At least one structurally valid image candidate, including partial "
        f"rows: **{reconstruction_ready}/{len(rows)}**.",
        f"- Unique exact Gauss reconstructions: **{unique_match}/{len(rows)}**.",
        f"- Reference present in emitted candidate set: **{candidate_match}/{len(rows)}**.",
        f"- Multi-candidate raster ambiguities: `{ambiguous}`.",
        f"- Crossing-count failures: `{failed_counts}`.",
        "",
        "## Per Figure",
        "",
        "| Figure | Expected | Intersections | Decodable crossings | Ambiguous contacts | Valid candidates | Unique match | Reference in set | Status |",
        "| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['figure_id']} | {row['expected_crossings']} | "
            f"{row['detected_intersections']} | "
            f"{row['decodable_crossings']} | "
            f"{row['ambiguous_contacts']} | {row['candidate_count']} | "
            f"{row['unique_reference_match']} | "
            f"{row['reference_in_candidate_set']} | "
            f"{row['status']} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "A unique match means the raster alone determined the same signed",
            "Gauss sequence up to basepoint, traversal orientation, and crossing",
            "relabeling. A candidate-set match means raster geometry lost a local",
            "strand pairing, but exhaustive local branching retained the intended",
            "code. Failure means the current orthogonal-gap assumptions or local",
            "branch model were insufficient.",
            "",
            "The decodable-crossing count is provisional rather than a topology",
            "certificate. In the FHW pair, one missed diagonal crossing and one",
            "false four-way contact cancel numerically. The invalid junction graph",
            "correctly prevents those rows from becoming Gauss candidates.",
            "",
            "Haken and PZ120 emit structurally balanced codes for only the small",
            "subset of crossings understood by this detector. They remain failed",
            "full-diagram rows because their decodable counts do not match the",
            "caption fixtures.",
            "",
            "No failed or ambiguous image is silently repaired from its caption.",
            "",
        ]
    )
    output.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--pdftoppm")
    parser.add_argument("--dpi", type=int, default=300)
    args = parser.parse_args()

    output_dir = (
        args.output_dir
        if args.output_dir
        else REPO_ROOT / "results" / "literature_diagram_benchmark"
    ).resolve()
    generated = output_dir / "generated"
    generated.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="knot-paper-benchmark-") as temporary:
        source_dir, source_metadata = obtain_source(
            args.source_dir,
            Path(temporary),
        )
        tex = (source_dir / "main.tex").read_text(encoding="utf-8")
        renderer = find_pdftoppm(args.pdftoppm)
        rows = []
        details = []
        for figure_id in coded_figure_names(tex):
            figure_pdf = source_dir / f"{figure_id}.pdf"
            if not figure_pdf.exists():
                continue
            reference = parse_caption_texttt_code_from_tex(tex, figure_id)
            expected = max(abs(value) for value in reference)
            validation = validate_gauss_code(reference, expected)
            rendered = render_figure(
                renderer,
                figure_pdf,
                generated / figure_id,
                args.dpi,
            )
            crossing_result = detect_orthogonal_crossings(
                rendered,
                dpi=args.dpi,
                overlay_path=generated / f"{figure_id}_crossings.png",
            )
            decodable_crossings = [
                candidate
                for candidate in crossing_result["candidates"]
                if candidate["over_orientation_confidence"] >= 0.10
            ]
            candidates = []
            errors = []
            if decodable_crossings:
                first = reconstruct_orthogonal_gauss_code(
                    rendered,
                    decodable_crossings,
                    dpi=args.dpi,
                    overlap_pairing_index=0,
                )
                candidates.append(first)
                if first["tangential_overlap_corridors"]:
                    candidates.append(
                        reconstruct_orthogonal_gauss_code(
                            rendered,
                            decodable_crossings,
                            dpi=args.dpi,
                            overlap_pairing_index=1,
                        )
                    )
                for candidate in candidates:
                    candidate["reference_comparison"] = compare_gauss_codes(
                        candidate["gauss_code"],
                        reference,
                    )
                    errors.extend(candidate["errors"])
            else:
                errors.append("no decodable image crossings")

            successful_candidates = [
                candidate
                for candidate in candidates
                if candidate["status"] == "success"
            ]
            matches = [
                candidate
                for candidate in successful_candidates
                if candidate["reference_comparison"]["equivalent"]
            ]
            overlap_corridors = max(
                (
                    candidate["tangential_overlap_corridors"]
                    for candidate in candidates
                ),
                default=0,
            )
            row = {
                "figure_id": figure_id,
                "expected_crossings": expected,
                "detected_intersections": crossing_result["crossing_count"],
                "decodable_crossings": len(decodable_crossings),
                "ambiguous_contacts": (
                    crossing_result["crossing_count"]
                    - len(decodable_crossings)
                ),
                "crossing_count_matches": (
                    len(decodable_crossings) == expected
                ),
                "reconstruction_attempt_count": len(candidates),
                "successful_reconstruction_count": len(
                    successful_candidates
                ),
                "candidate_count": len(successful_candidates),
                "unique_reference_match": (
                    len(successful_candidates) == 1 and len(matches) == 1
                ),
                "reference_in_candidate_set": bool(matches),
                "overlap_corridors": overlap_corridors,
                "status": (
                    "unique_match"
                    if len(successful_candidates) == 1
                    and len(matches) == 1
                    else "ambiguous_match"
                    if matches
                    else "failed"
                ),
                "errors": " | ".join(errors),
            }
            rows.append(row)
            details.append(
                {
                    **row,
                    "figure_pdf_sha256": sha256(figure_pdf),
                    "rendered_png_sha256": sha256(rendered),
                    "reference_gauss_code": reference,
                    "reference_validation": validation,
                    "crossing_result": crossing_result,
                    "reconstruction_candidates": candidates,
                }
            )

    columns = list(rows[0])
    with (output_dir / "diagram_extraction_benchmark.csv").open(
        "w", encoding="utf-8", newline=""
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    (output_dir / "diagram_extraction_benchmark.json").write_text(
        json.dumps(
            {
                "paper_url": PAPER_URL,
                "source": source_metadata,
                "dpi": args.dpi,
                "figures": details,
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    write_report(
        rows,
        output_dir / "LITERATURE_DIAGRAM_EXTRACTION_BENCHMARK.md",
    )
    print(
        json.dumps(
            {
                "figures": len(rows),
                "count_pass": sum(
                    row["crossing_count_matches"] for row in rows
                ),
                "unique_match": sum(
                    row["unique_reference_match"] for row in rows
                ),
                "candidate_match": sum(
                    row["reference_in_candidate_set"] for row in rows
                ),
                "output_dir": str(output_dir),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
