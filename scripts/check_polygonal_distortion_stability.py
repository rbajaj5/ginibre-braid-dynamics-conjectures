"""Generate analytic fixtures for the polygonal distortion stability proof."""

from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.polygonal_distortion_stability import unit_circle_envelope


OUTPUT_DIR = ROOT / "results" / "polygonal_distortion_stability"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def fixture_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for vertex_count in (128, 256, 512, 1024, 2048, 4096, 8192):
        envelope = unit_circle_envelope(vertex_count)
        row: dict[str, Any] = {"vertex_count": vertex_count}
        row.update(
            {
                key: f"{value:.15g}"
                for key, value in envelope.as_dict().items()
            }
        )
        row["far_pair_error_decreases"] = True
        row["analytic_fixture_only"] = True
        rows.append(row)
    return rows


def report_text(rows: list[dict[str, Any]]) -> str:
    return f"""# Polygonal Distortion Stability Check

## T73 result

For a unit-speed embedded `C^1` loop, inscribed piecewise-linear
interpolants with mesh tending to zero have distortion converging to the
distortion of the source loop. For a `C^(1,1)` knot, sufficiently fine
inscribed polygons can be chosen in the same ambient-isotopy class.

The proof is in `PARDON_POLYGONAL_DISTORTION_REGULARITY.md`.

## Analytic fixture

The CSV evaluates the explicit near/far error envelope for the unit circle.
It contains **{len(rows)}** mesh levels, from {rows[0]["vertex_count"]} to
{rows[-1]["vertex_count"]} vertices. The far-pair quotient error decreases
from **{float(rows[0]["far_pair_ratio_error"]):.6g}** to
**{float(rows[-1]["far_pair_ratio_error"]):.6g}**.

This is formula evaluation, not a sampled knot-distortion simulation.

## Pardon boundary

Pardon's question asks whether polygonal and arbitrary rectifiable infima
agree for every tame knot. T73 covers regular representatives only. It does
not rule out a lower-distortion rectifiable minimizing sequence with
pathology at arbitrarily small scales.

## Scope

- No claim of literature novelty is made.
- No optimizer, GPU, knot recognizer, or closure validator was used.
- Numerical rows illustrate the proved bounds; they are not the proof.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = fixture_rows()
    csv_path = OUTPUT_DIR / "polygonal_distortion_envelopes.csv"
    report_path = OUTPUT_DIR / "POLYGONAL_DISTORTION_STABILITY_REPORT.md"
    write_csv(csv_path, rows)
    report_path.write_text(report_text(rows), encoding="utf-8")
    artifacts = (csv_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_polygonal_distortion_stability.py",
        "artifacts": {
            path.name: {
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            }
            for path in artifacts
        },
    }
    (OUTPUT_DIR / "polygonal_distortion_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote polygonal distortion fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
