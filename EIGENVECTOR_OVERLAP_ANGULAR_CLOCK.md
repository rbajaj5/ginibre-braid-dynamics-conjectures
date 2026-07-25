# Eigenvector-Overlap Angular Clock

## Purpose

This note isolates an exact finite-dimensional bridge between nonnormal
eigenvector dynamics and pairwise eigenvalue winding. It does not prove a new
Ginibre asymptotic law. Its substantive stochastic input is the published
eigenvalue-overlap covariance for complex non-Hermitian matrix Brownian or
Ornstein-Uhlenbeck motion.

The useful reduction is:

```text
coupled left/right eigenvectors
    -> relative eigenvalue covariance
    -> angular quadratic-variation clock
    -> rigorous winding-suppression bound.
```

The unresolved problem is no longer whether overlaps are relevant. It is to
control the distribution of the resulting singular additive functional.

## Model and Convention

Stop the matrix process before the first eigenvalue collision. Let
`lambda_i(t)` be continuously labelled eigenvalues of complex matrix OU
dynamics, normalized so that

```text
d lambda_i = -gamma lambda_i dt + dM_i,

d<M_i,conj(M_j)>_t = O_ij(t) dt/N,
d<M_i,M_j>_t = 0.
```

Here `O(t)` is the Hermitian positive-semidefinite left/right eigenvector
overlap matrix. For a fixed pair put

```text
Z_ij = lambda_i-lambda_j,
D_ij = O_ii+O_jj-O_ij-O_ji
     = O_ii+O_jj-2 Re(O_ij).
```

Positive semidefiniteness gives

```text
D_ij = (e_i-e_j)^* O (e_i-e_j) >= 0.
```

Changing the complex Brownian normalization changes the displayed constant
but not the structure. Every theorem below declares the convention it uses.

## T51. Exact Overlap-Clock Representation

Let `Theta_ij(t)` be a continuous lift of `arg Z_ij(t)` before collision. Then

```text
d Theta_ij
  = Im(d(M_i-M_j)/Z_ij),

d<Theta_ij>_t
  = D_ij(t) dt/(2N |Z_ij(t)|^2).
```

Consequently

```text
A_ij(t)
  = (1/(2N)) integral_0^t D_ij(s)/|Z_ij(s)|^2 ds
```

is the exact angular quadratic-variation clock. By the
Dambis-Dubins-Schwarz theorem, after the usual localization there is a
one-dimensional Brownian motion `B_ij` such that

```text
Theta_ij(t)-Theta_ij(0) = B_ij(A_ij(t)).
```

The Brownian motion supplied by this theorem need not be independent of the
clock. No independence is used below.

**Status:** `proved_exact_from_standard_results`.

### Proof

The relative coordinate obeys

```text
dZ_ij = -gamma Z_ij dt+d(M_i-M_j).
```

The holomorphic Ito formula gives

```text
d log Z_ij
  = dZ_ij/Z_ij
    -(1/2)d<Z_ij,Z_ij>/Z_ij^2.
```

Circular complex matrix noise has zero holomorphic bracket, so the second
term vanishes. The OU drift contributes the real term `-gamma dt` and
therefore has zero imaginary part. Taking imaginary parts proves the angular
SDE.

For a circular complex martingale increment `dN` with
`d<N,conj(N)>=q dt` and `d<N,N>=0`,

```text
d<Im(a dN)> = |a|^2 q dt/2.
```

Apply this with `a=1/Z_ij` and

```text
q = (O_ii+O_jj-O_ij-O_ji)/N.
```

This proves the clock formula. Dambis-Dubins-Schwarz then gives the
time-change representation.

## T52. Clock-Capped Winding Suppression

For every `a,v>0`,

```text
P(
  sup_(s<=T) |Theta_ij(s)-Theta_ij(0)| >= a,
  A_ij(T) <= v
)
<= 2 exp(-a^2/(2v)).
```

If the relative path is closed and

```text
W_ij = (Theta_ij(T)-Theta_ij(0))/(2 pi)
```

is its integer winding number, then for every integer `k>=1`,

```text
P(|W_ij| >= k)
<= P(A_ij(T)>v)+2 exp(-2 pi^2 k^2/v).
```

**Status:** `proved_exact_from_standard_results`.

