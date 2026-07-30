"""Finite-horizon Bellman recursions for declared finite braid shadows."""

from __future__ import annotations

from collections.abc import Callable, Hashable, Sequence
import math
from typing import TypeVar


State = TypeVar("State", bound=Hashable)
Action = TypeVar("Action", bound=Hashable)


def finite_horizon_bellman(
    *,
    states: Sequence[State],
    actions: Sequence[Action],
    horizon: int,
    transition: Callable[[State, Action], State],
    stage_cost: Callable[[int, State, Action], float],
    terminal_cost: Callable[[State], float],
) -> tuple[tuple[dict[State, float], ...], tuple[dict[State, Action], ...]]:
    """Solve a deterministic finite-state, finite-horizon control problem."""

    if horizon < 0:
        raise ValueError("horizon must be nonnegative")
    state_tuple = tuple(states)
    action_tuple = tuple(actions)
    if not state_tuple or not action_tuple:
        raise ValueError("states and actions must be nonempty")
    state_set = frozenset(state_tuple)
    values: list[dict[State, float]] = [
        {} for _ in range(horizon + 1)
    ]
    policies: list[dict[State, Action]] = [
        {} for _ in range(horizon)
    ]
    values[horizon] = {
        state: float(terminal_cost(state))
        for state in state_tuple
    }
    for time in reversed(range(horizon)):
        for state in state_tuple:
            candidates = []
            for action in action_tuple:
                successor = transition(state, action)
                if successor not in state_set:
                    raise ValueError("transition left the declared state set")
                candidates.append(
                    (
                        float(stage_cost(time, state, action))
                        + values[time + 1][successor],
                        action,
                    )
                )
            best_index = min(
                range(len(candidates)),
                key=lambda index: candidates[index][0],
            )
            values[time][state] = candidates[best_index][0]
            policies[time][state] = candidates[best_index][1]
    return tuple(values), tuple(policies)


def soft_finite_horizon_bellman(
    *,
    states: Sequence[State],
    actions: Sequence[Action],
    horizon: int,
    temperature: float,
    transition: Callable[[State, Action], State],
    stage_cost: Callable[[int, State, Action], float],
    terminal_cost: Callable[[State], float],
) -> tuple[dict[State, float], ...]:
    """Solve the entropy-regularized finite-horizon Bellman recursion."""

    if horizon < 0:
        raise ValueError("horizon must be nonnegative")
    if not temperature > 0.0:
        raise ValueError("temperature must be positive")
    state_tuple = tuple(states)
    action_tuple = tuple(actions)
    if not state_tuple or not action_tuple:
        raise ValueError("states and actions must be nonempty")
    state_set = frozenset(state_tuple)
    values: list[dict[State, float]] = [
        {} for _ in range(horizon + 1)
    ]
    values[horizon] = {
        state: float(terminal_cost(state))
        for state in state_tuple
    }
    for time in reversed(range(horizon)):
        for state in state_tuple:
            costs = []
            for action in action_tuple:
                successor = transition(state, action)
                if successor not in state_set:
                    raise ValueError("transition left the declared state set")
                costs.append(
                    float(stage_cost(time, state, action))
                    + values[time + 1][successor]
                )
            minimum = min(costs)
            if math.isinf(minimum):
                values[time][state] = math.inf
                continue
            partition = sum(
                math.exp(-(cost - minimum) / temperature)
                for cost in costs
            )
            values[time][state] = (
                minimum - temperature * math.log(partition)
            )
    return tuple(values)
