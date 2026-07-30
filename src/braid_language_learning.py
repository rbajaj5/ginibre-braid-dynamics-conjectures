"""Learning fixtures for finite congruence-shadow braid languages."""

from __future__ import annotations

import math
from collections import deque
from typing import Hashable, Iterable, Sequence

from src.braid_padic_sofic import FiniteSignature, finite_signature_mod


Word = tuple[int, ...]


def braid_shadow_state(
    word: Iterable[int],
    *,
    prime: int,
    level: int,
) -> FiniteSignature:
    """Return the finite matrix-plus-exponent state of a braid word."""

    return finite_signature_mod(tuple(word), prime=prime, level=level)


def enumerate_shadow_image(
    *,
    prime: int,
    level: int,
) -> dict[FiniteSignature, Word]:
    """Enumerate the finite B3 image and one representative per state."""

    identity = braid_shadow_state((), prime=prime, level=level)
    representatives: dict[FiniteSignature, Word] = {identity: ()}
    frontier = deque([()])
    while frontier:
        word = frontier.popleft()
        for letter in (1, -1, 2, -2):
            candidate = word + (letter,)
            state = braid_shadow_state(
                candidate,
                prime=prime,
                level=level,
            )
            if state not in representatives:
                representatives[state] = candidate
                frontier.append(candidate)
    return representatives


def finite_shadow_membership(
    word: Iterable[int],
    accepted_states: Iterable[FiniteSignature],
    *,
    prime: int,
    level: int,
) -> bool:
    """Test membership in a language saturated by a finite shadow."""

    accepted = frozenset(accepted_states)
    return braid_shadow_state(
        word,
        prime=prime,
        level=level,
    ) in accepted


def positive_text_stabilization_index(
    target_states: Iterable[Hashable],
    text_states: Sequence[Hashable],
) -> int | None:
    """Return the first prefix length that has exposed every target state.

    ``None`` means the supplied finite prefix is not yet characteristic.
    Observations outside the target are rejected because a positive text for
    the declared target may contain only members of that language.
    """

    target = frozenset(target_states)
    if not target:
        return 0
    seen: set[Hashable] = set()
    for index, state in enumerate(text_states, start=1):
        if state not in target:
            raise ValueError("positive text contains a state outside target")
        seen.add(state)
        if seen == target:
            return index
    return None


def shadow_hypothesis_count(state_count: int) -> int:
    """Return the number of all subset languages on a finite state set."""

    if state_count < 0:
        raise ValueError("state_count must be nonnegative")
    return 1 << int(state_count)


def realizable_pac_sample_bound(
    state_count: int,
    *,
    epsilon: float,
    delta: float,
) -> int:
    """Return the standard finite-class consistent-learner sample bound."""

    if state_count < 0:
        raise ValueError("state_count must be nonnegative")
    if not 0.0 < epsilon < 1.0:
        raise ValueError("epsilon must lie in (0,1)")
    if not 0.0 < delta < 1.0:
        raise ValueError("delta must lie in (0,1)")
    numerator = state_count * math.log(2.0) + math.log(1.0 / delta)
    return math.ceil(numerator / epsilon)


def finite_class_failure_upper_bound(
    state_count: int,
    sample_count: int,
    *,
    epsilon: float,
) -> float:
    """Return ``2^|Q| exp(-epsilon*m)`` from the union-bound proof."""

    if state_count < 0 or sample_count < 0:
        raise ValueError("counts must be nonnegative")
    if not 0.0 < epsilon < 1.0:
        raise ValueError("epsilon must lie in (0,1)")
    return math.exp(state_count * math.log(2.0) - epsilon * sample_count)
