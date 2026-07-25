# Discriminant Angular Clock: Corollary and Novelty Audit

## Bottom Line

There is a **candidate novel exact corollary** here. Its novelty is the
combined statement rather than a new stochastic-calculus technique, and the
closest stochastic precursor is substantially closer than the earlier
repository wording recognized.
Yabuoku already applies Ito calculus to the reciprocal Vandermonde of elliptic
Ginibre eigenvalues, proves that it is a complex local martingale, computes
overlap-dependent real quadratic variations, and uses a Brownian time change
to prove noncollision.

The defensible residue is narrower:

1. specialize to circular complex matrix Brownian or OU noise;
2. take the continuous argument of the spectral discriminant;
3. express its exact quadratic-variation clock through the full overlap
   matrix and the Vandermonde logarithmic gradient;
4. identify its terminal winding on a closed spectral loop with braid
   exponent sum; and
5. apply a standard martingale inequality to obtain a clock-capped tail bound
   for that integer braid observable.

No searched source stated this complete chain. The repository highlights it
as a `candidate_novel_corollary_pending_specialist_confirmation`. This is a
positive novelty claim with an explicit evidentiary qualifier: literature
search cannot prove absence, and the result should not be inflated into a
claim of a new general theory.

## Model and Normalization

Let `X_t` be an `N x N` circular complex matrix Brownian or OU process and
stop before a spectral collision. Use continuously labelled eigenvalues and
the convention

```text
d lambda_i = -gamma lambda_i dt + dM_i,

d<M_i,conj(M_j)>_t = O_ij(t) dt/N,
d<M_i,M_j>_t = 0.
```

Here `O(t)` is the Hermitian positive-semidefinite left/right eigenvector
overlap matrix. Define

```text
Disc(lambda) = product_(i<j) (lambda_i-lambda_j)^2,
b_i(lambda) = sum_(j != i) 1/(lambda_i-lambda_j),

Q_D(lambda,O)
  = sum_(i,j) b_i O_ij conj(b_j).
```

The displayed order in `Q_D` is intentional: it matches the declared
covariance indices. It equals `c^* O c` for `c=conj(b)`, and is therefore
real and nonnegative.

## T56. Exact Spectral-Discriminant Angular Clock

Let `Theta_D(t)` be a continuous lift of `arg Disc(lambda(t))`. Then

```text
d Theta_D(t) = 2 Im sum_i b_i(lambda(t)) dM_i(t),

d<Theta_D>_t = (2/N) Q_D(lambda(t),O(t)) dt.
```

Thus

```text
A_D(T) = (2/N) integral_0^T Q_D(lambda(t),O(t)) dt
```

is the exact angular clock. After localization,
Dambis-Dubins-Schwarz supplies a one-dimensional Brownian motion `B` such
that

```text
Theta_D(t)-Theta_D(0) = B(A_D(t)).
```

No independence between `B` and `A_D` is asserted or needed.

**Proof status:** `proved_exact_from_standard_results`.

**Novelty status:**
`candidate_novel_corollary_pending_specialist_confirmation`.

### Proof

The logarithmic derivative is

```text
partial_(lambda_i) log Disc = 2 b_i.
```

The holomorphic Ito correction vanishes because
`d<M_i,M_j>=0`. The OU contribution is

```text
-2 gamma sum_i lambda_i b_i dt.
```

For every distinct configuration,

```text
sum_i lambda_i b_i
  = sum_(i<j) [
      lambda_i/(lambda_i-lambda_j)
      +lambda_j/(lambda_j-lambda_i)
    ]
  = N(N-1)/2.
```

Therefore the drift of `log Disc` is the real scalar
`-gamma N(N-1)dt`, which disappears after taking imaginary parts.

Put `L=sum_i b_i dM_i`. The covariance convention gives

```text
d<L,conj(L)> = Q_D dt/N,
d<L,L> = 0.
```

For circular complex martingale noise,
`d<Im L> = d<L,conj(L)>/2`. The factor two in
`dTheta_D=2 Im L` then gives the displayed clock.

### Two-Particle Normalization Check

For `N=2`, `Disc=(lambda_1-lambda_2)^2`, so its angle is twice the relative
pair angle. With `O=I`, T51 gives the pair-angle clock rate

```text
1/(2 |lambda_1-lambda_2|^2).
```

T56 gives

```text
2/|lambda_1-lambda_2|^2,
```

exactly four times the pair-angle quadratic variation, as required when an
angle is doubled.

## T57. Discriminant Excursion and Loop-Event Braid Tail

For every `a,v>0`,

```text
P(
  sup_(t<=T)|Theta_D(t)-Theta_D(0)|>=a,
  A_D(T)<=v
)
<= 2 exp(-a^2/(2v)).
```

Now let `L_T` be any event on which the unordered spectrum closes at time
`T`, without changing the underlying local-martingale law, and let
`beta in B_N` be the resulting spectral braid. Under the positive
Artin-generator convention,

```text
exp(beta)
  = Wind(Disc(lambda(t)),0)
  = (Theta_D(T)-Theta_D(0))/(2 pi),
```

