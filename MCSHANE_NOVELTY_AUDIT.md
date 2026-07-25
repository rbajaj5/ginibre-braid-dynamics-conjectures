# Novelty Audit: McShane Probability Deductions

## Scope and standard

This audit was completed on 2026-07-25. It asks a narrower question than
whether T40-T45 are mathematically correct:

> Which statements are established in the literature, which are immediate
> corollaries of established formulas, and which might contain an unrecorded
> observation?

The search covered McShane identities, Mirzakhani's unfolding formula,
probabilistic interpretations of McShane's identity, simple-geodesic
counting, trace and Markoff coordinates, geometric recursion, and the
Mirzakhani-Kontsevich matrix-model correspondence.

No finite literature search proves novelty. The classifications below are
conservative and should be reviewed by a specialist before any priority
claim.

## Verdict

| ID | Mathematical status | Novelty status | Audit conclusion |
| --- | --- | --- | --- |
| T40 | Correct | `explicitly_known` | McShane's identity gives the normalized masses directly. Labourie-Tan explicitly develops the probability interpretation. |
| T41 | Correct | `immediate_corollary` | The density is Mirzakhani's published unfolding integrand divided by her published volume calculation. The probability packaging may be convenient, but it is not a safe novelty claim. |
| T42 | Correct | `elementary_derived_formula` | The transform, zeta moments, and survival expansion follow routinely from T41 and the classical Fermi-Dirac integral. No exact duplicate was located, but this is not substantive evidence of research novelty. |
| T43 | Correct | `apparently_unrecorded_elementary_corollary` | The critical exponent combines the trace-length relation with the exponential McShane weight and McShane-Rivin quadratic counting. No verbatim statement was located. It is the best candidate for a short note, but it remains a low-complexity corollary pending expert review. |
| T44 | Correct | `elementary_observation` | The derivative test and Bernstein theorem immediately rule out a positive exponential mixture. This is useful model hygiene, not a credible standalone discovery claim. |
| T45 | Correct | `explicitly_known_framework` | Mirzakhani's generalized identity and integration recursion are standard. Eynard-Orantin identify the matrix-model loop equations. Andersen-Borot-Orantin go further with geometric recursion and interpolation to Kontsevich amplitudes. |
| C41 | Not yet a theorem statement | `research_question_novelty_uncertain` | Existing geometric recursion already supplies recursive excisions, fatgraph expansions, and Mirzakhani-to-Kontsevich interpolation. A stronger positive probability coupling may still be interesting, but the current wording does not define enough structure to support a novelty claim or a proof attempt. |

## Claim-by-claim findings

### T40: fixed-surface probability

This is classical. McShane's identity states

```text
sum_gamma 1/(1+exp(ell_X(gamma))) = 1/2.
```

Multiplication by two produces a probability mass function. Labourie and Tan
make the probabilistic nature explicit using harmonic measure on a coding
tree and state that their article contains no new results. T40 should remain
`standard_theorem`.

### T41: annealed selected-length density

Mirzakhani introduces the cover of pairs `(X,gamma)` and proves

```text
integral_(M_(1,1)) sum_gamma f(ell_X(gamma)) dVol_WP
  = integral_0^infinity ell f(ell) d ell
```

for the relevant orbit sum. She then substitutes
`f(ell)=1/(1+exp(ell))` and obtains

```text
Vol_WP(M_(1,1))
  = 2 integral_0^infinity ell/(1+exp(ell)) d ell
  = pi^2/6.
```

Choosing a surface from normalized Weil-Petersson measure and then a geodesic
with twice the McShane weight merely normalizes this same measure. Therefore

```text
q(ell) = (12/pi^2) ell/(1+exp(ell))
```

is best described as an immediate probability corollary of Mirzakhani's
calculation, not a new theorem.

### T42: transforms and moments

Once T41 is written down, the expansion

```text
1/(1+exp(ell))
  = sum_(n>=1) (-1)^(n-1) exp(-n ell)
```

and the classical Fermi-Dirac integral give the displayed moment-generating
function, moments, and survival tail. Searches did not locate the exact
constants `18 zeta(3)/pi^2` and `7 pi^2/10` in a McShane paper. That absence
does not elevate routine integration to a research theorem. The appropriate
description is `elementary_derived_formula`.

### T43: trace and Markoff moments

The threshold follows from

```text
2 cosh(ell/2) asymptotic to exp(ell/2)
```

and the McShane tail. On a fixed punctured torus, McShane-Rivin's quadratic
simple-geodesic counting controls the sum below the critical exponent, while
at and above the exponent the individual summands fail to tend to zero.
Hines also records the standard trace-coordinate form of McShane's identity.

