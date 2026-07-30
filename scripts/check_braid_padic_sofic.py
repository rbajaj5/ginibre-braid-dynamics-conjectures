"""Generate exact p-adic-ultrametric and sofic-quotient fixtures."""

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

from src.braid_padic_sofic import (
    ambient_codomain_size,
    congruence_depth,
    finite_signature_mod,
    ultrametric_distance,
)


OUTPUT_DIR = ROOT / "results" / "braid_padic_sofic"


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


def word_text(word: tuple[int, ...]) -> str:
    return " ".join(map(str, word))


def distance_rows() -> list[dict[str, Any]]:
    fixtures = (
        ("braid_relation", (1, 2, 1), (2, 1, 2)),
        ("central_kernel_vs_identity", (), (1, 2) * 6),
        ("commutator_vs_identity", (), (1, 2, -1, -2)),
        ("order_swap", (1, 2), (2, 1)),
        ("parabolic_vs_hyperbolic", (1, 1, 2, 2), (1, 1, -2, -2)),
    )
    rows: list[dict[str, Any]] = []
    for fixture, left, right in fixtures:
        for prime in (2, 3, 5):
            depth = congruence_depth(left, right, prime=prime)
            distance = ultrametric_distance(left, right, prime=prime)
            rows.append(
                {
                    "fixture": fixture,
                    "left_word": word_text(left),
                    "right_word": word_text(right),
                    "prime": prime,
                    "congruence_depth": "infinity" if depth is None else depth,
                    "distance": str(distance),
                    "distance_numerator": distance.numerator,
                    "distance_denominator": distance.denominator,
                    "equal_level_1": finite_signature_mod(
                        left,
                        prime=prime,
                        level=1,
                    )
                    == finite_signature_mod(right, prime=prime, level=1),
                    "equal_level_2": finite_signature_mod(
                        left,
                        prime=prime,
                        level=2,
                    )
                    == finite_signature_mod(right, prime=prime, level=2),
                    "equal_level_3": finite_signature_mod(
                        left,
                        prime=prime,
                        level=3,
                    )
                    == finite_signature_mod(right, prime=prime, level=3),
                    "equal_level_4": finite_signature_mod(
                        left,
                        prime=prime,
                        level=4,
                    )
                    == finite_signature_mod(right, prime=prime, level=4),
                }
            )
    return rows


def quotient_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for prime in (2, 3, 5):
        for level in range(1, 5):
            modulus = prime**level
            rows.append(
                {
                    "prime": prime,
                    "level": level,
                    "modulus": modulus,
                    "matrix_group_order": prime ** (3 * level - 2)
                    * (prime * prime - 1),
                    "exponent_factor_order": modulus,
                    "ambient_codomain_size": ambient_codomain_size(prime, level),
                    "actual_b3_quotient_order_status": "not_enumerated",
                    "sofic_action": "left_regular_on_B3_mod_K_r",
                    "multiplication_error": 0,
                    "fixed_point_fraction_nontrivial_eventually": 0,
                }
            )
    return rows


def report_text(rows: list[dict[str, Any]]) -> str:
    central = {
        int(row["prime"]): row
        for row in rows
        if row["fixture"] == "central_kernel_vs_identity"
    }
    return f"""# B3 p-Adic Ultrametric and Sofic Report

## T70 exact result

The T68 signature

```text
Phi(w) = (rho(w), exp(w)) in SL(2,Z) x Z
```

is faithful. For a prime `p`, reduce both coordinates modulo `p^r`, let
`K_r` be the kernel for `r>=1`, and set `K_0=B3`. The `K_r` form a nested
separating chain of finite-index normal subgroups. Therefore

```text
d_p(x,y) = p^(-max{{r : x^-1 y in K_r}})
```

is an exact bi-invariant ultrametric on `B3`.

The finite left-regular actions on `B3/K_r` are exact homomorphisms and
separate every nonidentity element. They consequently form a canonical sofic
approximation. This is a specialization of the standard
residually-finite-implies-sofic construction, not a new soficity theorem.
Integral-Burau congruence subgroups of braid groups are already studied in
the literature. The repository contribution is the explicit separating
matrix-plus-exponent specialization and its exact fixtures.

## Why the exponent channel matters

The central word

```text
(sigma1 sigma2)^6
```

has identity Dehn matrix but exponent sum 12. Its measured depths relative to
the identity are:

- `p=2`: depth **{central[2]["congruence_depth"]}**, distance **{central[2]["distance"]}**;
- `p=3`: depth **{central[3]["congruence_depth"]}**, distance **{central[3]["distance"]}**;
- `p=5`: depth **{central[5]["congruence_depth"]}**, distance **{central[5]["distance"]}**.

A matrix-only congruence metric would incorrectly assign distance zero to
this nontrivial braid.

## Finite-quotient size boundary

The output table records

```text
|SL(2,Z/p^r Z) x Z/p^r Z| = p^(4r-2)(p^2-1).
```

This is an ambient codomain size, not a claim that the B3 image has that
order. The matrix and exponent coordinates can satisfy compatibility
relations. No quotient order was inferred without enumeration or proof.

## Sofic entropy boundary

Sofic entropy is attached to a specified action or stationary process, not to
an isolated braid word. This branch supplies a canonical finite-model
sequence. It does not assign sofic entropy to the Ginibre, GOE/GUE, or bridge
sources because no measure-preserving B3 action or stationary braid subshift
has yet been fixed.

## C54 research question

For a declared stationary spectral-packet process or braid subshift, does
sofic entropy along the congruence quotients decompose into:

1. a mod-prime pair-winding contribution;
2. a nonabelian Dehn-holonomy residual; and
3. a central exponent contribution?

The question becomes meaningful only after the action, measure, and
approximation convention are fixed.

## Literature boundary

- Appel, Bloomquist, Gravel, and Holden:
  https://arxiv.org/abs/2011.13876
- Bloomquist, Patzt, and Scherich:
  https://arxiv.org/abs/2209.09889
- Bowen on sofic actions:
  https://arxiv.org/abs/0804.3582
- Kerr and Li on sofic entropy:
  https://arxiv.org/abs/1005.0399

## Scope

- All arithmetic in this package is exact integer or rational arithmetic.
- No simulation, GPU run, or knot validation was used.
- T70 is standard-derived and is not presented as a literature-new theorem.
- The completion is a closure in `SL(2,Z_p) x Z_p`, not automatically a
  pro-p group.
- Existing knot counts and topology statuses are unchanged.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    distances = distance_rows()
    quotients = quotient_rows()
    distance_path = OUTPUT_DIR / "braid_padic_distance_fixtures.csv"
    quotient_path = OUTPUT_DIR / "braid_congruence_quotient_levels.csv"
    report_path = OUTPUT_DIR / "BRAID_PADIC_SOFIC_REPORT.md"
    write_csv(distance_path, distances)
    write_csv(quotient_path, quotients)
    report_path.write_text(report_text(distances), encoding="utf-8")

    artifact_paths = (distance_path, quotient_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_braid_padic_sofic.py",
        "arithmetic": "exact_integer_and_fraction",
        "artifacts": {
            path.name: {
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            }
            for path in artifact_paths
        },
    }
    (OUTPUT_DIR / "braid_padic_sofic_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote exact p-adic braid fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
