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

## T9. Exact Reduction of an Invariant Three-Dimensional Spectral Block

Let `H` be Hermitian, let `V` contain three orthonormal eigenvectors of `H`,
and let `Lambda_3` be their eigenvalue matrix. For any complex `3 x 3` path
`C(t)`,

```text
A(t) = H + epsilon V C(t) V*
```

is unitarily similar to

```text
(Lambda_3 + epsilon C(t)) direct_sum Lambda_out.
```

The active eigenvalues are therefore exactly those of the `3 x 3` block, and
the outside eigenvalues remain fixed.

**Status:** `proved_exact` by a change to the eigenvector basis.

**Scope warning:** A loss of geometric isolation from a fixed outside
eigenvalue is not dynamical block mixing. The latter requires an off-block
coupling.

## T10. Pure-Braid Pair Winding Is an Additive Integer Vector

For a pure B3 word, let `c_ij` be the signed number of crossings between the
fixed initial strand labels `i` and `j`. Then each `c_ij` is even and

```text
ell(beta) = (c_01/2, c_02/2, c_12/2) in Z^3
```

is the vector of pairwise winding numbers. For pure braids,

```text
ell(alpha beta) = ell(alpha) + ell(beta)
exp_sum(beta) = 2 sum_{i<j} ell_ij(beta).
```

Mirror and inverse negate the vector.

**Status:** `standard_theorem` with the signed-word derivation included in
`BLOCK_PAIR_WINDING_THEOREMS.md` and checked exhaustively on bounded words.

## T11. Pair Winding Does Not Detect Packet Order

For `P=sigma_1^2` and `Q=sigma_2^2`,

```text
ell(PQ) = ell(QP) = (1,0,1),
```

but

```text
rho_-1(PQ) = [[-3,2],[-2,1]]
rho_-1(QP) = [[1,2],[-2,-3]].
```

The matrices differ, so the braids differ. Even the full three-coordinate
pair-winding vector is therefore order blind.

**Status:** `proved_exact`.

## T12. A Gap-Normalized Trivial-Braid Region

Let `Lambda_3=diag(lambda_1,lambda_2,lambda_3)` have minimum pair gap `g_min`.
Let `C(0)=C(T)=0`, and set

```text
r = epsilon sup_t ||C(t)||_2.
```

If `2r < g_min`, the eigenvalue loop of `Lambda_3+epsilon C(t)` is
null-homotopic in ordered configuration space. Its braid is the identity. In
particular, every labelled pair winding and every finite-quotient shadow
vanishes.

**Status:** `proved_exact` from Bauer-Fike, disjoint spectral clusters, and a
null-homotopy inside the product of the three disjoint spectral disks.

**Scope warning:** The reverse implication is false in general. Crossing the
amplitude threshold permits a nontrivial braid but does not force one.

## T13. Weak Off-Block Coupling Produces a Resolvent Self-Energy

For

```text
A_delta(t) =
  [[Lambda_3+epsilon C(t), delta B(t)],
   [delta D(t),            H_out   ]],
```

and `z` outside the spectrum of `H_out`,

```text
det(zI-A_delta)
  = det(zI-H_out)
    det(zI_3-Lambda_3-epsilon C(t)
        -delta^2 B(t)(zI-H_out)^(-1)D(t)).
```

**Status:** `proved_exact` by the Schur-complement determinant identity.

**Scope warning:** The identity does not itself determine the stochastic size
or topology induced by the self-energy.

## T14. Finite-Range CLT for Additive Pair-Winding Episodes

Let `(X_k)` be a strictly stationary `m`-dependent sequence of pair-winding
vectors in `Z^3`, with mean `mu` and a finite `2+eta` moment for some
`eta>0`. Then

```text
n^(-1/2) sum_{k=1}^n (X_k-mu)
  converges in law to Normal(0,Sigma),
```

where

```text
Sigma = sum_{h=-m}^m Cov(X_0,X_h).
```

The Gaussian law may be degenerate.

**Status:** `standard_theorem`, obtained from the central limit theorem for
`m`-dependent variables and the Cramer-Wold device.

**Scope warning:** The theorem does not prove that Ginibre-derived episodes are
stationary, finite-range dependent, or even canonically decomposable.

## T15. Burau Reduction Surjects onto `SL(2,F_p)`

For every prime `p`, reduce the `t=-1` Burau generators modulo `p`:

```text
A_p = [[1,1],[0,1]]
B_p = [[1,0],[-1,1]].
```

Their powers supply all upper and lower elementary matrices. Elementary
matrices generate `SL(2,F_p)`, so

```text
rho_p(B3) = SL(2,F_p)
|SL(2,F_p)| = p(p^2-1).
```

**Status:** `proved_exact` from elementary generation. The repository
enumerates the complete image for small primes as a convention check.

## T16. The Lazy IID Quotient Walk Converges to Uniform

On `SL(2,F_p)`, let each step independently right-multiply by one of

```text
I, A_p, A_p^-1, B_p, B_p^-1
```

with equal probability. The resulting finite Markov chain is irreducible by
T15, aperiodic because of the identity step, and doubly stochastic. Its unique
stationary law is uniform, and every initial law converges to it.

**Status:** `proved_exact` from elementary finite Markov-chain theory.

## T17. The IID Burau Quotient Baseline Mixes Rapidly

The fixed integer generators `A` and `B` generate the non-elementary group
`SL(2,Z)`. The Bourgain-Gamburd expansion theorem therefore gives a spectral
gap bounded away from zero for their congruence Cayley graphs
`SL(2,F_p)` as `p` varies. Laziness preserves a constant-factor gap.
Consequently, the total-variation mixing time of the lazy IID baseline is

```text
O(log |SL(2,F_p)| + log(1/delta))
  = O(log p + log(1/delta)).
```

**Status:** `standard_theorem`.

**Scope warning:** This theorem concerns IID Artin letters. It does not give a
spectral gap for dependent letters extracted from a Ginibre path.

## T18. Deterministic Braid Projections Cannot Create Min-Entropy

For a discrete random braid `Beta` and deterministic projection `f`,

```text
H_infinity(f(Beta)) <= H_infinity(Beta).
```

Indeed, the most likely output fiber has probability at least that of the most
likely input braid. Finite quotients can regularize, compress, and expose
mixing, but cannot manufacture entropy absent from the source.

**Status:** `proved_exact` by the data-processing inequality for min-entropy.

## T19. Small-Amplitude Drivers Force an Identity Atom

For a random closed local driver satisfying T12's hypotheses, define

```text
kappa = 2 epsilon sup_t ||C(t)||_2 / g_min.
```

Then for the braid `Beta` and every homomorphism `rho` into a finite group,

```text
P(Beta = identity) >= P(kappa < 1)
P(rho(Beta) = identity) >= P(kappa < 1).
```

**Status:** `proved_exact` as a probabilistic corollary of T12.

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

**Physical benchmark:** Belopolski et al. observe a Weyl-loop link in the
Brillouin three-torus with geometric pair-linking vector `(2,2,2)`. The exact
audit in `results/weyl_loop_linking_shadow/` shows that this vector is
compatible with the pairwise shadow of `T(3,6)` but does not determine a
three-braid. The material's essential `T^3` embedding requires additional
homology and convention data before comparison with ordinary braid closures.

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

Under a stationary mixing regime with a controlled block decomposition,
additive or logarithmic holonomy coordinates may satisfy a central limit
theorem. This does not directly imply a limit theorem for full braids, closure
knot types, or minimal word length.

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

## C16. Gap-Normalized Pair-Winding Onset

For a fixed closed local-driver family, the onset and low-order moments of
active pair winding are organized by

```text
kappa = 2 epsilon sup_t ||C(t)||_2 / g_min.
```

T12 proves exact zero support for `kappa<1`. The conjectural part is that, after
matching driver duration and regularity, winding laws from different local gap
scales exhibit a nondegenerate collapse for `kappa>1`.

**Falsifier:** Above the exact threshold, matched `kappa` values retain
order-one dependence on the unscaled local gap.

## C17. Exact-Block and Weak-Coupling Pocket Regimes Differ

In the exact invariant-subspace model of T9, outside eigenvalues affect only
the geometric isolation filter. Under a nonzero off-block coupling, the
resolvent self-energy in T13 changes the active winding law. Moderate-isolation
motif pockets and high-isolation long-word pockets therefore need not survive
with the same frequencies after weak coupling is introduced.

**Falsifier:** After matching the active `3 x 3` path and local gaps, varying
the declared off-block coupling has no reproducible effect before reliability
fails.

## C18. Spectral-Edge Suppression of Pair Winding

After local gap unfolding and driver-clock matching, selected triples near the
boundary of a finite Ginibre spectrum have a lower clean pair-winding rate than
bulk triples. The proposed mechanism is anisotropic spectral geometry together
with stronger sensitivity to the outside resolvent, not a universal statement
about every ensemble called a hard-edge ensemble.

**Falsifier:** Edge and bulk pair-winding laws agree after the declared
normalization, or the direction of the effect is not stable with matrix size.

## C19. Resolvent-Clock Collapse for Weakly Coupled Blocks

For small off-block coupling, an integrated self-energy scale such as

```text
R_T = integral_0^T ||B(t)(z(t)I-H_out)^(-1)D(t)|| dt
```

acts as a more effective event clock for pair winding and isolation loss than
elapsed time alone.

**Falsifier:** Conditioning on `R_T` adds no information beyond active gaps,
driver amplitude, and elapsed time.

## C20. Ginibre Episode Reduction Beyond Finite-Range Dependence

Local Ginibre pair winding admits a stationary closed-episode decomposition
whose dependence is weak enough for an additive-functional CLT. Under that
decomposition, centered cumulative pair winding has the covariance predicted
by its convergent lag-covariance series.

T14 settles the abstract finite-range-dependent case. The conjectural work is
to construct episodes from the matrix process, control their singular
near-discriminant behavior, and prove sufficient mixing or approximation by an
`m`-dependent sequence.

**Scope:** No CLT is claimed for full braid words, knot names, or minimal word
length.

**Falsifier:** No stable closed-episode decomposition exists, dependence is not
summable under any declared event clock, or normalized pair-winding sums have a
non-Gaussian limit despite the proposed moment and mixing bounds.

## C21. Overlap-Graph Locality Controls Winding Covariance

For overlapping local spectral triples, long-run covariance of pair-winding
increments is organized by the graph of shared eigenvalue labels and
eigenvector-overlap strength. Disjoint, spectrally separated triples become
asymptotically weakly dependent after event-clock normalization.

**Falsifier:** Disjoint triples retain order-one covariance after separation,
gap, overlap, and common-driver effects are controlled.

## C22. Closed-Driver Winding Universality After Clock Matching

Brownian bridges, OU bridges, and smooth closed Gaussian drivers with matched
quadratic variation, endpoint closure, and gap-normalized event clock have the
same limiting first-level pair-winding law, while their higher-order braid or
holonomy laws can remain different.

**Falsifier:** First-level winding discrepancies remain bounded away from zero
under the declared matching and scaling limit.

## C23. Bulk Ginibre Quotient Equidistribution

Let `mu_(N,p)` be the one-episode law on `SL(2,F_p)` obtained from independent,
closed, bulk-scaled Ginibre spectral episodes. For every fixed prime in a
predeclared range, the support of `mu_(N,p)` generates the full group and the
lazy convolution operator has a spectral gap bounded below as `N` grows.

**Why useful:** This is the minimum mathematical requirement for using
cumulative quotient states as approximately uniform finite outputs.

**Falsifier:** The source remains trapped in a proper subgroup or coset, or the
second singular value tends to one after event-clock matching.

## C24. Abelian Mixing Can Hide Nonabelian Source Dependence

There are matched regimes in which exponent sum modulo `m`, permutation, and
pair winding modulo `m` are close to their reference laws while nontrivial
characters of `rho_p(Beta)` still distinguish Ginibre, bridge, and IID-word
sources.

**Why useful:** It tests whether the nonabelian projection contributes
information beyond familiar winding-number diagnostics.

**Falsifier:** Every nonabelian character discrepancy vanishes whenever the
declared abelian projections and word length are matched.

## C25. Spectral-Edge Quotient Entropy Deficit

