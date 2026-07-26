"""Checkpointed Phase 4 image-first reconstruction runner.

The runner renders the published vector fixtures, enumerates independent
corridor and tangency choices, deduplicates structurally valid Gauss codes,
and sends every unique candidate directly to Regina. It never reads the
caption ground truth.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys
import time

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(SCRIPT_DIR))

from check_literature_diagram_fixtures import (  # noqa: E402
    find_pdftoppm,
    render_figure,
    sha256,
)
from src.literature_diagram_automation import (  # noqa: E402
    canonical_gauss_form,
    detect_orthogonal_crossings,
    enumerate_branched_reconstructions,
    realizability_certificate,
)

RUNNER_SCHEMA = "phase4-improved-runner-v5"


def load_fixture_index(index_path: Path) -> list[dict[str, str]]:
    with index_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    required = {"figure_id", "filename"}
    if not rows or not required.issubset(rows[0]):
        raise ValueError(f"fixture index must contain {sorted(required)}")
    return rows


def regina_check(code: list[int], *, check_solid_torus: bool) -> dict:
    import regina

    started = time.perf_counter()
    result = {
        "import_status": "error",
        "regina_version": regina.versionString(),
        "error": "",
    }
    try:
        link = regina.Link.fromGauss(code)
        result.update(
            {
                "import_status": "success",
                "diagram_crossing_count": link.size(),
                "component_count": link.countComponents(),
                "is_classical": link.isClassical(),
            }
        )
        if (
            check_solid_torus
            and result["component_count"] == 1
            and result["is_classical"]
        ):
            complement_started = time.perf_counter()
            complement = link.complement(True)
            result.update(
                {
                    "complement_tetrahedra": complement.size(),
                    "complement_is_solid_torus": complement.isSolidTorus(),
                    "complement_elapsed_seconds": (
                        time.perf_counter() - complement_started
                    ),
                }
            )
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    result["elapsed_seconds"] = time.perf_counter() - started
    return result


def materialize_raster(
    source_path: Path,
    render_dir: Path,
    *,
    dpi: int,
    pdftoppm: Path,
) -> Path:
    if source_path.suffix.lower() == ".png":
        return source_path
    if source_path.suffix.lower() != ".pdf":
        raise ValueError(f"unsupported fixture format: {source_path}")
    if sys.platform != "win32" and pdftoppm.suffix.lower() == ".exe":
        output_stem = render_dir / source_path.stem
        output_stem.parent.mkdir(parents=True, exist_ok=True)

        def windows_path(path: Path) -> str:
            completed = subprocess.run(
                ["wslpath", "-w", str(path.resolve())],
                capture_output=True,
                check=True,
                text=True,
            )
            return completed.stdout.strip()

        completed = subprocess.run(
            [
                str(pdftoppm),
                "-singlefile",
                "-png",
                "-r",
                str(dpi),
                windows_path(source_path),
                windows_path(output_stem),
            ],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if completed.returncode != 0:
            raise RuntimeError(
                f"pdftoppm failed for {source_path.name}: "
                f"{completed.stderr.strip()}"
            )
        rendered = output_stem.with_suffix(".png")
        if not rendered.exists():
            raise RuntimeError(f"pdftoppm did not create {rendered}")
        return rendered
    return render_figure(
        pdftoppm,
        source_path,
        render_dir / source_path.stem,
        dpi,
    )


def checkpoint_key(
    source_path: Path,
    raster_path: Path,
    *,
    dpi: int,
    assignment_cap: int,
    check_solid_torus: bool,
    minimum_over_confidence: float,
) -> dict:
    return {
        "schema": RUNNER_SCHEMA,
        "source_sha256": sha256(source_path),
        "raster_sha256": sha256(raster_path),
        "dpi": dpi,
        "assignment_cap": assignment_cap,
        "check_solid_torus": check_solid_torus,
        "minimum_over_confidence": minimum_over_confidence,
    }


def write_checkpoint(path: Path, result: dict) -> None:
    path.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def process_figure(
    fixture_id: str,
    source_path: Path,
    raster_path: Path,
    output_dir: Path,
    *,
    dpi: int,
    assignment_cap: int,
    check_solid_torus: bool,
    minimum_over_confidence: float,
    resume: bool,
) -> dict:
    checkpoint = output_dir / "checkpoints" / f"{fixture_id}.json"
    checkpoint.parent.mkdir(parents=True, exist_ok=True)
    key = checkpoint_key(
        source_path,
        raster_path,
        dpi=dpi,
        assignment_cap=assignment_cap,
        check_solid_torus=check_solid_torus,
        minimum_over_confidence=minimum_over_confidence,
    )
    if resume and checkpoint.exists():
        prior = json.loads(checkpoint.read_text(encoding="utf-8"))
        if prior.get("checkpoint_key") == key:
            print(f"{fixture_id}: resume checkpoint", flush=True)
            return prior

    started = time.perf_counter()
    result = {
        "fixture_id": fixture_id,
        "source_path": source_path.name,
        "checkpoint_key": key,
        "status": "error",
        "error": "",
        "unique_candidates": [],
        "provenance": [],
    }
    try:
        overlay_dir = output_dir / "overlays"
        overlay_dir.mkdir(parents=True, exist_ok=True)
        print(f"{fixture_id}: detecting crossings", flush=True)
        detection = detect_orthogonal_crossings(
            raster_path,
            dpi=dpi,
            overlay_path=overlay_dir / f"{fixture_id}.png",
        )
        decodable_crossings = [
            candidate
            for candidate in detection["candidates"]
            if candidate["over_orientation_confidence"]
            >= minimum_over_confidence
        ]
        ambiguous_contact_count = (
            detection["crossing_count"] - len(decodable_crossings)
        )
        result.update(
            {
                "status": "success",
                "source_sha256": sha256(source_path),
                "raster_sha256": sha256(raster_path),
                "detected_intersection_count": detection["crossing_count"],
                "decodable_crossing_count": len(decodable_crossings),
                "ambiguous_contact_count": ambiguous_contact_count,
            }
        )
        if not decodable_crossings or ambiguous_contact_count:
            result.update(
                {
                    "reconstruction_skipped_reason": (
                        "no_decodable_crossings"
                        if not decodable_crossings
                        else "ambiguous_contacts_present"
                    ),
                    "corridor_count": 0,
                    "tangency_count": 0,
                    "assignment_space_size": 0,
                    "assignments_evaluated": 0,
                    "enumeration_complete": False,
                    "assignment_cap": assignment_cap,
                    "structural_failure_count": 0,
                }
            )
            result["elapsed_seconds"] = time.perf_counter() - started
            write_checkpoint(checkpoint, result)
            print(
                f"{fixture_id}: reconstruction skipped "
                f"({result['reconstruction_skipped_reason']})",
                flush=True,
            )
            return result
        print(
            f"{fixture_id}: enumerating branch assignments from "
            f"{len(decodable_crossings)} decodable crossings "
            f"({detection['crossing_count']} intersections detected)",
            flush=True,
        )
        enumeration = enumerate_branched_reconstructions(
            raster_path,
            decodable_crossings,
            dpi=dpi,
            assignment_cap=assignment_cap,
        )

        unique: dict[tuple[int, ...], dict] = {}
        provenance = []
        structural_failure_count = 0
        for reconstruction in enumeration["reconstructions"]:
            code = reconstruction["gauss_code"]
            structurally_valid = (
                reconstruction["status"] == "success" and bool(code)
            )
            form = canonical_gauss_form(code) if structurally_valid else ()
            duplicate = unique.get(form) if structurally_valid else None
            provenance.append(
                {
                    "fixture_id": fixture_id,
                    "corridor_assignment": reconstruction[
                        "corridor_assignment"
                    ],
                    "tangency_assignment": reconstruction[
                        "tangency_assignment"
                    ],
                    "corridor_records": reconstruction["corridor_records"],
                    "tangency_records": reconstruction["tangency_records"],
                    "structural_status": reconstruction["status"],
                    "structural_errors": reconstruction["errors"],
                    "canonical_form": list(form),
                    "duplicate_of_first_assignment": (
                        duplicate["first_assignment"] if duplicate else None
                    ),
                }
            )
            if not structurally_valid:
                structural_failure_count += 1
                continue
            if form not in unique:
                unique[form] = {
                    "canonical_form": list(form),
                    "gauss_code": code,
                    "first_assignment": {
                        "corridor": reconstruction["corridor_assignment"],
                        "tangency": reconstruction["tangency_assignment"],
                    },
                    "assignment_multiplicity": 1,
                    "sign_flip_canonical_form": list(
                        canonical_gauss_form([-value for value in code])
                    ),
                }
            else:
                unique[form]["assignment_multiplicity"] += 1

        for candidate_index, entry in enumerate(unique.values()):
            print(
                f"{fixture_id}: Regina candidate "
                f"{candidate_index + 1}/{len(unique)}",
                flush=True,
            )
            entry["regina_result"] = regina_check(
                entry["gauss_code"],
                check_solid_torus=check_solid_torus,
            )
            error = entry["regina_result"].get("error", "")
            entry["obstruction_certificate"] = (
                realizability_certificate(entry["gauss_code"])
                if "non-bipartite" in error
                else None
            )

        result.update(
            {
                "corridor_count": enumeration["corridor_count"],
                "tangency_count": enumeration["tangency_count"],
                "assignment_space_size": enumeration[
                    "assignment_space_size"
                ],
                "assignments_evaluated": enumeration[
                    "assignments_evaluated"
                ],
                "enumeration_complete": enumeration["enumeration_complete"],
                "assignment_cap": enumeration["assignment_cap"],
                "structural_failure_count": structural_failure_count,
                "unique_candidates": list(unique.values()),
                "provenance": provenance,
            }
        )
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    result["elapsed_seconds"] = time.perf_counter() - started
    write_checkpoint(checkpoint, result)
    print(
        f"{fixture_id}: status={result['status']} "
        f"candidates={len(result['unique_candidates'])} "
        f"elapsed={result['elapsed_seconds']:.2f}s",
        flush=True,
    )
    return result


def write_aggregate_outputs(results: list[dict], output_dir: Path) -> None:
    with (output_dir / "improved_branch_candidates.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        fields = [
            "fixture_id",
            "candidate_rank",
            "assignment_multiplicity",
            "corridor_count",
            "tangency_count",
            "enumeration_complete",
            "regina_import_status",
            "regina_component_count",
            "regina_is_classical",
            "regina_complement_is_solid_torus",
            "regina_error",
            "has_obstruction_certificate",
            "gauss_code",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for result in results:
            for rank, entry in enumerate(result["unique_candidates"]):
                regina_result = entry["regina_result"]
                writer.writerow(
                    {
                        "fixture_id": result["fixture_id"],
                        "candidate_rank": rank,
                        "assignment_multiplicity": entry[
                            "assignment_multiplicity"
                        ],
                        "corridor_count": result.get("corridor_count"),
                        "tangency_count": result.get("tangency_count"),
                        "enumeration_complete": result.get(
                            "enumeration_complete"
                        ),
                        "regina_import_status": regina_result.get(
                            "import_status"
                        ),
                        "regina_component_count": regina_result.get(
                            "component_count"
                        ),
                        "regina_is_classical": regina_result.get(
                            "is_classical"
                        ),
                        "regina_complement_is_solid_torus": (
                            regina_result.get("complement_is_solid_torus")
                        ),
                        "regina_error": regina_result.get("error", ""),
                        "has_obstruction_certificate": (
                            entry["obstruction_certificate"] is not None
                        ),
                        "gauss_code": json.dumps(entry["gauss_code"]),
                    }
                )

    with (output_dir / "candidate_decision_provenance.jsonl").open(
        "w", encoding="utf-8"
    ) as handle:
        for result in results:
            for record in result["provenance"]:
                handle.write(json.dumps(record, sort_keys=True) + "\n")

    certificates = {
        result["fixture_id"]: [
            {
                "canonical_form": entry["canonical_form"],
                "gauss_code": entry["gauss_code"],
                "certificate": entry["obstruction_certificate"],
            }
            for entry in result["unique_candidates"]
            if entry["obstruction_certificate"] is not None
        ]
        for result in results
    }
    (output_dir / "gauss_realizability_obstruction_certificates.json").write_text(
        json.dumps(certificates, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    with (output_dir / "full_21_figure_improved_results.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        fields = [
            "fixture_id",
            "status",
            "error",
            "reconstruction_skipped_reason",
            "source_sha256",
            "raster_sha256",
            "detected_intersection_count",
            "decodable_crossing_count",
            "ambiguous_contact_count",
            "corridor_count",
            "tangency_count",
            "assignment_space_size",
            "assignments_evaluated",
            "enumeration_complete",
            "structural_failure_count",
            "unique_candidate_count",
            "regina_success_count",
            "nonbipartite_obstruction_count",
            "elapsed_seconds",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for result in results:
            entries = result["unique_candidates"]
            writer.writerow(
                {
                    "fixture_id": result["fixture_id"],
                    "status": result["status"],
                    "error": result["error"],
                    "reconstruction_skipped_reason": result.get(
                        "reconstruction_skipped_reason", ""
                    ),
                    "source_sha256": result.get("source_sha256"),
                    "raster_sha256": result.get("raster_sha256"),
                    "detected_intersection_count": result.get(
                        "detected_intersection_count"
                    ),
                    "decodable_crossing_count": result.get(
                        "decodable_crossing_count"
                    ),
                    "ambiguous_contact_count": result.get(
                        "ambiguous_contact_count"
                    ),
                    "corridor_count": result.get("corridor_count"),
                    "tangency_count": result.get("tangency_count"),
                    "assignment_space_size": result.get(
                        "assignment_space_size"
                    ),
                    "assignments_evaluated": result.get(
                        "assignments_evaluated"
                    ),
                    "enumeration_complete": result.get(
                        "enumeration_complete"
                    ),
                    "structural_failure_count": result.get(
                        "structural_failure_count"
                    ),
                    "unique_candidate_count": len(entries),
                    "regina_success_count": sum(
                        entry["regina_result"].get("import_status")
                        == "success"
                        for entry in entries
                    ),
                    "nonbipartite_obstruction_count": sum(
                        entry["obstruction_certificate"] is not None
                        for entry in entries
                    ),
                    "elapsed_seconds": round(
                        result.get("elapsed_seconds", 0.0), 6
                    ),
                }
            )

    manifest = {
        path.relative_to(output_dir).as_posix(): sha256(path)
        for path in sorted(output_dir.rglob("*"))
        if path.is_file() and path.name != "phase4_output_manifest.json"
    }
    (output_dir / "phase4_output_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    default_materials = REPO_ROOT / "audit_materials" / "fable_phase4"
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=default_materials / "figures_blind",
    )
    parser.add_argument(
        "--fixture-index",
        type=Path,
        default=default_materials / "figure_index.csv",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPO_ROOT / "results" / "phase4_improved_reconstruction",
    )
    parser.add_argument("--dpi", type=int, default=300)
    parser.add_argument("--assignment-cap", type=int, default=2**12)
    parser.add_argument("--minimum-over-confidence", type=float, default=0.10)
    parser.add_argument("--figures", nargs="*", default=None)
    parser.add_argument("--pdftoppm")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--check-solid-torus", action="store_true")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    render_dir = args.output_dir / "rendered"
    render_dir.mkdir(parents=True, exist_ok=True)
    pdftoppm = find_pdftoppm(args.pdftoppm)
    requested = set(args.figures) if args.figures else None
    fixtures = [
        row
        for row in load_fixture_index(args.fixture_index)
        if requested is None or row["figure_id"] in requested
    ]
    if requested is not None:
        found = {row["figure_id"] for row in fixtures}
        missing = sorted(requested - found)
        if missing:
            raise ValueError(f"unknown fixture ids: {missing}")

    results = []
    for row in fixtures:
        fixture_id = row["figure_id"]
        source_path = args.input_dir / row["filename"]
        raster_path = materialize_raster(
            source_path,
            render_dir,
            dpi=args.dpi,
            pdftoppm=pdftoppm,
        )
        results.append(
            process_figure(
                fixture_id,
                source_path,
                raster_path,
                args.output_dir,
                dpi=args.dpi,
                assignment_cap=args.assignment_cap,
                check_solid_torus=args.check_solid_torus,
                minimum_over_confidence=args.minimum_over_confidence,
                resume=args.resume,
            )
        )
        write_aggregate_outputs(results, args.output_dir)

    print(
        json.dumps(
            {
                "requested": len(fixtures),
                "completed": sum(
                    result["status"] == "success" for result in results
                ),
                "failed": sum(
                    result["status"] != "success" for result in results
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
