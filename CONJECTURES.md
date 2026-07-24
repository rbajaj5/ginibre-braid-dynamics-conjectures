# Theorems and Conjectures

## T0. Spectral Loop Defines a Braid

Let `A : [0,T] -> Mat_n(C)` be continuous, satisfy `A(0)=A(T)`, and have simple
spectrum for every time. The unordered eigenvalue configuration defines a loop
in `UConf_n(C)`. Since

```text
pi_1(UConf_n(C)) = B_n,
```

the spectral loop determines a braid up to homotopy through simple-spectrum
matrix loops.

**Status:** `standard_theorem`.

**Scope warning:** An open or approximately closed path needs an explicit
closure convention and does not automatically define the same object.

## T1. Discriminant Winding Equals Braid Abelianization

For the loop in T0, define

```text
Disc(A(t)) = product_{i<j} (lambda_i(t) - lambda_j(t))^2.
```

Then

```text
wind_0 Disc(A(t)) = exp_sum(beta),
```

where `beta` is the spectral braid and `exp_sum : B_n -> Z` sends every Artin
generator to `1`.

**Status:** `proved_exact`, as a standard consequence of the configuration
space description. A direct proof is included in `proofs/README.md`.

**Limitation:** This integer is only the abelianization of the braid. Distinct
braids and distinct closures can share it.

## T2. Conjugation Symmetry of an Isotropic Matrix Law

Suppose a random simple-spectrum matrix loop has the same law after entrywise
complex conjugation, and the braid extraction convention is equivariant under
reflection across the real axis. Then its braid law is mirror-symmetric:

```text
P(beta) = P(mirror(beta)).
```

Every integrable mirror-antisymmetric observable, including exponent sum, has
mean zero.

**Status:** `proved_exact` under the stated assumptions.

**Scope warning:** A deterministic drive, asymmetric conditioning event, or
projection-dependent reliability filter can break the assumptions.

## T3. Level-Two Pair-Log Signature Detects Packet Order

Let `P = sigma_1^2` and `Q = sigma_2^2` be canonical pure B3 packets, and let
`S_1,S_2` denote the first two Chen-signature levels of the normalized pair-log
forms `dlog(z_i-z_j)/(2 pi i)`.

Then

```text
S_1(PQ) = S_1(QP)
S_2(PQ) - S_2(QP) = e_12 tensor e_23 - e_23 tensor e_12 != 0.
```

**Status:** `proved_exact` for these canonical paths by Chen concatenation. A
numerical regression gives level-two Euclidean distance `sqrt(2)`.

**Limitation:** The unquotiented truncated tensor signature is a path-level
observable. This proposition does not assert that it is a complete braid or
knot invariant.

## T4. The Modular Shadow of B3

Define

```text
rho_-1(sigma_1) = [[1, 1], [0, 1]]
rho_-1(sigma_2) = [[1, 0], [-1, 1]].
```

These matrices lie in `SL(2,Z)` and satisfy the braid relation. Moreover,

```text
rho_-1((sigma_1 sigma_2)^3) = -I.
```

Projectivizing gives the classical quotient

```text
B3 / center(B3) is isomorphic to PSL(2,Z).
```

**Status:** `standard_theorem`, with the defining matrix identities proved
directly in `proofs/README.md`.

## T5. Closed Three-Braid Determinant Is a Modular Trace

Let `beta` be a B3 word whose standard closure is a knot `K`. Then

```text
det(K) = |Delta_K(-1)|
       = |det(I - rho_-1(beta))|
       = |2 - trace(rho_-1(beta))|.
```

The first equality is the definition of knot determinant, the second is the
classical reduced Burau-Alexander formula at `t=-1`, and the third follows
from `det(M)=1` for `M` in `SL(2,Z)`.

**Status:** `standard_theorem` plus an exact two-line determinant calculation.

**Scope warning:** For a multi-component closure the same matrix expression is
retained only as an arithmetic shadow; it is not labelled a knot determinant.

## T6. Parity of the Three-Braid Knot Determinant

If the closure of a B3 word is a knot, then

```text
|2 - trace(rho_-1(beta))|
```

is odd. Modulo two, the Burau generators realize the adjacent transpositions
inside `SL(2,F_2)`, which is isomorphic to `S3`. A one-component three-braid
closure has a three-cycle permutation, and the corresponding order-three
matrix has trace one in `F_2`.

