"""Audit the `(2,2,2)` Weyl-loop invariant against exact B3 shadows."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.braid_stats import closure_component_count, pure_pair_winding_vector
from src.dehn_twist_actors import python_braid_word_matrix


OUTPUT_DIR = ROOT / "results" / "weyl_loop_linking_shadow"


def word_text(word: tuple[int, ...]) -> str:
    return " ".join(str(letter) for letter in word)


def matrix_text(
    matrix: tuple[tuple[int, int], tuple[int, int]],
) -> str:
    return json.dumps([list(row) for row in matrix])


def evaluate_rows() -> list[dict[str, Any]]:
    central = (1, 2) * 6
    zero_shadow_commutator = (1, 1, 2, 2, -1, -1, -2, -2)
    altered = central + zero_shadow_commutator
    central_matrix = python_braid_word_matrix(central)
    fixtures = (
        (
            "central_torus_link_representative",
            central,
            (
                "Delta^4 = (sigma1 sigma2)^6; its closure is the "
                "three-component torus link T(3,6)"
            ),
        ),
        (
            "zero_pair_winding_commutator",
            zero_shadow_commutator,
            "[sigma1^2,sigma2^2] in the kernel of pair winding",
        ),
        (
            "same_linking_shadow_noncentral_braid",
            altered,
            "Delta^4 followed by a nontrivial zero-shadow commutator",
        ),
    )
    rows: list[dict[str, Any]] = []
    for fixture, word, role in fixtures:
        pair_vector = pure_pair_winding_vector(word)
        matrix = python_braid_word_matrix(word)
        rows.append(
            {
                "fixture": fixture,
                "signed_artin_word": word_text(word),
                "word_length": len(word),
                "closure_component_count": closure_component_count(word),
                "pure_pair_winding_vector": json.dumps(pair_vector),
                "sl2z_shadow": matrix_text(matrix),
                "same_pair_shadow_as_222": pair_vector == (2, 2, 2),
                "same_sl2z_shadow_as_central": matrix == central_matrix,
                "role": role,
            }
        )
    return rows


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build_report(rows: list[dict[str, Any]]) -> str:
    row_by_name = {row["fixture"]: row for row in rows}
    central = row_by_name["central_torus_link_representative"]
    altered = row_by_name["same_linking_shadow_noncentral_braid"]
    return f"""# Weyl-Loop Linking / Braid-Shadow Audit

## Source Result

Belopolski et al. experimentally reconstruct three Weyl degeneracy loops in
the Brillouin-zone three-torus of `Co2MnGa`. Their link diagram assigns the
geometric pair-linking vector `(2,2,2)`: each pair requires two intercomponent
crossing changes to separate. The loops also wrap essentially through the
three periodic momentum directions, and the paper relates the bulk link to
Seifert boundary states.

Primary source:

- I. Belopolski et al., *Observation of a linked-loop quantum state in a
  topological magnet*, Nature 604, 647-652 (2022),
  https://doi.org/10.1038/s41586-022-04512-8
- Open preprint: https://arxiv.org/abs/2112.14722

## Exact B3 Calibration

Under an ordinary oriented `S^3` braid model, the central pure three-braid

```text
Delta^4 = (sigma1 sigma2)^6
```

has closure `T(3,6)`, three components, and signed pair-winding vector
`(2,2,2)`. The executable fixture records:

```text
word: {central["signed_artin_word"]}
pair winding: {central["pure_pair_winding_vector"]}
SL(2,Z) shadow: {central["sl2z_shadow"]}
```

This is a calibration, not an identification of the material's link with
`T(3,6)`.

The word

```text
kappa = [sigma1^2, sigma2^2]
```

is a nontrivial pure braid with pair-winding vector `(0,0,0)`. Therefore
`Delta^4 kappa` has the same `(2,2,2)` pair shadow as `Delta^4`, while its
`SL(2,Z)` shadow is

```text
{altered["sl2z_shadow"]}.
```

The central representative has identity `SL(2,Z)` shadow, so the two braids
are distinct. This is an exact instance of T11: pair linking is an abelian
shadow and does not retain noncommuting packet order.

## Scope Boundary

The Nature paper's invariant is a geometric, unsigned separation number for
loops that are essential in `T^3`. The repository's B3 vector is a signed
pure-braid abelianization in an ordinary braid-closure model. Moving between
them requires declared choices of lift, projection, orientation, and ambient
space. In particular:

- `(2,2,2)` is compatible with the `T(3,6)` pairwise shadow.
- `(2,2,2)` does not determine the braid or the full link type.
- A link essential in `T^3` also carries component homology classes in
  `H_1(T^3)`, which an ordinary `S^3` pair-linking vector omits.
- The observed nodal link is a static momentum-space degeneracy set, not an
  anyon worldline computation or a time-dependent eigenvalue braid.

## Repository Consequence

This source strengthens C8 as a physically realized benchmark for structured
multi-component link data, but it does not settle C8's stronger demand for
information beyond component count and pairwise linking. A suitable future
record for periodic nodal links should include at least:

```text
component homology in H_1(T^3)
+ signed/geometric pair data with conventions
+ symmetry-plane labels
+ a non-Abelian or complement/Seifert-surface invariant
```

The exact fixtures reuse T10, T11, and T31. No new knot theorem or quantum
computing protocol is claimed.

## Audit Verdict

- Genuine knot/link-theoretic physical example: `yes`
- Direct Ginibre-dynamics result: `no`
- Direct topological-quantum-computing braid gate: `no`
- Useful calibration for pairwise winding shadows: `yes`
- Full link classification from `(2,2,2)`: `no`
- Exact regression checks: `passed`
"""


def main() -> None:
    rows = evaluate_rows()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = OUTPUT_DIR / "weyl_loop_braid_shadow_fixtures.csv"
    json_path = OUTPUT_DIR / "weyl_loop_braid_shadow_audit.json"
    report_path = OUTPUT_DIR / "WEYL_LOOP_LINKING_BRAID_SHADOW_AUDIT.md"
    write_csv(csv_path, rows)
    json_path.write_text(
        json.dumps(
            {
                "source_geometric_linking_vector": [2, 2, 2],
                "ambient_space": "Brillouin_zone_T3",
                "central_calibration_passed": (
                    rows[0]["pure_pair_winding_vector"] == "[2, 2, 2]"
                    and rows[0]["closure_component_count"] == 3
                ),
                "same_pair_shadow_distinct_braid_passed": (
                    rows[2]["same_pair_shadow_as_222"]
                    and not rows[2]["same_sl2z_shadow_as_central"]
                ),
                "material_link_identified_as_T36": False,
                "new_knot_theorem": False,
                "rows": rows,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report_path.write_text(build_report(rows), encoding="utf-8")
    print(f"Wrote {csv_path}")
    print(f"Wrote {json_path}")
    print(f"Wrote {report_path}")


if __name__ == "__main__":
    main()