After matching local gaps, episode duration, and reliable event count, triples
near the boundary of a finite Ginibre spectrum have lower conditional
min-entropy in `rho_p(Beta)` and a larger identity atom than bulk triples.

**Falsifier:** Edge and bulk quotient laws agree under the declared matching,
or the proposed deficit is not stable with matrix size.

## C26. Eigenvector Overlaps Predict Quotient Entropy Loss

Conditioning on integrated left/right eigenvector overlaps improves prediction
of the next quotient increment beyond gaps, position, and prior quotient
state. Large overlap episodes have lower conditional min-entropy because a
small set of crossing packets becomes more predictable.

**Falsifier:** Overlap variables add no held-out predictive information and do
not change conditional quotient entropy after the declared controls.

## C27. Endpoint Bridges Produce Identity or Central Bias

Closed Brownian and OU bridge drivers place excess probability on the identity
or center-visible states `+I` and `-I` in `SL(2,F_p)` relative to free drivers
matched by reliable event count and reduced length.

**Falsifier:** The central-state excess disappears after the declared matching
or reverses inconsistently across primes.

## C28. Threshold-Corrected Identity Mass Collapses Across Gap Scales

After subtracting the exact lower-bound contribution `P(kappa<1)` from T19,
the residual identity probability is primarily a function of a
gap-normalized event clock rather than the unscaled minimum gap.

**Falsifier:** Residual identity mass retains order-one dependence on the
unscaled gap under matched driver and event-clock conditions.

## C29. Weak Coupling Has an Interior Quotient-Entropy Optimum

In the weakly coupled block model of T13, increasing off-block coupling first
increases nonabelian quotient entropy by diversifying packet order, then
decreases usable entropy as intrusion and tracking ambiguity dominate. The
best reliable regime occurs at a nonzero intermediate coupling.

**Falsifier:** Quotient entropy is monotone in coupling or every apparent
interior optimum disappears after reliability conditioning.

## C30. Twisted-Generator Gap Controls Quotient Mixing

Augment the collision-free eigenvalue diffusion by the finite monodromy state
`rho_p(Beta_t)`. Decay of each nontrivial finite-group character is governed by
the bottom spectral gap of the corresponding `rho_p`-twisted diffusion
generator on a configuration-space fundamental domain.

**Why useful:** This is the direct bridge between the infinitesimal generator
of the continuous process and the mixing rate of the projected random output.

**Falsifier:** Character decay rates disagree with every consistently defined
twisted-generator spectral gap after discretization and boundary conventions
are controlled.

## C31. Multi-Prime Outputs Require Joint Equidistribution

For distinct primes `p_1,...,p_r`, the joint reduction of one cumulative braid
approaches the uniform law on

```text
SL(2,F_(p_1)) x ... x SL(2,F_(p_r))
```

under a common event clock. Marginal uniformity alone is insufficient.

**Why useful:** This determines whether residues from several primes may be
concatenated without silently double-counting shared randomness.

**Falsifier:** Persistent cross-prime character correlations remain after each
marginal has mixed.

## Controlled-Braid Realization Layer

This layer reverses the earlier observational question. Instead of asking
which braid a stochastic path happened to produce, it asks how to synthesize
and robustly track a prescribed braid task.

## T20. Every Artin Word Has an Explicit Collision-Free Realization

Every finite signed Artin word has a piecewise-smooth collision-free point
path obtained by concatenating local semicircle exchanges. A pure word returns
every labelled point to its initial position. A general word returns the
unordered configuration while realizing its induced permutation.

**Status:** `proved_exact`.

## T21. Modular Burau Targets Are Finitely Controllable

For every prime `p` and every state in `SL(2,F_p)`, a finite signed B3 word
reaches that state from the identity under the modular Burau action. A
breadth-first search of the finite Cayley graph returns a shortest such word.

**Status:** `proved_exact`, using T15.

## T22. Half-Clearance Tracking Preserves the Full Braid

Let a reference braid path have minimum pair clearance `Delta>0`. Any path
with the same endpoints and uniform per-agent tracking error strictly below
`Delta/2` is homotopic to the reference through collision-free paths and
therefore realizes the same full braid.

**Status:** `proved_exact`.

## T23. A First-Order Bounded-Disturbance Controller Enters the Braid Tube

For `dot x=u+d`, the controller

```text
u=dot r-k(x-r)
```

has tracking error at most `D/k` when `|d|<=D` and the initial error is zero.
Thus `2D/k<Delta` is sufficient for T22. Exact terminal return remains a
separate endpoint-control obligation.

**Status:** `proved_exact`.

## T24. Brownian-Bridge Target Fidelity Has a Clearance Bound

For `n` independent planar Brownian-bridge perturbations of scale `sigma` and
horizon `T` around a reference path of clearance `Delta`, the probability of
retaining the target braid is at least

```text
max(0, 1 - 4n exp(-Delta^2/(4 sigma^2 T))).
```

**Status:** `standard_theorem`; this is a Brownian-bridge supremum estimate
combined with T22.

## T25. Canonical Compiler Energy and Optimal Timing

For first-order point agents with quadratic control energy, a canonical
semicircle exchange of points separated by `d_j` over duration `tau_j` costs

```text
pi^2 d_j^2/(2 tau_j).
```

Under total duration `T`, the optimal primitive schedule is

```text
tau_j = T d_j/(sum_k d_k),
```

and the canonical word energy is

```text
pi^2 (sum_j d_j)^2/(2T).
```

For equal spacing and word length `L`, this becomes `pi^2 L^2/(2T)`.

**Status:** `proved_exact`.

## T26. Shortest Quotient Words Minimize Equal-Spacing Compiler Energy

For a fixed modular Burau target and horizon, every shortest word returned by
T21 minimizes energy among words sent through the equal-spacing canonical
compiler and reaching that target.

**Status:** `proved_exact`; T25 makes energy strictly increasing in word
length.

## T27. Minimum Pinned-Bridge Tube-Exit Action

For absolutely continuous pinned paths with action

```text
I(h)=(1/2) integral_0^T |dot h|^2 dt,
```

the minimum action required to reach radius `r` is `2r^2/T`, attained by a
piecewise-linear midpoint tent path. The T22 half-clearance tube therefore has
exit action `Delta^2/(2T)`.

**Status:** `proved_exact`.

## T28. Small-Noise Brownian-Bridge Tube-Exit Exponent

For any fixed finite number of independent planar Brownian bridges,

```text
lim_(sigma->0) sigma^2 log
  P(max_i sup_t |sigma B_i^bridge(t)| >= r)
= -2r^2/T.
```

At `r=Delta/2`, the exponent is `-Delta^2/(2T)`.

**Status:** `standard_theorem`; Schilder's theorem, contraction to the pinned
bridge, and T27.

## C32. Minimum Control Energy Has Nonabelian Word Geometry

After adding nontrivial geometry or dynamics beyond the equal-spacing
canonical compiler, minimum energy for realizing a B3 target is not determined
by reduced word length or exponent sum alone. Packet order and finite-quotient
state contribute reproducible residual variation.

**Falsifier:** After matching reduced length and endpoints, the optimal cost is
fully determined by an abelian statistic across all tested target classes.

**Baseline:** T25 proves that the unconstrained equal-spacing canonical
compiler is exactly order-blind, so it cannot support this conjecture by
itself.

## C33. Target-Braid Change Has a Path-Component Action

For small bridge noise, the logarithmic probability of leaving the target
braid component is controlled by the minimum Cameron-Martin action needed to
reach its path-space boundary. This action depends on the full reference
geometry and need not be determined by minimum clearance alone.

**Falsifier:** The upper and lower path-space large-deviation variational
bounds remain separated, or observed asymptotic rates disagree with the
minimum boundary action under a fully specified model.

**Baseline:** T27-T28 settle exit from the sufficient half-clearance tube.
Actual braid change may require more action because tube exit need not change
the braid.

## C34. Eigenvector Overlaps Determine Spectral-Braid Control Authority

For controlled nonnormal matrix paths, the actuation needed to steer a local
eigenvalue triple through a target braid depends on left/right eigenvector
overlaps even after local eigenvalue gaps are matched. Large overlaps can
either amplify control authority or reduce robustness through sensitivity.

**Falsifier:** Overlap data add no predictive power for control energy,
tracking error, or intrusion after gaps and actuator norms are matched.

## C35. Local Braid Monitors Can Form a Decentralized Assurance Layer

For a swarm with only local two- and three-agent interactions, finite local
braid-state monitors plus geometric barrier certificates can guarantee a
declared global collision-free braid task under explicit communication and
disturbance assumptions.

**Four-color partial upgrade:** If the monitor-interference graph is
separately certified planar, T102 schedules all monitor updates in at most
four conflict-free rounds. This resolves a conditional execution question,
not the global certificate-composition claim.

**Falsifier:** A compatible collection of locally certified states admits a
global collision or a forbidden global braid despite all declared assumptions.

## Continuous-Object Note

The braid group is discrete. The relevant infinitesimal object is the generator
of a diffusion on configuration or augmented eigenpair space. The
Drinfeld-Kohno infinitesimal braid Lie algebra and KZ/Chen holonomy provide
representation-valued continuous observables. See
`CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md`.

## Nonlinear Moving-Well Layer

This layer follows the nonlinear-measure direction suggested in the 2015 New
Random Topology blog. It uses controlled moving wells and phase-offset
synchronization as a tractable alternative to nonnormal eigenvalue dynamics.

## T29. Exact Co-Moving Nonlinear Reduction

For

```text
dX_i = [dot c_i-grad V(X_i-c_i)]dt + sqrt(2D)dW_i,
```

the error `Y_i=X_i-c_i` obeys the autonomous gradient diffusion

```text
dY_i = -grad V(Y_i)dt + sqrt(2D)dW_i.
```

For `V(y)=a|y|^2/2+b|y|^4/4`, its Gibbs density is proportional to
`exp(-V/D)`.

**Status:** `proved_exact`.

## T30. Quartic-Well Localization

The quartic well is `a`-strongly convex. Its deterministic tracking error
satisfies

```text
|Y(t)| <= exp(-at)|Y(0)|,
```

and in dimension `d`,

```text
E|Y(t)|^2
 <= exp(-2at)|Y(0)|^2
    +(dD/a)(1-exp(-2at)).
```

**Status:** `proved_exact`.

## T31. Rotating Clock Wells Realize the Full Twist

The regular-polygon path

```text
c_j(t)=R exp(i(phi(t)+2 pi j/n))
```

with lifted phase increment `2 pi m` has clearance `2R sin(pi/n)`,
pair winding `m` in every channel, and braid `Delta^(2m)`.

**Status:** `standard_theorem`, with an exact pair-difference proof.

## T32. Splay Synchronization Protects Relative Phase

The complete-graph phase-offset potential has Hessian

```text
K(nI-11^T)
```

at a regular splay state. Global rotation is a zero mode; all relative phase
modes have linear rate `nK`. If every phase error is below `delta<pi/n`, the
point clearance is at least `2R sin(pi/n-delta)`.

**Status:** `proved_exact` locally.

## T33. Minimum Central-Clock Energy

Among rigid radius-`R` rotations with winding `m` over horizon `T`, constant
angular speed minimizes kinetic control energy at

```text
2 pi^2 n R^2 m^2/T.
```

**Status:** `proved_exact`.

## T34. Perfect Synchronization Has a Quotient Bottleneck

A rigid clock remains in the braid-group center. For B3,
`rho_(t=-1)(Delta^2)=-I`; modulo an odd prime the clock reaches at most
`{I,-I}`, and modulo two only `I`.

**Status:** `proved_exact`.

## T35. Moving Wells Are a Universal Controlled Compiler

Choose the T20 collision-free center path for any signed Artin word. In the
noiseless feed-forward nonlinear-well model initialized at the centers, T29
keeps every co-moving error identically zero. Endpoint-pinned tracking error
below half the center clearance preserves the same full braid by T22.

**Status:** `proved_exact`.

This does not imply that an autonomous stationary potential samples every
braid or has high entropy.

## C36. Strong-Confinement Braid Concentration

For a fixed collision-free moving-center braid, the small-noise nonlinear
well process concentrates on the center braid with a rate given by the
quasipotential to the boundary of its path component.