**Status:** `proved_exact`; it is also a special case of the classical fact
that every knot determinant is odd.

## T7. Trace Recurrence for Repeated Braid Packets

For `M = rho_-1(beta)` with trace `r`, put `u_n = trace(M^n)`. Then

```text
u_0 = 2
u_1 = r
u_(n+1) = r u_n - u_(n-1).
```

This is Cayley-Hamilton for a determinant-one matrix. Whenever the closure of
`beta^n` is a knot, its determinant is `|2-u_n|`. For `|r|>2`, the associated
eigenvalues are reciprocal real quadratic units.

**Status:** `proved_exact`.

## T8. Two-Bridge Arithmetic Does Not Identify All Prime Knots

For a nontrivial two-bridge knot `K(p,q)`, the double branched cover is the
lens space `L(p,q)`. Consequently,

```text
det(K(p,q)) = |H_1(L(p,q); Z)| = p.
```

Schubert's theorem says every nontrivial two-bridge knot is prime. However,
prime knot and prime integer determinant are different notions: determinant
is multiplicative under connected sum, and nontrivial determinant-one knots
exist. Thus a composite knot can have prime determinant.

**Status:** `standard_theorem`.

**Scope warning:** A prime value of `|2-trace(rho_-1(beta))|` is an arithmetic
feature, not a primality certificate for the closed knot.

## C1. Overlap-Conditioned Local Crossing Law

For stationary complex or elliptic Ginibre matrix OU dynamics, local projected
crossing intensity and tracking ambiguity are not determined by eigenvalue gaps
alone. Conditioning additionally on diagonal and off-diagonal left/right
eigenvector overlaps materially changes their conditional law.

**Proposed route:** Combine the known overlap-controlled covariance of
eigenvalue increments with a Kac-Rice or small-time crossing calculation.

**Empirical test:** Compare held-out crossing-rate prediction from gap-only and
gap-plus-overlap models after fixing matrix size, bulk location, and time step.

**Falsifier:** Overlap variables add no reproducible information once local
gaps and discretization are controlled.

## C2. Weak-Non-Hermiticity Braid Crossover

In elliptic Ginibre dynamics, there is a nontrivial scaling window approaching
the Hermitian limit in which rescaled local braid-event statistics converge to
a crossover law rather than collapsing immediately to zero.

**Proposed route:** Couple known weak-non-Hermiticity eigenvalue and overlap
scales to a projected crossing observable.

**Falsifier:** Every predeclared scaling yields either the planar Ginibre limit
or a degenerate no-braid limit with no intermediate regime.

## C3. Local B3 Universality After Gap and Overlap Normalization

For bulk triples from non-Hermitian random matrices with matched first moments
and suitable tails, local B3 grammar statistics converge after microscopic gap
unfolding, overlap normalization, and event-clock matching.

Candidate observables include reliable crossing rate, pair-switch rate,
same-generator dwell distribution, signed motif counts, and braid
abelianization.

**Scope:** This is stronger than ordinary static eigenvalue universality because
it concerns a path-dependent, braid-valued observable.

**Falsifier:** Entry-distribution effects survive held-out matching and remain
bounded away from zero as matrix size increases.

## C4. Matrix Ginibre and Ginibre-Particle Braid Laws Differ

Finite-dimensional matrix Ginibre dynamics and Ginibre interacting Brownian
motion need not induce the same local braid process, even when their one-time
point statistics are locally matched.

The expected obstruction is the matrix process's eigenvector-overlap coupling,
which is absent from a point-only state description.

**Falsifier:** After canonical scaling and endpoint conditioning, all tested
finite-dimensional braid marginals converge to the same law.

## C5. Two Spectral-Pocket Basins

The empirically observed moderate-isolation motif basin and high-isolation
long-word basin persist on held-out random-matrix backgrounds:

- moderate isolation favors selected same-generator dwell motifs;
- high isolation favors reliable reduced length 8-16 support;
- driver family controls whether either opportunity is realized.

**Status:** `empirically_supported`.

**Falsifier:** The distinction disappears under preregistered filters or is
fully explained by reduced word length.

## C6. Source Dependence Beyond Reduced Length

