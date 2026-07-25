"""Control-oriented helpers for collision-free three-strand braid paths."""

from __future__ import annotations

import math
import random
from collections import deque
from collections.abc import Sequence
from fractions import Fraction

from src.braid_stats import (
    BURAU_MINUS_ONE,
    IDENTITY_MATRIX_2,
    Matrix2,
    matrix2_mod,
    matrix2_multiply_mod,
    reduced_burau_mod,
    validate_word,
)

CONTROL_ALPHABET = (1, -1, 2, -2)
PointPath = tuple[tuple[complex, ...], ...]
RationalInput = int | Fraction


def _positive_fraction(value: RationalInput, name: str) -> Fraction:
    result = Fraction(value)
    if result <= 0:
        raise ValueError(f"{name} must be positive")
    return result


def optimal_canonical_durations(
    primitive_distances: Sequence[RationalInput],
    horizon: RationalInput,
) -> tuple[Fraction, ...]:
    """Allocate time optimally among canonical semicircle primitives.

    A primitive exchanging points at distance ``d_j`` in time ``tau_j`` has
    quadratic first-order control energy ``pi^2 d_j^2 / (2 tau_j)``. Under a
    fixed total horizon, equality in Cauchy-Schwarz assigns time in proportion
    to primitive distance.
    """
    total_horizon = _positive_fraction(horizon, "horizon")
    distances = tuple(
        _positive_fraction(distance, "primitive distance")
        for distance in primitive_distances
    )
    if not distances:
        return ()
    total_distance = sum(distances, Fraction())
    return tuple(
        total_horizon * distance / total_distance
        for distance in distances
    )


def scheduled_canonical_energy_pi_squared_coefficient(
    primitive_distances: Sequence[RationalInput],
    primitive_durations: Sequence[RationalInput],
) -> Fraction:
    """Return the exact coefficient of ``pi^2`` for a fixed schedule."""
    if len(primitive_distances) != len(primitive_durations):
        raise ValueError("distances and durations must have equal length")
    distances = tuple(
        _positive_fraction(distance, "primitive distance")
        for distance in primitive_distances
    )
    durations = tuple(
        _positive_fraction(duration, "primitive duration")
        for duration in primitive_durations
    )
    return sum(
        (
            distance * distance / (2 * duration)
            for distance, duration in zip(distances, durations)
        ),
        Fraction(),
    )


def optimal_canonical_energy_pi_squared_coefficient(
    primitive_distances: Sequence[RationalInput],
    horizon: RationalInput,
) -> Fraction:
    """Return the minimum canonical energy coefficient under a fixed horizon."""
    total_horizon = _positive_fraction(horizon, "horizon")
    distances = tuple(
        _positive_fraction(distance, "primitive distance")
        for distance in primitive_distances
    )
    if not distances:
        return Fraction()
    total_distance = sum(distances, Fraction())
    return total_distance * total_distance / (2 * total_horizon)


def canonical_word_energy_pi_squared_coefficient(
    word: Sequence[int],
    horizon: RationalInput,
    generator_distances: tuple[RationalInput, RationalInput] = (1, 1),
) -> Fraction:
    """Return the optimally scheduled energy coefficient for a B3 word."""
    validate_word(word)
    if len(generator_distances) != 2:
        raise ValueError("B3 requires one distance for each of two generators")
    distances_by_generator = tuple(
        _positive_fraction(distance, "generator distance")
        for distance in generator_distances
    )
    distances = tuple(
        distances_by_generator[abs(letter) - 1]
        for letter in word
    )
    return optimal_canonical_energy_pi_squared_coefficient(
        distances,
        horizon,
    )


def pinned_bridge_tent_action(
    radius: RationalInput,
    horizon: RationalInput,
    hit_time: RationalInput,
) -> Fraction:
    """Return the least action of a bridge constrained at one hit time.

    The action convention is ``I(h)=1/2 integral |h_dot|^2 dt``. The minimizer
    is linear from zero to a point of norm ``radius`` and linear back to zero.
    """
    target_radius = _positive_fraction(radius, "radius")
    total_horizon = _positive_fraction(horizon, "horizon")
    target_time = _positive_fraction(hit_time, "hit_time")
    if target_time >= total_horizon:
        raise ValueError("hit_time must be strictly less than horizon")
    return target_radius * target_radius * (
        Fraction(1, 2) / target_time
        + Fraction(1, 2) / (total_horizon - target_time)
    )


def pinned_bridge_tube_exit_action(
    radius: RationalInput,
    horizon: RationalInput,
) -> Fraction:
    """Return the minimum action required to reach tube radius ``radius``."""
    target_radius = _positive_fraction(radius, "radius")
    total_horizon = _positive_fraction(horizon, "horizon")
    return 2 * target_radius * target_radius / total_horizon


