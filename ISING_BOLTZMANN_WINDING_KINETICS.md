# Ising Parity and Boltzmann-Style Winding Kinetics

## Purpose

This note asks whether two statistical-mechanics frameworks clarify random
spectral braids:

1. Ising-type signs as exact observables of pair-winding parity.
2. Boltzmann-style collision histories as a possible kinetic description of
   rare near-discriminant encounters.

The first layer is exact but deliberately coarse. The second is a proof
architecture and conjecture, not a derived Ginibre limit.

Yu Deng, Zaher Hani, and Xiao Ma's hard-sphere work is relevant here because
it retains complete collision histories and controls recollision cumulants
over long times. It does not imply a Boltzmann equation for Ginibre
eigenvalues. Nonnormal eigenvalue motion has no autonomous point-particle
description: left/right eigenvector overlaps enter its covariance. Any
honest kinetic state must therefore retain overlap data or an equivalent
memory variable.

## T54. Ising Characters Recover Pair-Winding Parity

Let a closed labelled `n`-strand path have pair-winding vector

```text
W = (W_ij)_(i<j) in Z^m,  m=n(n-1)/2.
```

For `s,a in (Z/2Z)^m`, define

```text
chi_s(W) = (-1)^(s dot W).
```

Then the complete mod-two pair-winding law is recovered from its Ising
characters:

```text
P(W mod 2 = a)
  = 2^(-m) sum_s (-1)^(s dot a) E[chi_s(W)].
```

**Status:** `standard_finite_fourier_inversion`.

**Novelty:** none claimed. The useful point is interpretive: Ising signs are
the lowest nontrivial Fourier observables of the abelian pair-winding shadow.

### Proof

Character orthogonality on `(Z/2Z)^m` gives

```text
2^(-m) sum_s (-1)^(s dot (a-b)) = 1_(a=b).
```

Multiply by `P(W mod 2=b)`, sum over `b`, and interchange the two finite
sums.

### Twisted-Kernel Form

Let `p_a(T;x,x)` be the diagonal transition kernel lifted to the mod-two
pair-winding cover, in deck sector `a`. For a bridge from `x` to `x`,

```text
E[chi_s(W) | X_T=x]
  = sum_a (-1)^(s dot a) p_a(T;x,x)
    / sum_a p_a(T;x,x).
```

Thus an Ising insertion is a `Z_2`-twisted heat kernel, analogous to winding
spin constructions from random-walk or Brownian loop soups. This statement
does not turn the underlying eigenvalue process into an Ising model.

## Information Boundary

T54 detects only `W_ij mod 2`. It loses:

- the magnitude of every integer winding;
- packet order;
- commutators with zero pair winding;
- Brunnian information invisible to abelianization; and
- knot type after closure.

An Ising layer is therefore a cheap parity diagnostic, not a replacement for
braid-valued holonomy.

## T55. Marked-Encounter Master Equation

Let `G` be a finite group or finite additive quotient. Suppose encounter
packets of type `a` arrive as independent Poisson processes with rates
`r_a`, and each packet right-multiplies the current state by `a`. If `f_t(g)`
is the state law, then

```text
d f_t(g)/dt
  = sum_a r_a [f_t(g a^(-1))-f_t(g)].
```

For an abelian quotient and character `chi`,

```text
hat f_t(chi)
  = hat f_0(chi)
    exp(t sum_a r_a(chi(a)-1)).
```

For one mod-two pair coordinate toggled at rate `lambda`,

```text
E[(-1)^W_t] = exp(-2 lambda t),

P(W_t even) = (1+exp(-2 lambda t))/2.
```

**Status:** `standard_compound_poisson_semigroup`.

**Novelty:** none claimed. This is the exact kinetic baseline against which
matrix-derived encounter dependence must be tested.

### Proof

