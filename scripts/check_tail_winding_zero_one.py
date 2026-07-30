"""Write symbolic fixtures for tail-event and maximal winding bounds."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.tail_winding_bounds import (  # noqa: E402
    borel_cantelli_classification,
    coordinate_maximal_bound,
    partial_probability_mass,
)


OUTPUT_DIR = ROOT / "results" / "tail_winding_zero_one"


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    maximal_rows = [
        {
            "fixture": "three_pair_unit_variance_n100",
            "dimension": 3,
            "threshold": 20.0,
            "sum_coordinate_variances": 300.0,
            "maximal_probability_upper_bound": coordinate_maximal_bound(
                (100.0, 100.0, 100.0), 20.0
            ),
            "status": "exact_corollary_under_independence",
        },
        {
            "fixture": "three_pair_square_summable_clock",
            "dimension": 3,
            "threshold": 5.0,
            "sum_coordinate_variances": 3.0 * math.pi**2 / 6.0,
            "maximal_probability_upper_bound": coordinate_maximal_bound(
                (math.pi**2 / 6.0,) * 3, 5.0
            ),
            "status": "exact_corollary_under_independence",
        },
    ]

    summable = [1.0 / (index * index) for index in range(1, 100_001)]
    harmonic = [1.0 / index for index in range(1, 100_001)]
    tail_rows = [
        {
            "fixture": "summable_large_block_events",
            "partial_terms": len(summable),
            "partial_probability_mass": partial_probability_mass(summable),
            "infinite_series_fact": "sum_n 1/n^2 converges",
            "tail_event_probability": 0,
            "classification": borel_cantelli_classification(summable),
            "assumption": "first Borel-Cantelli; independence not required",
        },
        {
            "fixture": "harmonic_large_block_events",
            "partial_terms": len(harmonic),
            "partial_probability_mass": partial_probability_mass(harmonic),
            "infinite_series_fact": "sum_n 1/n diverges",
            "tail_event_probability": 1,
            "classification": borel_cantelli_classification(
                harmonic, infinite_series_known=True
            ),
            "assumption": "independent block events",
        },
    ]

    write_csv(OUTPUT_DIR / "maximal_winding_bounds.csv", maximal_rows)
    write_csv(OUTPUT_DIR / "tail_event_classification.csv", tail_rows)

    audit = {
        "source": "Scott Sheffield, MIT 18.175 Lecture 10",
        "source_url": "https://math.mit.edu/~sheffield/175/Lecture10.pdf",
        "results_used": [
            "first and second Borel-Cantelli lemmas",
            "Kolmogorov zero-one law",
            "Kolmogorov maximal inequality",
        ],
        "simulation_used": False,
        "scope": "independent block increments or events only",
        "extension_to_interacting_eigenvalue_paths": "not_proved",
    }
    (OUTPUT_DIR / "tail_winding_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )

    report = f"""# Tail Winding Zero-One Gate

## Exact result

Let `X_i` be independent, mean-zero vectors in `R^d` with finite coordinate
variances, and let `S_k = X_1 + ... + X_k`. Coordinatewise application of
Kolmogorov's maximal inequality followed by a union bound gives

```text
P(max_(k <= n) ||S_k||_infinity >= a)
    <= a^(-2) sum_j Var(S_n^(j)).
```

For pure three-braid blocks, the three coordinates may be the labelled
pair-winding increments. This is an exact finite-horizon bound, not a
simulation and not a statement about the full nonabelian braid.

## Tail-event gate

For independent block events `A_n`, the event `A_n infinitely often` is a
tail event. Borel-Cantelli supplies the useful dichotomy:

- if `sum P(A_n) < infinity`, its probability is zero;
- if the events are independent and the sum diverges, its probability is one.

Kolmogorov's zero-one law independently explains why an event determined only
by arbitrarily late independent blocks cannot have a probability strictly
between zero and one.

The two deterministic fixtures are:

- `1/n^2`: partial mass {tail_rows[0]["partial_probability_mass"]:.9f};
  the complete series converges, so late large-block events occur only
  finitely often almost surely;
- `1/n`: partial mass {tail_rows[1]["partial_probability_mass"]:.9f};
  the complete series diverges, so independent late large-block events occur
  infinitely often almost surely.

## Boundary

This gate does **not** directly apply to interacting Ginibre or Dyson
eigenvalue trajectories, overlapping local triples, or conditioned increments.
Those models require an independent-block decomposition, a martingale
replacement, or an appropriate mixing theorem before the bound can be used.
It also controls an abelian pair-winding shadow, not knot type.

## Source

Scott Sheffield, MIT 18.175 Lecture 10, *Zero-one laws and maximal
inequalities*: https://math.mit.edu/~sheffield/175/Lecture10.pdf
"""
    (OUTPUT_DIR / "TAIL_WINDING_ZERO_ONE_REPORT.md").write_text(
        report,
        encoding="utf-8",
    )
    print(f"wrote tail-winding gate to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
