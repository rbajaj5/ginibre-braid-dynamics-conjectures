# McShane Probability, Exact Length Laws, and Matrix Models

## Purpose

Cotler's two-particle note pursues a scalar heat-kernel reduction, but the
repository's later review found that its Skellam index is an angular Fourier
mode rather than a winding sector. That correction is a warning to audit
exactly what a normalized scalar law measures. McShane's identity permits a
different symbolic reduction whose geometric indexing is explicit:

1. use McShane's summands as a conditional probability law on simple
   geodesics of a fixed punctured torus;
2. average that law over moduli space with normalized Weil-Petersson measure;
3. use Mirzakhani's unfolding formula to obtain an explicit scalar density.

No simulation is involved. The result is a probability reformulation of
classical identities, not a claim that a new proof of McShane's identity has
been found.

## Model and conventions

Let `X` be a complete finite-area hyperbolic once-punctured torus, and let
`G(X)` be its countable set of unoriented simple closed geodesics. Write
`ell_X(gamma)` for hyperbolic length.

McShane's identity is

```text
sum_(gamma in G(X)) 1/(1+exp(ell_X(gamma))) = 1/2.
```

Consequently,

```text
p_X(gamma) = 2/(1+exp(ell_X(gamma)))
```

is a probability mass function. Geometrically, these masses are normalized
cusp-gap or visual-measure intervals. A recent probabilistic exposition by
Labourie and Tan constructs the corresponding harmonic measure on a coding
tree. Thus the fixed-surface probability interpretation is classical.

## T40. The conditional McShane law

For every such `X`, the formula above defines a probability measure on
`G(X)`.

**Proof.** Every summand is positive, and McShane's identity says their sum is
one after multiplication by two.

**Status:** `standard_theorem` plus normalization.

**Novelty status:** `explicitly_known`. Labourie-Tan explicitly formulate the
probability interpretation.

## T41. The Weil-Petersson-annealed length law

Perform the following two-stage experiment:

1. draw `X` from normalized Weil-Petersson measure on `M_(1,1)`;
2. conditional on `X`, draw `Gamma` according to `p_X`.

Then `L=ell_X(Gamma)` has density

```text
q(l) = (12/pi^2) l/(1+exp(l)),  l>0.
```

**Proof.** For any bounded nonnegative test function `phi`, Mirzakhani's
Fenchel-Nielsen unfolding gives

```text
integral_(M_(1,1))
  sum_gamma phi(ell_X(gamma))/(1+exp(ell_X(gamma))) dVol_WP(X)

  = integral_0^infinity l phi(l)/(1+exp(l)) dl.
```

The conditional McShane law contributes a factor of two. In Mirzakhani's
normalization,

```text
Vol_WP(M_(1,1))
  = 2 integral_0^infinity l/(1+exp(l)) dl
  = pi^2/6.
```

Dividing by the volume proves the density. The same normalized density results
under the alternative orbifold-volume convention because the unfolding and
total volume acquire the same factor.

**Status:** `proved_exact_from_standard_results`.

**Novelty status:** `immediate_corollary`. This is Mirzakhani's unfolded
measure divided by her volume calculation and repackaged as a two-stage
probability experiment. No literature novelty is claimed.

## T42. Exact transforms and moments

The moment generating function exists exactly for `s<1` and is

```text
M_L(s)
  = (12/pi^2) sum_(n>=1) (-1)^(n-1)/(n-s)^2.
```

Equivalently, in terms of the trigamma function `psi_1`,

```text
M_L(s)
  = (3/pi^2)
    [psi_1((1-s)/2) - psi_1((2-s)/2)].
```

For every integer `k>=0`,

```text
E[L^k]
  = (12/pi^2)
    (1-2^(-k-1)) Gamma(k+2) zeta(k+2).
```

In particular,

```text
E[L]   = 18 zeta(3)/pi^2,
E[L^2] = 7 pi^2/10.
```

The exact survival function has the convergent expansion

```text
P(L>=a)
  = (12/pi^2)
    sum_(n>=1) (-1)^(n-1) exp(-n a) (a/n + 1/n^2),
```

and hence

```text
P(L>=a)
  ~ (12/pi^2)(a+1)exp(-a).
```

