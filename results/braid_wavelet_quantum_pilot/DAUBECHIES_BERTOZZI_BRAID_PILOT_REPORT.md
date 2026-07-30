# Daubechies-Bertozzi Braid/Quantum GPU Pilot

## Scope

This pilot combines compactly supported Daubechies multiresolution
descriptors with a finite wavelet-Ginzburg-Landau control energy
inspired by Dobrosotskaya and Bertozzi. It evaluates B3 words in
a conventional Fibonacci-anyon representation.

Wavelet fingerprints are sequence descriptors. They are not braid
or knot invariants and are not quantum error-correcting codes.

## GPU Audit

- CUDA used: `True`
- GPU: `NVIDIA GeForce RTX 5070 Ti Laptop GPU`
- PyTorch: `2.12.0.dev20260408+cu128`
- CUDA runtime: `12.8`

## Corpus Results

| corpus | words | length | fingerprint dimension | unique rounded fingerprints | largest collision | words/s |
|---|---:|---:|---:|---:|---:|---:|
| signed_exhaustive | 65536 | 8 | 3 | 135 | 3456 | 118174.6 |
| positive_exhaustive | 65536 | 16 | 4 | 1063 | 256 | 503858.4 |

## Algebraic Gate

The Fibonacci matrices satisfy the Artin braid relation in the
unit tests. The words `1 2 1 1` and `2 1 2 1` therefore have
the same represented unitary. Their cycle-spun D4 fingerprints
are distinct: `True`. This is a positive control
showing that wavelet descriptors cannot replace braid reduction
or representation-level equality.

## Exhaustive Length-8 Compilation Probe

| target | best projective distance | raw word | reduced word |
|---|---:|---|---|
| hadamard | 0.14743689 | `-2 -2 2 1 1 2 -2 -2` | `-2 1 1 -2` |
| identity | 0.00000000 | `-2 -2 -2 -2 2 2 2 2` | `` |
| pauli_x | 0.09168252 | `-2 -2 -2 -2 1 1 1 -2` | `-2 -2 -2 -2 1 1 1 -2` |
| phase_t | 0.16622266 | `1 1 -2 2 1 1 1 1` | `1 1 1 1 1 1` |

These are fixed-length exhaustive probe results in one chosen
representation and convention. They are not optimal compilation
theorems.

## Bertozzi-Style Variational Interpretation

For a relaxed generator schedule `p(t)` on the four signed B3
letters, the implemented finite energy is

```text
E_epsilon(p) = (epsilon/2) Besov_D4(p)
               + (1/(4 epsilon)) Multiwell(p)
               + simplex penalty.
```

The multiwell term vanishes on discrete one-hot generator
schedules. The wavelet term distinguishes long dwell blocks from
fine alternation across dyadic scales. This imports Bertozzi's
localized variational philosophy, but no Gamma-convergence
theorem is claimed for braid compilation.

## Decision

Use the D4 layer as a multiscale search coordinate or regularizer
for quantum braid compilation. Keep algebraic normal forms and
anyon representation matrices authoritative for equivalence.
The next experiment should optimize relaxed schedules against a
target unitary, then project to discrete braid words and verify
the result algebraically.

## Sources

- I. Daubechies, *Ten Lectures on Wavelets* and the 1990
  time-frequency localization paper.
- J. Dobrosotskaya and A. L. Bertozzi, *Wavelet analogue of
  the Ginzburg-Landau energy and its Gamma-convergence*.
- A. Kitaev, *Fault-tolerant quantum computation by anyons*.
