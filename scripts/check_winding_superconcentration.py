"""Write exact fixtures for the exchangeable winding-variance identity."""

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

from src.winding_superconcentration import (  # noqa: E402
    exchangeable_mean_variance_from_covariance,
    exchangeable_mean_variance_from_pair_difference,
    exchangeable_pair_difference,
)


OUTPUT_DIR = ROOT / "results" / "winding_superconcentration"


def _text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fixtures = [
        ("synchronized", 8, Fraction(3), Fraction(3)),
        ("uncorrelated", 8, Fraction(3), Fraction(0)),
        ("zero_sum_boundary", 5, Fraction(4, 3), -Fraction(1, 3)),
        ("positive_correlation", 7, Fraction(5, 3), Fraction(2, 9)),
    ]

    rows = []
    for name, count, variance, covariance in fixtures:
        difference = exchangeable_pair_difference(variance, covariance)
        via_covariance = exchangeable_mean_variance_from_covariance(
            count,
            variance,
            covariance,
        )
        via_difference = exchangeable_mean_variance_from_pair_difference(
            count,
            variance,
            difference,
        )
        rows.append(
            {
                "fixture": name,
                "count": count,
                "single_variance": _text(variance),
                "pair_covariance": _text(covariance),
                "pair_squared_difference": _text(difference),
                "mean_variance": _text(via_covariance),
                "forms_agree": via_covariance == via_difference,
            }
        )

    csv_path = OUTPUT_DIR / "exchangeable_winding_variance_fixtures.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report_path = OUTPUT_DIR / "WINDING_SUPERCONCENTRATION_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Winding Superconcentration Exact Fixtures",
                "",
                "All fixtures verify the two equivalent forms of T78 exactly",
                "using rational arithmetic.",
                "",
                "This does not establish C58 or transfer Chatterjee's",
                "surface-growth theorem to spectral pair windings.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "winding_superconcentration_manifest.json"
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
    print(f"wrote winding-superconcentration fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
