#!/usr/bin/env python3
"""Audit selection denominators in the existing B3 validation pipeline.

This script is intentionally read-only with respect to experimental inputs. It
does not regenerate braids, invoke topology backends, or change knot labels.
Run it with ``--root`` pointing to the artifact workspace.
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


VALIDATION_INPUTS = {
    "direct_random_B3": Path(
        "results_knot_validation_external/validated_knot_ids.csv"
    ),
    "eigen_B3_original": Path(
        "results_eigen_vs_random_knot_baseline/eigen_b3_validated_knot_ids.csv"
    ),
    "tuned_B3": Path(
        "results_b3_continuous_driver_validation/tuned_b3_validated_knot_ids.csv"
    ),
}

REGINA_INPUT = Path(
    "results_external_topology_tools_wsl"
    "/unknown_one_component_regina"
    "/unknown_one_component_regina_rows.csv"
)


@dataclass(frozen=True)
class CorpusCounts:
    source: str
    available_to_validator: int
    one_component: int
    multicomponent: int
    confirmed_named: int
    candidate_ambiguous: int
    unidentified_one_component: int
    other_status: int


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def is_one_component(row: dict[str, str]) -> bool:
    return row.get("closure_component_count", "").strip() == "1"


def count_validation_rows(source: str, rows: Iterable[dict[str, str]]) -> CorpusCounts:
    materialized = list(rows)
    statuses = Counter(row.get("identification_status", "").strip() for row in materialized)
    one_component = sum(is_one_component(row) for row in materialized)
    known_statuses = {
        "confirmed",
        "candidate_ambiguous",
        "unidentified",
        "link_not_knot",
    }
    other_status = sum(
        count for status, count in statuses.items() if status not in known_statuses
    )
    unidentified_one_component = sum(
        is_one_component(row)
        and row.get("identification_status", "").strip() == "unidentified"
        for row in materialized
    )
    return CorpusCounts(
        source=source,
        available_to_validator=len(materialized),
        one_component=one_component,
        multicomponent=len(materialized) - one_component,
        confirmed_named=statuses["confirmed"],
        candidate_ambiguous=statuses["candidate_ambiguous"],
        unidentified_one_component=unidentified_one_component,
        other_status=other_status,
    )


def percentage(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return ""
    return f"{100.0 * numerator / denominator:.3f}"


def write_csv(path: Path, fieldnames: list[str], rows: Iterable[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_funnel_rows(counts: CorpusCounts) -> list[dict[str, object]]:
    stages = [
        (
            "available_to_validator",
            counts.available_to_validator,
            "not_available_in_these_files",
            "",
            "",
        ),
        (
            "one_component",
            counts.one_component,
            "available_to_validator",
            counts.available_to_validator,
            percentage(counts.one_component, counts.available_to_validator),
        ),
        (
            "multicomponent",
            counts.multicomponent,
            "available_to_validator",
            counts.available_to_validator,
            percentage(counts.multicomponent, counts.available_to_validator),
        ),
        (
            "confirmed_named",
            counts.confirmed_named,
            "available_to_validator",
            counts.available_to_validator,
            percentage(counts.confirmed_named, counts.available_to_validator),
        ),
        (
            "confirmed_named_given_one_component",
            counts.confirmed_named,
            "one_component",
            counts.one_component,
            percentage(counts.confirmed_named, counts.one_component),
        ),
        (
            "candidate_ambiguous",
            counts.candidate_ambiguous,
            "available_to_validator",
            counts.available_to_validator,
            percentage(counts.candidate_ambiguous, counts.available_to_validator),
        ),
        (
            "unidentified_one_component",
            counts.unidentified_one_component,
            "one_component",
            counts.one_component,
            percentage(counts.unidentified_one_component, counts.one_component),
        ),
    ]
    return [
        {
            "source": counts.source,
            "stage": stage,
            "count": count,
            "denominator_stage": denominator_stage,
            "denominator_count": denominator_count,
            "rate_percent": rate,
        }
        for stage, count, denominator_stage, denominator_count, rate in stages
    ]


def build_probe_rows(
    validation_counts: dict[str, CorpusCounts],
    regina_rows: Iterable[dict[str, str]],
) -> list[dict[str, object]]:
    grouped: dict[str, Counter[str]] = {}
    for row in regina_rows:
        source = row.get("source", "").strip()
        label = row.get("regina_probe_label", "").strip() or "<blank>"
        grouped.setdefault(source, Counter())[label] += 1

    output = []
    for source in validation_counts:
        labels = grouped.get(source, Counter())
        total = sum(labels.values())
        unresolved = validation_counts[source].unidentified_one_component
        output.append(
            {
                "source": source,
                "unidentified_one_component_count": unresolved,
                "regina_probe_rows": total,
                "probe_coverage_percent": percentage(total, unresolved),
                "unknot_like_probe_count": labels["unknot_like_probe"],
                "unknot_like_probe_percent": percentage(
                    labels["unknot_like_probe"], total
                ),
                "nontrivial_signal_probe_count": labels[
                    "nontrivial_signal_probe"
                ],
                "nontrivial_signal_probe_percent": percentage(
                    labels["nontrivial_signal_probe"], total
                ),
                "other_probe_label_count": total
                - labels["unknot_like_probe"]
                - labels["nontrivial_signal_probe"],
            }
        )
    return output


def markdown_table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(value) for value in row) + " |")
    return "\n".join(lines)


def render_report(
    counts_by_source: dict[str, CorpusCounts],
    probe_rows: list[dict[str, object]],
) -> str:
    validation_table = markdown_table(
        [
            "Source",
            "Validator rows",
            "One component",
            "Named confirmed",
            "Confirmed / validator",
            "Confirmed / one-component",
            "Unidentified one-component",
        ],
        [
            [
                counts.source,
                counts.available_to_validator,
                counts.one_component,
                counts.confirmed_named,
                f"{percentage(counts.confirmed_named, counts.available_to_validator)}%",
                f"{percentage(counts.confirmed_named, counts.one_component)}%",
                counts.unidentified_one_component,
            ]
            for counts in counts_by_source.values()
        ],
    )
    probe_table = markdown_table(
        [
            "Source",
            "Probe coverage",
            "unknot_like_probe",
            "nontrivial_signal_probe",
        ],
        [
            [
                row["source"],
                (
                    f'{row["regina_probe_rows"]}/'
                    f'{row["unidentified_one_component_count"]} '
                    f'({row["probe_coverage_percent"]}%)'
                ),
                (
                    f'{row["unknot_like_probe_count"]} '
                    f'({row["unknot_like_probe_percent"]}%)'
                ),
                (
                    f'{row["nontrivial_signal_probe_count"]} '
                    f'({row["nontrivial_signal_probe_percent"]}%)'
                ),
            ]
            for row in probe_rows
        ],
    )

    return f"""# B3 Selection and Survivorship Audit

