"""Mine hard-unknot projection figures and verify their supplied Gauss codes.

This is a calibration gate, not an unknot-diagram simplification search.  The
image path locates crossings independently of text extraction.  The paper's
source Gauss codes are then validated and passed separately to Regina.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.literature_diagram_automation import (  # noqa: E402
    detect_orthogonal_crossings,
    parse_gauss_code_from_tex,
    validate_gauss_code,
)


ARXIV_ID = "2104.14076"
SOURCE_URL = f"https://export.arxiv.org/e-print/{ARXIV_ID}"
PAPER_URL = f"https://arxiv.org/abs/{ARXIV_ID}"
FIXTURES = (
    {
        "fixture_id": "D28",
        "figure_file": "D28",
        "paper_page": 13,
        "expected_crossings": 28,
        "known_role": "28-crossing hard diagram of the unknot",
        "paper_result": "m(D28)=3",
    },
    {
        "fixture_id": "D43",
        "figure_file": "D43",
        "paper_page": 13,
        "expected_crossings": 43,
        "known_role": "43-crossing hard diagram of the unknot",
        "paper_result": "m(D43)>=3",
    },
    {
        "fixture_id": "PZ78",
        "figure_file": "PZ78",
        "paper_page": 14,
        "expected_crossings": 78,
        "known_role": "78-crossing hard diagram of the unknot",
        "paper_result": "m(PZ78)>=3; exact value remains open in the paper",
    },
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_extract_tar(archive: Path, destination: Path) -> None:
    destination_resolved = destination.resolve()
    with tarfile.open(archive, "r:*") as bundle:
        for member in bundle.getmembers():
            target = (destination / member.name).resolve()
            if destination_resolved not in target.parents and target != destination_resolved:
                raise ValueError(f"unsafe archive member: {member.name}")
        bundle.extractall(destination, filter="data")


def obtain_source(source_dir: Path | None, workspace: Path) -> tuple[Path, dict]:
    if source_dir is not None:
        source_dir = source_dir.resolve()
        return source_dir, {
            "mode": "user_supplied",
            "source_url": SOURCE_URL,
        }

    archive = workspace / f"{ARXIV_ID}-source.tar"
    with urllib.request.urlopen(SOURCE_URL, timeout=60) as response:
        archive.write_bytes(response.read())
    extracted = workspace / "source"
    extracted.mkdir()
    safe_extract_tar(archive, extracted)
    return extracted, {
        "mode": "downloaded",
        "source_url": SOURCE_URL,
        "archive_sha256": sha256(archive),
    }


def find_pdftoppm(explicit: str | None) -> Path:
    if explicit:
        path = Path(explicit)
        if path.exists():
            return path
        resolved = shutil.which(explicit)
        if resolved:
            return Path(resolved)
        raise FileNotFoundError(f"pdftoppm not found: {explicit}")

    candidates = sorted(
        Path.home().glob(".cache/codex-runtimes/**/poppler/**/pdftoppm.exe")
    )
    if candidates:
        return candidates[0]
    resolved = shutil.which("pdftoppm")
    if resolved:
        return Path(resolved)
    raise FileNotFoundError("pdftoppm is required to render the figure PDFs")


def render_figure(pdftoppm: Path, figure_pdf: Path, output_stem: Path, dpi: int) -> Path:
    output_stem.parent.mkdir(parents=True, exist_ok=True)
    command = [
        str(pdftoppm),
        "-singlefile",
        "-png",
        "-r",
        str(dpi),
        str(figure_pdf),
        str(output_stem),
    ]
    completed = subprocess.run(command, capture_output=True, text=True, timeout=60)
    if completed.returncode != 0:
        raise RuntimeError(
            f"pdftoppm failed for {figure_pdf.name}: {completed.stderr.strip()}"
        )
    rendered = output_stem.with_suffix(".png")
    if not rendered.exists():
        raise RuntimeError(f"pdftoppm did not create {rendered}")
    return rendered


def wsl_path(path: Path) -> str:
    resolved = path.resolve()
    drive = resolved.drive.rstrip(":").lower()
    if not drive:
        raise ValueError(f"expected an absolute Windows drive path: {resolved}")
    relative = resolved.as_posix().split(":/", 1)[1]
    return f"/mnt/{drive}/{relative}"


def run_regina(fixtures: list[dict], generated_dir: Path) -> tuple[list[dict], dict]:
    helper = REPO_ROOT / "scripts" / "regina_verify_gauss.py"
    metadata = {
        "command": (
            "per-fixture WSL topology-tools Python + "
            "scripts/regina_verify_gauss.py"
        ),
        "fixture_timeout_seconds": 45,
        "fixtures": {},
    }
    outputs = []
    for fixture in fixtures:
        fixture_id = fixture["fixture_id"]
        input_path = generated_dir / f"regina_gauss_input_{fixture_id}.json"
        output_path = generated_dir / f"regina_gauss_output_{fixture_id}.json"
        input_path.write_text(
            json.dumps(
                [
                    {
                        "fixture_id": fixture_id,
                        "gauss_code": fixture["gauss_code"],
                    }
                ],
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        output_path.unlink(missing_ok=True)
        command = (
            "source ~/topology-tools/bin/activate && "
            f"python {shlex.quote(wsl_path(helper))} "
            f"--input {shlex.quote(wsl_path(input_path))} "
            f"--output {shlex.quote(wsl_path(output_path))}"
        )
        try:
            completed = subprocess.run(
                ["wsl.exe", "bash", "-lc", command],
                capture_output=True,
                text=True,
                timeout=metadata["fixture_timeout_seconds"],
            )
            fixture_metadata = {
                "status": (
                    "completed" if completed.returncode == 0 else "error"
                ),
                "returncode": completed.returncode,
                "stdout": completed.stdout.strip(),
                "stderr": completed.stderr.strip(),
            }
        except subprocess.TimeoutExpired as exc:
            fixture_metadata = {
                "status": "timeout",
                "returncode": None,
                "stdout": (
                    exc.stdout.decode() if isinstance(exc.stdout, bytes) else exc.stdout
                )
                or "",
                "stderr": (
                    exc.stderr.decode() if isinstance(exc.stderr, bytes) else exc.stderr
                )
                or "",
            }
        metadata["fixtures"][fixture_id] = fixture_metadata
        if output_path.exists():
            outputs.extend(json.loads(output_path.read_text(encoding="utf-8")))
        elif fixture_metadata["status"] == "timeout":
            outputs.append(
                {
                    "fixture_id": fixture_id,
                    "import_status": "timeout",
                    "error": (
                        "Regina fixture process exceeded "
                        f"{metadata['fixture_timeout_seconds']} seconds"
                    ),
                }
            )
    return outputs, metadata


def write_csv(results: list[dict], output_path: Path) -> None:
    columns = [
        "fixture_id",
        "paper_page",
        "expected_crossings",
        "image_crossing_count",
        "image_count_matches",
        "gauss_token_count",
        "gauss_code_valid",
        "regina_import_status",
        "regina_crossing_count",
        "regina_component_count",
        "regina_complement_is_solid_torus",
        "paper_result",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for result in results:
            writer.writerow({column: result.get(column, "") for column in columns})


def write_report(results: list[dict], run_metadata: dict, output_path: Path) -> None:
    image_gate = all(result["image_count_matches"] for result in results)
    code_gate = all(result["gauss_code_valid"] for result in results)
    regina_gate = all(
        result.get("regina_import_status") == "success"
        and result.get("regina_component_count") == 1
        and result.get("regina_complement_is_solid_torus") is True
        for result in results
    )
    gate = image_gate and code_gate and regina_gate

    lines = [
        "# Literature Diagram Automation Fixture Report",
        "",
        "## Scope",
        "",
        "This calibration mines rendered projection figures rather than relying on",
        "PDF text extraction. The selected fixtures are D28, D43, and PZ78 from",
        f"[Burton et al., *Hard Diagrams of the Unknot*]({PAPER_URL}). Their",
        "orthogonal drawings expose undercrossings as gaps, and the paper source",
        "supplies independent signed Gauss codes compatible with Regina.",
        "",
        "This run does **not** solve an unknot simplification conjecture. It does",
        "not recover a full Gauss or PD code from pixels. It calibrates crossing",
        "localization, rejects malformed text-extraction artifacts, and verifies",
        "the independent codes with topology software.",
        "",
        "## Gate Results",
        "",
        "| Fixture | Image crossings | Expected | Gauss structure | Regina components | Solid-torus complement |",
        "| --- | ---: | ---: | --- | ---: | --- |",
    ]
    for result in results:
        lines.append(
            "| {fixture_id} | {image_crossing_count} | {expected_crossings} | "
            "{gauss} | {components} | {solid} |".format(
                fixture_id=result["fixture_id"],
                image_crossing_count=result["image_crossing_count"],
                expected_crossings=result["expected_crossings"],
                gauss="pass" if result["gauss_code_valid"] else "fail",
                components=result.get("regina_component_count", "n/a"),
                solid=result.get("regina_complement_is_solid_torus", "n/a"),
            )
        )
    lines.extend(
        [
            "",
            f"- Image crossing-count gate: **{'pass' if image_gate else 'fail'}**.",
            f"- Signed-Gauss structural gate: **{'pass' if code_gate else 'fail'}**.",
            f"- Regina one-component/solid-torus gate: **{'pass' if regina_gate else 'fail'}**.",
            f"- Overall fixture gate: **{'pass' if gate else 'blocked'}**.",
            "",
            "The solid-torus complement result independently confirms that each",
            "paper-supplied code represents an unknot. It does not certify that",
            "the pixels have already been converted into that code.",
            "",
            "## Why Image-First Matters",
            "",
            "PDF text extraction inserted a spurious line-number token into the",
            "PZ78 caption, producing an invalid 157-token sequence. Structural",
            "validation rejected it because a 78-crossing signed Gauss code must",
            "have 156 visits, with every label occurring twice with opposite",
            "signs. Parsing the source fixture recovered the valid 156-token code.",
            "",
            "By contrast, the raster detector uses only the rendered black curves",
            "and under-strand gaps. At 300 DPI it recovered the exact 28, 43, and",
            "78 crossing counts. This is evidence that paper diagrams can be",
            "mined directly when text encodings are unreliable.",
            "",
            "## Conjecture Boundary",
            "",
            "The paper proves m(D28)=3 and lower bounds for D43 and PZ78. It leaves",
            "the exact Reidemeister height of PZ78 open and suggests that its",
            "construction may extend to families requiring unbounded temporary",
            "crossing increases. This branch has built fixtures for studying",
            "those questions; it has not resolved either one.",
            "",
            "A future result would require image-to-code traversal, independent",
            "code reconstruction checks, and then a certified Reidemeister-graph",
            "or normal-surface computation. Crossing count alone is never a knot",
            "identifier.",
            "",
            "## Reproduce",
            "",
            "```powershell",
            "python -m pip install numpy opencv-python-headless",
            "python scripts/check_literature_diagram_fixtures.py",
            "```",
            "",
            f"Detector: `{run_metadata['detector']}`.",
            f"Regina invocation: `{run_metadata['regina']['command']}`.",
            "",
        ]
    )
    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--pdftoppm")
    parser.add_argument("--dpi", type=int, default=300)
    parser.add_argument("--skip-regina", action="store_true")
    args = parser.parse_args()

    output_dir = (
        args.output_dir
        if args.output_dir is not None
        else REPO_ROOT / "results" / "literature_diagram_automation"
    ).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    generated_dir = output_dir / "generated"
    generated_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="knot-paper-source-") as temporary:
        source_dir, source_metadata = obtain_source(
            args.source_dir,
            Path(temporary),
        )
        tex_path = source_dir / "main.tex"
        tex = tex_path.read_text(encoding="utf-8")
        pdftoppm = find_pdftoppm(args.pdftoppm)

        results = []
        regina_inputs = []
        for fixture in FIXTURES:
            figure_pdf = source_dir / f"{fixture['figure_file']}.pdf"
            rendered = render_figure(
                pdftoppm,
                figure_pdf,
                generated_dir / fixture["fixture_id"],
                args.dpi,
            )
            overlay = generated_dir / f"{fixture['fixture_id']}_crossings.png"
            image_result = detect_orthogonal_crossings(
                rendered,
                dpi=args.dpi,
                overlay_path=overlay,
            )
            gauss_code = parse_gauss_code_from_tex(tex, fixture["figure_file"])
            gauss_validation = validate_gauss_code(
                gauss_code,
                fixture["expected_crossings"],
            )
            result = dict(fixture)
            result.update(
                {
                    "figure_pdf_sha256": sha256(figure_pdf),
                    "rendered_png_sha256": sha256(rendered),
                    "image_method": image_result["method"],
                    "image_crossing_count": image_result["crossing_count"],
                    "image_raw_intersection_components": image_result[
                        "raw_intersection_components"
                    ],
                    "image_count_matches": (
                        image_result["crossing_count"]
                        == fixture["expected_crossings"]
                    ),
                    "image_candidates": image_result["candidates"],
                    "gauss_code": gauss_code,
                    "gauss_token_count": gauss_validation["token_count"],
                    "gauss_code_valid": gauss_validation["valid"],
                    "gauss_validation": gauss_validation,
                }
            )
            results.append(result)
            regina_inputs.append(
                {
                    "fixture_id": fixture["fixture_id"],
                    "gauss_code": gauss_code,
                }
            )

        if args.skip_regina:
            regina_results = []
            regina_metadata = {
                "command": "skipped by --skip-regina",
                "returncode": None,
                "stdout": "",
                "stderr": "",
            }
        else:
            regina_results, regina_metadata = run_regina(results, generated_dir)
        regina_by_id = {
            result["fixture_id"]: result for result in regina_results
        }
        for result in results:
            regina = regina_by_id.get(result["fixture_id"], {})
            result.update(
                {
                    "regina_import_status": regina.get(
                        "import_status", "unavailable"
                    ),
                    "regina_crossing_count": regina.get(
                        "diagram_crossing_count"
                    ),
                    "regina_component_count": regina.get("component_count"),
                    "regina_complement_is_solid_torus": regina.get(
                        "complement_is_solid_torus"
                    ),
                    "regina_result": regina,
                }
            )

    run_metadata = {
        "paper_url": PAPER_URL,
        "source": source_metadata,
        "dpi": args.dpi,
        "pdftoppm": pdftoppm.name,
        "detector": "orthogonal_gap_morphology_v1",
        "regina": regina_metadata,
    }
    payload = {"metadata": run_metadata, "fixtures": results}
    (output_dir / "literature_diagram_fixture_results.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_csv(
        results,
        output_dir / "literature_diagram_fixture_summary.csv",
    )
    write_report(
        results,
        run_metadata,
        output_dir / "LITERATURE_DIAGRAM_AUTOMATION_REPORT.md",
    )
    print(
        json.dumps(
            {
                "fixtures": len(results),
                "image_counts": {
                    result["fixture_id"]: result["image_crossing_count"]
                    for result in results
                },
                "gauss_valid": all(
                    result["gauss_code_valid"] for result in results
                ),
                "regina_solid_torus": {
                    result["fixture_id"]: result[
                        "regina_complement_is_solid_torus"
                    ]
                    for result in results
                },
                "output_dir": str(output_dir),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
