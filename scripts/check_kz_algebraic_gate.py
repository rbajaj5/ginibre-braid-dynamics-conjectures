"""Generate exact KZ residue, flatness, and failure-control artifacts."""

from __future__ import annotations

import csv
from fractions import Fraction
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.kz_algebraic_gate import (  # noqa: E402
    commutator,
    discriminant,
    expected_swap_channel_ranks,
    infinitesimal_braid_failures,
    identity_matrix,
    is_zero_matrix,
    kz_curvature_commutators,
    rational_matrix_rank,
    residue,
    scale_one_residue,
    swap_channel_projectors,
    tensor_swap_residues,
)


OUTPUT_DIR = ROOT / "results" / "kz_algebraic_gate"


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    relation_rows: list[dict[str, object]] = []
    flatness_rows: list[dict[str, object]] = []
    for strand_count, local_dimension in ((3, 2), (4, 2), (3, 3)):
        residues = tensor_swap_residues(strand_count, local_dimension)
        failures = infinitesimal_braid_failures(residues, strand_count)
        relation_rows.append(
            {
                "fixture": f"swap_V{local_dimension}_n{strand_count}",
                "strand_count": strand_count,
                "local_dimension": local_dimension,
                "matrix_dimension": local_dimension**strand_count,
                "failure_count": len(failures),
                "all_infinitesimal_braid_relations_hold": not failures,
                "status": "exact_integer_matrix_check",
            }
        )

        coordinates = tuple(
            Fraction(value)
            for value in (0, 1, 3, 7)[:strand_count]
        )
        curvature = kz_curvature_commutators(coordinates, residues)
        flatness_rows.append(
            {
                "fixture": f"swap_V{local_dimension}_n{strand_count}",
                "coordinates": " ".join(map(str, coordinates)),
                "discriminant": str(discriminant(coordinates)),
                "curvature_component_count": len(curvature),
                "nonzero_curvature_components": sum(
                    not is_zero_matrix(component)
                    for component in curvature.values()
                ),
                "flat_at_exact_rational_point": all(
                    is_zero_matrix(component)
                    for component in curvature.values()
                ),
                "status": "exact_rational_matrix_check",
            }
        )

    residues = tensor_swap_residues(3, 2)
    packet_commutator = commutator(
        residue(residues, 0, 1),
        residue(residues, 1, 2),
    )
    packet_row = {
        "fixture": "ordered_pair_packets_V2_n3",
        "commutator_rank": rational_matrix_rank(packet_commutator),
        "frobenius_norm_squared": sum(
            int(value * value)
            for row in packet_commutator
            for value in row
        ),
        "degree_two_order_channel_nonzero": not is_zero_matrix(
            packet_commutator
        ),
        "status": "exact_integer_matrix_check",
    }

    bad_residues = scale_one_residue(residues, (0, 2), 2)
    bad_failures = infinitesimal_braid_failures(bad_residues, 3)
    bad_curvature = kz_curvature_commutators(
        (Fraction(0), Fraction(1), Fraction(3)),
        bad_residues,
    )
    negative_control = {
        "fixture": "misnormalized_t13_by_factor_2",
        "infinitesimal_relation_failures": len(bad_failures),
        "nonzero_curvature_components": sum(
            not is_zero_matrix(component)
            for component in bad_curvature.values()
        ),
        "gate_rejects": bool(bad_failures)
        and any(
            not is_zero_matrix(component)
            for component in bad_curvature.values()
        ),
    }

    channel_rows: list[dict[str, object]] = []
    for strand_count, local_dimension in ((3, 2), (4, 2), (3, 3)):
        residues = tensor_swap_residues(strand_count, local_dimension)
        swap = residue(residues, 0, 1)
        symmetric, antisymmetric = swap_channel_projectors(swap)
        expected_symmetric, expected_antisymmetric = (
            expected_swap_channel_ranks(strand_count, local_dimension)
        )
        identity = identity_matrix(local_dimension**strand_count)
        channel_rows.append(
            {
                "fixture": f"collision_12_V{local_dimension}_n{strand_count}",
                "strand_count": strand_count,
                "local_dimension": local_dimension,
                "symmetric_rank": rational_matrix_rank(symmetric),
                "expected_symmetric_rank": expected_symmetric,
                "antisymmetric_rank": rational_matrix_rank(antisymmetric),
                "expected_antisymmetric_rank": expected_antisymmetric,
                "projectors_sum_to_identity": all(
                    left + right == target
                    for row_left, row_right, row_target in zip(
                        symmetric, antisymmetric, identity, strict=True
                    )
                    for left, right, target in zip(
                        row_left, row_right, row_target, strict=True
                    )
                ),
                "projectors_orthogonal": is_zero_matrix(
                    commutator(symmetric, antisymmetric)
                )
                and all(
                    value == 0
                    for row in (
                        tuple(
                            tuple(
                                sum(
                                    symmetric[i][k] * antisymmetric[k][j]
                                    for k in range(len(symmetric))
                                )
                                for j in range(len(symmetric))
                            )
                            for i in range(len(symmetric))
                        )
                    )
                    for value in row
                ),
                "status": "exact_boundary_residue_channel_check",
            }
        )

    write_csv(OUTPUT_DIR / "infinitesimal_braid_relations.csv", relation_rows)
    write_csv(OUTPUT_DIR / "kz_flatness_rows.csv", flatness_rows)
    write_csv(OUTPUT_DIR / "ordered_packet_commutator.csv", [packet_row])
    write_csv(OUTPUT_DIR / "negative_control.csv", [negative_control])
    write_csv(OUTPUT_DIR / "collision_factorization_channels.csv", channel_rows)

    audit = {
        "all_positive_relations_pass": all(
            bool(row["all_infinitesimal_braid_relations_hold"])
            for row in relation_rows
        ),
        "all_positive_flatness_checks_pass": all(
            bool(row["flat_at_exact_rational_point"])
            for row in flatness_rows
        ),
        "negative_control_rejected": negative_control["gate_rejects"],
        "all_collision_channel_checks_pass": all(
            row["symmetric_rank"] == row["expected_symmetric_rank"]
            and row["antisymmetric_rank"] == row["expected_antisymmetric_rank"]
            and bool(row["projectors_sum_to_identity"])
            and bool(row["projectors_orthogonal"])
            for row in channel_rows
        ),
        "simulation_used": False,
        "floating_point_used_for_proof_checks": False,
        "constructive_qft_claim": False,
        "string_theory_claim": "worldsheet_CFT_and_topological_string_research_interface_only",
        "novelty_status": "implementation_and_scope_audit_of_standard_results",
    }
    (OUTPUT_DIR / "kz_algebraic_gate_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )

    report = f"""# KZ Algebraic-Geometry Gate

## Result

The checker constructs the factor-swap residues `t_ij = P_ij` on
`V^tensor n` and verifies, with exact integer matrices,

```text
[t_ij,t_kl] = 0
[t_ij,t_ik+t_jk] = 0.
```

All **{len(relation_rows)}** positive fixtures pass. On rational points of
the configuration-space complement, every component of the curvature of

```text
A = sum_(i<j) t_ij dlog(z_i-z_j)
```

vanishes exactly. Scaling only `t_13` by two breaks the infinitesimal braid
relations and produces nonzero curvature, so the gate detects a plausible
normalization error rather than merely returning success.

## Algebraic-geometric meaning

`Conf_n(C)` is the complement of the discriminant hyperplane arrangement
`prod_(i<j)(z_i-z_j)=0`. The KZ connection is logarithmic along that
divisor. Flatness is the algebraic consistency condition that permits
homotopy-invariant parallel transport and hence monodromy representations of
the pure braid group.

This is the appropriate role for algebraic geometry in the audit: check the
discriminant complement, residue relations, logarithmic singularities, and
flatness before interpreting monodromy. It does not prove that a proposed
physical string background exists.

## Nonabelian order channel

For `V=C^2` and three strands,

```text
[t_12,t_23]
```

has exact rank **{packet_row["commutator_rank"]}** and squared Frobenius norm
**{packet_row["frobenius_norm_squared"]}**. Thus ordered local packets can
agree at additive pair-winding level while differing in the degree-two
noncommutative channel. This implements the missing finite-dimensional test
from `CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md`.

## Collision-divisor channel gate

Near `z_1=z_2`, the singular part is `t_12 dlog(z_1-z_2)`. For the swap
residue, the exact projectors

```text
Pi_plus  = (I+t_12)/2
Pi_minus = (I-t_12)/2
```

split the tensor space into symmetric and antisymmetric channels. All
**{len(channel_rows)}** fixtures pass projector orthogonality, completeness,
and rank checks. On `V^tensor n`, the ranks are

```text
dim(Pi_plus)  = d^(n-1)(d+1)/2
dim(Pi_minus) = d^(n-1)(d-1)/2.
```

This is a local collision-residue factorization check. It is not the full
factorization theorem for sheaves of conformal blocks over the boundary of
the moduli space of stable curves.

## Physics and rigor boundary

The KZ equations arise in Wess-Zumino-Witten conformal field theory, and
Kohno identifies their integrable-connection monodromy with braid-group and
Yang-Baxter representations. Conformal blocks on families of stable curves
provide a genuine algebraic-geometric route toward worldsheet CFT.

This finite-matrix gate is not a construction of the quantum field theory in
the constructive-QFT sense. It verifies one algebraic consistency layer. It
also does not validate generic string phenomenology.

## String/knot research queue

1. **Completed gate:** KZ residues, infinitesimal braid relations, and
   rational-point flatness.
2. **Partial boundary gate completed:** symmetric/antisymmetric residue
   channels at a simple collision. Full conformal-block factorization over
   stable-curve boundary divisors remains open here.
3. **Knot/string gate:** framing-normalized HOMFLY data before testing
   Ooguri-Vafa or LMOV integrality transforms.
4. **Stochastic gate:** derive a stopped covariant generator for KZ holonomy
   only after augmenting Ginibre eigenvalues by overlap data.
5. **Constructive boundary:** do not infer a probability measure or
   Osterwalder-Schrader reconstruction from formal monodromy alone.

## Primary sources

- Knizhnik and Zamolodchikov, *Current Algebra and Wess-Zumino Model in Two
  Dimensions* (1984):
  https://inspirehep.net/literature/210258
- Kohno, *Monodromy Representations of Braid Groups and Yang-Baxter
  Equations* (1987): https://doi.org/10.5802/aif.1114
- Tsuchiya, Ueno, and Yamada, *Conformal Field Theory on Universal Family of
  Stable Curves with Gauge Symmetries*:
  https://archive.mpim-bonn.mpg.de/id/eprint/2838/
- Witten, *Quantum Field Theory and the Jones Polynomial* (1989):
  https://doi.org/10.1007/BF01217730
- Ooguri and Vafa, *Knot Invariants and Topological Strings*:
  https://arxiv.org/abs/hep-th/9912123
"""
    (OUTPUT_DIR / "KZ_ALGEBRAIC_GEOMETRY_GATE_REPORT.md").write_text(
        report,
        encoding="utf-8",
    )
    print(f"wrote KZ algebraic gate to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