No source located in this audit states the exact selected-trace moment
threshold or `E[T]=48/pi^2` in this probabilistic packaging. This is the
strongest candidate for an unrecorded observation in the group, but it is
still a short corollary of standard results. It should be presented to a
specialist as:

> an apparently unrecorded elementary consequence, with no priority claim.

For the modular torus, the Markoff-number wording also requires the trace
normalization and multiplicity convention to be stated explicitly.

### T44: positive-mixture obstruction

Bernstein's theorem characterizes positive Laplace mixtures by complete
monotonicity. Since

```text
2/(1+exp(ell)) = 1 - ell/2 + ell^3/24 + O(ell^5),
```

the positive third derivative at zero violates complete monotonicity. The
argument is sound. It is a generic one-line obstruction once the question is
asked, so it should be treated as an elementary modeling observation.

### T45 and C41: matrix models and pathwise coupling

The literature boundary is stronger than the first repository draft
suggested:

1. Mirzakhani's generalized identity gives recursive adjacent-pants terms and
   Weil-Petersson volume recursion.
2. Eynard-Orantin identify the Laplace-transformed recursion with matrix-model
   loop equations.
3. Andersen-Borot-Orantin's geometric recursion proceeds by successive
   excision of embedded pairs of pants, includes sums over fatgraphs, computes
   length statistics, and explicitly interpolates Mirzakhani initial data to
   Kontsevich amplitudes.

Thus, "upgrade equality of recursions to a pathwise object" is too broad:
substantial object-level recursive structure already exists.

The potentially distinct question is whether there is a **positive
probability coupling** with all of the following properties:

- one marginal is an iterated, normalized McShane conditional selection law;
- the other marginal is a specified positive metric-ribbon-graph law;
- the rooted splitting tree agrees almost surely;
- a stated map identifies internal hyperbolic lengths with graph edge
  variables in law.

Before C41 can be called a conjecture, the sample spaces, sigma-algebras,
normalizations, finite-complexity truncations, and marginal laws must be
specified. Matrix integrals and genus expansions are not automatically
positive probability measures.

## What can honestly be claimed

The repository now contains:

1. a correct, self-contained probabilistic repackaging of the punctured-torus
   McShane-Mirzakhani calculation;
2. exact transform and moment consequences that appear useful for comparison
   with winding and random-matrix observables;
3. an apparently unrecorded elementary trace-moment corollary worth asking a
   specialist to check;
4. a clearly stated obstruction to one naive positive-mixture model;
5. a research question about positive couplings that still needs formal
   definition.

It does **not** currently contain a defensible literature-new theorem in this
McShane branch.

## Primary sources

- G. McShane, ["Simple geodesics and a series constant over Teichmuller
  space"](https://doi.org/10.1007/s002220050235), *Inventiones Mathematicae*
  132 (1998), 607-632.
- M. Mirzakhani, ["Simple geodesics and Weil-Petersson volumes of moduli
  spaces of bordered Riemann
  surfaces"](https://doi.org/10.1007/s00222-006-0013-2), *Inventiones
  Mathematicae* 167 (2007), 179-222.
- G. McShane and I. Rivin, ["Simple curves on hyperbolic
  tori"](https://arxiv.org/abs/math/0005220).
- F. Labourie and S. P. Tan, ["The Probabilistic Nature of McShane's
  Identity"](https://math.univ-cotedazur.fr/~labourie/preprints/pdf/BowditchGD.pdf).
- B. Eynard and N. Orantin, ["Weil-Petersson volume of moduli spaces,
  Mirzakhani's recursion and matrix
  models"](https://arxiv.org/abs/0705.3600).
- J. E. Andersen, G. Borot, and N. Orantin, ["Geometric
  recursion"](https://arxiv.org/abs/1711.04729).
- R. Hines, ["An infinite product on the Teichmuller space of the
  once-punctured torus"](https://arxiv.org/abs/2001.05557).

## Specialist review questions

1. Is the annealed density in T41 stated explicitly anywhere as a sampled
   geodesic law, rather than only as Mirzakhani's unfolded measure?
2. Has the trace or Markoff-coordinate critical moment exponent in T43 been
   recorded under McShane sampling?
3. Which trace normalization and multiplicity convention is standard for the
   modular-torus Markoff statement?
4. Does geometric recursion already imply a positive probabilistic object
   satisfying any meaningful subset of the proposed C41 marginals?
5. Is there a natural finite-complexity metric-ribbon-graph probability law
   against which a positive coupling question can be made precise?
