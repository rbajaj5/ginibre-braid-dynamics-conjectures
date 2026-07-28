"""Generate exact FIFO/LIFO dependency-retention fixtures."""

from __future__ import annotations

import csv
import hashlib
import itertools
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.dependency_ordering import (  # noqa: E402
    fifo_closure_order,
    lifo_closure_order,
    maximum_retention,
    quadratic_retention,
    total_retention,
)


OUTPUT_DIR = ROOT / "results" / "zdd_braid_families"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for item_count in range(1, 9):
        orders = tuple(
            itertools.permutations(range(1, item_count + 1))
        )
        totals = [total_retention(order) for order in orders]
        peak_costs = [maximum_retention(order) for order in orders]
        quadratic_costs = [quadratic_retention(order) for order in orders]
        fifo = fifo_closure_order(item_count)
        lifo = lifo_closure_order(item_count)
        rows.append(
            {
                "item_count": item_count,
                "permutation_count": len(orders),
                "all_linear_totals_equal": len(set(totals)) == 1,
                "linear_total": totals[0],
                "fifo_peak": maximum_retention(fifo),
                "global_minimum_peak": min(peak_costs),
                "fifo_unique_peak_minimizer": (
                    peak_costs.count(min(peak_costs)) == 1
                ),
                "lifo_peak": maximum_retention(lifo),
                "fifo_quadratic": quadratic_retention(fifo),
                "global_minimum_quadratic": min(quadratic_costs),
                "fifo_unique_quadratic_minimizer": (
                    quadratic_costs.count(min(quadratic_costs)) == 1
                ),
                "lifo_quadratic": quadratic_retention(lifo),
            }
        )

    output_path = OUTPUT_DIR / "fifo_lifo_retention_summary.csv"
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report_path = OUTPUT_DIR / "FIFO_LIFO_DEPENDENCY_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# FIFO/LIFO Dependency Retention",
                "",
                "Open items 1 through k, then close them in an arbitrary",
                "permutation. Every order has total linear retention k^2.",
                "FIFO uniquely minimizes the maximum retention at k and",
                "the quadratic retention at k^3. LIFO has maximum",
                "retention 2k-1 and quadratic retention",
                "k(4k^2-1)/3.",
                "",
                "The exhaustive fixture checks every permutation through",
                "k=8. The general result follows from conservation of the",
                "sum of close slots and Jensen's inequality.",
                "",
                "This isolates dependency lifetime as a resource measure.",
                "It does not claim that human sentence processing is a",
                "literal queue or stack implementation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    manifest_path = OUTPUT_DIR / "fifo_lifo_retention_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "files": {
                    output_path.name: sha256(output_path),
                    report_path.name: sha256(report_path),
                }
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote FIFO/LIFO fixtures to {output_path}")


if __name__ == "__main__":
    main()
