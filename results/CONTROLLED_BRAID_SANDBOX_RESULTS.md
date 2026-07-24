# Controlled Braid Sandbox Results

Generated: `2026-07-24T23:41:23.863807+00:00`

## Scope

This bounded experiment perturbs explicit collision-free B3 reference
paths by independent planar discrete Brownian bridges. It is a classical
control/topology sandbox, not an anyonic quantum computation and not a
Ginibre asymptotic result.

## Finite-Quotient Control Graphs

| p | states | diameter | mean shortest length |
| ---: | ---: | ---: | ---: |
| 2 | 6 | 3 | 1.5000 |
| 3 | 24 | 4 | 2.2500 |
| 5 | 120 | 6 | 3.7167 |
| 7 | 336 | 7 | 4.8333 |

Every listed finite state is reachable by a shortest signed Artin
control word. This is finite-state controllability of the modular
Burau shadow, not controllability of a physical drone model.

## Brownian-Bridge Fixtures

| fixture | sigma | target | closure | safe-tube rate | quotient-match rate | exact projection-word rate | analytic lower bound |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: |
| `pure_closed_1122` | 0.100 | `[1, 1, 2, 2]` | `labelled_return` | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| `pure_closed_1122` | 0.200 | `[1, 1, 2, 2]` | `labelled_return` | 1.0000 | 1.0000 | 1.0000 | 0.9768 |
| `pure_closed_1122` | 0.300 | `[1, 1, 2, 2]` | `labelled_return` | 0.9520 | 1.0000 | 0.9940 | 0.2539 |
| `pure_closed_1122` | 0.400 | `[1, 1, 2, 2]` | `labelled_return` | 0.4660 | 1.0000 | 0.9680 | 0.0000 |
| `permuted_closed_12` | 0.100 | `[1, 2]` | `unlabelled_return_with_permutation` | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| `permuted_closed_12` | 0.200 | `[1, 2]` | `unlabelled_return_with_permutation` | 1.0000 | 1.0000 | 1.0000 | 0.9768 |
| `permuted_closed_12` | 0.300 | `[1, 2]` | `unlabelled_return_with_permutation` | 0.9360 | 1.0000 | 0.9900 | 0.2539 |
| `permuted_closed_12` | 0.400 | `[1, 2]` | `unlabelled_return_with_permutation` | 0.5280 | 1.0000 | 0.9460 | 0.0000 |

The analytic probability is a conservative continuous-bridge lower
bound. The Monte Carlo bridge is exact only on the selected sample
grid. The safe-tube event certifies the full braid class; a matching
finite quotient is only a weaker diagnostic.

## Interpretation

- `1122` is pure: all labelled agents return to their original
  positions while a nonidentity modular image certifies a nontrivial
  braid.
- `12` closes only as an unordered configuration: labels undergo the
  induced three-cycle.
- Brownian endpoint pinning alone never guarantees the target braid.
  Clearance and tracking error must also be controlled.
- Unbounded Gaussian disturbance prevents an unconditional
  always-correct guarantee. The theorem supplies a probability bound;
  deterministic assurance requires a bounded-error controller or
  runtime barrier.

No knot closure was validated and no cryptographic or quantum
computational claim is made.
