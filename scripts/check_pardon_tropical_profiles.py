"""Generate exact Pardon-Lee-Newton complexity profile tables."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.pardon_tropical_profiles import (  # noqa: E402
    cable_alexander_polynomial,
    expected_cable_alexander_span,
    newton_interval,
    pardon_cable_parameter_bound,
    polynomial_span,
    torus_b3_complexity_profile,
    torus_alexander_polynomial,
    two_block_complexity_profile,
)


BASE_KNOTS = {
    "trefoil": (1, -1, 1),
    "figure_eight": (1, -3, 1),
    "T_2_5": (1, -1, 1, -1, 1),
}


def _fraction_text(value: Fraction | str | int) -> str:
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    return str(value)


def build_positive_b3_rows(
    max_parameter: int, max_power: int
) -> list[dict[str, object]]:
    if max_parameter < 0:
        raise ValueError("max_parameter must be nonnegative")
    if max_power < 2:
        raise ValueError("max_power must be at least two")

    rows: list[dict[str, object]] = []
    for a in range(max_parameter + 1):
        for b in range(max_parameter + 1):
            row = two_block_complexity_profile(a, b)
            row["profile_identity_passed"] = (
                row["alexander_span"]
                == row["rasmussen_s"]
                == row["word_length_minus_two"]
            )
            row["pardon_parameter_bound"] = ""
            row["bound_to_alexander_span_ratio"] = ""
            rows.append(row)

    for n in range(2, max_power + 1):
        if gcd(3, n) != 1:
            continue
        row = torus_b3_complexity_profile(n)
        row["profile_identity_passed"] = (
            row["alexander_span"]
            == row["rasmussen_s"]
            == row["word_length_minus_two"]
        )
        row["pardon_parameter_bound"] = _fraction_text(
            row["pardon_parameter_bound"]
        )
        row["bound_to_alexander_span_ratio"] = _fraction_text(
            row["bound_to_alexander_span_ratio"]
        )
        rows.append(row)
    return rows


def build_cable_rows(max_winding: int, max_meridional: int) -> list[dict[str, object]]:
    if max_winding < 2:
        raise ValueError("max_winding must be at least two")
    if max_meridional < 1:
        raise ValueError("max_meridional must be positive")

    rows: list[dict[str, object]] = []
    for base_name, base_polynomial in BASE_KNOTS.items():
        base_span = polynomial_span(base_polynomial)
        for winding in range(2, max_winding + 1):
            for meridional in range(1, max_meridional + 1):
                if gcd(winding, meridional) != 1:
                    continue
                pattern = torus_alexander_polynomial(winding, meridional)
                cable = cable_alexander_polynomial(
                    base_polynomial, winding, meridional
                )
                expected_span = expected_cable_alexander_span(
                    base_span, winding, meridional
                )
                actual_span = polynomial_span(cable)
                rows.append(
                    {
                        "companion": base_name,
                        "companion_alexander": json.dumps(base_polynomial),
                        "companion_span": base_span,
                        "winding_p": winding,
                        "meridional_q": meridional,
                        "pattern_alexander": json.dumps(pattern),
                        "pattern_newton_interval": json.dumps(
                            newton_interval(pattern)
                        ),
                        "cable_alexander": json.dumps(cable),
                        "cable_newton_interval": json.dumps(
                            newton_interval(cable)
                        ),
                        "expected_cable_span": expected_span,
                        "actual_cable_span": actual_span,
                        "newton_minkowski_identity_passed": (
                            expected_span == actual_span
                        ),
                        "pardon_cable_parameter_bound": _fraction_text(
                            pardon_cable_parameter_bound(winding)
                        ),
                        "convention": (
                            "p=winding/longitudinal coefficient; "
                            "Delta_cable=Delta_T(p,q)*Delta_K(t^p)"
                        ),
                    }
                )
    return rows


def render_report(
    positive_rows: list[dict[str, object]],
    cable_rows: list[dict[str, object]],
    max_parameter: int,
    max_power: int,
) -> str:
    torus_rows = [
        row for row in positive_rows if row["family"] == "positive_B3_torus"
    ]
    two_block_rows = [
        row
        for row in positive_rows
        if row["family"] == "two_block_positive_B3"
    ]
    return "\n".join(
        [
            "# Pardon-Lee-Tropical Complexity Profile Check",
            "",
            "## Exact Identities",
            "",
            "For both proved positive-B3 families,",
            "",
            "```text",
            "Alexander span = Rasmussen s = positive word length - 2.",
            "```",
            "",
            "For `T(3,n)`, Pardon's published torus-parameter contribution is",
            "`min(3,n)/160`, so it is constant at `3/160` for `n>=3` even",
            "while the other displayed quantities grow linearly. This says",
            "only that the published lower bound does not detect that growth;",
            "it does not say the actual distortion is bounded.",
            "",
            "For a canonical cable with winding `p`,",
            "",
            "```text",
            "Newt(Delta_cable)",
            "  = Newt(Delta_T(p,q)) + p Newt(Delta_K),",
            "span(Delta_cable)",
            "  = (p-1)(q-1) + p span(Delta_K).",
            "```",
            "",
            "This is the one-dimensional Newton-polytope, or elementary",
            "tropical-support, form of the standard satellite Alexander",
            "formula. Pardon independently supplies the geometric lower bound",
            "`distortion(K_(p,q)) >= p/160` for a nontrivial companion.",
            "",
            "## Regression Scope",
            "",
            f"- Two-block parameter box: `0 <= a,b <= {max_parameter}`",
            f"- Two-block rows: `{len(two_block_rows)}`",
            f"- Torus powers: `2 <= n <= {max_power}`, `gcd(3,n)=1`",
            f"- Torus rows: `{len(torus_rows)}`",
            f"- Canonical cable fixtures: `{len(cable_rows)}`",
            f"- Positive-B3 profile identities passed: `{str(all(row['profile_identity_passed'] for row in positive_rows)).lower()}`",
            f"- Cable Newton identities passed: `{str(all(row['newton_minkowski_identity_passed'] for row in cable_rows)).lower()}`",
            "",
            "## Interpretation",
            "",
            "The tables are exact arithmetic regression fixtures for T60-T61.",
            "They do not estimate minimal distortion and do not identify knots.",
            "Newton support can disprove polynomial equality when intervals",
            "differ, but equal intervals do not imply equal polynomials or",
            "equivalent knots. KKT conditions apply only to the local convex",
            "subproblems described in `PARDON_LEE_TROPICAL_COMPLEXITY.md`.",
            "",
        ]
    )


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-parameter", type=int, default=12)
    parser.add_argument("--max-power", type=int, default=60)
    parser.add_argument("--max-winding", type=int, default=6)
    parser.add_argument("--max-meridional", type=int, default=9)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "pardon_tropical_complexity",
    )
    args = parser.parse_args()

    positive_rows = build_positive_b3_rows(
        args.max_parameter, args.max_power
    )
    cable_rows = build_cable_rows(
        args.max_winding, args.max_meridional
    )
    args.output_dir.mkdir(parents=True, exist_ok=True)
    _write_csv(
        args.output_dir / "positive_b3_complexity_profiles.csv",
        positive_rows,
    )
    _write_csv(
        args.output_dir / "canonical_cable_newton_profiles.csv",
        cable_rows,
    )
    (
        args.output_dir / "PARDON_TROPICAL_COMPLEXITY_REPORT.md"
    ).write_text(
        render_report(
            positive_rows,
            cable_rows,
            args.max_parameter,
            args.max_power,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