def braid_safe_tube_exit_action(
    clearance: RationalInput,
    horizon: RationalInput,
) -> Fraction:
    """Return the exit action for the sufficient half-clearance braid tube."""
    minimum_clearance = _positive_fraction(clearance, "clearance")
    total_horizon = _positive_fraction(horizon, "horizon")
    return minimum_clearance * minimum_clearance / (2 * total_horizon)


def path_min_pair_distance(point_path: Sequence[Sequence[complex]]) -> float:
    """Return the minimum sampled distance between distinct labelled points."""
    if not point_path:
        raise ValueError("point_path must contain at least one sample")
    n_agents = len(point_path[0])
    if n_agents < 2:
        raise ValueError("point_path must contain at least two agents")
    minimum = math.inf
    for sample in point_path:
        if len(sample) != n_agents:
            raise ValueError("all point_path samples must have the same width")
        for left in range(n_agents):
            for right in range(left + 1, n_agents):
                minimum = min(minimum, abs(sample[left] - sample[right]))
    return minimum


def burau_shortest_word_map(modulus: int) -> dict[Matrix2, tuple[int, ...]]:
    """Return one shortest signed B3 word for every reachable modular state."""
    if modulus < 2:
        raise ValueError("modulus must be at least two")
    identity = matrix2_mod(IDENTITY_MATRIX_2, modulus)
    moves = tuple(
        (letter, matrix2_mod(BURAU_MINUS_ONE[letter], modulus))
        for letter in CONTROL_ALPHABET
    )
    words: dict[Matrix2, tuple[int, ...]] = {identity: ()}
    frontier = deque([identity])
    while frontier:
        state = frontier.popleft()
        for letter, move in moves:
            target = matrix2_multiply_mod(state, move, modulus)
            if target not in words:
                words[target] = words[state] + (letter,)
                frontier.append(target)
    return words


def shortest_burau_word_mod(target: Matrix2, modulus: int) -> tuple[int, ...]:
    """Return a shortest control word reaching ``target`` modulo ``modulus``."""
    normalized = matrix2_mod(target, modulus)
    words = burau_shortest_word_map(modulus)
    if normalized not in words:
        raise ValueError("target is not in the modular Burau image")
    return words[normalized]


def brownian_bridge_perturbations(
    sample_count: int,
    n_agents: int,
    sigma: float,
    horizon: float,
    seed: int,
) -> PointPath:
    """Generate independent planar discrete Brownian bridges.

    Each real coordinate is generated as a Gaussian random walk and then
    linearly pinned to zero at the final sample. This is an exact bridge on the
    selected time grid, not an exact simulator for a continuously observed
    conditioned diffusion between samples.
    """
    if sample_count < 2:
        raise ValueError("sample_count must be at least two")
    if n_agents < 1:
        raise ValueError("n_agents must be positive")
    if sigma < 0.0:
        raise ValueError("sigma must be nonnegative")
    if horizon <= 0.0:
        raise ValueError("horizon must be positive")

    rng = random.Random(seed)
    dt = horizon / (sample_count - 1)
    increment_scale = math.sqrt(dt)
    coordinates: list[list[list[float]]] = []
    for _ in range(n_agents):
        agent_coordinates: list[list[float]] = []
        for _ in range(2):
            walk = [0.0]
            for _ in range(sample_count - 1):
                walk.append(walk[-1] + increment_scale * rng.gauss(0.0, 1.0))
            endpoint = walk[-1]
            bridge = [
                sigma * (value - index * endpoint / (sample_count - 1))
                for index, value in enumerate(walk)
            ]
            bridge[0] = 0.0
            bridge[-1] = 0.0
            agent_coordinates.append(bridge)
        coordinates.append(agent_coordinates)

    return tuple(
        tuple(
            complex(
                coordinates[agent][0][sample],
                coordinates[agent][1][sample],
            )
            for agent in range(n_agents)
        )
        for sample in range(sample_count)
    )


def perturb_point_path(
    reference: Sequence[Sequence[complex]],
    perturbations: Sequence[Sequence[complex]],
) -> PointPath:
    """Add labelled perturbations to a reference point path."""
    if len(reference) != len(perturbations):
        raise ValueError("reference and perturbations must have equal length")
    output: list[tuple[complex, ...]] = []
    for reference_sample, perturbation_sample in zip(reference, perturbations):
        if len(reference_sample) != len(perturbation_sample):
            raise ValueError("reference and perturbation widths must agree")
        output.append(
            tuple(
                point + perturbation
                for point, perturbation in zip(
                    reference_sample,
                    perturbation_sample,
                )
            )
        )
    return tuple(output)


def max_agent_perturbation(
    perturbations: Sequence[Sequence[complex]],
) -> float:
    """Return the maximum Euclidean perturbation of any labelled agent."""
    return max(
        (abs(value) for sample in perturbations for value in sample),
        default=0.0,
    )


def bridge_endpoint_error(
    perturbations: Sequence[Sequence[complex]],
) -> float:
    """Return the largest endpoint displacement of a perturbation path."""
    if not perturbations:
        raise ValueError("perturbations must contain at least one sample")
    return max(
        (abs(value) for value in (*perturbations[0], *perturbations[-1])),
        default=0.0,
    )