**Falsifier:** A fully specified model has no matching path-space exponent or
the minimum action does not govern observed failure.

## C37. Metastable Phase Slips Produce a Central Random Walk

Rare `+2 pi` and `-2 pi` slips of a periodic global phase, while relative
splay modes remain locked, converge after metastable rescaling to a biased
continuous-time random walk on full-twist count.

**Falsifier:** Slip times retain long-range dependence or relative-mode
failures remain equally likely on the proposed scale.

## C38. Sequential Dwell Wells Generate Noncentral Packet Order

Pair-specific hold-and-release wells can produce endpoint-closed B3 paths with
equal first-level pair winding and unequal level-two pair-log signatures.

**Falsifier:** Every reliable protocol in the declared family remains central
or is determined by an abelian statistic.

## C39. Synchronization Has a Topological Tradeoff

Weak relative coupling loses clearance; very strong splay locking collapses
output toward the central clock subgroup. Reliable noncentral output is
maximized at an intermediate coupling after event count and energy are
matched.

**Falsifier:** Reliable noncentral output is monotone in coupling.

## C40. Symmetry Breaking Unlocks Quotient Support

A small pair-asymmetric perturbation of the splay potential expands B3
finite-quotient support beyond `{I,-I}` before causing a large reliability
loss.

**Falsifier:** Support expands only after clearance or endpoint closure fails.

Full statements and proofs are in `NONLINEAR_MOVING_WELL_BRAIDS.md`.

## Brownian Winding Model Boundary

Cotler's `B_2` note motivates an exact scalar problem, but its integer-order
Bessel coefficients are angular Fourier modes, not winding sectors. The
repository corrects that distinction before treating nonlinear wells.

## T36. Cotler's Integer-Bessel Weights Are an Angular-Mode Skellam Law

For coincident endpoint angles, radii `r0,r1>0`, and duration `T`,

```text
p_mode(m)=exp(-a) I_|m|(a),  a=r0*r1/T.
```

This is symmetric Skellam with equal Poisson parameters `a/2`, but `m` is
the angular Fourier-mode index. Actual winding sectors require Fourier
inversion in Aharonov-Bohm flux. Yor's Brownian-lace winding law has an
inverse-square tail and infinite variance, so it is not Skellam.

**Status:** `correction_from_standard_results`.

## T37. Circle Brownian Bridge Winding Is Discrete Gaussian

For the lift `dTheta=v dt+sqrt(2D)dW`, conditioned to return modulo `2*pi`,

```text
P(N=m) proportional to exp(-(2*pi*m-vT)^2/(4DT)).
```

This is not Yor's point-puncture Brownian-lace law.

**Status:** `standard_theorem`.

## T38. Periodic Nonlinear Drift Uses a Twisted Generator

For `L=D*d2+b(theta)*d`, the return-bridge winding MGF is the ratio of
twisted and untwisted diagonal heat kernels. With `q=s/(2*pi)`,

```text
L_s = D*d2 +(b+2Dq)*d +(Dq^2+bq).
```

**Status:** `standard_theorem` for the deck/heat-kernel identity, with exact
algebra for the displayed generator.

## T39. The Skellam Proxy Does Not Prove Homogeneous Poisson Slips

Matching the angular-mode proxy by symmetric homogeneous Poisson slips at
duration `T` requires rate

```text
lambda(T)=r0*r1/(2*T^2).
```

No single constant rate matches the proxy family at every horizon.

**Status:** `proved_exact`.

The full argument and its consequence for C37 are in
`BROWNIAN_WINDING_SKELLAM_BOUNDARY.md`.

## McShane Probability and Matrix-Model Layer

McShane's identity supplies a conditional probability law on simple geodesics
of a fixed once-punctured torus. Mirzakhani's unfolding makes its
Weil-Petersson-annealed length law explicit.

## T40. Conditional McShane Probability

For a complete finite-area once-punctured torus `X`,

```text
p_X(gamma) = 2/(1+exp(ell_X(gamma)))
```

is a probability mass function on unoriented simple closed geodesics.

**Status:** `standard_theorem` plus normalization.

**Novelty:** `explicitly_known`.

## T41. Weil-Petersson-Annealed McShane Length Law

Sample `X` from normalized Weil-Petersson measure on `M_(1,1)`, then sample
`Gamma` from `p_X`. The selected length `L=ell_X(Gamma)` has density

```text
q(l) = (12/pi^2) l/(1+exp(l)),  l>0.
```

**Status:** `proved_exact_from_standard_results`.

**Novelty:** `immediate_corollary`; this is Mirzakhani's unfolded measure
repackaged as a normalized sampling law.

## T42. Exact McShane Length Transforms

For `s<1`,

```text
E[exp(sL)]
  = (12/pi^2) sum_(n>=1) (-1)^(n-1)/(n-s)^2.
```

For every integer `k>=0`,

```text
E[L^k]
  = (12/pi^2)(1-2^(-k-1)) Gamma(k+2) zeta(k+2).
```

**Status:** `proved_exact_from_standard_results`.

**Novelty:** `elementary_derived_formula`.

## T43. Trace and Markoff Moment Threshold

For `T=2 cosh(L/2)` under the annealed law,

```text
E[T^r] < infinity  iff  0<=r<2,
E[T] = 48/pi^2.
```

The same critical exponent holds under the fixed-surface McShane law. On the
modular torus it therefore holds for the associated Markoff-number coordinate.

**Status:** `proved_exact_from_standard_results`.

**Novelty:** `apparently_unrecorded_elementary_corollary`; no priority claim.

## T44. No Positive Exponential-Mixture Representation

The function `2/(1+exp(l))` is not completely monotone and hence is not the
Laplace transform of a positive finite measure. A naive positive mixture of
pure exponential length penalties cannot reproduce the McShane weight.

**Status:** `proved_exact`.

**Novelty:** `elementary_observation`.

## T45. Generalized McShane Probability Kernel

Dividing Mirzakhani's generalized McShane identity by the distinguished
boundary length defines a probability kernel on adjacent embedded pairs of
pants. Weil-Petersson integration gives the volume recursion; after Laplace
transform, Eynard-Orantin identify it with a Kontsevich matrix-model loop
equation.

**Status:** `standard_theorem` plus probabilistic normalization.

**Novelty:** `explicitly_known_framework`.

## C41. Positive McShane-Kontsevich Coupling Question

Is there a coupling between the positive Weil-Petersson-annealed McShane
pants-selection tree and a specified positive metric-ribbon-graph probability
law such that rooted splitting trees agree almost surely and a stated map of
internal length variables agrees in law?

**Falsifier:** No positive coupling can preserve both the pointwise McShane
conditional probabilities and the matrix-model edge variables, even though
their integrated recursions agree.

**Status:** `research_question_novelty_uncertain`. Geometric recursion already
contains recursive pants excisions, fatgraph sums, and
Mirzakhani-to-Kontsevich interpolation. Sample spaces and marginals must be
defined before this becomes a conjecture.

Full proofs, model boundaries, and literature cautions are in
`MCSHANE_PROBABILITY_AND_MATRIX_MODELS.md`.

## Nonlinear Brownian-Winding Perturbation Layer

The 2015 *New Random Topology* post "Trouble" explicitly proposed replacing a
Brownian bridge by a nonlinear measure with an interaction term. The
correction in T36 changes the correct perturbative baseline from Skellam to
Yor's Brownian-lace law for a point puncture.

## T46. Yor Brownian-Lace Winding Has an Inverse-Square Tail

For a Brownian loop of duration `T` based at `z0 != 0`, with
`r=|z0|^2/T`,

```text
P(W=k) ~ exp(-r) K_0(r)/(2*pi^2*k^2).
```

Hence its variance and all absolute moments of order at least one diverge.

**Status:** `standard_theorem_plus_elementary_corollary`.

## T47. Exact Nonlinear Sector Reweighting

For

```text
dP_epsilon/dP_0
  = exp(-epsilon A)/E_0[exp(-epsilon A)],
```

the perturbed winding PMF satisfies

```text
p_epsilon(k)/p_0(k)
  = E_0[exp(-epsilon A)|N=k]
    / E_0[exp(-epsilon A)].
```

**Status:** `proved_exact`.

## T48. Bounded Nonlinear Energies Give Uniform Winding Envelopes

If `R=osc(A)`, then

```text
exp(-|epsilon|R) <= p_epsilon(k)/p_0(k)
                  <= exp(|epsilon|R),

TV(Law_epsilon(N),Law_0(N))
  <= min(1,|epsilon|R/4).
```

Bounded reweighting preserves the coarse tail class and every divergent
nonnegative winding moment.

**Status:** `proved_exact`.

## T49. First-Order Sector-Energy Formula

For bounded `A`, with `m_k=E_0[A|N=k]` and `m=E_0[A]`,

```text
log(p_epsilon(k)/p_0(k))
  = -epsilon(m_k-m)+R_k,

|R_k| <= epsilon^2 osc(A)^2/4.
```

**Status:** `proved_exact`.

## T50. Quartic OU Bridge Girsanov Score

For the two-dimensional OU bridge perturbed by
`-epsilon*kappa*|X|^2 X`,

```text
log weight
  = epsilon*kappa integral(2|X|^2-lambda|X|^4)dt
    -epsilon^2*kappa^2/2 integral |X|^6 dt
```

up to bridge normalization.

**Status:** `proved_exact_under_Girsanov_integrability`.

## C42. Radial-Confinement Tail Stability

A smooth radial potential regular at the puncture and confining at infinity
preserves the inverse-square fixed-endpoint winding tail, with a
potential-dependent prefactor.

**Falsifier:** such a potential changes the tail exponent or creates finite
variance.

## C43. Quartic Sector-Score Asymptotics

The sector-conditioned radial occupation score in T50 has a stable
large-`|k|` asymptotic that determines the first perturbative correction to
the winding-tail prefactor.

**Falsifier:** no stable large-winding asymptotic exists under the stated
integrability conditions.

Full derivations and novelty boundaries are in
`NONLINEAR_BROWNIAN_WINDING_PERTURBATIONS.md`.

## Eigenvector-Overlap and Kinetic-Parity Layer

## T51. Exact Eigenvector-Overlap Angular Clock

For complex matrix OU eigenvalues in the covariance convention

```text
d<M_i,conj(M_j)> = O_ij dt/N,
d<M_i,M_j> = 0,
```

the continuously lifted pair angle has quadratic-variation clock

```text
A_ij(t)
  = (1/(2N)) integral_0^t
      (O_ii+O_jj-2 Re O_ij)/|lambda_i-lambda_j|^2 ds.
```

After localization, its angular martingale is a Brownian motion evaluated at
this clock.

**Status:** `proved_exact_from_standard_results`.

## T52. Clock-Capped Winding Suppression

For every `a,v>0`,

```text
P(sup_(s<=T)|Delta Theta_ij(s)|>=a, A_ij(T)<=v)
  <= 2 exp(-a^2/(2v)).
```

For a closed pair path this gives

```text
P(|W_ij|>=k)
  <= P(A_ij(T)>v)+2 exp(-2 pi^2 k^2/v).
```

**Status:** `proved_exact_from_standard_results`.

## T53. Deterministic Gap-Overlap Cap

If the pair gap stays at least `delta` and both diagonal overlaps stay at most
`K`, then

```text
A_ij(T) <= 2KT/(N delta^2)
```

and the cap event obeys the corresponding exponential winding bound.

**Status:** `proved_exact`.

Full conventions and proofs are in
`EIGENVECTOR_OVERLAP_ANGULAR_CLOCK.md`.

## T54. Ising Characters Recover Pair-Winding Parity

For `W in Z^m` and `a in (Z/2Z)^m`,

```text
P(W mod 2=a)
  = 2^(-m) sum_s (-1)^(s dot a)
      E[(-1)^(s dot W)].
```

**Status:** `standard_finite_fourier_inversion`.

## T55. Marked-Encounter Master Equation

Independent Poisson braid packets of type `a` and rate `r_a` generate

```text
d f_t(g)/dt
  = sum_a r_a[f_t(g a^(-1))-f_t(g)].
```

