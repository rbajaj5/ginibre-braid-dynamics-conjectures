"""Exact scheduling fixtures and event-driven M/G/1 regression checks."""

from __future__ import annotations

import csv
import itertools
import json
import math
import random
from pathlib import Path
from typing import Callable, Mapping, Sequence


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "results" / "queueing_research_priority_audit"


def weighted_completion_cost(
    order: Sequence[str],
    processing_times: Mapping[str, float],
    weights: Mapping[str, float],
) -> float:
    if set(order) != set(processing_times) or set(order) != set(weights):
        raise ValueError("order, processing times, and weights must share jobs")
    elapsed = 0.0
    total = 0.0
    for job in order:
        processing_time = processing_times[job]
        weight = weights[job]
        if processing_time <= 0 or weight <= 0:
            raise ValueError("processing times and weights must be positive")
        elapsed += processing_time
        total += weight * elapsed
    return total


def smith_order(
    processing_times: Mapping[str, float],
    weights: Mapping[str, float],
) -> tuple[str, ...]:
    if processing_times.keys() != weights.keys():
        raise ValueError("processing times and weights must share jobs")
    if any(value <= 0 for value in processing_times.values()):
        raise ValueError("processing times must be positive")
    if any(value <= 0 for value in weights.values()):
        raise ValueError("weights must be positive")
    return tuple(
        sorted(
            processing_times,
            key=lambda job: (
                processing_times[job] / weights[job],
                job,
            ),
        )
    )


def adjacent_swap_difference(
    first_processing: float,
    first_weight: float,
    second_processing: float,
    second_weight: float,
) -> float:
    return second_weight * first_processing - first_weight * second_processing


def pollaczek_khinchine_mean_wait(
    arrival_rate: float,
    service_mean: float,
    service_second_moment: float,
) -> float:
    if arrival_rate < 0 or service_mean <= 0 or service_second_moment <= 0:
        raise ValueError("queue parameters must be positive")
    load = arrival_rate * service_mean
    if load >= 1:
        raise ValueError("M/G/1 queue must have load below one")
    return arrival_rate * service_second_moment / (2.0 * (1.0 - load))


def meta_measure_waits(
    arrival_rate: float,
    regimes: Sequence[tuple[float, float, float]],
) -> tuple[float, float]:
    """Return frozen and jobwise-mixture waits for (weight, mean, second moment)."""
    if not regimes or not math.isclose(
        sum(weight for weight, _, _ in regimes), 1.0, abs_tol=1e-12
    ):
        raise ValueError("regime weights must sum to one")
    if any(weight < 0 for weight, _, _ in regimes):
        raise ValueError("regime weights must be nonnegative")
    frozen = sum(
        weight
        * pollaczek_khinchine_mean_wait(
            arrival_rate, service_mean, second_moment
        )
        for weight, service_mean, second_moment in regimes
    )
    mixture_mean = sum(
        weight * service_mean for weight, service_mean, _ in regimes
    )
    mixture_second_moment = sum(
        weight * second_moment for weight, _, second_moment in regimes
    )
    mixture = pollaczek_khinchine_mean_wait(
        arrival_rate, mixture_mean, mixture_second_moment
    )
    return frozen, mixture


def simulate_fcfs_mg1(
    arrival_rate: float,
    service_sampler: Callable[[random.Random], float],
    jobs: int,
    warmup: int,
    seed: int,
) -> tuple[float, float]:
    if jobs <= warmup or warmup < 0:
        raise ValueError("jobs must exceed a nonnegative warmup")
    rng = random.Random(seed)
    arrival_time = 0.0
    server_available = 0.0
    waiting_total = 0.0
    response_total = 0.0
    retained = 0
    for index in range(jobs):
        arrival_time += rng.expovariate(arrival_rate)
        service_time = service_sampler(rng)
        if service_time <= 0 or not math.isfinite(service_time):
            raise ValueError("service sampler must return finite positive values")
        waiting_time = max(0.0, server_available - arrival_time)
        response_time = waiting_time + service_time
        server_available = arrival_time + response_time
        if index >= warmup:
            waiting_total += waiting_time
            response_total += response_time
            retained += 1
    return waiting_total / retained, response_total / retained