**Proof.** Expand

```text
1/(1+exp(l)) = sum_(n>=1) (-1)^(n-1) exp(-n l)
```

for `l>0`, integrate term by term in the nonnegative Laplace-transform
regime, and extend to `s<1` by dominated convergence. The moment formula is
the classical Fermi-Dirac integral

```text
integral_0^infinity
  l^(k+1)/(1+exp(l)) dl
  = (1-2^(-k-1)) Gamma(k+2) zeta(k+2).
```

The survival expansion follows by integrating each exponential term from `a`
to infinity. Its first term gives the asymptotic.

**Status:** `proved_exact_from_standard_results`.

**Novelty status:** `elementary_derived_formula`. No exact duplicate was
located in the audit, but these formulas are routine consequences of T41 and
classical Fermi-Dirac integrals.

## T43. Trace and Markoff-number moment threshold

Let

```text
T = 2 cosh(L/2).
```

This is the absolute hyperbolic trace associated with the selected geodesic.
Under the annealed law of T41,

```text
E[T^r] < infinity  iff  0<=r<2,
E[T] = 48/pi^2.
```

The same critical exponent holds for McShane selection on every fixed
once-punctured torus. For the modular torus, where the standard trace
coordinate is `3m` for the associated Markoff number `m`, the selected Markoff
number therefore has finite `r`-th moment exactly when `r<2`.

**Proof.** For `l>=0`,

```text
exp(l/2) <= 2 cosh(l/2) <= 2 exp(l/2).
```

Thus the trace moment threshold is the length moment-generating threshold
`s=1` from T42. For the fixed-surface statement, McShane-Rivin's quadratic
counting bound for simple geodesics makes

```text
sum_gamma exp(s ell_X(gamma)) p_X(gamma)
```

finite for `s<1`; for `s>=1`, its infinitely many summands do not tend to
zero. Finally,

```text
2 cosh(l/2)/(1+exp(l)) = exp(-l/2),
```

so T41 gives

```text
E[T] = (12/pi^2) integral_0^infinity l exp(-l/2) dl
     = 48/pi^2.
```

**Status:** `proved_exact_from_standard_results`.

**Novelty status:** `apparently_unrecorded_elementary_corollary`. The audit
did not locate the exact threshold or mean in this sampling language. This is
not a priority claim and requires specialist review, especially for the
modular-torus Markoff normalization.

## T44. A boundary for naive subordination

The McShane weight

```text
w(l)=2/(1+exp(l))
```

is not the Laplace transform of a positive finite measure on
`[0,infinity)`. Therefore it cannot be produced by a naive positive mixture
of pure exponential length penalties.

**Proof.** Bernstein's theorem says that every positive Laplace mixture is
completely monotone. But

```text
w(l) = 1 - l/2 + l^3/24 + O(l^5),
```

so

```text
w'''(0+) = 1/4 > 0.
```

Complete monotonicity would require `w'''<=0`. This is a contradiction.

**Scope warning.** This does not obstruct geometric or Markovian probability
interpretations. In particular, the cusp-gap law and the Labourie-Tan
harmonic-tree process are positive constructions. It only rules out one
overly simple Brownian-time or exponential-mixture ansatz.

**Status:** `proved_exact`.

**Novelty status:** `elementary_observation`; useful as a model obstruction,
not as a standalone discovery claim.

## T45. Generalized McShane identities are probability kernels

For a bordered hyperbolic surface with distinguished boundary of length `L1`,
Mirzakhani's generalized identity has nonnegative terms

```text
sum_{gamma_1,gamma_2} D(L1,ell_1,ell_2)
+ sum_{i,gamma} R(L1,Li,ell_gamma)
= L1.
```

Dividing every term by `L1` defines a probability kernel on the embedded pairs
of pants adjacent to the distinguished boundary. Applying
Weil-Petersson integration to this kernel gives Mirzakhani's volume recursion.
After Laplace transform, Eynard and Orantin proved that the recursion is a
random-matrix loop equation for the Kontsevich model.

This supplies the precise chain of ideas suggested by the blog:

```text
boundary visual measure
  -> random adjacent pair of pants
  -> Weil-Petersson annealing
  -> recursive random surface decomposition
  -> Laplace-transformed matrix-model loop equations.
```

