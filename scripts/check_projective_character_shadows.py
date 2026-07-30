"""Generate exact finite-character certificates for selected B3 laws."""

from __future__ import annotations

import csv
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.braid_stats import pure_pair_winding_vector
from src.projective_character_shadows import (
    character_tv_lower_bound,
    exact_b3_total_variation,
    normalized_projective_character,
    projective_fixed_count,
)


OUTPUT_DIR = ROOT / "results" / "projective_character_shadows"
IDENTITY_RELATION_WORD = (-2, -1, -2, 1, 2, 1)
PAIR_WINDING_BLIND_WORD = (-2, 1, -2, 1, -2, 1)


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


def certificate_rows() -> list[dict[str, Any]]:
    left = {IDENTITY_RELATION_WORD: Fraction(1)}
    right = {PAIR_WINDING_BLIND_WORD: Fraction(1)}
    rows: list[dict[str, Any]] = []
    for prime in (2, 3, 5, 7, 11):
        rows.append(
            {
                "prime": prime,
                "word_A": json.dumps(IDENTITY_RELATION_WORD),
                "word_B": json.dumps(PAIR_WINDING_BLIND_WORD),
                "pair_winding_A": json.dumps(
                    pure_pair_winding_vector(IDENTITY_RELATION_WORD)
                ),
                "pair_winding_B": json.dumps(
                    pure_pair_winding_vector(PAIR_WINDING_BLIND_WORD)
                ),
                "fixed_points_A": projective_fixed_count(
                    IDENTITY_RELATION_WORD,
                    prime=prime,
                ),
                "fixed_points_B": projective_fixed_count(
                    PAIR_WINDING_BLIND_WORD,
                    prime=prime,
                ),
                "normalized_character_A": str(
                    normalized_projective_character(
                        IDENTITY_RELATION_WORD,
                        prime=prime,
                    )
                ),
                "normalized_character_B": str(
                    normalized_projective_character(
                        PAIR_WINDING_BLIND_WORD,
                        prime=prime,
                    )
                ),
                "character_tv_lower_bound": str(
                    character_tv_lower_bound(left, right, prime=prime)
                ),
                "exact_b3_total_variation": str(
                    exact_b3_total_variation(left, right)
                ),
                "pair_winding_distinguishes": False,
                "projective_character_distinguishes": (
                    normalized_projective_character(
                        IDENTITY_RELATION_WORD,
                        prime=prime,
                    )
                    != normalized_projective_character(
                        PAIR_WINDING_BLIND_WORD,
                        prime=prime,
                    )
                ),
            }
        )
    return rows


def report_text(rows: list[dict[str, Any]]) -> str:
    detected = [
        int(row["prime"])
        for row in rows
        if row["projective_character_distinguishes"]
    ]
    return f"""# Projective-Character Braid-Law Report

## T74 exact certificate

For any two laws `mu,nu` on `B3` and the normalized permutation character
`phi_p` of the projective action,

```text
TV(mu,nu) >= |E_mu phi_p - E_nu phi_p|.
```

The CSV checks a pure-braid pair with equal exponent sum and equal pair
winding `(0,0,0)`. One word is braid-equivalent to the identity; the other
is nontrivial. Projective characters distinguish the deterministic laws at
primes **{", ".join(map(str, detected))}**.

At `p=3` and `p=7`, the character lower bound is `1`; at `p=5` it is
`5/6`. Exact group-level total variation is one.

## Meaning

The result supplies a rigorous finite prefilter for comparing stochastic
braid generators. It can detect distributional differences invisible to
pair winding without running closure recognition.

## Scope

- This is a standard bounded-character inequality with exact B3 fixtures.
- A zero gap is inconclusive.
- No knot-type, anyon-gate, or quantum-complexity conclusion follows.
- No stochastic simulation or GPU run was used.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = certificate_rows()
    csv_path = OUTPUT_DIR / "projective_character_certificates.csv"
    report_path = OUTPUT_DIR / "PROJECTIVE_CHARACTER_SHADOW_REPORT.md"
    write_csv(csv_path, rows)
    report_path.write_text(report_text(rows), encoding="utf-8")
    artifacts = (csv_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_projective_character_shadows.py",
        "artifacts": {
            path.name: {
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            }
            for path in artifacts
        },
    }
    (OUTPUT_DIR / "projective_character_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote projective character fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