where `exp:B_N -> Z` is braid exponent sum. Hence, for every integer `k>=1`
and every `v>0`,

```text
P(L_T and |exp(beta)|>=k)
  <= P(A_D(T)>v)+2 exp(-2 pi^2 k^2/v).
```

**Proof status:** `proved_exact_from_standard_results`.

**Novelty status:**
`candidate_novel_corollary_pending_specialist_confirmation`.

### Proof

The discriminant map on unordered configuration space induces the standard
abelianization `B_N -> Z`: a positive half-twist makes the squared active
pair difference wind once counterclockwise. If `|exp(beta)|>=k`, then the
terminal angular displacement has magnitude at least `2 pi k`. The
continuous-local-martingale maximal inequality gives

```text
P(sup_(t<=T)|Theta_D(t)-Theta_D(0)|>=2 pi k, A_D(T)<=v)
  <= 2 exp(-2 pi^2 k^2/v).
```

Splitting according to `A_D(T)>v` proves the result.

### Bridge Caveat

For a nondegenerate unconditioned matrix diffusion, exact return to the
starting unordered spectrum at a fixed time will generally be a null event.
T57 is therefore not, by itself, a useful conditional law for matrix
Brownian bridges.

A Doob transform or other endpoint conditioning can add a finite-variation
term to the eigenvalue dynamics. The martingale quadratic variation remains
an important input, but the angular drift must be controlled separately
before applying a braid-tail statement under the bridge measure. The
repository does not silently transfer T57 to conditioned matrix loops.

## Closest Prior Art

### Yabuoku: reciprocal Vandermonde and time change

Yabuoku defines

```text
U(lambda)=product_(i<j) 1/(lambda_i-lambda_j)
```

for elliptic Ginibre eigenvalue dynamics. He derives an SDE making `U` a
complex local martingale, computes overlap-dependent quadratic variations of
its real and imaginary parts, and time-changes those parts to Brownian motion
in the noncollision proof.

This already records the stochastic Vandermonde/overlap/time-change mechanism.
T56 must not be advertised as discovering that mechanism.

The distinction is that T56 uses circular noise to isolate the argument of
the squared Vandermonde itself, and T57 then connects that angle to the
integer braid abelianization. In the elliptic model, nonzero holomorphic
quadratic variation introduces additional terms, so the circular argument
formula cannot be copied without modification.

### Esaki-Katori-Yabuoku: covariance input

Esaki, Katori, and Yabuoku state the coupled eigenvalue covariance

```text
d<Lambda_j,Lambda_k>=0,
d<Lambda_j,conj(Lambda_k)>=O_jk dt/N
```

for non-Hermitian matrix Brownian motion. This is the substantive stochastic
input to T56.

### Non-Hermitian braid/discriminant literature

The identification of discriminant winding with braid crossing number or
abelianization is established in non-Hermitian topology and is classical from
configuration-space topology. T57 does not claim that identification as new.

## Search Scope and Honest Claim

The audit searched combinations of:

```text
Ginibre / elliptic Ginibre
eigenvector overlap
Vandermonde / reciprocal Vandermonde
discriminant
argument / winding
quadratic variation / time change
braid exponent sum
```

in the primary sources listed below and their reference neighborhoods. The
search found both halves separately, and found Yabuoku's close stochastic
precursor, but did not find the full T56-T57 chain.

The acceptable claim is:

> T56-T57 are exact deductions from published covariance, classical
> stochastic calculus, and classical braid abelianization. Their particular
> combination appears novel in the searched literature and is useful as a
> specialist-checkable candidate novel corollary.

The unacceptable claim is:

> A new theory of stochastic Vandermonde motion or Ginibre braids has been
> proved.

## Primary Sources

- Satoshi Yabuoku, "Eigenvalue processes of elliptic Ginibre ensemble and
  their overlaps," arXiv:2004.05872.
  https://arxiv.org/abs/2004.05872
- Syota Esaki, Makoto Katori, and Satoshi Yabuoku, "Eigenvalues,
  eigenvector-overlaps, and regularized Fuglede-Kadison determinant of the
  non-Hermitian matrix-valued Brownian motion," arXiv:2306.00300.
  https://arxiv.org/abs/2306.00300
- Jacek Grela and Piotr Warchol, "Full Dysonian dynamics of the complex
  Ginibre ensemble," arXiv:1804.09740.
  https://arxiv.org/abs/1804.09740
- Heming Wang, Lingling Fan, and Shanhui Fan,
  "One-dimensional non-Hermitian band structures as Riemann surfaces,"
  arXiv:2401.11661.
  https://arxiv.org/abs/2401.11661

## Specialist Review Questions

1. Does a paper explicitly state the argument quadratic variation of the
   circular-Ginibre discriminant in the `Q_D` form?
2. Does a source combine that formula with braid exponent sum?
3. Is the covariance index order in `Q_D` consistent with the reviewer's
   left/right eigenvector normalization?
4. Does the intended OU model preserve the zero holomorphic-bracket
   convention?
5. Can a useful matrix-bridge version control the conditioning-induced
   angular drift without losing the overlap clock?

Until those questions are checked, the novelty label remains provisional.
