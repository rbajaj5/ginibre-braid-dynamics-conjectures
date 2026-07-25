# Discriminant Angular Clock Results

These deterministic fixtures check constants and index ordering
for T56-T57. They do not simulate a matrix process, establish a
Ginibre clock-tail law, or prove literature novelty.

## Scaling and OU Fixture

- `sum_i lambda_i b_i`: `3 + 5.55111512313e-17i`
- Expected `N(N-1)/2`: `3`
- Identity-overlap clock rate: `1.33651298357`
- OU log-discriminant drift at `N=3`, `mass=0.7`: `-4.2`

## Two-Particle Factor-of-Four Check

- Pair-angle clock rate: `0.1`
- Discriminant-angle clock rate: `0.4`
- Ratio: `4`

The ratio is four because the discriminant angle is twice the
relative pair angle.

## Clock-Capped Braid Tail Fixture

- Clock cap: `4`
- One exponent unit: `0.0143837667117`
- Two exponent units: `5.35057598215e-09`

## Novelty Boundary

Yabuoku already records the reciprocal-Vandermonde local
martingale, overlap-dependent quadratic variations, and a
Brownian time change. The discriminant-angle and braid-tail
chain is retained only as an apparently unrecorded synthesis
pending specialist review.

The braid statement applies on a genuine closed-loop event
under the same local-martingale law. Conditioning a matrix
diffusion to close changes its drift and requires a separate
bridge analysis.
