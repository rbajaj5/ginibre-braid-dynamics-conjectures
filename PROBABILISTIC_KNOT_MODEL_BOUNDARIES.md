# Probabilistic Knot Model Boundaries

## Why the model comes first

There is no model-independent probability that a random diagram is an
unknot. Each construction first places a probability law on geometric or
combinatorial data and then pushes that law to diagrams, braids, links, or
knot types. Different starting laws generally induce different knot
distributions.

The MathOverflow discussion on probabilistic knot theory contains several
distinct models:

| Model | Random object | Map to topology | Main boundary |
|---|---|---|---|
| Fixed planar shadow | Independent over/under choices at fixed crossings | Resolve the shadow | Depends strongly on the chosen shadow |
| Random braid word | Random walk in a chosen braid generating set | Take a specified closure | Often produces links; depends on generators, step law, and closure |
| Random polygon or lattice walk | Vertices or edges in three dimensions | Close the polygon | Geometry and self-avoidance determine the law |
| Chebyshev billiard diagram | Diagram parameters and crossing signs | Interpret the resulting diagram | Samples a restricted diagram family |
| Matrix eigenvalue dynamics | Matrix-valued stochastic path | Follow collision-free eigenvalues in configuration space | Requires a tracking convention and a no-collision regime |

Alexander's theorem does not identify these models. The fact that every knot
is a braid closure is an existence statement, not a measure-preserving
correspondence, and braid presentations are nonunique.

## The Brownian-matrix proposal

The 2015 project proposal uses independent Brownian matrix entries and follows
the planar eigenvalue trajectories of a non-Hermitian matrix. On an interval
with no spectral collisions, the trajectory lies in an unordered
configuration space and determines a braid after endpoint and labeling
conventions are fixed.

This is not the same as choosing braid generators independently. The induced
word law is constrained by:

1. eigenvalue repulsion and nonnormal sensitivity;
2. continuity of the matrix path;
3. the geometry of the discriminant locus;
4. the choice of projection used to extract crossings; and
5. endpoint conditioning when a bridge or loop is required.

Pairwise winding numbers are useful abelian shadows of this law, but they do
not retain noncommuting order. In particular, a pure-braid commutator can have
zero pair winding while remaining nontrivial.

## Representation-theoretic comparison

Finite-dimensional representations give a principled way to compare two
random-braid models before attempting closure recognition. If `mu` and `nu`
are two probability laws on a braid group and `rho` is a unitary
`d`-dimensional representation, then its normalized character satisfies

```text
phi_rho(beta) = Tr(rho(beta))/d,
|phi_rho(beta)| <= 1.
```

Consequently,

```text
TV(mu, nu)
  >= (1/2) |E_mu[phi_rho] - E_nu[phi_rho]|.
```

This is the standard bounded-test-function inequality for total variation.
It is not a new theorem, but it turns a representation shadow into a rigorous
certificate that two proposed braid generators do not have the same law.
A family of characters can provide progressively stronger finite tests
without claiming to recover the full braid or knot distribution.

Etingof et al.'s *Introduction to Representation Theory* supplies the
foundational language of representations, characters, tensor products, and
symmetric-group representations used in this comparison. The linked volume
does not itself develop braid groups, braid monodromy, Hecke algebras, or
anyon representations, so it is not direct support for topological quantum
computing claims.

## Research boundary

A defensible future comparison should declare:

1. the probability space on paths or words;
2. the braid extraction and endpoint convention;
3. whether the closure is conditioned to be one component;
4. the representation or invariant used as a shadow; and
5. which conclusions concern the shadow, the braid, the closure, or the knot
   type.

No result in this repository currently identifies the matrix-eigenvalue braid
law with a standard random-walk law on a braid group. No unknot probability
is transferred between the models in the table.
