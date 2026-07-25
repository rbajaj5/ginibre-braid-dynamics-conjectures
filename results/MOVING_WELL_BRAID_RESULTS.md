# Nonlinear Moving-Well Braid Results

Generated: `2026-07-25T01:55:08.729548+00:00`

These are deterministic symbolic or bounded numerical regression
fixtures. No stochastic trajectory sweep or knot validation was run.

## Rotating Clock Wells

| n | turns | clearance | discriminant winding | B3 extracted word |
| ---: | ---: | ---: | ---: | --- |
| 3 | -2 | 1.73205081 | -12.00000000 | `[-1, -2, -1, -2, -1, -2, -1, -2, -1, -2, -1, -2]` |
| 3 | -1 | 1.73205081 | -6.00000000 | `[-1, -2, -1, -2, -1, -2]` |
| 3 | 1 | 1.73205081 | 6.00000000 | `[2, 1, 2, 1, 2, 1]` |
| 3 | 2 | 1.73205081 | 12.00000000 | `[2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1]` |
| 4 | -2 | 1.41421356 | -24.00000000 | `` |
| 4 | -1 | 1.41421356 | -12.00000000 | `` |
| 4 | 1 | 1.41421356 | 12.00000000 | `` |
| 4 | 2 | 1.41421356 | 24.00000000 | `` |
| 5 | -2 | 1.17557050 | -40.00000000 | `` |
| 5 | -1 | 1.17557050 | -20.00000000 | `` |
| 5 | 1 | 1.17557050 | 20.00000000 | `` |
| 5 | 2 | 1.17557050 | 40.00000000 | `` |

Every labelled pair winds by the declared integer number of turns.
For B3 the extracted word has the same Burau image as the central
full twist `(sigma_1 sigma_2)^(3m)`.

## Quartic Co-Moving Wells

| a | b | D | Gibbs normalizer | E|Y(1)|^2 upper bound |
| ---: | ---: | ---: | ---: | ---: |
| 1.00 | 0.00 | 0.25 | 1.57079633 | 0.56766764 |
| 1.00 | 1.00 | 0.25 | 1.19046280 | 0.56766764 |
| 2.00 | 0.50 | 0.50 | 1.42212689 | 0.50915782 |

The quartic well has density proportional to
`exp(-(a|y|^2/2+b|y|^4/4)/D)` in the feed-forward co-moving
frame. The second-moment bound uses strong convexity `a`; the
quartic term can improve localization but was discarded in this
conservative bound.

## Splay-Locked Clock Stability

| n | K | global mode | relative rate | multiplicity |
| ---: | ---: | ---: | ---: | ---: |
| 3 | `1/2` | `0` | `3/2` | 2 |
| 3 | `1` | `0` | `3` | 2 |
| 3 | `2` | `0` | `6` | 2 |
| 4 | `1/2` | `0` | `2` | 3 |
| 4 | `1` | `0` | `4` | 3 |
| 4 | `2` | `0` | `8` | 3 |
| 5 | `1/2` | `0` | `5/2` | 4 |
| 5 | `1` | `0` | `5` | 4 |
| 5 | `2` | `0` | `10` | 4 |
| 6 | `1/2` | `0` | `3` | 5 |
| 6 | `1` | `0` | `6` | 5 |
| 6 | `2` | `0` | `12` | 5 |

The zero mode is collective rotation. All relative phase modes
contract at linear rate `nK`. This is phase-offset synchronization:
ordinary in-phase synchronization would collapse equal-radius
particles instead of protecting a braid.

## Minimum Clock Energy

For radius `R`, winding `m`, and horizon `T`,

```text
E_min = 2 pi^2 n R^2 m^2 / T.
```

Constant angular speed attains equality.

## Finite-Quotient Bottleneck

| p | clock states observed | full SL(2,F_p) order |
| ---: | ---: | ---: |
| 2 | 1 | 6 |
| 3 | 2 | 24 |
| 5 | 2 | 120 |
| 7 | 2 | 336 |
| 11 | 2 | 1320 |

A rigid synchronized clock is nontrivially braided but remains in
the center. Under the `t=-1` Burau quotient it exposes only parity
of the full-twist count for odd primes, and only the identity for
`p=2`. It is therefore not a rich random-braid generator by itself.

## Universal Controlled Moving-Well Compiler

| target word | extracted word | samples | clearance |
| --- | --- | ---: | ---: |
| `[1, 1, 2, 2]` | `[1, 1, 2, 2]` | 69 | 1.00000000 |
| `[1, -2, 1, -2]` | `[1, -2, 1, -2]` | 69 | 1.00000000 |
| `[-1, -1, -1, -2]` | `[-1, -1, -1, -2]` | 69 | 1.00000000 |
| `[2, 1, 2, 1, 2, 1]` | `[2, 1, 2, 1, 2, 1]` | 103 | 1.00000000 |

Any signed B3 word can be programmed into the moving centers. With
zero noise and initialization at the centers, the co-moving error
stays exactly zero. Endpoint-pinned errors below half the center
clearance preserve the same full braid by T22.

## Scope

- The co-moving reduction requires explicit center-velocity
  feed-forward; a passively dragged well has an extra lag term.
- Gibbs density and phase-locking do not prove pathwise braid
  fidelity. Endpoint closure and collision avoidance remain
  separate obligations.
- The clock construction proves a central-braid baseline, not
  nonabelian braid grammar.
- No new Ginibre asymptotic theorem or cryptographic entropy claim
  is made.