def write_csv(
    path: Path, rows: Sequence[Mapping[str, object]], fields: Sequence[str]
) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def build_audit() -> dict[str, object]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    processing_times = {"A": 100.0, "B": 1.0, "C": 2.0}
    weights = {"A": 3.0, "B": 2.0, "C": 1.0}
    score_order = ("A", "B", "C")
    optimal_order = smith_order(processing_times, weights)
    schedule_rows: list[dict[str, object]] = []
    exhaustive = []
    for order in itertools.permutations(processing_times):
        cost = weighted_completion_cost(order, processing_times, weights)
        exhaustive.append((cost, order))
        schedule_rows.append(
            {
                "order": ">".join(order),
                "weighted_completion_cost": cost,
                "is_score_descending": order == score_order,
                "is_smith_order": order == optimal_order,
            }
        )
    exhaustive.sort()
    write_csv(
        OUTPUT_DIR / "smith_schedule_fixture.csv",
        schedule_rows,
        (
            "order",
            "weighted_completion_cost",
            "is_score_descending",
            "is_smith_order",
        ),
    )

    arrival_rate = 0.6
    workloads = [
        {
            "name": "deterministic",
            "mean": 1.0,
            "second_moment": 1.0,
            "sampler": lambda rng: 1.0,
            "seed": 101,
        },
        {
            "name": "exponential",
            "mean": 1.0,
            "second_moment": 2.0,
            "sampler": lambda rng: rng.expovariate(1.0),
            "seed": 202,
        },
        {
            "name": "two_point_heavy_variability",
            "mean": 1.0,
            "second_moment": 6.76,
            "sampler": lambda rng: 0.2 if rng.random() < 0.9 else 8.2,
            "seed": 303,
        },
    ]
    queue_rows: list[dict[str, object]] = []
    max_relative_error = 0.0
    for workload in workloads:
        exact_wait = pollaczek_khinchine_mean_wait(
            arrival_rate,
            workload["mean"],
            workload["second_moment"],
        )
        simulated_wait, simulated_response = simulate_fcfs_mg1(
            arrival_rate,
            workload["sampler"],
            jobs=500_000,
            warmup=20_000,
            seed=workload["seed"],
        )
        relative_error = abs(simulated_wait - exact_wait) / exact_wait
        max_relative_error = max(max_relative_error, relative_error)
        queue_rows.append(
            {
                "workload": workload["name"],
                "arrival_rate": arrival_rate,
                "service_mean": workload["mean"],
                "service_second_moment": workload["second_moment"],
                "load": arrival_rate * workload["mean"],
                "exact_mean_wait": exact_wait,
                "simulated_mean_wait": simulated_wait,
                "simulated_mean_response": simulated_response,
                "relative_wait_error": relative_error,
                "jobs": 500_000,
                "warmup": 20_000,
                "seed": workload["seed"],
            }
        )
    write_csv(
        OUTPUT_DIR / "mg1_variability_fixture.csv",
        queue_rows,
        (
            "workload",
            "arrival_rate",
            "service_mean",
            "service_second_moment",
            "load",
            "exact_mean_wait",
            "simulated_mean_wait",
            "simulated_mean_response",
            "relative_wait_error",
            "jobs",
            "warmup",
            "seed",
        ),
    )

    deterministic_regimes = [
        (0.5, 0.5, 0.5**2),
        (0.5, 1.4, 1.4**2),
    ]
    frozen_wait, mixture_wait = meta_measure_waits(
        arrival_rate, deterministic_regimes
    )
    meta_rows = []
    for index, (weight, service_mean, second_moment) in enumerate(
        deterministic_regimes, start=1
    ):
        meta_rows.append(
            {
                "regime": index,
                "meta_probability": weight,
                "service_law": f"dirac_{service_mean}",
                "service_mean": service_mean,
                "service_second_moment": second_moment,
                "conditional_exact_mean_wait": (
                    pollaczek_khinchine_mean_wait(
                        arrival_rate, service_mean, second_moment
                    )
                ),
                "frozen_meta_mean_wait": frozen_wait,
                "jobwise_mixture_mean_wait": mixture_wait,
            }
        )
    write_csv(
        OUTPUT_DIR / "service_meta_measure_fixture.csv",
        meta_rows,
        (
            "regime",
            "meta_probability",
            "service_law",
            "service_mean",
            "service_second_moment",
            "conditional_exact_mean_wait",
            "frozen_meta_mean_wait",
            "jobwise_mixture_mean_wait",
        ),
    )

    score_cost = weighted_completion_cost(
        score_order, processing_times, weights
    )
    smith_cost = weighted_completion_cost(
        optimal_order, processing_times, weights
    )
    audit: dict[str, object] = {
        "event_boundary": {
            "measure_theoretic_event": "measurable subset of a sample space",
            "discrete_simulation_event": "state-changing occurrence at a time",
            "simulation_is_proof": False,
        },
        "smith_fixture": {
            "processing_times": processing_times,
            "weights": weights,
            "score_descending_order": list(score_order),
            "smith_order": list(optimal_order),
            "score_descending_cost": score_cost,
            "smith_cost": smith_cost,
            "improvement_fraction": (score_cost - smith_cost) / score_cost,
            "exhaustive_minimum_order": list(exhaustive[0][1]),
            "exhaustive_minimum_cost": exhaustive[0][0],
            "passed": (
                optimal_order == exhaustive[0][1]
                and smith_cost == exhaustive[0][0]
            ),
        },
        "mg1_fixture": {
            "arrival_rate": arrival_rate,
            "shared_service_mean": 1.0,
            "max_simulation_relative_error": max_relative_error,
            "exact_wait_increases_with_second_moment": all(
                queue_rows[index]["exact_mean_wait"]
                < queue_rows[index + 1]["exact_mean_wait"]
                for index in range(len(queue_rows) - 1)
            ),
            "simulation_is_regression_only": True,
        },
        "service_meta_measure_fixture": {
            "meta_law": "equal mixture of dirac_0.5 and dirac_1.4",
            "frozen_environment_mean_wait": frozen_wait,
            "jobwise_mixture_mean_wait": mixture_wait,
            "frozen_exceeds_mixture": frozen_wait > mixture_wait,
            "uniform_measure_on_all_service_laws_assumed": False,
        },
        "policy_boundary": {
            "boltzmann_allocation_is_queue_discipline": False,
            "known_single_server_sizes": "Smith or SPT/SRPT-type analysis",
            "unknown_or_multiserver_sizes": "separate stochastic scheduling model",
            "current_research_queue_has_runtime_model": False,
        },
    }
    with (OUTPUT_DIR / "queueing_priority_audit.json").open(
        "w", encoding="utf-8"
    ) as handle:
        json.dump(audit, handle, indent=2)
        handle.write("\n")
    return audit


def main() -> None:
    audit = build_audit()
    assert audit["smith_fixture"]["passed"]
    assert audit["mg1_fixture"]["exact_wait_increases_with_second_moment"]
    assert audit["mg1_fixture"]["max_simulation_relative_error"] < 0.08
    assert audit["service_meta_measure_fixture"]["frozen_exceeds_mixture"]
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
