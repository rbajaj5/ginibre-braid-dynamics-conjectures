"""Generate exact artifacts for the Hermitized overlap closure gate."""

from __future__ import annotations

import csv
from fractions import Fraction
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.hermitized_overlap_gate import (  # noqa: E402
    closure_gate_summary,
    exact_derivative_fixture,
    same_spectrum_rows,
)


OUTPUT_DIR = ROOT / "results" / "hermitized_overlap_closure_gate"


def scalar_text(value: object) -> object:
    if isinstance(value, Fraction):
        return str(value)
    return value


def serializable(row: dict[str, object]) -> dict[str, object]:
    return {
        key: scalar_text(value)
        for key, value in row.items()
    }


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    cooked = [serializable(row) for row in rows]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(cooked[0]))
        writer.writeheader()
        writer.writerows(cooked)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = same_spectrum_rows()
    derivative = exact_derivative_fixture()
    summary = closure_gate_summary()

    write_csv(
        OUTPUT_DIR / "same_spectrum_hermitization_rows.csv",
        rows,
    )
    write_csv(
        OUTPUT_DIR / "hermitized_resolvent_derivative_checks.csv",
        [derivative],
    )

    audit = {
        **summary,
        "fixture": "X_a=[[1,a],[0,2]], a in {0,1,2}",
        "center_z": "0",
        "regulator_w": "3",
        "conclusion": (
            "eigenvalues alone do not determine eigenvector overlaps, "
            "Hermitized second moments, or regulated Hermitized resolvents"
        ),
        "scope": (
            "finite exact counterexample to a proposed state-space closure; "
            "not an asymptotic random-matrix theorem"
        ),
        "sources": [
            {
                "authors": ["J. Feinberg", "A. Zee"],
                "title": (
                    "Non-Hermitean Random Matrix Theory: "
                    "method of hermitization"
                ),
                "arxiv": "cond-mat/9703087",
            },
            {
                "authors": ["Paul Bourgade", "Guillaume Dubach"],
                "title": (
                    "The distribution of overlaps between eigenvectors "
                    "of Ginibre matrices"
                ),
                "arxiv": "1801.01219",
            },
            {
                "authors": [
                    "Syota Esaki",
                    "Makoto Katori",
                    "Satoshi Yabuoku",
                ],
                "title": (
                    "Eigenvalues, eigenvector-overlaps, and regularized "
                    "Fuglede-Kadison determinant of the non-Hermitian "
                    "matrix-valued Brownian motion"
                ),
                "arxiv": "2306.00300",
            },
        ],
    }
    (OUTPUT_DIR / "hermitized_overlap_gate_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )

    report = f"""# Hermitized Overlap Closure Gate

## Verdict

The proposed closure of a nonnormal loop hierarchy on eigenvalues or their
braid alone is **{summary["eigenvalue_only_closure_status"]}**.

The obstruction is finite and exact. Consider

```text
X_a = [[1, a],
       [0, 2]].
```

For every `a`, the eigenvalues are `1` and `2`. Nevertheless, the diagonal
biorthogonal overlap of either eigenvalue is `1 + a^2`. For `a = 0, 1, 2`,
the overlap values are `1, 2, 5`.

## Hermitization Check

At center `z = 0`, form

```text
H_a(z) = [[0,             X_a - zI],
          [(X_a - zI)^T,          0]].
```

All three fixtures have

```text
det(X_a) = 2
det(H_a(0)) = 4.
```

Thus even the zero-regulator determinant does not distinguish them. But

```text
Tr(H_a(0)^2) = 2(5 + a^2),
```

so the exact values are `10, 12, 18`. At regulator `w = 3`, the exact
resolvent traces are

```text
a = 0: -39/20
a = 1: -72/31
a = 2: -27/2.
```

The eigenvalue data are identical while the singular-value-sensitive
Hermitized observables differ.

## Differentiated Resolvent

For a second rational fixture (`a = 2`, `z = 1/3`, `w = 4`), exact
`Fraction` arithmetic verifies

```text
R'  = -R Delta R
R'' = 2 R Delta R Delta R,
```

where `Delta = dH/dz`, by substitution into the first and second
differentiated inverse equations. The zero-regulator inverse also agrees
with the exact block formula

```text
H^-1 = [[0,       (M^T)^-1],
        [M^-1,            0]].
```

## Meaning For The Braid Program

An eigenvalue braid records the moving spectrum. It does not record the
left/right eigenvector geometry that controls nonnormal sensitivity, nor
the singular values exposed by Hermitization. Therefore a time-dependent
Hermitized loop equation cannot, in general, close on braid words or
pairwise windings alone.

The next symbolic target should retain an overlap observable and derive a
stopped two-point Hermitized identity before projecting anything to a
winding statistic. This gate prevents a false simplification; it does not
yet provide that hierarchy.

## Literature Position

Hermitization is standard in non-Hermitian random-matrix theory. Bourgade
and Dubach show that eigenvector overlaps quantify spectral stability and
enter Dyson-type eigenvalue increments for Ginibre matrices. Esaki, Katori,
and Yabuoku explicitly derive a coupled eigenvalue-overlap process and
relate overlap-weighted eigenvalue variations to derivatives of a
regularized Fuglede-Kadison determinant.

This artifact's `2 x 2` calculation is an elementary exact counterexample
used as a project design gate. It is **not claimed as a new theorem in the
literature**.

## Scope

- No simulation or GPU run was used.
- No asymptotic Ginibre law is inferred.
- No braid or knot invariant is computed.
- No theorem from the cited papers is re-proved.

## Sources

- J. Feinberg and A. Zee, *Non-Hermitean Random Matrix Theory: method of
  hermitization*, arXiv:cond-mat/9703087.
- Paul Bourgade and Guillaume Dubach, *The distribution of overlaps between
  eigenvectors of Ginibre matrices*, arXiv:1801.01219.
- Syota Esaki, Makoto Katori, and Satoshi Yabuoku, *Eigenvalues,
  eigenvector-overlaps, and regularized Fuglede-Kadison determinant of the
  non-Hermitian matrix-valued Brownian motion*, arXiv:2306.00300.
"""
    (
        OUTPUT_DIR / "HERMITIZED_OVERLAP_CLOSURE_GATE_REPORT.md"
    ).write_text(report, encoding="utf-8")
    print(
        f"wrote Hermitized overlap gate to {OUTPUT_DIR}; "
        f"closure_status={summary['eigenvalue_only_closure_status']}"
    )


if __name__ == "__main__":
    main()