Characters diagonalize the equation. A single mod-two pair toggle of rate
`lambda` has parity bias `exp(-2 lambda t)`.

**Status:** `standard_compound_poisson_semigroup`.

## C44. Overlap-Marked Ginibre Boltzmann Limit

At a declared rare-gap scale and time acceleration, overlap-marked
near-discriminant encounter episodes converge to a kinetic jump process on an
augmented local spectral state and a finite braid quotient.

**Falsifier:** no scaling has finite encounter intensity and negligible
recollision cumulants, or no finite overlap augmentation removes the relevant
memory.

## C45. Encounter-Molecule Recollision Bound

In the scaling of C44, tree-like encounter histories supply the kinetic term,
while the total twisted weight of cyclic, repeated, and overlapping encounter
molecules is `o(1)`.

**Falsifier:** recurrent encounter graphs carry a nonvanishing fraction of a
parity or finite-quotient transform.

## C46. Ising-Parity Kinetic Closure

Under C44-C45, the mod-two pair-winding characters converge to a closed
twisted kinetic equation, and T54 reconstructs the limiting parity law.

**Falsifier:** character dynamics retain nonlocal history after the declared
overlap augmentation, or depend on the episode partition.

The exact finite baselines, proposed hierarchy, and the boundary with
Deng-Hani-Ma's hard-sphere result are in
`ISING_BOLTZMANN_WINDING_KINETICS.md`.

## Discriminant-Angle Corollary

## T56. Exact Spectral-Discriminant Angular Clock

For circular complex matrix Brownian or OU dynamics before collision, define

```text
b_i = sum_(j != i) 1/(lambda_i-lambda_j),
Q_D = sum_(i,j) b_i O_ij conj(b_j).
```

In the covariance convention

```text
d<M_i,conj(M_j)> = O_ij dt/N,
d<M_i,M_j> = 0,
```

the continuously lifted discriminant angle satisfies

```text
d Theta_D = 2 Im sum_i b_i dM_i,
d<Theta_D> = (2/N) Q_D dt.
```

The OU mass contributes only the real log-discriminant drift
`-gamma N(N-1)dt`.

**Proof status:** `proved_exact_from_standard_results`.

**Novelty status:**
`candidate_novel_corollary_pending_specialist_confirmation`.

## T57. Discriminant Excursion and Loop-Event Braid Tail

For every `a,v>0`, the discriminant-angle martingale obeys

```text
P(sup_(t<=T)|Delta Theta_D(t)|>=a, A_D(T)<=v)
  <= 2 exp(-a^2/(2v)).
```

On any event `L_T` where the same unconditioned process closes its unordered
spectrum and defines a braid `beta`, discriminant winding equals `exp(beta)`,
the Artin exponent sum. If

```text
A_D(T) = (2/N) integral_0^T Q_D(t) dt,
```

then for every integer `k>=1` and `v>0`,

```text
P(L_T and |exp(beta)|>=k)
  <= P(A_D(T)>v)+2 exp(-2 pi^2 k^2/v).
```

**Proof status:** `proved_exact_from_standard_results`.

**Novelty status:**
`candidate_novel_corollary_pending_specialist_confirmation`.

Yabuoku already records a reciprocal-Vandermonde complex local martingale,
overlap-dependent quadratic variations, and a Brownian time change in the
elliptic Ginibre noncollision proof. The claimed residue is only the explicit
circular discriminant-angle/braid chain. The derivation and literature audit
are in `DISCRIMINANT_ANGULAR_CLOCK_NOVELTY_AUDIT.md`. Exact endpoint
conditioning changes the law and requires a separate angular-drift analysis;
T57 is not asserted as a matrix-bridge theorem.

## Published Positive-B3 Target

## C47. Dunfield--Tiozzo Coefficient Positivity

For a positive 3-braid word `w` of length `2m` whose standard closure is a
knot, write

```text
det(B_t(w)-I) = t^m f(t+t^-1)
```

and

```text
h(y) = Re(i^-m f(iy)) = sum_k b_k y^(m-2k).
```

Then every `b_k` is positive.

**Provenance:** published Conjecture 7.10 of Dunfield--Tiozzo (2025); the
repository does not claim authorship.

**Evidence:** exact exhaustive enumeration found no counterexample among
932,060 one-component positive words through length 20. The smallest observed
coefficient was 1.

**Status:** `open_with_bounded_exact_no_counterexample`.

**Falsifier:** any positive word satisfying the knot-closure condition with
some `b_k <= 0`.

## T58. Positive-B3 Two-Block Coefficient Positivity

For all nonnegative integers `a,b`, the positive three-braid

```text
w(a,b) = sigma_1^(2a+1) sigma_2^(2b+1)
```

has a knot closure and satisfies the conclusion of C47. More precisely, for

```text
V_n(y) = sum_k C(n-k,k)y^(n-2k),
```

the transformed polynomial is, when `b>=1`,

```text
h_(a,b)(y) = V_a V_(b+1) + V_(a-1) V_(b-2),
```

with negative-index terms zero; for `b=0`, it is `V_(a+1)`. Every allowed
coefficient is strictly positive.

**Proof status:** `proved_exact`.

**Novelty status:**
`apparently_unrecorded_specialization_pending_specialist_confirmation`.

The proof uses the Chebyshev formula for the Alexander polynomial of a
two-strand torus knot, connected-sum multiplicativity, and the positive
Fibonacci-polynomial recurrence. See
`POSITIVE_B3_TWO_BLOCK_THEOREM.md`. The classical ingredients, targeted
search, citation graph, and conservative novelty boundary are documented in
`POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`.

## T59. Positive-B3 Torus-Family Coefficient Positivity

For every positive integer `n` not divisible by three, the closure of

```text
(sigma_1 sigma_2)^n
```

is the torus knot `T(3,n)` and satisfies C47. In fact,

```text
det(B_t((sigma_1 sigma_2)^n)-I) = 1+t^n+t^(2n),
```

and its transformed polynomial is the positive Lucas polynomial `L_n(y)`,
with the constant correction `(-1)^(n/2)` when `n` is even. The resulting
constant coefficient is then either 1 or 3, so all coefficients remain
strictly positive.

**Proof status:** `proved_exact`.

**Novelty status:** `standard_torus_formula_in_new_conjecture_coordinates`.

See `POSITIVE_B3_TORUS_FAMILY_THEOREM.md` and
`POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`.

## Geometric and Tropical Complexity

## T60. Positive-B3 Lee-Alexander Profile

For the two knot families in T58 and T59, the Alexander span, Rasmussen
invariant, and displayed positive braid length satisfy

```text
span Delta = s = word_length - 2.
```

For T58 the common value is `2(a+b)`. For T59 it is `2(n-1)`.
Pardon's Lee filtration for each knot is supported in levels `s-1` and
`s+1`.

For the T59 family, Pardon's published torus-parameter lower bound is
`min(3,n)/160`, which is constant at `3/160` for `n>=3`. Thus that bound
does not detect the linear Alexander/Lee growth. This does not assert that
the actual distortion is bounded.

**Proof status:** `proved_exact_from_standard_results`.

**Novelty status:** `standard_results_combined_as_complexity_profile`.

## T61. Canonical Cable Newton Profile

For the canonical `(p,q)` cable of a nontrivial knot `K`, with `p` the
winding or longitudinal coefficient and `gcd(p,q)=1`,

```text
Newt(Delta_(K_(p,q)))
  = Newt(Delta_(T(p,q))) + p Newt(Delta_K),

span Delta_(K_(p,q))
  = (p-1)(q-1) + p span Delta_K.
```

Here `+` denotes Minkowski addition of intervals. Pardon's independent
geometric theorem gives

```text
distortion(K_(p,q)) >= p/160.
```

**Proof status:** `proved_exact_from_standard_results`.

**Novelty status:** `standard_theorem_repackaged_as_newton_profile`.

## T62. Standard-Torus `T(3,n)` Distortion Bound

For every `R>r>0`, `n>=4`, and `gcd(3,n)=1`, the torus-of-revolution
embedding

```text
gamma(t)=((R+r cos(3t))cos(nt),
          (R+r cos(3t))sin(nt),
          r sin(3t))
```

satisfies

```text
distortion(gamma)
  >= pi n/4.
```

The proof uses an arclength-antipodal pair, the lower bound
`length(gamma)>=2pi nR`, and the diameter bound `diameter(gamma)<=2(R+r)`.
Shortest major-angle and inner-equator arcs give an additional
aspect-ratio-dependent estimate.

**Proof status:** `proved_exact_restricted_embedding_family`.

**Novelty status:** `standard_linear_order_known_explicit_uniform_constant`.

This is not a lower bound on the knot invariant, whose definition takes an
infimum over all embeddings. See
`STANDARD_TORUS_B3_DISTORTION_BOUND.md`.

## T63. Axis-Action Distortion Bound

For a rectifiable closed curve `gamma` disjoint from the `z` axis, define

```text
A_z(gamma)
  = integral_gamma rho dtheta
  = integral_gamma (-y dx+x dy)/sqrt(x^2+y^2).
```

If `D=diameter(gamma)`, then

```text
distortion(gamma) >= |A_z(gamma)|/(2D).
```

For every standard two-radius torus-of-revolution curve

```text
gamma_(p,q)(t)=((R+r cos(pt))cos(qt),
                (R+r cos(pt))sin(qt),
                r sin(pt)),
```

with `R>r>0` and coprime nonzero `p,q`, the action is `2pi qR` and the
diameter is at most `2(R+r)`. Therefore

```text
distortion(gamma_(p,q))
  >= pi |q| R/(2(R+r))
  >  pi |q|/4.
```

**Proof status:** `proved_exact_restricted_embedding_family`.

**Novelty status:** `standard_linear_order_known_action_formulation_unreviewed`.

The action depends on the selected axis and radial geometry; it is not an
isotopy invariant. The result therefore does not lower-bound the infimal
distortion of `T(p,q)`. See
`ARNOLD_GEOMETRIC_READING_OF_PARDON.md`.

## C48. Fixed-Index Torus Distortion

Does `distortion(T(2,q))` tend to infinity through odd `q`?

**Provenance:** published question in Pardon (2011), not a repository
conjecture.

**Status:** `published_open_question`.

Studer's later `O(q/log q)` upper construction rules out linear lower growth
but does not settle divergence.

## C49. Polygonal Approximation of Knot Distortion

Is

```text
delta_PL(K) = delta(K)
```

for every tame knot `K`?

**Provenance:** published question in Pardon (2011), not a repository
conjecture.

**Status:** `published_open_question_with_regular_regime_progress`.

This is the gate between increasingly fine polygonal convex-optimization
models and the original rectifiable-curve invariant.

**Restricted progress:** T73 proves distortion convergence for inscribed
polygonal approximations of regular embedded curves and supplies same-knot
approximations in the `C^(1,1)` regime. The published question remains open
because the infimum defining `delta(K)` ranges over arbitrary rectifiable
representatives, where distortion does not provide coercive regularity.

## C50. Positive-B3 Fixed-Index Distortion Analogue

Does `distortion(T(3,n))` tend to infinity through `gcd(3,n)=1`?

**Provenance:** `explicit_literature_expectation_specialized_to_p=3`.

Hill (2019) writes that fixed-`p` divergence appears likely and proves, for
each fixed `p`, the complementary upper bound

```text
distortion(T(p,q)) < 7q/log(q)
```

for sufficiently large coprime `q`.

**Status:** `open_after_restricted_standard_embedding_progress`.

**Evidence:** T60 gives linear Alexander-span and Rasmussen-`s` growth.
T62 proves that every embedding in the displayed two-radius
torus-of-revolution family has distortion at least `pi n/4`, uniformly
over its aspect ratio. T63 identifies this term as an axis-action bound and
extends the restricted statement to standard `T(p,q)` curves. Pardon's
all-embeddings torus lower bound remains constant in this fixed-index regime.
A bounded 1,296-candidate CUDA study used explicit ambient diffeomorphisms
through `q=49` to lower dense sampled distortion relative to
aspect-ratio-scanned standard controls. The improvement ratio peaked at
`q=25` and then narrowed, while every adaptively selected candidate
distortion still increased with `q`. Resolution audits superseded coarse
high-`q` winners; the selected `q=49` winner remains 5% resolution-sensitive.
This supplies candidate upper constructions, not a continuous certificate,
lower bound, or asymptotic law.

