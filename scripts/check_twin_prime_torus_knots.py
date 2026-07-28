"""Write exact finite fixtures for the twin-prime torus-knot boundary."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.twin_prime_torus_knots import twin_prime_torus_rows  # noqa: E402


OUTPUT_DIR = ROOT / "results" / "twin_prime_torus_knots"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=100_000)
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = list(twin_prime_torus_rows(args.limit))
    csv_path = OUTPUT_DIR / "twin_prime_torus_pairs.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "lower_prime",
                "upper_prime",
                "lower_knot",
                "upper_knot",
                "lower_determinant",
                "upper_determinant",
                "determinant_gap",
                "lower_crossing_number",
                "upper_crossing_number",
                "both_topologically_prime",
                "arithmetic_twin_pair",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    summary_path = OUTPUT_DIR / "twin_prime_torus_summary.csv"
    with summary_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["limit", "pair_count", "largest_lower_prime"],
        )
        writer.writeheader()
        writer.writerow(
            {
                "limit": args.limit,
                "pair_count": len(rows),
                "largest_lower_prime": rows[-1]["lower_prime"] if rows else "",
            }
        )

    report_path = OUTPUT_DIR / "TWIN_PRIME_TORUS_KNOT_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Twin-Prime Torus-Knot Boundary",
                "",
                f"The finite checker enumerated {len(rows)} twin-prime pairs",
                f"with lower member at most {args.limit}.",
                "",
                "For every odd `n>=3`, `T(2,n)` is a topologically prime",
                "torus knot, while its determinant and crossing number are",
                "`n`. Therefore topological primality does not test",
                "arithmetic primality: `T(2,9)` is already a prime knot.",
                "",
                "The twin-prime conjecture is exactly equivalent to",
                "infinitely many pairs `T(2,p), T(2,p+2)` whose determinant",
                "values are both arithmetic primes. This is a translation,",
                "not progress on the conjecture.",
                "",
                "The unconditional bound `H_1<=246` transfers to infinitely",
                "many prime-determinant torus-knot pairs with determinant",
                "gap at most 246. Reducing that bound to 2 is precisely the",
                "unresolved arithmetic problem.",
                "",
                "No proof of the twin-prime conjecture is claimed.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "twin_prime_torus_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "limit": args.limit,
                "files": {
                    path.name: _sha256(path)
                    for path in (csv_path, summary_path, report_path)
                },
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote {len(rows)} twin-prime torus pairs to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
