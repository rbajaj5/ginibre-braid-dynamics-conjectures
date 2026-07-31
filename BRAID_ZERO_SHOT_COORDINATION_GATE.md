# Braid Zero-Shot Coordination Gate

## Source and Purpose

Gessler et al., *OvercookedV2: Rethinking Overcooked for Zero-Shot
Coordination* (ICLR 2025), distinguish failures caused by poor state coverage
from coordination problems that require asymmetric information, grounded
communication, or test-time protocol formation:

<https://arxiv.org/abs/2503.17821>

This branch ports that diagnostic distinction into a finite local-B3 control
model. It does not claim that braid control is equivalent to OvercookedV2.

Kong, Ram, and Yu, *AlphaZero in Sparsely Rewarded Games: Limits and
Auxiliary Supervision*, show that strong aggregate play can coexist with
failure to follow exact oracle-optimal trajectories:

<https://arxiv.org/abs/2607.08984>

Accordingly, this gate records exact action agreement and a worst-case mistake
bound, not merely a cumulative task reward.

## Action Alphabet

The four actions are

```text
sigma_1, sigma_1^-1, sigma_2, sigma_2^-1.
```

They are treated as labels for local control commands. No closure invariant or
knot type is inferred from this coordination game.

## Gate 1: Coverage Failure

Suppose a grounded observation uniquely identifies the required action, but a
lookup policy has only seen `c` of `q` actions. Under a uniform target, its
success rate is `c/q`. State augmentation that covers all `q` states raises
this to one. This is a coverage problem, not a convention problem.

## Gate 2: Private Convention Failure

Let independently trained sender and receiver policies each choose a
permutation of `q` action labels onto `q` signals. In cross-play, success is
the fraction of fixed points of their relative permutation. Averaging over
independent uniform conventions gives

```text
E[cross-play success] = 1/q.
```

For the four signed B3 actions, the exact mean is `1/4`. Showing the receiver
every signal state does not change this result if its decoder remains tied to
its own private convention. State coverage is complete, but semantics are not
shared.

## Gate 3: Test-Time Adaptation

An elimination decoder keeps all `q` actions as candidates for each signal
and tests candidates in one shared order. After a failed guess, it removes
that action. After success, it fixes the signal's meaning. If a signal's true
action has index `a`, it causes exactly `a` failures before resolution. Since
the convention is a permutation, the total failures are bounded sharply by

```text
0 + 1 + ... + (q-1) = q(q-1)/2.
```

For `q=4`, at most six failures occur per partner, regardless of horizon.
This finite guarantee illustrates why test-time protocol learning is a
different capability from state augmentation.

Every successful episode is also an oracle-consistent action: the decoded
signed generator exactly equals the target signed generator. This avoids
conflating high average return with exact preservation of a required control
sequence.

## Scope

The exact `1/q` identity and `q(q-1)` mistake bound are elementary finite
results. They are useful benchmark gates, not claims of literature novelty,
multi-agent reinforcement learning performance, or topological computation.
