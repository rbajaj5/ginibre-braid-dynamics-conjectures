"""Generate exact Alexander-Nakayama congruence fixtures."""

from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.alexander_nakayama import (
    augmentation_is_unit,
    connected_sum_cyclic_residue_dimension,
    cyclic_residue_dimension,
)


OUTPUT_DIR = ROOT / "results" / "alexander_nakayama_congruence"
POLYNOMIALS = {
    "unknot": (1,),
    "trefoil_3_1": (1, -1, 1),
    "figure_eight_4_1": (1, -3, 1),
    "trefoil_sum_figure_eight": (1, -4, 5, -4, 1),
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    for knot_name, polynomial in POLYNOMIALS.items():
        for prime in (2, 3, 5, 7, 11):
            rows.append(
                {
                    "knot": knot_name,
                    "alexander_coefficients_low_to_high": list(polynomial),
                    "prime": prime,
                    "residue_polynomial": "t-1",
                    "augmentation_is_unit": augmentation_is_unit(
                        polynomial,
                        prime=prime,
                    ),
                    "local_support": False,
                    "cyclic_residue_dimension": 0,
                    "role": "universal_augmentation_no_go",
                }
            )

    special = (
        ("trefoil_3_1", 2, (1, 1, 1), "t^2+t+1"),
        ("figure_eight_4_1", 2, (1, 1, 1), "t^2+t+1"),
        ("trefoil_3_1", 3, (1, 1), "t+1"),
        ("figure_eight_4_1", 5, (1, 1), "t+1"),
    )
    for knot_name, prime, residue, label in special:
        dimension = cyclic_residue_dimension(
            POLYNOMIALS[knot_name],
            residue,
            prime=prime,
        )
        rows.append(
            {
                "knot": knot_name,
                "alexander_coefficients_low_to_high": list(
                    POLYNOMIALS[knot_name]
                ),
                "prime": prime,
                "residue_polynomial": label,
                "augmentation_is_unit": augmentation_is_unit(
                    POLYNOMIALS[knot_name],
                    prime=prime,
                ),
                "local_support": bool(dimension),
                "cyclic_residue_dimension": dimension,
                "role": "nonaugmentation_support",
            }
        )

    csv_path = OUTPUT_DIR / "alexander_nakayama_support.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    sum_dimension = connected_sum_cyclic_residue_dimension(
        (POLYNOMIALS["trefoil_3_1"], POLYNOMIALS["figure_eight_4_1"]),
        (1, 1, 1),
        prime=2,
    )
    report_path = OUTPUT_DIR / "ALEXANDER_NAKAYAMA_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Alexander-Nakayama Congruence Report",
                "",
                "## Exact boundary",
                "",
                "For every knot and prime `p`, `Delta_K(1)=+-1` makes the",
                "`(p,t-1)`-localized Alexander presentation invertible.",
                "Every augmentation prime-power shadow is therefore zero.",
                "",
                "Nontrivial support can occur only over a non-augmentation",
                "factor `f | Delta_K mod p`. Nakayama identifies nonzero",
                "localized modules with nonzero first residue fibers.",
                "",
                "## Connected-sum fixture",
                "",
                "Modulo two, the trefoil and figure-eight Alexander",
                "polynomials share the irreducible factor `t^2+t+1`.",
                f"The declared cyclic connected-sum fiber dimension is {sum_dimension}.",
                "",
                "This additive profile is not a prime-knot test: Alexander-one",
                "summands remain invisible.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "alexander_nakayama_manifest.json"
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_alexander_nakayama.py",
        "artifacts": {
            csv_path.name: {"sha256": _sha256(csv_path), "bytes": csv_path.stat().st_size},
            report_path.name: {
                "sha256": _sha256(report_path),
                "bytes": report_path.stat().st_size,
            },
        },
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote Alexander-Nakayama fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
