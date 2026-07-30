# Daubechies-Bertozzi Braid/Quantum Framework

## Purpose

Topological quantum computation treats a braid word as a gate sequence. This
note adds a multiscale variational layer without confusing a signal
descriptor with topology:

```text
braid word
  -> Daubechies multiresolution coordinates for search and regularization
  -> algebraic braid reduction and Fibonacci representation for equality
  -> target-unitary distance for compilation
```

The wavelet layer is auxiliary. It does not replace braid relations, knot
invariants, or quantum verification.

## Daubechies Layer

Daubechies' compactly supported orthonormal wavelets combine exact
reconstruction, spatial localization, and vanishing moments. The implemented
filter is the four-tap, two-vanishing-moment Daubechies filter, often called
`D4` in the older tap-count convention and `db2` in some software.

For a periodic signal `x` of dyadic length, one analysis level produces
approximation and detail coefficients:

```text
a[k] = sum_n h[n] x[2k+n]
d[k] = sum_n g[n] x[2k+n],
```

with indices interpreted periodically. Recursing on `a` gives a dyadic
multiresolution decomposition. The repository checks orthogonality, Parseval
energy conservation, and exact reconstruction up to floating-point
roundoff.

## Encoding a Braid Word

A signed B3 word is encoded as a four-channel one-hot signal on

```text
{-sigma_2, -sigma_1, sigma_1, sigma_2}.
```

For detail levels `d_1,...,d_J` and coarsest approximation `a_J`, the basic
fingerprint records normalized scale energies. Because a closed braid word
has no preferred starting index, every circular shift is transformed and
the energies are averaged:

```text
F(w) = average_shift(
         ||d_1||^2, ..., ||d_J||^2, ||a_J||^2
       ).
```

This makes `F` invariant under cyclic rotation of the displayed word. It
does not make `F` invariant under Artin relations or general conjugation.

The exact positive control is:

```text
1 2 1 1 = 2 1 2 1 in B3,
```

because `121=212`. The two words have equal Fibonacci-representation
unitaries but different D4 fingerprints:

```text
F(1211) = (0.25, 0.75)
F(2121) = (0.50, 0.50).
```

Therefore the wavelet fingerprint lives on word presentations, not on the
braid group.

## Bertozzi Variational Layer

Dobrosotskaya and Bertozzi replace the gradient term in a classical
Ginzburg-Landau energy with a wavelet-defined Besov seminorm. For suitable
binary image problems, their wavelet energy has a Gamma-limit given by an
anisotropic weighted total-variation or surface-tension functional.

The finite braid-control analogue implemented here uses a relaxed schedule

```text
p(t) in the four-generator probability simplex
```

and the energy

```text
E_epsilon(p)
  = (epsilon/2) Besov_D4(p)
    + (1/(4 epsilon)) sum_t,c p_c(t)^2 (1-p_c(t))^2
    + lambda sum_t (sum_c p_c(t)-1)^2.
```

The multiwell term drives each time step toward a discrete generator. The
wavelet term penalizes multiscale switching and can favor generator dwell.
For closed words, the implemented Besov term is cycle-averaged to remove
dependence on the arbitrary basepoint.

This is a finite variational construction inspired by Bertozzi's method. No
Gamma-convergence theorem is currently proved for the braid-control energy.

## Quantum Layer

For Fibonacci anyons, a conventional two-dimensional representation sends

```text
rho: B3 -> U(2)
```

with `sigma_1=R` and `sigma_2=F R F`. The implementation verifies unitarity
and the braid relation. A candidate word is scored against a target gate by
the global-phase-insensitive distance

```text
d(U,V) = sqrt(1 - |trace(U* V)|/2).
```

The correct division of labor is:

- D4 coefficients: multiscale coordinates, compression, and regularization;
- Bertozzi energy: relaxed schedule prior;
- braid relations or normal forms: algebraic equivalence;
- Fibonacci matrices: computational action;
- target-unitary distance: compilation quality.

## GPU Pilot

The CUDA pilot exhaustively evaluates:

- all `4^8 = 65,536` signed B3 words of length 8; and
- all `2^16 = 65,536` positive B3 words of length 16.

The signed words collapse to only 135 rounded three-coordinate fingerprints,
with a largest collision class of 3,456. The positive words produce 1,063
rounded four-coordinate fingerprints, with a largest collision class of
256. Thus scale energy is intentionally coarse: useful for stratifying a
search, inadequate for identification.

The fixed-length Fibonacci search finds the following best probe distances:

| Target | Best projective distance |
|---|---:|
| Identity | 0.000000 |
| Pauli X | 0.091683 |
| Hadamard | 0.147437 |
| Phase T | 0.166223 |

These are bounded search results in one representation and convention, not
optimal compilation theorems.

## Research Questions

### WQ1. Relation-aware multiresolution coordinates

Can wavelet features be defined on a Garside automaton, Cayley graph, or
finite braid-group quotient so that equivalent presentations map to the same
descriptor?

### WQ2. Wavelet-Ginzburg-Landau compilation limit

For a sequence of increasingly fine cyclic schedules with a terminal
holonomy constraint, does the multiwell wavelet energy Gamma-converge to a
weighted generator-interface cost? The Dobrosotskaya-Bertozzi theorem does
not directly imply this.

### WQ3. Multiscale admissible heuristics

Can a lower bound derived from coarse wavelet scales be made admissible for
shortest-braid search toward a target unitary? A valid bound would connect
multiresolution analysis to A* or branch-and-bound compilation.

### WQ4. Noise and control

Does a cycle-spun wavelet prior improve recovery of corrupted generator
schedules while preserving the represented unitary after discrete
projection and algebraic repair?

## Interpretation

The useful synthesis is not "wavelets classify knots." It is:

```text
wavelets organize the search;
variational wells discretize the control;
braid algebra verifies equivalence;
anyon representations verify computation.
```

That makes the Daubechies-Bertozzi layer compatible with Kitaev's braid-as-
computation viewpoint without assigning it topological authority it does not
possess.

## Sources

- Ingrid Daubechies, [The Wavelet Transform, Time-Frequency Localization and
  Signal Analysis](https://scholars.duke.edu/individual/pub767486), *IEEE
  Transactions on Information Theory* 36 (1990).
- Ingrid Daubechies, [Ten Lectures on
  Wavelets](https://epubs.siam.org/doi/10.1137/1.9781611970104.ch1), SIAM
  (1992).
- Julia A. Dobrosotskaya and Andrea L. Bertozzi, [Wavelet analogue of the
  Ginzburg-Landau energy and its
  Gamma-convergence](https://www.math.ucla.edu/~bertozzi/papers/IFB09-2.pdf),
  *Interfaces and Free Boundaries* 12 (2010).
- Alexei Kitaev, [Fault-tolerant quantum computation by
  anyons](https://authors.library.caltech.edu/records/b6es1-vp247), *Annals
  of Physics* 303 (2003).

## Reproduction

```bash
py -3.12 gpu_braid_wavelet_quantum_pilot.py --smoke --overwrite
py -3.12 gpu_braid_wavelet_quantum_pilot.py --pilot --overwrite
py -3.12 -m unittest tests.test_braid_wavelets -v
```

Raw outputs are in:

```text
results/braid_wavelet_quantum_pilot/
```