**Falsifier:** a uniformly bounded-distortion sequence of embeddings for
`T(3,n)` along an unbounded coprime sequence.

The proofs, literature boundary, Newton arithmetic, and local
sequential-convexification formulation are in
`PARDON_LEE_TROPICAL_COMPLEXITY.md` and
`STANDARD_TORUS_B3_DISTORTION_BOUND.md`. The action/sweepout research
direction is in `ARNOLD_GEOMETRIC_READING_OF_PARDON.md`.
The topology-preserving GPU pilot and adaptive-resolution continuation are
in `C50_GPU_AMBIENT_ISOTOPY_PILOT.md` and
`C50_GPU_ADAPTIVE_RESOLUTION_STUDY.md`.

## T64. Clearance-Certified Pair-Winding Stability

Let `z,z_tilde:[0,T]->C\{0}` be continuous relative paths, and set

```text
rho   = inf_t |z(t)|,
delta = sup_t |z_tilde(t)-z(t)|.
```

If `delta<rho`, the straight-line homotopy avoids the origin.  Closed
relative paths therefore have equal integer winding.  For open paths with
compatible continuous argument lifts,

```text
|Delta arg(z_tilde)-Delta arg(z)|/(2pi)
    <= asin(delta/rho)/pi.
```

**Proof status:** `proved_exact_elementary`.

**Novelty status:** `standard_homotopy_fact_formulated_as_multiscale_gate`.

The result supplies an exact certificate for comparing braid or winding
proxies across numerical scales.  It does not establish convergence of a
discrete visualization to an imaginary-geometry flow line.

## C51. Continuum-Calibrated Winding Observable

Can one start from a discrete GFF interface or local-set construction with a
proved SLE/imaginary-geometry scaling limit and prove convergence of a
declared pairwise winding or braid-shadow observable on a
clearance-separated subset of curve space?

**Provenance:** `repository_research_question_from_imaginary_geometry_boundary`.

**Status:** `research_question_novelty_uncertain`.

**Evidence:** T64 identifies a sufficient continuity domain for winding.  A
bounded CUDA audit of mollified periodic-GFF ODE trajectories found stable
aggregate winding but only `14/192` exact adjacent-scale clearance
certificates.  A paired 13,824-row CUDA follow-up found that a
clearance-weighted fine-scale velocity score had pooled instability AUC
`0.7125` but only `0.5428` after stratifying by configuration and refinement.

The ODE trajectories are negative controls, not Miller--Sheffield flow lines.

**Falsifier:** the proposed observable is not tight under a calibrated
discrete-to-SLE refinement, or all nontrivial winding mass is forced into
vanishing-clearance configurations outside any uniform continuity gate.

See `IMAGINARY_GEOMETRY_MULTISCALE_BRAID_FRAMEWORK.md`.

## T65. Ordered Dehn-Twist Ledger

For a primitive torus curve `v=(p,q)`, symplectic form
`J=[[0,1],[-1,0]]`, and integer `k`, define

```text
T_v^k = I + k v(v^T J).
```

Then `det(T_v^k)=1`, twists on the same curve add their powers, and the
standard curves `a=(1,0)` and `b=(0,1)` give matrices `A,B` satisfying
`ABA=BAB`. Consequently an ordered B3 word defines an exact `SL(2,Z)`
mapping-class ledger. This ledger retains order information lost by separate
generator exponent sums: `A^2 B^2 != ABAB`.

The ledger is not complete. Direct multiplication gives `(AB)^3=-I` and
`(AB)^6=I`, so the nonempty central word `(sigma1 sigma2)^6` collides with the
empty word in this representation.

**Provenance:** `standard_genus_one_dehn_twist_action_plus_exact_repository_fixtures`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** The matrix identities follow from the rank-one nilpotent
formula. `tests/test_dehn_twist_actors.py` checks the braid relation, power
addition, naturality, order sensitivity, and kernel fixture. The bounded
actor pilot exhaustively evaluated all `4^10` signed B3 words, with 128
arbitrary-precision oracle checks and no failures.

## C52. Clearance-Gated Mapping-Class Cocycle Limit

Can a time-refined, clearance-certified local spectral B3 path be packetized
into an ordered Dehn-twist ledger whose distribution converges in every fixed
finite quotient `SL(2,Z/mZ)`? If so, can its limiting generator be expressed
through local eigenvalue gaps and eigenvector-overlap clocks rather than an
IID word surrogate?

**Provenance:** `repository_configuration_space_mapping_class_question`.

**Status:** `open`.

**Evidence:** T22 and T64 supply path-stability gates, while T65 supplies the
exact ordered cocycle and T15 supplies surjectivity of its modular image. No
packetization convergence, Markov property, or overlap-driven generator has
been proved.

## T66. Two-Block Dehn-Twist Phase Diagram

For every pair of integers `a,b`, let `A=rho(sigma_1)` and
`B=rho(sigma_2)` be the T65 Dehn-twist matrices. Then

```text
A^a B^b = [[1-ab,a],[-b,1]],
trace(A^a B^b) = 2-ab.
```

For nonzero exponents, the modular homology shadow is elliptic when
`ab` lies in `{1,2,3}`, parabolic when `ab=4`, and hyperbolic when
`ab<0` or `ab>4`. On the hyperbolic set its stretch factor is

```text
(|2-ab| + sqrt((2-ab)^2-4))/2.
```

At fixed opposite-sign dwell budget `L=|a|+|b|`, this stretch factor is
maximized by the balanced integer split because
`|ab| <= floor(L^2/4)`.

**Provenance:** `elementary_corollary_of_standard_torus_mapping_class_action`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `DEHN_TWIST_DWELL_BLOCK_THEOREM.md` contains the symbolic
argument. The generated 1,024-row exponent grid matches direct
arbitrary-precision word evaluation, and actor tests verify representative
signed blocks. The statement concerns the modular mapping-class shadow, not
the knot type of a braid closure.

## T67. Exact Dehn-Twist Iterate Growth

For `P=A^2B^2` and `H=A^2B^-2`,

```text
P^k(1,0)=(-1)^k(2k+1,2k),
||P^k(1,0)||_1=4k+1.
```

If `s_k=||H^k(1,0)||_1`, then

```text
s_0=1, s_1=7, s_(k+2)=6s_(k+1)-s_k,
lim s_(k+1)/s_k=3+2 sqrt(2).
```

**Provenance:** `elementary_corollary_of_standard_torus_mapping_class_action`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `DEHN_TWIST_ITERATE_GROWTH_THEOREM.md` gives the nilpotent
binomial and Cayley--Hamilton proofs. The visual-evidence generator records
exact iterate checks before producing its supporting torus illustrations.

## T68. Faithful B3 Learning Signature

For the T65 representation `rho`, every linear map between standard
two-dimensional feature channels that commutes with `rho(B3)` has the form

```text
K tensor I_2.
```

The four anchored traces

```text
tr(M), tr(MA), tr(MB), tr(MAB)
```

recover every `2x2` matrix `M` exactly. Moreover,

```text
w -> (rho(w), exp(w))
```

is faithful on `B3`, because `ker(rho)=<(sigma1 sigma2)^6>` and the kernel
generator has exponent sum 12. Thus four anchored traces plus exponent sum
give a five-scalar exact encoding of a B3 element.

The commutator `[sigma1,sigma2]` has zero total exponent sum but matrix
`[[1,1],[1,2]]`, so every additive homomorphism from `B3` misses an explicit
hyperbolic nonabelian holonomy. Unequal per-generator weights are only word
statistics because they do not respect the braid relation.

**Provenance:** `standard_B3_central_extension_plus_elementary_intertwiner_and_trace_calculations`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `DEHN_TWIST_GEOMETRIC_LEARNING_THEOREM.md` contains the proofs.
`tests/test_dehn_twist_geometric_learning.py` checks trace recovery,
equivariant channel blocks, the braid relation, the central-kernel repair,
and the commutator fixture.

**Scope:** This is an exact braid-element encoding, not a Markov-invariant
closure-knot encoding. The additive-versus-holonomy comparison is only a
structural analogy to geometric arbitrage, not a financial theorem.

## T69. Mod-Prime Pair-Winding Almost Periodicity

For `m` pure three-braid blocks, concatenate the three labelled pair-winding
coordinates of each block and reduce modulo a prime:

```text
q_p : P3^m -> F_p^(3m).
```

If `A1,A2,S` are subsets of this vector space and
`mu(A1),mu(A2)>=alpha`, Wigderson's finite-field almost-periodicity theorem
supplies a subspace `V` such that

```text
codim(V) <= C epsilon^-2 log(2/alpha)^4
```

and averaging the convolution `mu_A1*mu_A2` over translations by `V` changes
its correlation with `1_S` by at most `epsilon`.

**Provenance:** `direct_specialization_of_Wigderson_finite_field_almost_periodicity`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `ALMOST_PERIODIC_BRAID_SHADOWS.md` records the deduction.
`tests/test_almost_periodic_braid_shadows.py` checks an exact finite-field
normalization fixture. The pure commutator `[sigma1^2,sigma2^2]` has zero
pair-winding vector but hyperbolic Dehn matrix `[[13,8],[8,5]]`, so this
theorem controls only the abelian shadow.

**Scope:** For one B3 block the ambient dimension is only three and the
guaranteed subspace can be trivial. Applying the result to an actual spectral
source requires a density hypothesis. Nonabelian Croot--Sisask variants
instead require source-specific small-doubling or energy hypotheses.

## C53. Spectral-Packet Almost-Period Regime

Do Ginibre, GOE/GUE-pocket, or controlled-bridge packet sources produce
mod-prime block pair-winding supports whose density stays bounded below, or
whose small-doubling or high-energy structure yields nontrivial
almost-periods? If so, do the almost-period directions persist under time
refinement, and how much information remains in the Dehn-holonomy residual?

**Status:** `open`.

**Falsifier:** Projected support densities vanish with block count, no usable
small-doubling or energy estimate holds, or the inferred directions are
unstable under refinement.

## T70. Faithful Congruence Ultrametric and Sofic Approximation

Let

```text
Phi(w) = (rho(w), exp(w)) in SL(2,Z) x Z
```

be the faithful T68 signature. For a prime `p`, define

```text
K_r = ker(B3 -> SL(2,Z/p^r Z) x Z/p^r Z).
```

Set `K_0=B3`. The `K_r` form a nested separating chain of finite-index normal
subgroups.
Consequently

```text
d_p(x,y) = p^(-max{r>=0 : x^-1 y belongs to K_r})
```

for `x!=y`, with `d_p(x,x)=0`, is a bi-invariant ultrametric on `B3`.
The left-regular actions on the finite quotients `B3/K_r` form a sofic
approximation: multiplication is exact, and every nonidentity element
eventually acts without fixed points.

**Provenance:** `standard_residual_finiteness_construction_applied_to_T68`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `BRAID_PADIC_ULTRAMETRIC_AND_SOFIC.md` proves nestedness,
separation, the strong triangle inequality, bi-invariance, and the sofic
criterion. `tests/test_braid_padic_sofic.py` checks braid-relation invariance,
strong triangles, left/right translations, and exact central-word depths.

**Scope:** The completion is the closure of `Phi(B3)` in
`SL(2,Z_p) x Z_p`; it is not automatically pro-p. Sofic entropy requires a
specified action or stationary process and is not assigned to an isolated
braid word.

## C54. Congruence-Sofic Entropy Decomposition

For a specified stationary spectral-packet process or braid subshift, does
sofic entropy along the T70 quotient sequence decompose into an additive
pair-winding contribution, a nonabelian Dehn-holonomy residual, and a central
exponent contribution?

**Status:** `open`.

**Falsifier:** After fixing an action, measure, and approximation convention,
no stable entropy rates exist along the quotient sequence, or no meaningful
channel comparison survives refinement.

## T71. Maximum-Entropy Alternation-to-Randomness Interpolation

Let `X_1` be a fair bit and prescribe independent transition probabilities

```text
P(X_(n+1) != X_n) = (1+alpha_n)/2,
0 <= alpha_n <= 1.
```