During `dt`, no packet occurs with probability
`1-dt sum_a r_a+o(dt)`, while one type-`a` packet occurs with probability
`r_a dt+o(dt)`. The forward equation follows. Multiplying by a character and
summing over `g` diagonalizes translation by `a`, yielding the scalar ODE

```text
d hat f_t(chi)/dt
  = [sum_a r_a(chi(a)-1)] hat f_t(chi).
```

Solving the ODE proves the transform formula.

## C44. Overlap-Marked Ginibre Boltzmann Limit

Choose a declared rare-gap scale `delta_N` and stop before collision. Define
an encounter episode when a labelled pair enters

```text
|lambda_i-lambda_j| <= delta_N
```

and end it at a declared exit radius. Mark the episode by:

```text
pair label,
signed winding or braid packet,
entry and exit data,
integrated overlap angular clock,
neighboring spectral gaps.
```

After a suitable time acceleration, the marked episode process converges to
a kinetic jump process whose state includes a finite braid quotient and
overlap information. The limiting generator has the form

```text
L_kinetic F(g,y)
  = transport_or_overlap_part
    + integral [F(g a,y')-F(g,y)] K(y,da,dy').
```

Here `y` denotes the retained local spectral and overlap state.

**Status:** `open`.

**Falsifier:** no scaling produces finite encounter intensity and negligible
non-tree recollision cumulants, or overlap memory prevents closure on every
declared finite-dimensional augmented state.

No exponent for `delta_N`, time acceleration, or kernel `K` is asserted
before a separate scaling analysis.

## C45. Encounter-Molecule Recollision Bound

Expand the stopped, twisted semigroup in complete near-encounter histories.
Tree-like histories supply the candidate kinetic term. Histories in which
labels repeatedly re-encounter, or multiple pair episodes overlap in time,
form recollision molecules.

The conjectural estimate is that, in the scaling of C44, the total twisted
weight of non-tree encounter molecules is `o(1)` after the overlap-clock
marks are retained.

**Status:** `open`.

**Falsifier:** a positive fraction of the parity or finite-quotient transform
is carried by recurrent encounter graphs at the proposed scale.

This is the closest structural analogue of the collision-history/cutting
strategy in the long-time hard-sphere derivation. It is not an application of
that theorem.

## C46. Ising-Parity Kinetic Closure

Under C44-C45, each mod-two winding character converges to the solution of the
twisted kinetic equation

```text
partial_t u_s
  = L_base u_s
    + integral [(-1)^(s dot a) u_s(y')-u_s(y)] K(y,da,dy').
```

If the retained state equilibrates fast enough, the character has an
effective exponential decay rate. T54 then reconstructs the limiting
pair-winding parity law.

**Status:** `open`.

**Falsifier:** the character dynamics retain nonlocal history even after the
declared overlap augmentation, or different episode partitions yield
different limiting transforms.

## Proposed Proof Program

1. Start from the coupled eigenvalue-overlap generator, not an autonomous
   eigenvalue gas.
2. Lift it to the mod-two pair-winding cover and derive the twisted generator.
3. Stop at declared gap and overlap thresholds using T51-T53.
4. Expand the stopped twisted semigroup into encounter histories.
5. Identify tree histories with the kinetic hierarchy.
6. Bound cyclic and overlapping encounter molecules by a cutting argument.
7. Remove stopping only after proving overlap-clock and inverse-gap tails.

The key object is therefore not a classical billiard velocity distribution.
It is an overlap-marked jump process on a braid quotient.

## Literature and Novelty Boundary

- Finite Fourier inversion, twisted covers, and compound-Poisson master
  equations are standard.
- Winding-defined spin systems already appear in loop-soup literature.
- Deng-Hani-Ma derive Boltzmann from deterministic hard-sphere dynamics by
  controlling full collision histories; their result does not cover random
  matrices.
- C44-C46 are research conjectures. Their novelty has not been established by
  a comprehensive literature review.
- No new Ginibre theorem is claimed in this note.

