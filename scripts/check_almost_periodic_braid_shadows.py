"""Generate exact almost-periodic pair-winding shadow calibrations."""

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

from src.almost_periodic_braid_shadows import (
    all_vectors,
    average_over_subspace,
    block_pair_winding_shadow,
    correlation_with_indicator,
    indicator_set,
    normalized_set_convolution,
    span,
)
from src.braid_stats import pure_pair_winding_vector
from src.dehn_twist_actors import (
    python_braid_word_matrix,
    torus_mapping_class_type,
)


OUTPUT_DIR = ROOT / "results" / "almost_periodic_braid_shadows"
WIGDERSON_URL = (
    "https://ywigderson.math.ethz.ch/math/static/AlmostPeriodicity.pdf"
)
CROOT_SISASK_URL = "https://arxiv.org/abs/1003.2978"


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


def calibration_row() -> dict[str, Any]:
    prime = 3
    block_count = 2
    dimension = 3 * block_count
    group = all_vectors(prime, dimension)
    basis = (
        (1, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0),
    )
    subspace = span(basis, prime)
    first = indicator_set(
        group,
        lambda x: (x[2] + x[3] + x[5]) % prime == 0,
    )
    second = indicator_set(group, lambda x: x[4] in (0, 1))
    target = indicator_set(
        group,
        lambda x: (x[2] + 2 * x[3] + x[4] + x[5]) % prime == 0,
    )
    convolution = normalized_set_convolution(
        first,
        second,
        group=group,
        prime=prime,
    )
    averaged = average_over_subspace(
        convolution,
        subspace,
        group=group,
        prime=prime,
    )
    original_correlation = correlation_with_indicator(
        convolution,
        target,
        group_size=len(group),
    )
    averaged_correlation = correlation_with_indicator(
        averaged,
        target,
        group_size=len(group),
    )
    return {
        "fixture": "F3_two_block_cylinder",
        "prime": prime,
        "pure_braid_block_count": block_count,
        "shadow_dimension": dimension,
        "group_size": len(group),
        "subspace_dimension": len(basis),
        "subspace_size": len(subspace),
        "first_set_size": len(first),
        "second_set_size": len(second),
        "target_set_size": len(target),
        "first_density": f"{len(first)}/{len(group)}",
        "second_density": f"{len(second)}/{len(group)}",
        "target_density": f"{len(target)}/{len(group)}",
        "original_correlation": str(original_correlation),
        "subspace_averaged_correlation": str(averaged_correlation),
        "absolute_difference": str(
            abs(averaged_correlation - original_correlation)
        ),
        "pointwise_invariance_exact": averaged == convolution,
        "randomness": "none",
        "interpretation": "exact calibration, not evidence about a braid source",
    }


def nonabelian_boundary_row() -> dict[str, Any]:
    word = (1, 1, 2, 2, -1, -1, -2, -2)
    pair_winding = pure_pair_winding_vector(word)
    matrix = python_braid_word_matrix(word)
    return {
        "fixture": "pure_commutator_sigma1sq_sigma2sq",
        "braid_word": " ".join(map(str, word)),
        "is_pure": True,
        "pair_winding_12": pair_winding[0],
        "pair_winding_13": pair_winding[1],
        "pair_winding_23": pair_winding[2],
        "pair_winding_mod_3": " ".join(
            map(str, block_pair_winding_shadow((word,), 3))
        ),
        "matrix_00": matrix[0][0],
        "matrix_01": matrix[0][1],
        "matrix_10": matrix[1][0],
        "matrix_11": matrix[1][1],
        "matrix_trace": matrix[0][0] + matrix[1][1],
        "mapping_class_shadow": torus_mapping_class_type(matrix),
        "abelian_shadow_detects": any(pair_winding),
        "nonabelian_matrix_detects": matrix != ((1, 0), (0, 1)),
    }