## Scope

This is a denominator audit of existing CSV artifacts. It did not regenerate
braids, rerun Spherogram, SnapPy, or Regina, or modify any validation label.
Existing confirmed knot counts remain unchanged.

The central warning is the same one illustrated by the returning-aircraft
example of survivorship bias: the rows that reach named-knot confirmation are
the visible survivors of earlier filters. The missing and deferred rows are
part of the scientific result, not bookkeeping noise.

There is a complementary flux interpretation. Smith et al. (2026) found that
sprinkler torque tracks fluid momentum flux through the device rather than the
total angular momentum stored in the fluid. Here the useful quantity is
likewise the row flux through each selection boundary, not only the final stock
of named knots. This is an analogy about accounting, not a claim that the braid
pipeline obeys sprinkler fluid mechanics.

## Visible validation funnel

{validation_table}

`Validator rows` is the earliest denominator available in these three
validation files. It is not asserted to be the number of attempted paths.
In particular, the eigen and tuned inputs are already reliability-filtered.
Their upstream failed, ambiguous, empty, or excluded trajectories cannot be
recovered from the named-knot CSVs alone.

## Conditional Regina decomposition

{probe_table}

These percentages condition on rows that survived to a one-component closure
and then remained unidentified. They do not estimate unconditional knot
probabilities. `unknot_like_probe` is not `confirmed_unknot`, and
`nontrivial_signal_probe` is not a named knot.

