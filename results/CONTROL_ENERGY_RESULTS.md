# Braid Control Energy Results

Generated: `2026-07-25T00:45:32.090751+00:00`

## Canonical Equal-Spacing Compiler

For a signed word of length `L` executed in horizon `T=1`, the
optimally scheduled canonical semicircle compiler has energy

```text
E = (L^2/2) pi^2.
```

| L | words checked | coefficient of pi^2 |
| ---: | ---: | ---: |
| 0 | 1 | `0` |
| 1 | 4 | `1/2` |
| 2 | 16 | `2` |
| 3 | 64 | `9/2` |
| 4 | 256 | `8` |
| 5 | 1024 | `25/2` |
| 6 | 4096 | `18` |
| 7 | 16384 | `49/2` |

## Unequal-Distance Timing Fixture

- Primitive distances: `['1', '2', '2', '2']`
- Optimal durations: `['1/7', '2/7', '2/7', '2/7']`
- Energy coefficient: `49/2`

Time is allocated in proportion to exchange distance.

## Finite-Quotient Compiler

| p | states | diameter | max coefficient | mean coefficient |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 6 | 3 | `9/2` | `19/12` |
| 3 | 24 | 4 | `8` | `71/24` |
| 5 | 120 | 6 | `18` | `151/20` |
| 7 | 336 | 7 | `49/2` | `4183/336` |

Because equal-spacing canonical energy is strictly increasing in
word length, the breadth-first word from T21 minimizes energy among
canonical compiled words reaching the same finite quotient state.

## Pinned-Bridge Safe-Tube Exit

| clearance | tube radius | minimum action |
| ---: | ---: | ---: |
| `1/2` | `1/4` | `1/8` |
| `1` | `1/2` | `1/2` |
| `2` | `1` | `2` |

For clearance `Delta` and horizon `T`, the sufficient braid-safe
tube has radius `Delta/2`, and its exact Cameron-Martin exit action
is `Delta^2/(2T)`. The pinned Gaussian path large-deviation
principle therefore gives the logarithmic tube-exit exponent
`-Delta^2/(2T)` at speed `1/sigma^2`.

This is the exit rate of the sufficient tracking tube, not the
failure rate of the braid class itself. A path may leave this tube
and still realize the target braid.

## Interpretation

- The baseline compiler is exactly order-blind at equal spacing.
- Any packet-order energy effect must enter through geometry,
  obstacles, dynamics, actuation, or robustness constraints.
- The same quadratic action appears as deterministic control
  energy and as the stochastic small-noise rate function.
- No Ginibre asymptotic, physical-drone optimum, or quantum
  computation claim is established.
