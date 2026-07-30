"""Generate exact finite-horizon Yablo dependency fixtures."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.yablo_tail_dependencies import (
    all_false_limit_constraint,
    exhaustive_fixed_points,
    finite_fixed_point,
    restrictions_are_compatible,
)


OUTPUT_DIR = ROOT / "results" / "yablo_tail_dependencies"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    for horizon in range(1, 17):
        fixed = finite_fixed_point(horizon)
        rows.append(
            {
                "horizon": horizon,
                "fixed_point": "".join("1" if value else "0" for value in fixed),
                "fixed_point_count": len(exhaustive_fixed_points(horizon))
                if horizon <= 12
                else "",
                "compatible_with_previous": ""
                if horizon == 1
                else restrictions_are_compatible(horizon - 1, horizon),
            }
        )

    csv_path = OUTPUT_DIR / "finite_horizon_fixed_points.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    left, right = all_false_limit_constraint(0)
    report_path = OUTPUT_DIR / "YABLO_TAIL_DEPENDENCY_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Yablo Tail-Dependency Fixture Report",
                "",
                "Every finite horizon has the unique fixed point `00...001`.",
                "No adjacent horizons are compatible under prefix restriction.",
                "The coordinatewise limit is all zero, while an all-zero tail",
                f"evaluates each equation as `{left} = {right}` and fails.",
                "",
                "This is a bounded-horizon assurance fixture derived from",
                "Yablo's published construction. It is not a knot theorem,",
                "probabilistic result, or literature-novel claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "manifest.json"
    manifest = {
        "generator": "scripts/check_yablo_tail_dependencies.py",
        "artifacts": {
            csv_path.name: _sha256(csv_path),
            report_path.name: _sha256(report_path),
        },
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"wrote Yablo tail-dependency fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
