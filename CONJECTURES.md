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

## Continuous-Object Note

The braid group is discrete. The relevant infinitesimal object is the generator
of a diffusion on configuration or augmented eigenpair space. The
Drinfeld-Kohno infinitesimal braid Lie algebra and KZ/Chen holonomy provide
representation-valued continuous observables. See
`CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md`.
