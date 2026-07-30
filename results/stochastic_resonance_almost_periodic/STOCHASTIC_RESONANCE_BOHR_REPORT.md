# Stochastic Resonance and Bohr Almost-Periodic Response

## T72 exact reduced-model result

For a finite trigonometric forcing, the linearized symmetric two-state
equation preserves every input frequency. With

```text
r(D)=r_0 exp(-Delta/D),
```

the response power vanishes as `D->0` and `D->infinity`, so every nonzero
finite-frequency input with nonzero forcing scale has an interior noise
optimum.

For one frequency the optimum is unique and solves

```text
D (4 r(D)^2 + omega^2) = Delta omega^2.
```

The generated calibrations cover 4 frequencies. Every numerical
root has residual below
**1.71e-13**
and lies strictly below the declared barrier.

## Two notions of almost periodicity

This is Bohr almost periodicity in time. It is not Wigderson's
finite-group convolution almost periodicity. The shared phrase does not
create a theorem connecting them.

## Infinite-dimensional update

The 2015 MathOverflow question asked whether stochastic resonance has an SPDE
formulation. Berglund and Nader later proved such a result for periodically
forced SPDEs on the one-dimensional torus:

https://arxiv.org/abs/2107.07292

They establish a critical noise intensity separating exponentially unlikely
from overwhelmingly likely transitions between stable branches, with
Sobolev-norm concentration estimates. Their result is stronger and genuinely
infinite-dimensional; this package does not reprove it.

## Braid and Boltzmann boundary

A braid application would need multiple metastable channels whose ordered
transitions implement noncommuting generators. The scalar response here
cannot establish that. A Boltzmann or master-equation description would
additionally require a justified kinetic limit and collision-history
closure. Those remain open in C44-C46 and C55.

## Scope

- The response formulas are analytic; no stochastic simulation was run.
- The Kramers rate is an assumed metastable ansatz.
- No SPDE, Ginibre, braid, knot, or quantum-computing theorem follows.
- T72 is standard linear-response mathematics, not a literature breakthrough.