The path law is invariant under global bit complementation and, with
`S_n=(-1)^(X_n)`,

```text
E[S_i S_j]
  = (-1)^(j-i) product_(k=i)^(j-1) alpha_k.
```

For the 2014 schedule `alpha_n=1/n`,

```text
E[S_1 S_(m+1)] = (-1)^m/m!.
```

Among complement-symmetric binary path laws with the same nearest-neighbor
spin correlations, this nonhomogeneous Markov chain uniquely maximizes path
entropy. Its entropy deficit from a uniform bit string is

```text
sum_n (1-h_2((1+alpha_n)/2)) bits.
```

**Provenance:** `standard_entropy_chain_rule_applied_to_archived_schedule`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `CANONICAL_ALTERNATION_RANDOMNESS_INTERPOLATION.md` gives the
correlation and maximum-entropy proofs.
`tests/test_alternation_randomness_interpolation.py` checks exact
normalization, complement symmetry, factorial correlation, and path entropy.

**Scope:** This is a transparent stochastic interpolation, not a
cryptographic generator or a braid model.

## T72. Finite-Bohr Stochastic-Resonance Response

For a finite trigonometric forcing with distinct nonzero frequencies, the
linearized symmetric two-state equation

```text
m'(t)+2r(D)m(t)=2r(D)(epsilon/D)f(t),
r(D)=r_0 exp(-Delta/D),
```

preserves the input Bohr frequencies. Its mean-square response is

```text
P(D) = (epsilon^2/(2D^2))
       sum_j A_j^2 4r(D)^2/(4r(D)^2+omega_j^2).
```

For nonzero forcing, `P(D)` vanishes as `D` tends to zero or infinity and
therefore has an interior maximum. For one frequency the maximum is unique
and is characterized by

```text
D(4r(D)^2+omega^2)=Delta omega^2,
0<D<Delta.
```

**Provenance:** `standard_two_state_linear_response_with_declared_Kramers_ansatz`.

**Status:** `proved_exact_under_declared_reduced_model`.

**Evidence:** `STOCHASTIC_RESONANCE_BOHR_ALMOST_PERIODIC.md` gives the
mode-response and monotonicity proofs.
`tests/test_stochastic_resonance_almost_periodic.py` checks the response ODE,
the unique optimum, and both noise limits.

**Scope:** The Kramers rate is assumed, not derived from a declared diffusion
or SPDE. Bohr almost periodicity in time is not Wigderson finite-group almost
periodicity.

## C55. Infinite-Dimensional Topological Stochastic Resonance

Can a periodically or almost-periodically forced SPDE have several
metastable, collision-free sectors whose reduced jump process retains ordered
noncommuting braid generators, with an intermediate noise range maximizing a
declared target-braid event?

**Status:** `open`.

**Evidence boundary:** Berglund and Nader prove critical-noise stochastic
resonance for a periodically forced SPDE with two stable branches. Their
theorem does not supply braid-labelled sectors, a noncommutative jump law, or
a Boltzmann closure.

**Falsifier:** Metastable reduction destroys generator order, collision-free
sectors cannot be maintained uniformly under discretization, or target-braid
probability has no robust intermediate-noise regime.

## T73. Regular Polygonal Distortion Convergence

Let `gamma:R/LZ->R^3` be a unit-speed `C^1` embedded loop, and let `eta_h`
be its inscribed piecewise-linear interpolation on partitions of maximum
mesh `h`. Then

```text
distortion(eta_h) -> distortion(gamma).
```

For `C^(1,1)` knots, a sufficiently fine sequence may be chosen ambient
isotopic to `gamma`.

**Provenance:** `standard_compactness_and_finite_total_curvature_isotopy`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `PARDON_POLYGONAL_DISTORTION_REGULARITY.md` gives the two-scale
proof. `tests/test_polygonal_distortion_stability.py` checks the explicit
near/far quotient envelopes.

**Scope:** This is restricted progress around C49. It does not compare the
polygonal infimum with pathological rectifiable representatives and does not
solve Pardon's published question.

## T74. Projective-Character Braid-Law Certificate

For probability laws `mu,nu` on `B3`, reduce the Dehn matrix modulo a prime
`p` and let it act on `P^1(F_p)`. With normalized permutation character

```text
phi_p(beta)=#Fix(rho_p(beta))/(p+1),
```

we have

```text
TV(mu,nu)
 >= |E_mu[phi_p]-E_nu[phi_p]|.
```

**Provenance:** `standard_bounded_character_total_variation_inequality`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `PROJECTIVE_CHARACTER_BRAID_LAW_CERTIFICATES.md` gives the
proof and an exact pure-B3 witness. The witness laws have equal pair winding
but character lower bounds `1`, `5/6`, and `1` at primes 3, 5, and 7.

**Scope:** A positive gap proves two braid laws differ. A zero gap is
inconclusive, and no closure or knot-type conclusion follows automatically.

## T75. Yablo Bounded-Horizon Escape

For the finite Boolean tail operator

```text
(F_N x)_n = AND_{n<k<=N} NOT x_k,
```

with an empty conjunction equal to true, the unique fixed point is
`x^(N)=(0,...,0,1)`. These fixed points are not compatible under restriction.
They converge coordinatewise to the all-zero sequence, which violates every
equation in the corresponding infinite system. The infinite system has no
Boolean solution.

**Provenance:** `direct_finite_truncation_of_yablo_1993`.

**Status:** `proved_exact_from_published_construction`.

**Evidence:** `YABLO_TAIL_DEPENDENCY_BOUNDARY.md` gives the proof.
`tests/test_yablo_tail_dependencies.py` checks finite uniqueness, restriction
incompatibility, and failure of the coordinatewise limit.

**Scope:** This is a logic and bounded-horizon assurance fixture, not a knot,
braid, Ginibre, or probabilistic theorem. No literature novelty is claimed.

## T76. Alexander-Nakayama Congruence Boundary

Let `A_K` be the Alexander module over `Lambda=Z[t,t^(-1)]`.
For every prime `p`, localization at `m=(p,t-1)` vanishes, and indeed

```text
A_K / m^r A_K = 0
```

for every `r>=1`. More generally, if `f` is irreducible over `F_p` with
nonzero constant term, then

```text
(A_K)_(p,f) != 0
iff
f divides Delta_K(t) mod p.
```

The residue-fiber dimension

```text
beta_(p,f)(K)
 = dim_(F_p[t]/(f))(A_K tensor F_p[t]/(f))
```

is additive under connected sum.

**Provenance:** `standard_alexander_presentation_plus_nakayama`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `ALEXANDER_NAKAYAMA_CONGRUENCE_BOUNDARY.md` gives the proof.
`tests/test_alexander_nakayama.py` checks exact finite-field support and
connected-sum fixtures.

**Scope:** The augmentation result is a no-go theorem for a naive Alexander
supercongruence tower. The non-augmentation profile is a factor-support sieve,
not a prime-knot detector; Alexander-polynomial-one summands are invisible.

## C56. Habiro-Frobenius Detection of Alexander-Invisible Summands

After fixing a canonical normalization and connected-sum convention, can the
Frobenius-lifted colored Jones invariant define a prime-power filtration
profile that:

1. is additive or multiplicative in a controlled way under connected sum;
2. is nonzero for some prime knots with Alexander polynomial one; and
3. is stable under the relevant Habiro completion and framing convention?

**Status:** `open_after_alexander_nakayama_no_go`.

**Evidence boundary:** Garoufalidis and Wheeler construct the required
Frobenius-compatible Habiro-ring lift. They do not claim that it detects
prime decomposition or every Alexander-invisible summand.

**Falsifier:** the only canonical defects fail connected-sum compatibility,
depend on framing/normalization, or vanish on all tested and theoretically
controlled Alexander-one families.

## T77. Finite-Shadow Braid Languages Are Learnable

Fix a finite congruence shadow `phi_r:B3->Q_r`. For every nonempty subset
`S` of `Q_r`, the language

```text
L_S = {w : phi_r(w) in S}
```

is identifiable in the limit from positive text: output the set of quotient
states observed so far. Since `S` is finite and every state has a word
representative, the hypothesis stabilizes after every state in `S` has
appeared.

For IID labeled data and the realizable class of all subsets of `Q_r`, a
consistent learner has failure probability at most

```text
2^|Q_r| exp(-epsilon m),
```

so it suffices that

```text
m >= (|Q_r| log 2 + log(1/delta))/epsilon.
```

**Provenance:** `standard_finite_gold_text_and_finite_class_pac_bounds`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `BRAID_LANGUAGE_LEARNABILITY_BOUNDARY.md` gives the proofs.
`tests/test_braid_language_learning.py` checks finite quotient enumeration,
positive-text stabilization, and the PAC bound.

**Scope:** These are regular finite-shadow languages. This does not learn
full braid equality, closure topology, unrestricted categorial grammars, or
material context.

## C57. Compatible Inverse-Limit Braid-Grammar Learning

Can compatible learners on a tower

```text
Q_1 <- Q_2 <- Q_3 <- ...
```

identify a target braid or gesture language when the evidence protocol and
either a finite characteristic level or an explicit approximation criterion
are fixed?

**Status:** `open`.

**Evidence boundary:** Gold/Kanazawa learnability for fixed `k`-valued
categorial grammars and finite-shadow learnability at each fixed quotient do
not imply inverse-limit identification.

**Falsifier:** construct a target family whose every finite quotient is
learnable but whose compatible targets admit no finite tell-tale or declared
approximation modulus.

## T78. Exchangeable Winding-Variance Identity

Let `W_1,...,W_m` be square-integrable exchangeable real random variables,
with

```text
v = Var(W_1),
d = E[(W_1-W_2)^2].
```

Then

```text
Var((W_1+...+W_m)/m) = v - ((m-1)/(2m)) d.
```

**Provenance:** `standard_exchangeable_covariance_algebra`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `WINDING_SUPERCONCENTRATION_BOUNDARY.md` gives the proof.
`tests/test_winding_superconcentration.py` checks synchronized,
uncorrelated, and zero-sum covariance fixtures with exact rational
arithmetic.

**Scope:** This is a finite second-moment identity. It is not Chatterjee's
surface-growth theorem and establishes no Ginibre or Dyson asymptotic.

## C58. Local Pair-Winding Superconcentration

For a collision-stopped bulk-scaled weakly nonnormal deformation of Dyson
matrix dynamics, define a tracked neighboring-pair angle field

```text
h_i(t) = Arg_unwrapped(lambda_(i+1)(t)-lambda_i(t))/(2 pi).
```

Under a stationary local scaling limit, is

```text
Var(h_i(t)) = o(t)
```

equivalent to the existence of `i!=j` with

```text
E[(h_i(t)-h_j(t))^2] = o(t)?
```

**Status:** `open_inspired_by_surface_growth`.

**Evidence boundary:** Chatterjee proves a superconcentration/subroughness
equivalence for a specified class of random surface-growth models. The
translation-invariance, locality, collision control, and deposition
hypotheses have not been established for spectral pair windings.

**Falsifier:** a valid stationary spectral scaling limit satisfying the
declared tracking conventions in which exactly one of the two sublinear
properties holds.

## T79. Berkovich Alexander Augmentation Disc

Let `K` be a knot and `Delta_K(t)` an integral Laurent normalization of its
Alexander polynomial. For every prime `p` and every point `x` in the
Berkovich open disc over `Q_p` satisfying

```text
|t-1|_x < 1,
```

we have

```text
|Delta_K(t)|_x = 1.
```

Thus the open augmentation disc contains no Alexander zero, and a square
Alexander presentation is analytically invertible throughout it.

**Provenance:** `standard_nonarchimedean_unit_disc_argument`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `BERKOVICH_ALEXANDER_AUGMENTATION_DISC.md` gives the proof.
`tests/test_berkovich_alexander.py` checks exact Gauss norms on rational
closed subdiscs for several knot-normalized Laurent polynomials.

**Scope:** T79 is the Berkovich-geometric form of T76 and
`Delta_K(1)=+-1`. It is not a prime-knot detector, does not see
Alexander-one summands, and does not identify the full braid congruence
tree with a Berkovich analytic space.

## T80. Endpoint Ranks Erase Pure-Braid History

