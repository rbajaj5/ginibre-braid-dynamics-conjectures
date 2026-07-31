"""Finite zero-shot coordination gates for local signed braid actions.

The action alphabet is ``(sigma_1, sigma_1^-1, sigma_2, sigma_2^-1)``.
These helpers separate two failure modes:

* missing state coverage, which a complete lookup table repairs; and
* incompatible private signal conventions, which state coverage alone does
  not repair and which requires grounding or test-time adaptation.

This is a finite coordination model, not a braid-group learning algorithm.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import torch


SIGNED_B3_ACTIONS = (1, -1, 2, -2)


@dataclass(frozen=True)
class ProtocolSimulation:
    """Curves and terminal diagnostics for a batched protocol experiment."""

    fixed_cross_play_success: torch.Tensor
    adaptive_success: torch.Tensor
    adaptive_cumulative_success: torch.Tensor
    adaptive_total_failures: torch.Tensor
    sender_conventions: torch.Tensor
    receiver_conventions: torch.Tensor


def validate_convention(convention: tuple[int, ...]) -> None:
    """Require a permutation of ``0,...,q-1``."""

    if not convention:
        raise ValueError("convention must be nonempty")
    if sorted(convention) != list(range(len(convention))):
        raise ValueError("convention must be a permutation of signal labels")


def decoder_for(convention: tuple[int, ...]) -> tuple[int, ...]:
    """Return the action decoded from each signal under a convention."""

    validate_convention(convention)
    inverse = [0] * len(convention)
    for action, signal in enumerate(convention):
        inverse[signal] = action
    return tuple(inverse)


def cross_play_success_rate(
    sender_convention: tuple[int, ...],
    receiver_convention: tuple[int, ...],
) -> float:
    """Return uniform-target success for a fixed convention pairing."""

    validate_convention(sender_convention)
    validate_convention(receiver_convention)
    if len(sender_convention) != len(receiver_convention):
        raise ValueError("sender and receiver alphabets must agree")
    receiver_decoder = decoder_for(receiver_convention)
    successes = sum(
        receiver_decoder[signal] == action
        for action, signal in enumerate(sender_convention)
    )
    return successes / len(sender_convention)


def exact_cross_play_rows(action_count: int = 4) -> list[dict[str, object]]:
    """Enumerate all independently chosen convention pairs."""

    if action_count < 2:
        raise ValueError("action_count must be at least two")
    conventions = list(itertools.permutations(range(action_count)))
    rows = []
    for sender_id, sender in enumerate(conventions):
        for receiver_id, receiver in enumerate(conventions):
            rows.append(
                {
                    "sender_convention_id": sender_id,
                    "receiver_convention_id": receiver_id,
                    "sender_convention": " ".join(map(str, sender)),
                    "receiver_convention": " ".join(map(str, receiver)),
                    "success_rate": cross_play_success_rate(sender, receiver),
                }
            )
    return rows


def exact_mean_cross_play_rate(action_count: int = 4) -> float:
    """Return the exact mean over independent uniform conventions."""

    rows = exact_cross_play_rows(action_count)
    return sum(float(row["success_rate"]) for row in rows) / len(rows)


def coverage_only_success_rate(
    covered_action_count: int,
    action_count: int = 4,
) -> float:
    """Return success when only covered grounded actions are answered."""

    if action_count < 1:
        raise ValueError("action_count must be positive")
    if not 0 <= covered_action_count <= action_count:
        raise ValueError("covered_action_count must lie in [0, action_count]")
    return covered_action_count / action_count


def ordered_elimination_failure_bound(action_count: int = 4) -> int:
    """Return the sharp total mistake bound for ordered elimination.

    For a signal whose true action has index ``a``, ascending elimination
    makes exactly ``a`` mistakes before selecting it. A convention is a
    permutation, so the total over all signals is
    ``sum(a, a=0,...,q-1) = q(q-1)/2``.
    """

    if action_count < 2:
        raise ValueError("action_count must be at least two")
    return action_count * (action_count - 1) // 2


def _random_permutations(
    count: int,
    action_count: int,
    *,
    generator: torch.Generator,
    device: torch.device,
) -> torch.Tensor:
    scores = torch.rand(
        (count, action_count),
        generator=generator,
        device=device,
    )
    return scores.argsort(dim=1)


def _inverse_permutations(permutations: torch.Tensor) -> torch.Tensor:
    action_count = permutations.shape[1]
    actions = torch.arange(
        action_count,
        device=permutations.device,
    ).expand_as(permutations)
    inverse = torch.empty_like(permutations)
    inverse.scatter_(1, permutations, actions)
    return inverse


def simulate_online_protocol_learning(
    pair_count: int,
    episodes: int,
    *,
    action_count: int = 4,
    seed: int = 20260730,
    device: torch.device,
) -> ProtocolSimulation:
    """Compare fixed cross-play with online elimination decoding.

    The sender uses an unknown permutation from actions to signals.  The
    adaptive receiver keeps a candidate action set for each signal, choosing
    its lowest remaining candidate. Binary success/failure feedback removes a
    wrong candidate or confirms a correct one.

    Every signal has one true action, which is never removed. Since the true
    actions across signals form a permutation, ascending elimination incurs
    at most ``action_count * (action_count - 1) / 2`` adaptive failures,
    independently of the episode horizon.
    """

    if pair_count < 1 or episodes < 1:
        raise ValueError("pair_count and episodes must be positive")
    if action_count < 2:
        raise ValueError("action_count must be at least two")

    generator = torch.Generator(device=device).manual_seed(seed)
    senders = _random_permutations(
        pair_count,
        action_count,
        generator=generator,
        device=device,
    )
    receivers = _random_permutations(
        pair_count,
        action_count,
        generator=generator,
        device=device,
    )
    fixed_decoders = _inverse_permutations(receivers)
    candidates = torch.ones(
        (pair_count, action_count, action_count),
        dtype=torch.bool,
        device=device,
    )
    pair_index = torch.arange(pair_count, device=device)
    fixed_curve = []
    adaptive_curve = []
    cumulative_curve = []
    total_successes = torch.zeros(pair_count, dtype=torch.int64, device=device)

    for episode in range(episodes):
        targets = torch.randint(
            action_count,
            (pair_count,),
            generator=generator,
            device=device,
        )
        signals = senders.gather(1, targets[:, None]).squeeze(1)

        fixed_guesses = fixed_decoders.gather(1, signals[:, None]).squeeze(1)
        fixed_success = fixed_guesses == targets

        active_candidates = candidates[pair_index, signals]
        adaptive_guesses = active_candidates.to(torch.int8).argmax(dim=1)
        adaptive_success = adaptive_guesses == targets
        total_successes += adaptive_success

        failed = ~adaptive_success
        if bool(failed.any()):
            candidates[
                pair_index[failed],
                signals[failed],
                adaptive_guesses[failed],
            ] = False
        if bool(adaptive_success.any()):
            successful_pairs = pair_index[adaptive_success]
            successful_signals = signals[adaptive_success]
            candidates[successful_pairs, successful_signals] = False
            candidates[
                successful_pairs,
                successful_signals,
                targets[adaptive_success],
            ] = True

        fixed_curve.append(fixed_success.float().mean())
        adaptive_curve.append(adaptive_success.float().mean())
        cumulative_curve.append(
            total_successes.float().sum() / (pair_count * (episode + 1))
        )

    total_failures = episodes - total_successes
    theoretical_limit = ordered_elimination_failure_bound(action_count)
    if bool((total_failures > theoretical_limit).any()):
        raise AssertionError("online elimination exceeded its failure bound")

    return ProtocolSimulation(
        fixed_cross_play_success=torch.stack(fixed_curve),
        adaptive_success=torch.stack(adaptive_curve),
        adaptive_cumulative_success=torch.stack(cumulative_curve),
        adaptive_total_failures=total_failures,
        sender_conventions=senders,
        receiver_conventions=receivers,
    )