## What the audit changes

It changes interpretation, not counts:

1. A confirmed-only spectrum describes the named tail among surviving rows.
   It does not by itself describe the full output distribution of a driver.
2. Cross-source confirmation rates are conditional on source-specific
   preselection. Direct random, eigen, and tuned rows do not share a documented
   common attempted-path denominator in these artifacts.
3. The Regina result remains useful because probe coverage of the unresolved
   one-component bucket is complete here. Its source contrast is still
   conditional on reaching that bucket.
4. Projection probes and curated candidate validation are later filters. Their
   hit rates must not be reported as corpus prevalence without restoring the
   earlier denominators.

## Required reporting rule

Every future topology claim should report a stage vector:

`attempted -> finite path -> reliable extraction -> nonempty reduced word ->
closure built -> one component -> invariant completed -> named confirmation`

If an earlier denominator is unavailable, the report should say
`not recorded`, not silently begin with the surviving subset. Counts for
timeouts, backend errors, deferrals, links, ambiguous rows, and empty words
should remain visible.

## Interpretation

The strongest existing statement remains conditional: among the current
validated short-word rows, source-dependent grammar is associated with a
different confirmed-knot spectrum, and the unresolved one-component reservoir
also differs by source under the auxiliary Regina probe. A stronger
generator-level probability claim requires a shared attempted-path denominator
and explicit accounting for every selection gate.

## Reversal caution

The reverse-sprinkler result also helps separate two operations that should not
be conflated. Exact time reversal of a collision-free labeled configuration
path represents the inverse braid, subject to the endpoint-label convention.
Reversing a physical forcing protocol in a dissipative, stochastic, or
geometry-dependent driver does not generally retrace the original path and
therefore need not generate the inverse braid. Any future "forward versus
reverse" experiment must specify which operation is being tested.

## Reference

J. E. Smith, M. Zuo, W. Kuhlke, B. Sprinkle, and L. Ristroph, "Geometry
controls momentum flux in the sprinkler problem," *Proceedings of the National
Academy of Sciences* 123(30), e2537479123 (2026).
https://doi.org/10.1073/pnas.2537479123
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("."),
        help="Project root containing the existing result folders.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results_selection_survivorship_audit"),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    output_dir = args.output_dir
    if not output_dir.is_absolute():
        output_dir = root / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    counts_by_source: dict[str, CorpusCounts] = {}
    for source, relative_path in VALIDATION_INPUTS.items():
        path = root / relative_path
        if not path.exists():
            raise FileNotFoundError(path)
        counts_by_source[source] = count_validation_rows(source, read_rows(path))

    regina_path = root / REGINA_INPUT
    if not regina_path.exists():
        raise FileNotFoundError(regina_path)
    probe_rows = build_probe_rows(counts_by_source, read_rows(regina_path))

    funnel_rows = [
        row
        for counts in counts_by_source.values()
        for row in build_funnel_rows(counts)
    ]
    write_csv(
        output_dir / "validation_selection_funnel.csv",
        [
            "source",
            "stage",
            "count",
            "denominator_stage",
            "denominator_count",
            "rate_percent",
        ],
        funnel_rows,
    )
    write_csv(
        output_dir / "regina_conditional_probe_breakdown.csv",
        [
            "source",
            "unidentified_one_component_count",
            "regina_probe_rows",
            "probe_coverage_percent",
            "unknot_like_probe_count",
            "unknot_like_probe_percent",
            "nontrivial_signal_probe_count",
            "nontrivial_signal_probe_percent",
            "other_probe_label_count",
        ],
        probe_rows,
    )
    (output_dir / "SELECTION_SURVIVORSHIP_AUDIT.md").write_text(
        render_report(counts_by_source, probe_rows),
        encoding="utf-8",
    )
    print(f"Wrote selection audit to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
