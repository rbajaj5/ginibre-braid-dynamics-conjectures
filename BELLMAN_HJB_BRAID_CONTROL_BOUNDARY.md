# Bellman and HJB Boundary for Braid Control

## Exact discrete layer

Fix a finite braid shadow `Q`, action alphabet `Sigma`, transition
`delta(q,a)`, finite horizon, stage cost, and terminal cost. The value
function satisfies the ordinary Bellman recursion

```text
V_t(q) = min_a {c_t(q,a) + V_(t+1)(delta(q,a))}.
```

This is exact because the declared finite state is Markov-sufficient for the
declared terminal objective.

With entropy regularization at temperature `tau`,

```text
V_t(q) = -tau log sum_a exp(
  -(c_t(q,a)+V_(t+1)(delta(q,a)))/tau
).
```

At zero stage cost and an identity-only terminal condition, `exp(-V_0)` is
the number of accepted action words. The checker verifies that this partition
count equals the independent ZDD count.

## Where continuous HJB is justified

A continuous HJB equation requires a controlled Markov state, a dynamic
programming principle, a specified infinitesimal generator, and enough
regularity or a viscosity-solution framework. A collision-stopped,
clearance-gated eigenvalue/eigenvector state may be a candidate only after
those ingredients are proved for the chosen matrix process.

## Where HJB stops working even theoretically

The existing finite-shadow presentation must stop before claiming a
continuous HJB result when any of these failures occurs:

1. The projected eigenvalues or finite braid shadow are not Markov-sufficient.
2. The objective depends on omitted path history, such as full braid class,
   without augmenting that history into the state.
3. Eigenvalue collisions or vanishing gaps make the generator or cost
   singular and no stopped-domain/viscosity formulation is supplied.
4. The endpoint-conditioned bridge law or admissible control class is not
   specified.
5. The finite quotient identifies distinct braids relevant to the objective.

At that boundary the discrete Bellman computation remains valid for its
finite target, but it cannot be advertised as a solution of the original
continuous topology-control problem.

## Status

- Finite hard and soft Bellman recursions: exact standard results.
- Equality of soft partition and ZDD counts: exact and regression-tested.
- Continuous Ginibre/DBM HJB with braid-sensitive terminal data: open and
  not claimed.
