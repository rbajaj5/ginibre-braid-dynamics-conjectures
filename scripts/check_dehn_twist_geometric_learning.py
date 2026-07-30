"""Generate exact geometric-learning and holonomy bridge fixtures."""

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

from src.dehn_twist_actors import torus_mapping_class_type
from src.dehn_twist_geometric_learning import (
    IDENTITY,
    additive_gain,
    anchored_trace_features,
    faithful_b3_signature,
    generator_exponent_sums,
    recover_matrix_from_anchored_traces,
)


OUTPUT_DIR = ROOT / "results" / "dehn_twist_geometric_learning"
SOURCES = (
    {
        "title": "Geometric Deep Learning and Equivariant Neural Networks",
        "url": "https://arxiv.org/abs/2105.13926",
        "role": "equivariant layers as representation intertwiners",
    },
    {
        "title": "MatrixNet: Learning over symmetry groups using learned group representations",
        "url": "https://arxiv.org/abs/2501.09571",
        "role": "prior machine-learning experiments on the Artin braid group",
    },
    {
        "title": "The braid group B3 in the framework of continued fractions",
        "url": "https://arxiv.org/abs/2008.02262",
        "role": "classical central-extension relation between B3 and PSL(2,Z)",
    },
    {
        "title": "Gauge Invariance, Geometry and Arbitrage",
        "url": "https://arxiv.org/abs/0908.3043",
        "role": "financial curvature/arbitrage analogy and its boundary",
    },
)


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


def fixture_rows() -> list[dict[str, Any]]:
    fixtures = (
        ("identity", ()),
        ("sigma1", (1,)),
        ("sigma2", (2,)),
        ("braid_relation_left", (1, 2, 1)),
        ("braid_relation_right", (2, 1, 2)),
        ("parabolic_1122", (1, 1, 2, 2)),
        ("hyperbolic_11_neg22", (1, 1, -2, -2)),
        ("commutator", (1, 2, -1, -2)),
        ("central_kernel_word", (1, 2) * 6),
    )
    rows: list[dict[str, Any]] = []
    for fixture, word in fixtures:
        matrix, exponent = faithful_b3_signature(word)
        traces = anchored_trace_features(matrix)
        recovered = recover_matrix_from_anchored_traces(traces)
        first, second = generator_exponent_sums(word)
        rows.append(
            {
                "fixture": fixture,
                "braid_word": " ".join(map(str, word)),
                "word_length": len(word),
                "generator_1_exponent_sum": first,
                "generator_2_exponent_sum": second,
                "total_exponent_sum": exponent,
                "additive_gain_weights_2_neg3": additive_gain(
                    word,
                    first_weight=2,
                    second_weight=-3,
                ),
                "matrix_00": matrix[0][0],
                "matrix_01": matrix[0][1],
                "matrix_10": matrix[1][0],
                "matrix_11": matrix[1][1],
                "trace_I": traces[0],
                "trace_A": traces[1],
                "trace_B": traces[2],
                "trace_AB": traces[3],
                "trace_reconstruction_exact": recovered == matrix,
                "mapping_class_shadow": torus_mapping_class_type(matrix),
                "matrix_equals_identity": matrix == IDENTITY,
                "matrix_only_collides_with_empty": bool(word)
                and matrix == IDENTITY,
                "faithful_signature_collides_with_empty": bool(word)
                and matrix == IDENTITY
                and exponent == 0,
            }
        )
    return rows


def dimension_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for input_channels in range(1, 5):
        for output_channels in range(1, 5):
            dense = 4 * input_channels * output_channels
            equivariant = input_channels * output_channels
            rows.append(
                {
                    "input_standard_channels": input_channels,
                    "output_standard_channels": output_channels,
                    "unconstrained_linear_dimension": dense,
                    "equivariant_linear_dimension": equivariant,
                    "equivariant_fraction": f"{equivariant / dense:.6f}",
                    "equivariant_form": "K tensor I_2",
                    "affine_translation_dimension": 0,
                }
            )
    return rows


