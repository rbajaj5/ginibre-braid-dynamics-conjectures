"""Descriptive LDA and ILR-Mahalanobis analysis of the C50 GPU table."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np
import sklearn
from scipy.stats import spearmanr
from sklearn.covariance import LedoitWolf
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parents[1]
INPUT_PATH = (
    ROOT
    / "results"
    / "c50_gpu_isotopy_extended_q"
    / "c50_gpu_isotopy_runs.csv"
)
OUTPUT_DIR = ROOT / "results" / "c50_lda_mahalanobis"
RANDOM_STATE = 20260728
TOPIC_COUNTS = range(2, 7)

BASE_TOKEN_FIELDS = (
    "major_to_minor_ratio",
    "baseline_sampled_distortion",
    "total_length",
    "diameter",
)
OUTCOME_FIELDS = (
    "final_sampled_distortion",
    "baseline_over_final_ratio",
    "sampled_action_bound",
    "min_axis_radius",
    "min_nonlocal_chord",
)


def load_rows(path: Path = INPUT_PATH) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def quantile_edges(values: Sequence[float]) -> np.ndarray:
    return np.unique(np.quantile(np.asarray(values, dtype=float), [0.2, 0.4, 0.6, 0.8]))


def quantile_token(name: str, value: float, edges: np.ndarray) -> str:
    index = int(np.searchsorted(edges, value, side="right"))
    return f"{name}_q{index + 1}"


def shear_layer_norms(row: Mapping[str, str]) -> list[float]:
    matrices = json.loads(row["shear_parameters_json"])
    return [
        math.sqrt(sum(float(value) ** 2 for value in matrix))
        for matrix in matrices
    ]


def build_token_documents(
    rows: Sequence[Mapping[str, str]],
) -> tuple[list[list[str]], dict[str, list[float]]]:
    parsed_logs = [list(map(float, json.loads(row["log_scales_json"]))) for row in rows]
    parsed_shears = [shear_layer_norms(row) for row in rows]
    token_values: dict[str, list[float]] = {
        field: [float(row[field]) for row in rows] for field in BASE_TOKEN_FIELDS
    }
    for index in range(3):
        token_values[f"log_scale_{index + 1}"] = [
            values[index] for values in parsed_logs
        ]
    for index in range(6):
        token_values[f"shear_layer_{index + 1}_norm"] = [
            values[index] for values in parsed_shears
        ]
    edges = {
        name: quantile_edges(values) for name, values in token_values.items()
    }

    documents: list[list[str]] = []
    for row_index, row in enumerate(rows):
        tokens = [f"q_value_{int(row['q'])}"]
        for name, values in token_values.items():
            tokens.append(
                quantile_token(name, values[row_index], edges[name])
            )
        documents.append(tokens)
    return documents, token_values


def helmert_ilr_basis(parts: int) -> np.ndarray:
    if parts < 2:
        raise ValueError("ILR requires at least two parts")
    basis = np.zeros((parts - 1, parts), dtype=float)
    for index in range(1, parts):
        scale = math.sqrt(index * (index + 1))
        basis[index - 1, :index] = 1.0 / scale
        basis[index - 1, index] = -index / scale
    return basis


def ilr_transform(proportions: np.ndarray) -> np.ndarray:
    values = np.asarray(proportions, dtype=float)
    if values.ndim != 2 or values.shape[1] < 2:
        raise ValueError("proportions must be a two-dimensional simplex array")
    if np.any(values <= 0):
        raise ValueError("ILR requires strictly positive proportions")
    normalized = values / values.sum(axis=1, keepdims=True)
    return np.log(normalized) @ helmert_ilr_basis(values.shape[1]).T


def clr_transform(proportions: np.ndarray) -> np.ndarray:
    values = np.asarray(proportions, dtype=float)
    if np.any(values <= 0):
        raise ValueError("CLR requires strictly positive proportions")
    logs = np.log(values / values.sum(axis=1, keepdims=True))
    return logs - logs.mean(axis=1, keepdims=True)


def squared_mahalanobis(values: np.ndarray) -> tuple[np.ndarray, LedoitWolf]:
    estimator = LedoitWolf().fit(values)
    centered = values - estimator.location_
    distances = np.einsum(
        "ij,jk,ik->i", centered, estimator.precision_, centered
    )
    return distances, estimator


def vectorize_documents(
    documents: Sequence[Sequence[str]],
) -> tuple[np.ndarray, CountVectorizer]:
    vectorizer = CountVectorizer(
        analyzer=lambda document: document,
        lowercase=False,
    )
    matrix = vectorizer.fit_transform(documents)
    return matrix, vectorizer


def select_topic_count(
    matrix,
    q_values: np.ndarray,
) -> tuple[int, list[dict[str, float]]]:
    records: list[dict[str, float]] = []
    unique_q = sorted(set(q_values.tolist()))
    for topics in TOPIC_COUNTS:
        fold_values = []
        for held_out_q in unique_q:
            train = q_values != held_out_q
            test = ~train
            model = LatentDirichletAllocation(
                n_components=topics,
                learning_method="batch",
                max_iter=75,
                random_state=RANDOM_STATE,
            )
            model.fit(matrix[train])
            fold_values.append(float(model.perplexity(matrix[test])))
        records.append(
            {
                "topic_count": topics,
                "mean_leave_one_q_out_perplexity": float(np.mean(fold_values)),
                "std_leave_one_q_out_perplexity": float(np.std(fold_values)),
            }
        )
    selected = int(
        min(
            records,
            key=lambda record: (
                record["mean_leave_one_q_out_perplexity"],
                record["topic_count"],
            ),
        )["topic_count"]
    )
    return selected, records


def write_csv(
    path: Path, rows: Sequence[Mapping[str, object]], fields: Sequence[str]
) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def run_analysis() -> dict[str, object]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = load_rows()
    documents, _ = build_token_documents(rows)
    matrix, vectorizer = vectorize_documents(documents)
    q_values = np.asarray([int(row["q"]) for row in rows])
    selected_topics, selection_records = select_topic_count(matrix, q_values)
    write_csv(
        OUTPUT_DIR / "topic_count_selection.csv",
        selection_records,
        (
            "topic_count",
            "mean_leave_one_q_out_perplexity",
            "std_leave_one_q_out_perplexity",
        ),
    )

    model = LatentDirichletAllocation(
        n_components=selected_topics,
        learning_method="batch",
        max_iter=200,
        random_state=RANDOM_STATE,
    )
    topic_proportions = model.fit_transform(matrix)
    ilr_values = ilr_transform(topic_proportions)
    topic_distances, topic_covariance = squared_mahalanobis(ilr_values)

    outcome_values = np.asarray(
        [[float(row[field]) for field in OUTCOME_FIELDS] for row in rows]
    )
    log_outcomes = np.log(np.maximum(outcome_values, 1e-12))
    standardized_outcomes = StandardScaler().fit_transform(log_outcomes)
    joint_values = np.column_stack((ilr_values, standardized_outcomes))
    joint_distances, joint_covariance = squared_mahalanobis(joint_values)

    feature_names = np.asarray(vectorizer.get_feature_names_out())
    topic_term_rows: list[dict[str, object]] = []
    top_terms_by_topic: list[list[str]] = []
    for topic_index, weights in enumerate(model.components_):
        order = np.argsort(weights)[::-1][:12]
        terms = feature_names[order].tolist()
        top_terms_by_topic.append(terms)
        for rank, feature_index in enumerate(order, start=1):
            topic_term_rows.append(
                {
                    "topic": topic_index + 1,
                    "term_rank": rank,
                    "token": feature_names[feature_index],
                    "weight": weights[feature_index],
                }
            )
    write_csv(
        OUTPUT_DIR / "c50_lda_topic_terms.csv",
        topic_term_rows,
        ("topic", "term_rank", "token", "weight"),
    )

    dominant_topics = np.argmax(topic_proportions, axis=1)
    result_rows: list[dict[str, object]] = []
    for index, row in enumerate(rows):
        result: dict[str, object] = {
            "row_id": index,
            "q": row["q"],
            "restart_id": row["restart_id"],
            "dominant_topic": int(dominant_topics[index] + 1),
            "topic_mahalanobis_squared": topic_distances[index],
            "joint_mahalanobis_squared": joint_distances[index],
        }
        for topic in range(selected_topics):
            result[f"topic_{topic + 1}_proportion"] = topic_proportions[
                index, topic
            ]
        for coordinate in range(selected_topics - 1):
            result[f"ilr_{coordinate + 1}"] = ilr_values[index, coordinate]
        for field in OUTCOME_FIELDS:
            result[field] = row[field]
        result_rows.append(result)
    result_fields = (
        "row_id",
        "q",
        "restart_id",
        "dominant_topic",
        *(
            f"topic_{topic + 1}_proportion"
            for topic in range(selected_topics)
        ),
        *(f"ilr_{index + 1}" for index in range(selected_topics - 1)),
        *OUTCOME_FIELDS,
        "topic_mahalanobis_squared",
        "joint_mahalanobis_squared",
    )
    write_csv(
        OUTPUT_DIR / "c50_lda_mahalanobis_rows.csv",
        result_rows,
        result_fields,
    )

    topic_summary_rows: list[dict[str, object]] = []
    for topic in range(selected_topics):
        mask = dominant_topics == topic
        summary: dict[str, object] = {
            "topic": topic + 1,
            "dominant_row_count": int(mask.sum()),
            "dominant_row_fraction": float(mask.mean()),
            "top_terms": " | ".join(top_terms_by_topic[topic]),
            "mean_topic_mahalanobis_squared": float(
                topic_distances[mask].mean()
            ),
            "mean_joint_mahalanobis_squared": float(
                joint_distances[mask].mean()
            ),
        }
        for field_index, field in enumerate(OUTCOME_FIELDS):
            summary[f"mean_{field}"] = float(outcome_values[mask, field_index].mean())
        topic_summary_rows.append(summary)
    topic_summary_fields = (
        "topic",
        "dominant_row_count",
        "dominant_row_fraction",
        "top_terms",
        *(f"mean_{field}" for field in OUTCOME_FIELDS),
        "mean_topic_mahalanobis_squared",
        "mean_joint_mahalanobis_squared",
    )
    write_csv(
        OUTPUT_DIR / "c50_lda_topic_covariate_summary.csv",
        topic_summary_rows,
        topic_summary_fields,
    )

    association_rows: list[dict[str, object]] = []
    for coordinate in range(selected_topics - 1):
        for field_index, field in enumerate(OUTCOME_FIELDS):
            correlation, p_value = spearmanr(
                ilr_values[:, coordinate], outcome_values[:, field_index]
            )
            association_rows.append(
                {
                    "ilr_coordinate": coordinate + 1,
                    "covariate": field,
                    "spearman_correlation": correlation,
                    "nominal_p_value_descriptive_only": p_value,
                }
            )
    write_csv(
        OUTPUT_DIR / "c50_lda_covariate_associations.csv",
        association_rows,
        (
            "ilr_coordinate",
            "covariate",
            "spearman_correlation",
            "nominal_p_value_descriptive_only",
        ),
    )

    outlier_order = np.argsort(joint_distances)[::-1][:20]
    outlier_rows = [result_rows[index] for index in outlier_order]
    write_csv(
        OUTPUT_DIR / "c50_lda_top_outliers.csv",
        outlier_rows,
        result_fields,
    )

    raw_topic_covariance = np.cov(topic_proportions, rowvar=False)
    raw_smallest_eigenvalue = float(
        np.linalg.eigvalsh(raw_topic_covariance).min()
    )
    strongest_association = max(
        association_rows,
        key=lambda record: abs(record["spearman_correlation"]),
    )
    audit: dict[str, object] = {
        "input": str(INPUT_PATH.relative_to(ROOT)),
        "rows": len(rows),
        "tokens_per_row": int(matrix.sum(axis=1).A1[0]),
        "vocabulary_size": int(matrix.shape[1]),
        "topic_count_candidates": list(TOPIC_COUNTS),
        "selected_topic_count": selected_topics,
        "selection_rule": "minimum mean leave-one-q-value-out perplexity",
        "raw_topic_covariance_smallest_eigenvalue": raw_smallest_eigenvalue,
        "topic_covariance_is_singular_by_simplex_closure": True,
        "ilr_dimension": selected_topics - 1,
        "topic_covariance_shrinkage": float(topic_covariance.shrinkage_),
        "joint_covariance_shrinkage": float(joint_covariance.shrinkage_),
        "strongest_descriptive_ilr_covariate_association": strongest_association,
        "maximum_topic_mahalanobis_squared": float(topic_distances.max()),
        "maximum_joint_mahalanobis_squared": float(joint_distances.max()),
        "claims": {
            "causal": False,
            "knot_classification": False,
            "c50_status_changed": False,
            "outliers_are_counterexamples": False,
        },
        "versions": {
            "numpy": np.__version__,
            "sklearn": sklearn.__version__,
        },
    }
    with (OUTPUT_DIR / "c50_lda_mahalanobis_audit.json").open(
        "w", encoding="utf-8"
    ) as handle:
        json.dump(audit, handle, indent=2)
        handle.write("\n")

    report_lines = [
        "# C50 LDA and Mahalanobis Covariate Report",
        "",
        f"- Input rows: {len(rows)}",
        f"- Vocabulary size: {matrix.shape[1]}",
        f"- Selected topic count: {selected_topics}",
        "- Selection: minimum mean leave-one-q-value-out perplexity",
        f"- ILR dimension: {selected_topics - 1}",
        (
            "- Maximum topic-only squared Mahalanobis distance: "
            f"{topic_distances.max():.6f}"
        ),
        (
            "- Maximum joint squared Mahalanobis distance: "
            f"{joint_distances.max():.6f}"
        ),
        "",
        "## Topic Summaries",
        "",
    ]
    for summary in topic_summary_rows:
        report_lines.extend(
            [
                f"### Topic {summary['topic']}",
                "",
                (
                    f"Dominant rows: {summary['dominant_row_count']} "
                    f"({summary['dominant_row_fraction']:.3f})"
                ),
                f"Top tokens: {summary['top_terms']}",
                "",
            ]
        )
    report_lines.extend(
        [
            "## Interpretation Boundary",
            "",
            "The topic proportions are compositional and were transformed to "
            "ILR coordinates before covariance inversion. Ledoit-Wolf "
            "shrinkage was then applied in Euclidean ILR and joint spaces.",
            "",
            "This is descriptive regime and outlier analysis. Topic labels "
            "are not knot types, nominal association p-values do not account "
            "for repeated configurations or model selection, and outliers are "
            "not counterexamples to C50. The conjecture status is unchanged.",
            "",
        ]
    )
    (OUTPUT_DIR / "C50_LDA_MAHALANOBIS_REPORT.md").write_text(
        "\n".join(report_lines), encoding="utf-8"
    )
    return audit


def main() -> None:
    audit = run_analysis()
    assert audit["rows"] > 100
    assert audit["selected_topic_count"] in TOPIC_COUNTS
    assert audit["ilr_dimension"] == audit["selected_topic_count"] - 1
    assert not audit["claims"]["c50_status_changed"]
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()