The endpoint-rank map is the standard projection

```text
B_n -> S_n
```

with kernel `P_n`. Therefore every statistic retaining only the endpoint
permutation is constant on pure-braid cosets and cannot recover braid class.
In B3, the identity and `(sigma_1 sigma_2)^3` have the same identity
permutation but exponent sums 0 and 6.

**Provenance:** `standard_braid_group_exact_sequence`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `CIRCULAR_DYSON_PATH_AND_WINDING_BOUNDARY.md` gives the proof
and `tests/test_circular_dyson_path_boundary.py` checks the full-twist
witness.

**Scope:** This applies to rank-only endpoint observations. It does not say
that every observable of a final unitary matrix factors through `S_n`.

## T81. Raw Brownian-Loop Winding Is Outside the T78 L2 Domain

For raw point-puncture winding `N_a` of a planar Brownian loop, Hannay's
published result gives

```text
E[N_a^2] = infinity,
```

while `E[N_a N_b]` is finite for distinct marked points. Therefore the
square-integrability hypothesis of T78 fails for the raw variables `N_a`.

**Provenance:** `hannay_2019_plus_exact_hypothesis_check`.

**Status:** `proved_exact_from_published_result`.

**Evidence:** `CIRCULAR_DYSON_PATH_AND_WINDING_BOUNDARY.md`.

**Scope:** T78 remains valid. Brownian-loop applications must first declare a
bounded, truncated, mollified, finite-core, or otherwise square-integrable
winding observable.

## C59. Clearance-Gated Dyson-Dirichlet Braid-Class LDP

For a specified weakly nonnormal transverse lift of circular Dyson dynamics
into collision-free annular configuration space, do positive-clearance,
fixed-endpoint braid-class probabilities satisfy a path LDP whose exponent
is the constrained minimum of an extended Dyson-Dirichlet action?

**Status:** `open`.

**Evidence boundary:** Abuzaid, Olsiewski Healey, and Peltola prove the
path-space LDP in an ordered circular chamber. That process preserves cyclic
order. The transverse lift, its singular-drift control, and the braid-class
continuity-set argument are not in their theorem.

**Falsifier:** a well-posed lifted process satisfying the proposed base LDP
for which a positive-clearance braid event has a different logarithmic
asymptotic or no matching upper and lower rate.

## T82. Delaunay Flip Histories Do Not Determine Braid Class

A stationary labelled triangle and the same triangle rigidly rotated through
`2 pi` both retain the Delaunay graph `K3` with no edge flips. The stationary
path is the identity braid, whereas the rotating path is
`(sigma_1 sigma_2)^3`.

**Provenance:** `standard_planar_delaunay_and_braid_full_twist`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `KINETIC_VORONOI_BRAID_BOUNDARY.md` and the executable witness
in `scripts/check_circular_dyson_path_boundary.py`.

**Scope:** Simple Delaunay cycles are Jordan polygons and provide local
inside/outside certificates. General winding requires signed degree, and
braiding also requires temporal order.

## C60. Voronoi-Local Winding Cover

Can a positive-clearance moving configuration be covered by constant-
Delaunay time charts whose signed local edge-angle increments and ordered
transition maps recover a declared finite braid quotient with cost
proportional to kinetic events rather than all particle pairs?

**Status:** `open`.

**Evidence boundary:** Kinetic Delaunay maintenance supplies a sparse local
event structure. T82 proves that the unaugmented flip history is
insufficient. If a declared chart-conflict graph is planar, T102 supplies a
four-round schedule, but it does not prove event coverage or transition
compatibility.

**Falsifier:** two positive-clearance paths with identical augmented local
records under the declared transition rule but different images in the
target finite braid quotient.

## T83. Twin-Prime Torus-Knot Equivalence

For odd `n>=3`, the torus knot `T(2,n)` is topologically prime and has

```text
det(T(2,n)) = cr(T(2,n)) = n.
```

Thus the twin-prime conjecture is equivalent to the existence of infinitely
many pairs `T(2,p), T(2,p+2)` whose determinants, or crossing numbers, are
both arithmetic primes.

**Provenance:** `standard_torus_knot_formulas_and_twin_prime_definition`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `TWIN_PRIME_TORUS_KNOT_BOUNDARY.md` and
`tests/test_twin_prime_torus_knots.py`.

**Scope:** This is an exact translation, not progress on twin primes.
Topological primality does not test arithmetic primality: `T(2,9)` is a
prime knot with composite determinant.

## T84. Bounded Prime-Determinant Gaps in the T(2,n) Family

There are infinitely many pairs of topologically prime torus knots
`T(2,p_j), T(2,p_(j+1))` whose determinants are arithmetic primes and differ
by at most 246.

**Provenance:** `polymath8b_H1_at_most_246_plus_T83_dictionary`.

**Status:** `proved_exact_from_published_result`.

**Evidence:** The Polymath8b bounded-prime-gap theorem and
`TWIN_PRIME_TORUS_KNOT_BOUNDARY.md`.

**Scope:** Knot theory does not improve 246. Replacing 246 by 2 is exactly
the unresolved twin-prime conjecture.

## C61. Twin Prime-Determinant Torus Pairs

Are there infinitely many pairs `T(2,p), T(2,p+2)` whose determinant values
are both arithmetic primes?

**Status:** `equivalent_to_twin_prime_conjecture`.

**Evidence boundary:** T83 is a reversible dictionary. It introduces no new
sieve, distribution estimate, or constraint on the integers `p`.

**Falsifier:** exactly the same as for the twin-prime conjecture.

## T85. Linear-Size ZDD for Fixed-Length Finite-Shadow Languages

Let a deterministic finite automaton have state set `Q`, alphabet `Sigma`,
initial state, and accepted state set. The one-hot set family encoding its
accepted words of length `L` has an ordered ZDD with at most

```text
L |Q| |Sigma|
```

nonterminal nodes.

**Provenance:** `standard_layered_automaton_and_zdd_construction`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `ZDD_BRAID_FAMILY_FRAMEWORK.md` gives the construction.
`tests/test_zdd_braid_families.py` compares it with brute-force B3 shadow
membership and checks the node bound.

**Scope:** The bound applies to a fixed finite automaton and fixed length.
It does not solve infinite braid equality or imply compression for arbitrary
topological constraints.

## C62. Subexponential ZDD Growth for Local Braid Grammars

For a fixed finite braid quotient plus bounded-memory motif, reliability, and
kinetic-Delaunay constraints, is there a variable order under which the
reduced ZDD node count grows subexponentially in word length while the
accepted family grows exponentially?

**Status:** `open`.

**Evidence boundary:** T85 settles quotient-only acceptance with a linear
construction. Richer source and geometric constraints must be specified
before a compression theorem is meaningful.

**Falsifier:** a declared bounded-memory constraint family for which every
allowed variable ordering has exponential reduced-ZDD size.

## T86. Exact Uniform Generation from a Finite ZDD Family

Let a reduced ordered ZDD represent a finite family with `N` members. Cached
subtree counts define a bijection from integer ranks `0,...,N-1` to family
members. A uniform integer rank therefore gives an exact uniform family
member without rejection.

**Provenance:** `standard_zdd_subtree_counting_and_unranking`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `ZDD_BRAID_FAMILY_FRAMEWORK.md`,
`src/zdd_braid_families.py`, and `tests/test_zdd_braid_families.py`.

**Scope:** Uniformity is relative to the supplied integer rank. No
cryptographic claim is made about the rank source.

## T87. FIFO Minimizes Nonlinear Dependency Retention

When `k` items open in order and subsequently close in an arbitrary order,
all orders have total linear retention `k^2`. FIFO uniquely minimizes the
maximum retention at `k` and every strictly convex total retention penalty.
LIFO has maximum retention `2k-1`.

**Provenance:** `standard_permutation_sum_and_Jensen_argument`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `ZDD_BRAID_FAMILY_FRAMEWORK.md`,
`src/dependency_ordering.py`, and `tests/test_dependency_ordering.py`.

**Scope:** This is an abstract scheduling result. The cited
psycholinguistic evidence motivates the resource measure but does not prove
that human parsing literally implements these data structures.

## T88. Bounded ZDD Variable-Order Selection

For the modulo-2 B3 identity-shadow families at lengths 2, 4, 6, and 8,
forward and reverse position-major orders have equal reduced ZDD node counts.
They both use fewer nodes than symbol-major order. Calibration on lengths
2, 4, and 6 correctly retains both tied orders at held-out length 8.

**Provenance:** `repository_bounded_exhaustive_fixture`.

**Status:** `verified_bounded_exhaustive`.

**Evidence:** `results/zdd_braid_families/` and
`scripts/check_zdd_model_selection.py`.

**Scope:** The forward/reverse tie is specific to the declared symmetric
finite language. It is not a general theorem about ZDD orders.

## C63. Directional ZDD Order Selection for Asymmetric Braid Grammars

After a source grammar breaks word-reversal symmetry, does a position-major
direction selected on short calibration lengths continue to minimize reduced
ZDD size on held-out longer lengths?

**Status:** `open`.

**Evidence boundary:** T88 shows that the current identity-shadow fixture
cannot distinguish direction. A source-specific asymmetric constraint and a
frozen holdout protocol are required.

**Falsifier:** an asymmetric declared grammar for which the calibration
winner is strictly worse than another candidate order throughout the frozen
holdout range.

## T89. Soft Bellman Partition Equals Finite-Language Count

For a finite deterministic automaton with zero stage cost, temperature one,
and terminal cost zero on accepted states and infinity elsewhere, the
finite-horizon soft Bellman value satisfies

```text
exp(-V_0(q_0)) = number of accepted action words.
```

**Provenance:** `standard_entropy_regularized_dynamic_programming`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `BELLMAN_HJB_BRAID_CONTROL_BOUNDARY.md`,
`src/braid_bellman.py`, and `tests/test_braid_bellman.py`.

**Scope:** This is a discrete finite-state identity. It does not provide a
continuous HJB equation for eigenvalue dynamics.

## C64. Continuous Braid-Sensitive HJB Limit

Can a collision-stopped controlled matrix diffusion be augmented by enough
path history to become Markov-sufficient for a braid-sensitive terminal
objective, and can its finite-shadow Bellman equations converge to a
well-posed viscosity HJB problem?

**Status:** `open`.

**Evidence boundary:** The matrix process, bridge conditioning, admissible
controls, stopped domain, state augmentation, and convergence topology must
all be fixed before an HJB claim is meaningful.

**Falsifier:** failure of the dynamic programming principle, loss of Markov
sufficiency under every proposed finite augmentation, or incompatible
finite-shadow limits.

## T90. Classical HJB Shock Boundary

The Hopf-Lax viscosity solution of

```text
V_t + (V_x)^2/2 = 0,  V(0,x)=-|x|
```

is `V(t,x)=-|x|-t/2`. It is classical away from `x=0` and nondifferentiable
at `x=0`. Its gradient is the stationary entropy shock with Burgers states
`u_L=1`, `u_R=-1`, and Rankine-Hugoniot speed zero.

**Provenance:** `standard_Hopf_Lax_and_Riemann_shock`.

**Status:** `standard_theorem_with_exact_fixture`.

**Evidence:** `SHOCK_DISTRIBUTION_MICROLOCAL_BOUNDARY.md` and
`tests/test_hjb_shock_boundary.py`.

**Scope:** This fixture locates the classical-to-viscosity/distributional
boundary. It is not a new shock theorem or a braid-control result.

## C65. Non-Isospectral Dispersive Braid Modulation

Can a specified small non-isospectral perturbation of a finite-gap KdV-type
system produce collision-free moving branch points whose configuration-space
path has a controlled nontrivial braid shadow, with an asymptotic law derived
from the perturbed Whitham system?

**Status:** `open`.

**Evidence boundary:** Pure KdV Lax evolution is isospectral, so fixed Lax
eigenvalues do not braid. The perturbation, branch-point state, clearance
condition, modulation regime, and braid observable must be declared first.

**Falsifier:** a proposed perturbation whose branch-point motion remains
isospectral/trivial, violates clearance, or fails the stated Whitham
approximation.

## T91. Closed Linear-Frame Loops Add Central Full Twists