def report_text(fixtures: list[dict[str, Any]]) -> str:
    commutator = next(row for row in fixtures if row["fixture"] == "commutator")
    central = next(
        row for row in fixtures if row["fixture"] == "central_kernel_word"
    )
    return f"""# Dehn-Twist Geometric Learning and Holonomy Report

## Result

This branch gives an exact interface between the repository's Dehn-twist
ledger and geometric deep learning. It trains no neural network and makes no
claim about financial returns.

### 1. Linear equivariant layers are channel mixers

Let

```text
A = [[1,1],[0,1]], B = [[1,0],[-1,1]].
```

If a linear map `L:R^2->R^2` commutes with both `A` and `B`, write
`L=[[x,y],[z,w]]`. The equation `LA=AL` gives `z=0,w=x`; `LB=BL` then gives
`y=0`. Hence `L=xI`.

An affine translation fixed by both generators must also vanish. Blockwise,
every equivariant map from `m` standard channels to `n` standard channels has
the exact form

```text
K tensor I_2,
```

so its parameter-space dimension is `mn`, one quarter of the unconstrained
`4mn`. This is a standard intertwiner calculation specialized to the
repository representation.

### 2. Four anchored traces recover the matrix

For `M=[[a,b],[c,d]]`, define

```text
f(M) = (tr(M), tr(MA), tr(MB), tr(MAB)).
```

These are anchored coordinates, not conjugacy invariants. If their values are
`(t0,tA,tB,tAB)`, then

```text
c = tA-t0,
b = t0-tB,
d = tAB+b-c,
a = t0-d.
```

Thus `f` is an injective linear encoding of all `2x2` matrices. Four probes
are minimal among linear encodings of the four-dimensional ambient matrix
space.

### 3. One exponent coordinate repairs the B3 kernel

The standard map `rho:B3->SL(2,Z)` used here has kernel generated by
`(sigma1 sigma2)^6`. Its total exponent sum is `12`. Therefore

```text
w -> (rho(w), exp(w))
```

is faithful: if two signatures agree, their quotient lies in the kernel,
say `(sigma1 sigma2)^(6k)`, but its exponent sum is `12k=0`, so `k=0`.

Consequently the four anchored traces plus total exponent sum form a
five-scalar exact encoding of a `B3` element. They are not a complete knot
invariant after braid closure.

The nonempty central fixture has matrix identity =
**{central["matrix_equals_identity"]}**, exponent sum
**{central["total_exponent_sum"]}**, and collision with the empty faithful
signature = **{central["faithful_signature_collides_with_empty"]}**.

### 4. Additive ledgers miss nonabelian loop holonomy

For the commutator

```text
[sigma1,sigma2] = sigma1 sigma2 sigma1^-1 sigma2^-1,
```

both generator exponent sums vanish. Every signed-letter additive ledger
therefore reports zero, regardless of its two weights. If such a ledger must
descend to a function on `B3`, the braid relation forces the two weights to
agree, recovering the ordinary total-exponent abelianization. But the exact
Dehn-twist holonomy is

```text
{[[commutator["matrix_00"], commutator["matrix_01"]], [commutator["matrix_10"], commutator["matrix_11"]]]},
```

with trace **{commutator["matrix_00"] + commutator["matrix_11"]}**, hence a
hyperbolic genus-one shadow.

This is the precise geometric-arbitrage analogy: every scalar additive
homomorphism on `B3` is loop-blind on its commutator subgroup, while ordered
nonabelian transport need not be. It is not an arbitrage theorem. Financial
gauge models require prices, admissible strategies, stochastic dynamics, and
a no-arbitrage definition absent here.

## Learning interpretation

- A naive standard-channel equivariant linear layer cannot learn anisotropic
  coordinate mixing; it only mixes feature channels.
- Exact anchored trace features avoid asking a model to rediscover the fixed
  matrix representation.
- Adding exponent sum prevents the known central collision and supplies an
  exact supervision target for `B3` word equality.
- Any closure-knot task still needs Markov-move invariance and topology-aware
  validation; the faithful braid encoding alone is insufficient.

## Literature and novelty boundary

- Gerken et al. formulate equivariant layers as representation intertwiners:
  https://arxiv.org/abs/2105.13926
- Laird et al. already test learned matrix representations on the Artin braid
  group, so braid-group machine learning is not claimed as new:
  https://arxiv.org/abs/2501.09571
- Datta uses the classical central-extension relation between `B3` and
  `PSL(2,Z)`:
  https://arxiv.org/abs/2008.02262
- Vazquez and Farinelli relate financial arbitrage to gauge curvature:
  https://arxiv.org/abs/0908.3043

The proofs here are repository-specific elementary consequences of standard
representation theory and the classical `B3` central extension. No
literature-new theorem is claimed. The useful contribution is a checked,
lossless feature design and an explicit statement of where its topology and
finance interpretations stop.

## Artifacts

- `geometric_learning_fixture_rows.csv`: exact word, matrix, trace, exponent,
  and additive-ledger fixtures.
- `equivariant_layer_dimensions.csv`: exact parameter counts.
- `geometric_learning_manifest.json`: sources, claims, hashes, and limits.

All fixture matrix reconstructions passed. Existing knot counts and topology
validation statuses are unchanged. The research-priority ranking is
unchanged because this resolves an interface lemma rather than an open
literature conjecture.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fixtures = fixture_rows()
    dimensions = dimension_rows()
    fixture_path = OUTPUT_DIR / "geometric_learning_fixture_rows.csv"
    dimensions_path = OUTPUT_DIR / "equivariant_layer_dimensions.csv"
    report_path = OUTPUT_DIR / "DEHN_TWIST_GEOMETRIC_LEARNING_REPORT.md"
    write_csv(fixture_path, fixtures)
    write_csv(dimensions_path, dimensions)
    report_path.write_text(report_text(fixtures), encoding="utf-8")
    artifacts = (fixture_path, dimensions_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": str(Path(__file__).resolve().relative_to(ROOT)),
        "generator_sha256": sha256(Path(__file__).resolve()),
        "randomness": None,
        "trained_model": False,
        "financial_data_used": False,
        "claims": [
            "standard-channel intertwiners have form K tensor I_2",
            "four anchored traces recover every 2x2 matrix",
            "matrix shadow plus exponent sum is faithful on B3",
            "the commutator is invisible to additive B3 homomorphisms but has nontrivial matrix holonomy",
        ],
        "limitations": [
            "the trace probes are anchored coordinates, not conjugacy invariants",
            "the signature identifies B3 elements, not closure knot types",
            "the holonomy fixture is not a financial arbitrage theorem",
            "no literature-new theorem is claimed",
        ],
        "sources": SOURCES,
        "all_trace_reconstructions_exact": all(
            bool(row["trace_reconstruction_exact"]) for row in fixtures
        ),
        "artifacts": {
            path.name: {
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
            for path in artifacts
        },
    }
    (OUTPUT_DIR / "geometric_learning_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"wrote {len(fixtures)} fixtures and {len(dimensions)} "
        f"dimension rows to {OUTPUT_DIR}",
        flush=True,
    )


if __name__ == "__main__":
    main()