def report_text(
    calibration: dict[str, Any],
    boundary: dict[str, Any],
) -> str:
    return f"""# Almost-Periodic Braid-Shadow Report

## Source theorem

Yuval Wigderson's *An exposition of almost periodicity* proves the following
finite-field statement. If `A1,A2,S` are subsets of `F^n` and
`mu(A1),mu(A2)>=alpha`, then for every `epsilon>0` there is a subspace `V`
with

```text
codim(V) <= C epsilon^-2 log(2/alpha)^4
```

such that averaging `mu_A1 * mu_A2` over shifts in `V` changes its
correlation with `1_S` by at most `epsilon`.

Source: {WIGDERSON_URL}

## T69: pair-winding corollary

The abelianization of the pure three-braid group is its three labelled
pair-winding coordinates:

```text
P3 -> Z^3.
```

For `m` local pure-braid blocks, reduction modulo a prime gives

```text
P3^m -> F_p^(3m).
```

Applying Wigderson's theorem in this target space immediately gives a
low-codimension almost-period subspace for every dense convolution event
defined only through the reduced pair-winding shadows. This is a direct
corollary, not a new almost-periodicity theorem.

The result becomes potentially informative when `m` is large enough that the
codimension bound is below `3m`. For one local B3 block the ambient dimension
is only three, so the guaranteed subspace can be trivial.

## Exact calibration

The generated finite fixture uses:

- field: `F_{calibration["prime"]}`;
- pure-braid blocks: **{calibration["pure_braid_block_count"]}**;
- shadow dimension: **{calibration["shadow_dimension"]}**;
- group size: **{calibration["group_size"]}**;
- declared subspace dimension: **{calibration["subspace_dimension"]}**;
- set densities: **{calibration["first_density"]}** and
  **{calibration["second_density"]}**.

The selected cylinder sets are exactly invariant along the declared
subspace. The original and subspace-averaged correlations are both
**{calibration["original_correlation"]}**, with exact difference
**{calibration["absolute_difference"]}**.

This fixture checks normalization and implementation only. Wigderson's
theorem is what supplies the general existence result.

## Nonabelian boundary

Pair-winding almost-periodicity cannot control the full braid. The pure
commutator

```text
[sigma1^2,sigma2^2]
  = 1 1 2 2 -1 -1 -2 -2
```

has pair-winding vector

```text
({boundary["pair_winding_12"]},
 {boundary["pair_winding_13"]},
 {boundary["pair_winding_23"]})
```

but Dehn-twist matrix

```text
[[{boundary["matrix_00"]},{boundary["matrix_01"]}],
 [{boundary["matrix_10"]},{boundary["matrix_11"]}]],
```

with trace **{boundary["matrix_trace"]}**. Thus the abelian shadow reports
zero while the nonabelian mapping-class shadow is hyperbolic.

## Use as a randomness diagnostic

For a braid-derived random-number construction, concatenate pair-winding
residues from several local blocks and estimate convolution-event stability
under candidate subspace shifts. A large almost-period subspace indicates
compressible additive structure in that projection. It does not by itself
prove predictability, low entropy, or cryptographic weakness.

The recommended representation is two-channel:

1. an abelian pair-winding channel, where almost-periodicity and Fourier
   methods apply; and
2. a nonabelian Dehn-holonomy residual, which detects commutator structure.

## C53 research question

Do Ginibre, GOE/GUE-pocket, or controlled-bridge packet sources produce
mod-prime block pair-winding supports whose density stays bounded below, or
whose small-doubling/high-energy structure yields nontrivial almost-periods?
If so, do those almost-period directions remain stable under time refinement,
and what nonabelian information remains in the Dehn-holonomy residual?

The original Croot--Sisask technique has nonabelian group versions, but using
them here requires proving small-doubling or multiplicative-energy hypotheses
for the actual packet sets:

{CROOT_SISASK_URL}

## Scope

- No spectral or GPU experiment was run.
- No random-number-generator security claim is made.
- The finite-field theorem does not directly apply to `SL(2,Z/mZ)`.
- The calibration does not prove the C53 source hypotheses.
- Existing knot counts and topology statuses are unchanged.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    calibration = calibration_row()
    boundary = nonabelian_boundary_row()
    calibration_path = OUTPUT_DIR / "almost_periodic_calibration.csv"
    boundary_path = OUTPUT_DIR / "almost_periodic_nonabelian_boundary.csv"
    report_path = OUTPUT_DIR / "ALMOST_PERIODIC_BRAID_SHADOW_REPORT.md"
    write_csv(calibration_path, [calibration])
    write_csv(boundary_path, [boundary])
    report_path.write_text(
        report_text(calibration, boundary),
        encoding="utf-8",
    )
    artifacts = (calibration_path, boundary_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": str(Path(__file__).resolve().relative_to(ROOT)),
        "generator_sha256": sha256(Path(__file__).resolve()),
        "randomness": None,
        "sources": [
            {
                "title": "An exposition of almost periodicity",
                "author": "Yuval Wigderson",
                "url": WIGDERSON_URL,
                "role": "finite-field almost-periodicity theorem",
            },
            {
                "title": "A probabilistic technique for finding almost-periods of convolutions",
                "authors": "Ernie Croot and Olof Sisask",
                "url": CROOT_SISASK_URL,
                "role": "general-group and nonabelian almost-periodicity boundary",
            },
        ],
        "claims": [
            "Wigderson's theorem transfers directly to mod-prime block pair-winding shadows",
            "the finite cylinder fixture is exactly invariant under its declared subspace",
            "a pure commutator has zero pair winding but hyperbolic Dehn holonomy",
        ],
        "limitations": [
            "the theorem does not directly cover nonabelian Dehn-twist quotients",
            "the finite fixture is a calibration rather than source evidence",
            "no randomness or security property is established",
        ],
        "artifacts": {
            path.name: {
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
            for path in artifacts
        },
    }
    (OUTPUT_DIR / "almost_periodic_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"wrote exact almost-periodic calibration to {OUTPUT_DIR}",
        flush=True,
    )


if __name__ == "__main__":
    main()