Ginibre/eigenvalue-generated and direct-random B3 corpora remain distinguishable
after jointly matching reduced length, exponent sum, generator balance, sign
balance, and local crossing opportunity.

The expected residual is stronger B2 packetization and weaker free
interleaving in spectral paths.

**Status:** `empirically_supported`.

**Falsifier:** A held-out matched analysis eliminates source predictability and
closure-spectrum differences.

## C7. Integrated Nonnormality Predicts Braid Complexity

For reliable local triples, a path-integrated overlap or eigenvalue-condition
measure predicts braid complexity beyond minimum pair distance and elapsed
time.

Candidate responses are reduced word length, both-generator activity,
pair-switch rate, and signed motif diversity.

**Falsifier:** The effect vanishes after gap, time, reliability, and driver
conditioning.

## C8. Structured Link Reservoir

Multi-component spectral braid closures contain non-split or otherwise
nontrivial link structure not explained by component count and pairwise linking
number alone.

**Status:** `open`; direct link identification remains a tooling constraint.

**Falsifier:** Strong link invariants show that the apparent reservoir is
dominated by split or elementary links.

## C9. Overlap-Twisted Holonomy Generator

For finite-N Ginibre matrix Brownian motion stopped away from the discriminant,
moments of a finite-dimensional KZ holonomy representation satisfy a covariant
backward equation for the coupled eigenvalue-overlap generator. A gap-only
generator gives incorrect second-level holonomy covariance.

**Falsifier:** Overlaps add no held-out information after local gaps, bulk
position, and time discretization are controlled.

## C10. Bridge Deck Law Is Not a Word-IID Law

For endpoint-conditioned local Ginibre triples, the induced B3 law is a
deck-transformation heat-kernel law and cannot be reproduced by an IID Artin
letter model after matching reduced length and exponent sum.

**Falsifier:** Representation characters and pair-log signature discrepancies
vanish under preregistered matching.

## C11. Degree-Two Holonomy Predicts Interleaving

Conditioned on reduced length and first-level pair winding, degree-two
pair-log/KZ features predict pair-switch rate, interleaving, and selected
signed motifs in held-out local B3 paths.

**Falsifier:** Degree-two features add no predictive information over
first-level winding, gaps, and length.

## C12. Discriminant-Stratum Packetization

In a small-noise or short-time regime, local spectral braids decompose into
ordered packets associated with near-visits to simple discriminant strata.
Overlap-weighted spectral sensitivity controls packet rate, while degree-two
holonomy controls packet order.

**Falsifier:** Packets are unstable under time refinement or unrelated to
discriminant distance and overlaps.

## C13. Local-Dependence CLT for Additive Holonomy Shadows

Under a stationary mixing regime, Pardon-style block decomposition can support
limit theorems for additive or logarithmic holonomy coordinates. It does not
directly imply a central limit theorem for full braids, closure knot types, or
minimal word length.

**Falsifier:** Dependence remains long-range at every proposed block scale, or
no controlled additive decomposition exists.

## C14. Modular-Trace Law Separates Local Driver Ensembles

After matching reliable B3 words by reduced length, exponent sum, and closure
component count, the distribution of

```text
trace(rho_-1(beta))
```

still differs between matrix Ginibre, locally perturbed GOE/GUE, and direct
random-word sources.

**Proposed route:** Treat modular trace and its reductions modulo small primes
as preregistered arithmetic observables, then compare held-out source laws.

**Falsifier:** All trace and congruence discrepancies vanish after the declared
matching.

## C15. Arithmetic Bias Within Validated Prime-Knot Closures

Among independently validated prime-knot closures, Ginibre-derived B3 sources
show a non-null distribution of odd determinant shadows and modular conjugacy
classes after matching reduced length and exponent sum.

**Scope:** Prime-knot status must come from topology validation, not from a
prime determinant or a modular trace value.

**Falsifier:** The arithmetic distribution agrees with the matched word-null
model, or any apparent effect is explained by length and component filtering.

## Continuous-Object Note

The braid group is discrete. The relevant infinitesimal object is the generator
of a diffusion on configuration or augmented eigenpair space. The
Drinfeld-Kohno infinitesimal braid Lie algebra and KZ/Chen holonomy provide
representation-valued continuous observables. See
`CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md`.
