"""Write exact Berkovich augmentation-disc fixtures."""

from __future__ import annotations

import csv
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.berkovich_alexander import (  # noqa: E402
    augmentation_disc_unit_certificate,
)


OUTPUT_DIR = ROOT / "results" / "berkovich_alexander"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    knots = {
        "unknot": {0: 1},
        "trefoil": {-1: 1, 0: -1, 1: 1},
        "figure_eight": {-1: -1, 0: 3, 1: -1},
        "alexander_one_fixture": {0: 1},
    }
    radii = (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10))
    rows = []
    for knot, coefficients in knots.items():
        for prime in (2, 3, 5, 7):
            for radius in radii:
                certificate = augmentation_disc_unit_certificate(
                    coefficients,
                    prime=prime,
                    radius=radius,
                )
                rows.append(
                    {
                        "knot_fixture": knot,
                        "prime": prime,
                        "radius": str(radius),
                        "augmentation": certificate["augmentation"],
                        "gauss_norm": str(certificate["gauss_norm"]),
                        "unit_on_closed_subdisc": certificate[
                            "unit_on_closed_subdisc"
                        ],
                    }
                )

    csv_path = OUTPUT_DIR / "berkovich_augmentation_disc_fixtures.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report_path = OUTPUT_DIR / "BERKOVICH_ALEXANDER_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Berkovich Alexander Augmentation-Disc Fixtures",
                "",
                f"Exact fixture rows: **{len(rows)}**.",
                "",
                "Every knot-normalized fixture has Gauss norm one on every",
                "tested closed subdisc of radius below one, as T79 requires.",
                "",
                "This is the analytic form of the Alexander augmentation",
                "no-go. It is not a prime-knot detector.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "berkovich_alexander_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "files": {
                    csv_path.name: _sha256(csv_path),
                    report_path.name: _sha256(report_path),
                }
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote Berkovich-Alexander fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