The direct matrix-model bridge here is Eynard-Orantin. The Dijkgraaf-Vafa
correspondence is useful broader motivation for treating matrix models as
dual descriptions of geometry, but it is not needed to prove T40-T45.

**Status:** `standard_theorem` plus probabilistic normalization.

**Novelty status:** `explicitly_known_framework`. Geometric recursion already
adds recursive pants excisions, fatgraph sums, length statistics, and an
interpolation to Kontsevich amplitudes.

## C41. Positive McShane-Kontsevich coupling question

Ask whether the positive Weil-Petersson-annealed McShane pants-selection tree
can be coupled to a specified positive random metric-ribbon-graph object so
that the rooted splitting tree agrees almost surely and an explicit map of
internal length variables agrees in law.

**Why this is nontrivial.** Andersen-Borot-Orantin's geometric recursion
already supplies object-level recursive pants excisions, fatgraph sums, and a
Mirzakhani-to-Kontsevich interpolation. Equality of amplitudes, loop
equations, or genus expansions nevertheless does not automatically provide a
positive finite-size probability coupling. Matrix-model expansions may be
formal, signed, or organized by observables that do not retain the pointwise
McShane conditional law.

**Proposed route.**

1. Specify finite-complexity sample spaces and sigma-algebras for both
   marginals.
2. Write the full joint density of one annealed McShane pants choice using
   Mirzakhani's integration formula and iterate it to a rooted metric tree.
3. Select a genuinely positive metric-ribbon-graph probability law rather
   than a formal matrix integral.
4. State the measurable map between hyperbolic internal lengths and graph
   edge variables.
5. Compare this formulation with the existing geometric-recursion
   interpolation before attempting a coupling proof.

**Falsifier.** A proof that no consistent positive coupling can preserve both
the McShane conditional probabilities and the matrix-model edge variables,
even though their integrated recursions agree.

**Status:** `research_question_novelty_uncertain`. This is not yet a
well-posed conjecture or a literature-new claim.

## Relation to Brownian winding and braids

The Cotler and McShane laws live at different levels:

| Construction | Random object | Exact scalar law |
| --- | --- | --- |
| Cotler | polar heat-kernel angular Fourier coefficients | symmetric Skellam mode proxy |
| McShane on fixed `X` | cusp visual ray / coding-tree path | discrete simple-geodesic law `p_X` |
| McShane plus WP annealing | random punctured torus, then random simple geodesic | density `(12/pi^2)l/(1+exp(l))` |

This suggests a research discipline for the braid project: seek exact
conditional decompositions and annealed transforms before adding simulations.
The matrix model need not be a literal evolving Ginibre matrix. In the
McShane-Mirzakhani setting it appears through moduli-space recursion and its
Laplace-transformed loop equations.

## Literature boundary

- G. McShane, "Simple geodesics and a series constant over Teichmuller
  space," *Inventiones Mathematicae* 132 (1998), 607-632.
- G. McShane and I. Rivin, "Simple curves on hyperbolic tori,"
  arXiv:math/0005220.
- M. Mirzakhani, "Simple geodesics and Weil-Petersson volumes of moduli spaces
  of bordered Riemann surfaces," *Inventiones Mathematicae* 167 (2007),
  179-222.
- B. Eynard and N. Orantin, "Weil-Petersson volume of moduli spaces,
  Mirzakhani's recursion and matrix models," arXiv:0705.3600.
- J. E. Andersen, G. Borot, and N. Orantin, "Geometric recursion,"
  arXiv:1711.04729.
- F. Labourie and S. P. Tan, "The Probabilistic Nature of McShane's
  Identity" (preprint).
- R. Dijkgraaf and C. Vafa, "Matrix Models, Topological Strings, and
  Supersymmetric Gauge Theories," *Nuclear Physics B* 644 (2002), 3-20.

T40 and T45 are direct normalizations of established geometric identities.
T41-T44 are elementary deductions recorded here to make the exact probability
content explicit. `MCSHANE_NOVELTY_AUDIT.md` gives the claim-by-claim review.
It finds no defensible literature-new theorem in this branch; T43 is the best
candidate for an apparently unrecorded elementary corollary.