If a based loop in `GL+(2,R)` with rotation index `m` is applied
simultaneously to every strand of a braid `beta`, the resulting braid is

```text
Delta^(2m) beta = beta Delta^(2m).
```

**Provenance:** `standard_configuration_space_and_polar_decomposition`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `MODULI_FRAME_BRAID_TWIST.md`,
`scripts/check_moduli_frame_braid_twist.py`, and
`tests/test_moduli_frame_braid_twist.py`.

**Scope:** This is a global planar-frame theorem. It neither classifies
`SL(2,R)` orbit closures of translation surfaces nor addresses local
strand-dependent deformations.

## C66. Noncentral Monodromy from Local Driver Moduli

For a declared finite-dimensional nonnormal local-block family
`H(lambda)`, does the eigenvalue continuation map on the complement of its
discriminant have a noncentral image in `B_n`, after the T91 global-frame
channel is quotiented out?

**Status:** `open`.

**Evidence boundary:** The parameter family, discriminant, basepoint,
continuation convention, and collision-free domain must be explicit. Global
`GL+(2,R)` modulation alone cannot establish the claim.

**Falsifier:** a computed monodromy image contained in the center, or a family
whose discriminant complement has no loop producing noncentral continuation.

## T92. Oracle-Uniform Generation of Bounded Braid Witnesses

Every fixed-length braid-word language accepted by a polynomial-time finite
shadow verifier is an NP-witness relation. Bellare-Goldreich-Petrank therefore
gives an exact uniform generator over accepted words, conditioned on
nonfailure, in probabilistic polynomial time with an NP oracle.

**Provenance:** `direct_specialization_of_published_theorem`.

**Status:** `proved_exact_from_published_result`.

**Evidence:** `NP_WITNESS_BRAID_GENERATION_BOUNDARY.md`,
`scripts/check_braid_witness_multiplicity.py`, and
`tests/test_braid_witness_multiplicity.py`.

**Scope:** The generated distribution is uniform on accepted words, not on
braid elements, conjugacy classes, or knot closures.

## C67. Canonical Quotient-Uniform Braid Generation

Can a useful source-constrained braid family be equipped with polynomially
bounded, polynomial-time verifiable canonical witnesses so that uniform
witness generation pushes forward uniformly to braid elements or a declared
closure quotient?

**Status:** `open`.

**Evidence boundary:** The target equivalence relation and canonical form must
be explicit. Garside normal form addresses braid equality but does not alone
remove conjugacy, Markov, or closure multiplicities.

**Falsifier:** unavoidable superpolynomial witness size or verification cost,
or a declared canonical relation that still assigns unequal witness
multiplicities to target objects.

## T93. Arrow Obstruction for Unrestricted Research-Priority Rankings

For at least three research targets, no unrestricted aggregation of complete
transitive reviewer rankings can itself always be complete and transitive
while satisfying weak Pareto, independence of irrelevant alternatives, and
non-dictatorship.

**Provenance:** `direct_specialization_of_Arrow_impossibility_theorem`.

**Status:** `proved_exact_from_published_result`.

**Evidence:** `ARROW_BOLTZMANN_RESEARCH_PRIORITY_BOUNDARY.md`,
`scripts/check_arrow_boltzmann_priority.py`, and
`tests/test_arrow_boltzmann_priority.py`.

**Scope:** The result concerns ordinal social-welfare aggregation. It does not
invalidate evidence gates, partial orders, declared cardinal scores, or an
explicit editorial research schedule.

## T94. Entropy-Regularized Cardinal Research Allocation

For finite declared scores `s_i` and `beta > 0`, the unique maximizer over the
probability simplex of

```text
sum_i p_i s_i + H(p)/beta
```

is `p_i = exp(beta s_i)/sum_j exp(beta s_j)`. Its expected score has derivative
`Var_beta(s)`, while its entropy has derivative `-beta Var_beta(s)`.

**Provenance:** `standard_KKT_and_exponential_family_identity`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `ARROW_BOLTZMANN_RESEARCH_PRIORITY_BOUNDARY.md`,
`scripts/check_arrow_boltzmann_priority.py`, and
`tests/test_arrow_boltzmann_priority.py`.

**Scope:** This is a cardinal divisible-budget allocation rule. It neither
turns ordinal ranks into justified utilities nor proves distributive fairness.

## T95. Fixed-Score SPMA Research-Allocation Identity

For a probability allocation `p`, fixed scores `s`, mean score `mu`, and an
admissible nonnegative step,

```text
p_i^+ = p_i (1 + eta (s_i-mu))
```

stays in the probability simplex and increases expected score by exactly
`eta Var_p(s)`.

**Provenance:** `elementary_corollary_of_the_SPMA_bandit_update`.

**Status:** `proved_exact_from_published_update`.

**Evidence:** `ARROW_BOLTZMANN_RESEARCH_PRIORITY_BOUNDARY.md`,
`scripts/check_arrow_boltzmann_priority.py`, and
`tests/test_arrow_boltzmann_priority.py`.

**Scope:** Scores are fixed and exact. The identity is not a fairness result,
an exploration guarantee, or a convergence theorem for the current
nonstationary research queue.

## T96. Private Boltzmann Selection from Sensitive Utilities

For a finite target range and a utility of global sensitivity `Delta_u > 0`,
the Boltzmann selection rule with

```text
beta = epsilon/(2 Delta_u)
```

is `epsilon`-differentially private and obeys the standard exponential
mechanism utility tail.

**Provenance:** `direct_specialization_of_the_exponential_mechanism`.

**Status:** `proved_exact_from_published_result`.

**Evidence:** `ARROW_BOLTZMANN_RESEARCH_PRIORITY_BOUNDARY.md`,
`scripts/check_arrow_boltzmann_priority.py`, and
`tests/test_arrow_boltzmann_priority.py`.

**Scope:** The result requires an explicit database adjacency relation,
sensitivity bound, and privacy budget. Privacy does not establish fairness,
truthfulness, or a canonical ordinal consensus.

## T97. Smith Ordering for Finite Research Batches

For positive deterministic processing times and weights, ordering a
single-server nonpreemptive batch by nondecreasing processing-time/weight ratio
minimizes total weighted completion time.

**Provenance:** `classical_Smith_scheduling_rule`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `QUEUEING_RESEARCH_ALLOCATION_BOUNDARY.md`,
`scripts/check_queueing_research_priority.py`, and
`tests/test_queueing_research_priority.py`.

**Scope:** This is a finite known-size scheduling theorem. It is not a policy
for stochastic arrivals, unknown proof runtimes, multiple servers, or fairness.

## T98. FCFS M/G/1 Service-Variability Penalty

In a stable FCFS `M/G/1` queue,

```text
E[W] = lambda E[S^2]/(2(1-lambda E[S])).
```

At fixed arrival rate and service mean, expected waiting grows linearly with
the service-time second moment.

**Provenance:** `classical_Pollaczek_Khinchine_formula`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `QUEUEING_RESEARCH_ALLOCATION_BOUNDARY.md`,
`scripts/check_queueing_research_priority.py`, and
`tests/test_queueing_research_priority.py`.

**Scope:** The formula assumes Poisson arrivals, one server, FCFS, independent
service times, and stability. Simulations only regression-check the fixture.

## T99. Frozen Deterministic Service Regimes Exceed Their Mixture

For a stable meta-distribution over deterministic service laws `delta_s`, the
mean FCFS `M/G/1` waiting time obtained by freezing one regime for the whole
queue is at least the mean wait under the jobwise mixture service law, with
strict inequality unless the service duration is constant.

**Provenance:** `elementary_corollary_of_Pollaczek_Khinchine`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `QUEUEING_RESEARCH_ALLOCATION_BOUNDARY.md`,
`scripts/check_queueing_research_priority.py`, and
`tests/test_queueing_research_priority.py`.

**Scope:** The ordering uses deterministic scalar service regimes. For a
general measure on service measures, the covariance term can have either sign.

## T100. ILR Removes the Topic-Simplex Covariance Singularity

An interior `K`-topic proportion has ordinary covariance rank at most `K-1`.
An isometric log-ratio map into an orthonormal basis of the zero-sum subspace
preserves Aitchison distance and permits covariance analysis in `R^(K-1)`.

**Provenance:** `standard_compositional_data_geometry`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `LDA_SIMPLEX_MAHALANOBIS_BOUNDARY.md`,
`scripts/analyze_c50_lda_covariates.py`, and
`tests/test_c50_lda_covariates.py`.

**Scope:** ILR fixes the structural simplex singularity. Finite-sample
regularization, topic selection, association analysis, and interpretation
remain model choices.

## T101. Positive B3 Knot Words with at Most Three Linear Syllables

Every positive three-braid word whose closure is a knot and which has at most
three linear syllables satisfies Dunfield--Tiozzo Conjecture 7.10.

**Provenance:** `elementary_corollary_of_T58_and_closure_conjugacy`.

**Status:** `proved_exact_from_T58_and_standard_closure_conjugacy`.

**Evidence:** `POSITIVE_B3_LOW_SYLLABLE_COROLLARY.md` and
`tests/test_positive_b3_alexander.py`.

**Scope:** Cyclic conjugation merges the equal-generator end blocks of a
three-syllable word, reducing it to T58. This is not a new four-syllable
theorem or a proof of the full published conjecture.

## C68. Four-Odd-Block Positive B3 Product Domination

For nonnegative `a,b,c,d`, is

```text
H4(a,b,c,d) - H2(a,b) H2(c,d)
```

coefficientwise nonnegative, where `H4` is the Dunfield--Tiozzo transformed
polynomial of

```text
sigma1^(2a+1) sigma2^(2b+1)
sigma1^(2c+1) sigma2^(2d+1)
```

and `H2` is the proved two-block polynomial?

**Status:** `open_with_bounded_exact_no_counterexample`.

**Evidence:** `POSITIVE_B3_FOUR_ODD_BLOCK_CONJECTURE.md`,
`scripts/check_positive_b3_four_odd_block.py`, and
`results/positive_b3_four_odd_block/`.

**Falsifier:** one exact parameter tuple with a negative coefficient in the
displayed difference.

## T102. Four-Color Weighted Planar Conflict Selection

Let `H` be a finite planar graph whose vertices represent candidate local
operations and whose edges represent pairwise incompatibility. For every
nonnegative vertex weight `w`, the vertices can be partitioned into at most
four independent sets, and at least one of those sets has weight at least

```text
(sum_v w(v)) / 4.
```

Consequently, every planar family of pairwise-conflicting local operations can
be scheduled in at most four conflict-free rounds.

**Provenance:** `immediate_corollary_of_four_color_theorem_and_averaging`.

**Status:** `proved_exact_from_standard_results`.

**Evidence:** `results/four_color_goemans_conflicts/`,
`src/four_color_flow_conflicts.py`, and
`tests/test_four_color_goemans_conflicts.py`.

**Scope:** Planarity belongs to the conflict graph, not merely to the
underlying flow network, knot projection, or Voronoi diagram. The theorem
does not establish that a naturally defined conflict graph is planar and does
not prove Goemans' cost conjecture or a knot-equivalence claim.

## C69. Planar Route-Conflict Subclass for Nice SSUF Decompositions

Is there a useful, explicitly declared subclass of the nice noncrossing planar
single-source-unsplittable-flow path decompositions of Traub, Vargas Koch, and
Zenklusen for which the graph of incompatible binary detour choices is
planar? A positive answer would let T102 retain a conflict-free detour family
with at least one quarter of any declared nonnegative savings weight.

**Status:** `open_application_question`.

**Evidence boundary:** The published planar SSUF proof uses structured
discrepancy and noncrossing path decompositions, not the Four Color Theorem.
The circulating July 2026 candidate counterexample to Goemans' cost conjecture
is unreviewed, and its exact seven-vertex witness was not imported into this
repository.

**Proposed route:** Freeze a local conflict rule based on additive-capacity
violations, prove that independent sets are jointly feasible, and either
construct a planar embedding from noninterleaving path order or locate a
forbidden minor.

**Falsifier:** An instance inside the declared subclass whose conflict graph
has a `K5` or `K3,3` minor, or an independent set that still violates the
claimed joint-capacity rule.