### Proof

The exponential-supermartingale maximal inequality gives

```text
P(sup M>=a, <M>_T<=v) <= exp(-a^2/(2v))
```

for a continuous local martingale `M`. Apply it to the angular martingale and
to its negative, then use a union bound. A closed relative path with
`|W_ij|>=k` has terminal angular displacement at least `2 pi k`, so it is
contained in the corresponding maximum event. Split according to whether
`A_ij(T)>v`.

## T53. Deterministic Gap-Overlap Cap

Suppose that throughout `[0,T]`,

```text
|lambda_i-lambda_j| >= delta,
O_ii <= K,
O_jj <= K.
```

Then

```text
A_ij(T) <= 2KT/(N delta^2).
```

Therefore

```text
P(
  sup_(s<=T) |Theta_ij(s)-Theta_ij(0)| >= 2 pi k,
  gap and overlap caps hold
)
<= 2 exp(-pi^2 k^2 N delta^2/(KT)).
```

For a closed relative path the same upper bound applies to
`P(|W_ij|>=k, caps hold)`.

**Status:** `proved_exact`.

### Proof

Positive semidefiniteness gives

```text
|O_ij| <= sqrt(O_ii O_jj) <= K.
```

Hence

```text
D_ij <= O_ii+O_jj+2|O_ij| <= 4K.
```

Substitution into T51 yields the clock cap. T52 with
`v=2KT/(N delta^2)` proves the probability bound.

## What These Results Do and Do Not Say

The theorems establish an exact mechanism:

```text
large pairwise angular motion requires
    a large overlap-weighted inverse-gap clock.
```

They do not establish that the clock is usually small in stationary Ginibre
OU dynamics. The diagonal overlaps have heavy tails, microscopic gaps are
singular in the clock, and the clock is coupled to the Brownian motion in its
time-change representation.

They also do not imply that zero pairwise winding makes an `n>=3` braid
trivial. Pairwise winding is the pure-braid abelianization and can miss
commutator or Brunnian structure.

Endpoint conditioning requires separate care. Conditioning the matrix path
to close changes the joint law of the angle and clock; one cannot substitute
Yor's independent planar-loop law without proving a reduction.

## New Proof Targets

### C44. Bulk Overlap-Clock Tightness

For a suitably stopped or regularized bulk pair on its microscopic time
scale, the family of overlap clocks `A_ij(T_N)` is tight after a declared
unfolding and normalization.

**Falsifier:** every natural normalization either collapses to zero or has
uncontrolled mass escaping to infinity.

### C45. Rare-Winding Reduction to Clock Tails

After excluding a vanishing exceptional collision neighborhood, the leading
finite-time probability of a completed pair winding is governed by the upper
tail of `A_ij`, rather than by an additional angular large-deviation cost.

**Falsifier:** matched clock distributions retain order-one differences in
pair-winding probabilities.

### C46. Overlap-Spike Localization of Winding

Conditional on a completed bulk pair winding, a nonvanishing fraction of the
clock accumulates during intervals in which both the normalized gap is small
and the relative overlap intensity `D_ij` is anomalously large.

**Falsifier:** winding clocks accumulate diffusely, or gap-only conditioning
fully explains their concentration.

## Literature and Novelty Boundary

The coupled eigenvalue-overlap covariance is in Bourgade-Dubach and in the
coupled SDE work of Esaki-Katori-Yabuoku. The angular Ito calculation,
Dambis-Dubins-Schwarz representation, and exponential martingale bound are
standard stochastic calculus.

A targeted search did not locate this exact overlap-weighted winding
corollary stated for Ginibre eigenvalue pairs. That is not a novelty proof.
T51-T53 should be described as elementary exact deductions from standard
results until a specialist review establishes otherwise.

## Follow-Up: Full Discriminant Corollary

`DISCRIMINANT_ANGULAR_CLOCK_NOVELTY_AUDIT.md` performs a stricter follow-up
review. It records that Yabuoku's reciprocal-Vandermonde local martingale,
overlap-dependent quadratic variations, and Brownian time change are a close
published predecessor. The follow-up therefore retains only the circular
discriminant-angle formula and braid exponent-sum tail as an apparently
unrecorded synthesis pending specialist review.
