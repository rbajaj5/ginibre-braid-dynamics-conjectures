"""Generate exact fixtures for the alternation-to-randomness interpolation."""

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

from src.alternation_randomness_interpolation import (
    alternation_probability,
    binary_entropy,
    endpoint_spin_correlation,
    kl_from_fair_bits,
    path_entropy_bits,
    ravi_schedule,
)


OUTPUT_DIR = ROOT / "results" / "alternation_randomness_interpolation"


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


def schedule_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for step in range(1, 65):
        schedule = ravi_schedule(step)
        alpha = schedule[-1]
        q = alternation_probability(alpha)
        correlation = endpoint_spin_correlation(schedule)
        rows.append(
            {
                "step": step,
                "alpha_n": str(alpha),
                "alternation_probability_q_n": str(q),
                "transition_entropy_bits": f"{binary_entropy(q):.15g}",
                "endpoint_spin_correlation": str(correlation),
                "path_entropy_bits": f"{path_entropy_bits(schedule):.15g}",
                "kl_from_uniform_bits": f"{kl_from_fair_bits(schedule):.15g}",
                "complement_symmetric": True,
                "correlation_formula": f"(-1)^{step}/{step}!",
            }
        )
    return rows


def report_text(rows: list[dict[str, Any]]) -> str:
    last = rows[-1]
    return f"""# Canonical Alternation-to-Randomness Report

## Archived question

The 2014 MathOverflow question proposed

```text
P(X_(n+1) != X_n) = 1/2 + 1/(2n).
```

This package treats that formula as a nonhomogeneous symmetric Markov chain.

## T71 exact result

For a general schedule `q_n=(1+alpha_n)/2`,

```text
E[(-1)^X_i (-1)^X_j]
  = (-1)^(j-i) product_(k=i)^(j-1) alpha_k.
```

For `alpha_n=1/n`, this becomes

```text
E[(-1)^X_1 (-1)^X_(m+1)] = (-1)^m/m!.
```

The path law is invariant under `0 <-> 1`. It is also the unique
maximum-entropy path law among complement-symmetric laws with the same
nearest-neighbor anticorrelations.

At step 64 the exact endpoint correlation is

```text
{last["endpoint_spin_correlation"]}.
```

The cumulative entropy deficit from 65 fair bits is
**{float(last["kl_from_uniform_bits"]):.8f} bits**. Local transitions approach
fairness, but finite-prefix nonuniformity remains measurable.

## Pseudorandomness boundary

The construction is not a cryptographic generator. Its schedule is public,
its correlations are explicit, and no computational indistinguishability
claim is made. It is a canonical maximum-entropy interpolation under local
constraints, not a source of secret randomness.

## Braid boundary

A binary transition can schedule two local actions, but it does not encode
generator signs, noncommuting order, collision avoidance, or closure
topology. No knot probability follows from T71.

## Scope

- All path probabilities and correlations are exact rational values.
- Entropies are floating-point evaluations of closed formulas.
- No random simulation, GPU run, or topology validation was used.
- T71 is standard-derived, not claimed as a literature-new theorem.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = schedule_rows()
    csv_path = OUTPUT_DIR / "alternation_randomness_schedule.csv"
    report_path = OUTPUT_DIR / "ALTERNATION_RANDOMNESS_REPORT.md"
    write_csv(csv_path, rows)
    report_path.write_text(report_text(rows), encoding="utf-8")
    artifacts = (csv_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_alternation_randomness_interpolation.py",
        "artifacts": {
            path.name: {
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            }
            for path in artifacts
        },
    }
    (OUTPUT_DIR / "alternation_randomness_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote alternation/randomness fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