def brownian_bridge_fidelity_lower_bound(
    n_agents: int,
    clearance: float,
    sigma: float,
    horizon: float,
) -> float:
    """Bound the probability that planar bridges stay in the braid-safe tube.

    The bound applies to continuously observed independent standard Brownian
    bridge coordinates scaled by ``sigma`` over an interval of length
    ``horizon``. A union bound over two coordinates and all agents gives

        1 - 4 n exp(-clearance^2 / (4 sigma^2 horizon)).

    Values below zero are replaced by the trivial lower bound zero.
    """
    if n_agents < 1:
        raise ValueError("n_agents must be positive")
    if clearance <= 0.0:
        raise ValueError("clearance must be positive")
    if sigma < 0.0:
        raise ValueError("sigma must be nonnegative")
    if horizon <= 0.0:
        raise ValueError("horizon must be positive")
    if sigma == 0.0:
        return 1.0
    failure_bound = 4.0 * n_agents * math.exp(
        -(clearance * clearance) / (4.0 * sigma * sigma * horizon)
    )
    return max(0.0, 1.0 - failure_bound)


def extract_artin_word_from_point_path(
    point_path: Sequence[Sequence[complex]],
    projection_tolerance: float = 1e-12,
    simultaneous_tolerance: float = 1e-9,
) -> tuple[int, ...]:
    """Extract a signed Artin word from a generic sampled planar trajectory.

    Crossings are detected when the real-coordinate order of a labelled pair
    changes. The imaginary-coordinate ordering at the crossing supplies the
    sign. The routine is a sampled-path diagnostic: unresolved multiple
    crossings between samples remain the caller's responsibility.
    """
    if len(point_path) < 2:
        return ()
    n_agents = len(point_path[0])
    if n_agents != 3:
        raise ValueError("the extractor currently supports exactly three agents")
    for sample in point_path:
        if len(sample) != n_agents:
            raise ValueError("all point_path samples must have the same width")
        if any(
            not math.isfinite(point.real) or not math.isfinite(point.imag)
            for point in sample
        ):
            raise ValueError("point_path contains a nonfinite coordinate")
        if min(
            abs(sample[left] - sample[right])
            for left in range(n_agents)
            for right in range(left + 1, n_agents)
        ) <= projection_tolerance:
            raise ValueError("point_path contains a collision")

    events: list[tuple[float, int, int, int]] = []
    for left in range(n_agents):
        for right in range(left + 1, n_agents):
            last_index: int | None = None
            last_difference = 0.0
            for index, sample in enumerate(point_path):
                difference = sample[left].real - sample[right].real
                if abs(difference) <= projection_tolerance:
                    continue
                if (
                    last_index is not None
                    and last_difference * difference < 0.0
                ):
                    interval = index - last_index
                    fraction = -last_difference / (
                        difference - last_difference
                    )
                    event_time = last_index + fraction * interval
                    before_imaginary = (
                        point_path[last_index][left].imag
                        - point_path[last_index][right].imag
                    )
                    after_imaginary = (
                        sample[left].imag - sample[right].imag
                    )
                    crossing_imaginary = (
                        before_imaginary
                        + fraction * (after_imaginary - before_imaginary)
                    )
                    if abs(crossing_imaginary) <= projection_tolerance:
                        raise ValueError("projection crossing is unresolved")
                    sign = (
                        1
                        if last_difference * crossing_imaginary > 0.0
                        else -1
                    )
                    events.append((event_time, left, right, sign))
                last_index = index
                last_difference = difference

    events.sort()
    for previous, current in zip(events, events[1:]):
        if abs(previous[0] - current[0]) <= simultaneous_tolerance:
            raise ValueError("simultaneous projection crossings are unsupported")

    order = sorted(
        range(n_agents),
        key=lambda label: (
            point_path[0][label].real,
            point_path[0][label].imag,
        ),
    )
    word: list[int] = []
    for _, left, right, sign in events:
        left_slot = order.index(left)
        right_slot = order.index(right)
        if abs(left_slot - right_slot) != 1:
            raise ValueError("a detected crossing is not between adjacent strands")
        generator = min(left_slot, right_slot) + 1
        word.append(sign * generator)
        order[left_slot], order[right_slot] = order[right_slot], order[left_slot]

    endpoint_order = sorted(
        range(n_agents),
        key=lambda label: (
            point_path[-1][label].real,
            point_path[-1][label].imag,
        ),
    )
    if order != endpoint_order:
        raise ValueError("sampled crossings do not recover the endpoint order")
    return tuple(word)


def quotient_state_matches(
    first_word: Sequence[int],
    second_word: Sequence[int],
    modulus: int,
) -> bool:
    """Return whether two B3 words have the same modular Burau state."""
    return reduced_burau_mod(first_word, modulus) == reduced_burau_mod(
        second_word,
        modulus,
    )
