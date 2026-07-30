# Polygonal Distortion Stability Check

## T73 result

For a unit-speed embedded `C^1` loop, inscribed piecewise-linear
interpolants with mesh tending to zero have distortion converging to the
distortion of the source loop. For a `C^(1,1)` knot, sufficiently fine
inscribed polygons can be chosen in the same ambient-isotopy class.

The proof is in `PARDON_POLYGONAL_DISTORTION_REGULARITY.md`.

## Analytic fixture

The CSV evaluates the explicit near/far error envelope for the unit circle.
It contains **7** mesh levels, from 128 to
8192 vertices. The far-pair quotient error decreases
from **1.7596** to
**0.0162436**.

This is formula evaluation, not a sampled knot-distortion simulation.

## Pardon boundary

Pardon's question asks whether polygonal and arbitrary rectifiable infima
agree for every tame knot. T73 covers regular representatives only. It does
not rule out a lower-distortion rectifiable minimizing sequence with
pathology at arbitrarily small scales.

## Scope

- No claim of literature novelty is made.
- No optimizer, GPU, knot recognizer, or closure validator was used.
- Numerical rows illustrate the proved bounds; they are not the proof.
