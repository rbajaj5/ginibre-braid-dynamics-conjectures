# Tail Winding Zero-One Gate

## Exact result

Let `X_i` be independent, mean-zero vectors in `R^d` with finite coordinate
variances, and let `S_k = X_1 + ... + X_k`. Coordinatewise application of
Kolmogorov's maximal inequality followed by a union bound gives

```text
P(max_(k <= n) ||S_k||_infinity >= a)
    <= a^(-2) sum_j Var(S_n^(j)).
```

For pure three-braid blocks, the three coordinates may be the labelled
pair-winding increments. This is an exact finite-horizon bound, not a
simulation and not a statement about the full nonabelian braid.

## Tail-event gate

For independent block events `A_n`, the event `A_n infinitely often` is a
tail event. Borel-Cantelli supplies the useful dichotomy:

- if `sum P(A_n) < infinity`, its probability is zero;
- if the events are independent and the sum diverges, its probability is one.

Kolmogorov's zero-one law independently explains why an event determined only
by arbitrarily late independent blocks cannot have a probability strictly
between zero and one.

The two deterministic fixtures are:

- `1/n^2`: partial mass 1.644924067;
  the complete series converges, so late large-block events occur only
  finitely often almost surely;
- `1/n`: partial mass 12.090146130;
  the complete series diverges, so independent late large-block events occur
  infinitely often almost surely.

## Boundary

This gate does **not** directly apply to interacting Ginibre or Dyson
eigenvalue trajectories, overlapping local triples, or conditioned increments.
Those models require an independent-block decomposition, a martingale
replacement, or an appropriate mixing theorem before the bound can be used.
It also controls an abelian pair-winding shadow, not knot type.

## Source

Scott Sheffield, MIT 18.175 Lecture 10, *Zero-one laws and maximal
inequalities*: https://math.mit.edu/~sheffield/175/Lecture10.pdf
