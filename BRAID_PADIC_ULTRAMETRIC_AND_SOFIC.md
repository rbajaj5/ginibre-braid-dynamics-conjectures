# A Congruence Ultrametric and Sofic Approximation for B3

## Faithful arithmetic signature

Let

```text
Phi(w) = (rho(w), exp(w)) in SL(2,Z) x Z,
```

where `rho` is the standard Dehn-twist representation and `exp` is the total
Artin exponent sum. T68 proves that `Phi` is faithful on `B3`.

Fix a prime `p`. For each integer `r>=1`, define

```text
K_r = ker(B3 -> SL(2,Z/p^r Z) x Z/p^r Z).
```

Set `K_0=B3`. Every `K_r` is finite-index and normal, and

```text
K_(r+1) subset K_r.
```

If an element lies in every `K_r`, all entries of `rho(w)-I` and the integer
`exp(w)` are divisible by every power of `p`. They are therefore zero.
Faithfulness of `Phi` then gives

```text
intersection_r K_r = {1}.
```

## Exact ultrametric

For distinct `x,y`, let

```text
nu_p(x,y) = max {r>=0 : x^-1 y belongs to K_r}
d_p(x,y) = p^(-nu_p(x,y)),
```

and set `d_p(x,x)=0`. Nestedness gives the strong triangle inequality:

```text
d_p(x,z) <= max(d_p(x,y),d_p(y,z)).
```

Left invariance is immediate. Right translation conjugates `x^-1 y`;
normality of every `K_r` preserves its depth. Thus `d_p` is a bi-invariant
ultrametric on `B3`.

The metric completion is the closure of `Phi(B3)` in

```text
SL(2,Z_p) x Z_p.
```

It should not be called automatically pro-p: the level-one matrix image can
contain non-p torsion inherited from `SL(2,F_p)`.

## Canonical sofic approximation

Let `B3` act by left multiplication on each finite quotient `B3/K_r`.
These are exact actions, not approximate multiplication tables. For every
nonidentity `g`, separation of the chain gives an `r_0` such that
`g` is not in `K_r` for all `r>=r_0`. Normality then implies that left
multiplication by `g` has no fixed points on `B3/K_r`. The quotient actions
therefore form a canonical sofic approximation.

This is the standard residual-finiteness construction specialized to the T68
faithful signature. It is not a new theorem about sofic groups.

Congruence subgroups defined through integral Burau representations are
already studied in the braid-group literature. The contribution here is a
reproducible specialization that adjoins the exponent coordinate needed to
separate the central kernel of this particular `SL(2,Z)` shadow. It is not a
claim of a new congruence-subgroup theory.

## Entropy boundary

Sofic entropy belongs to a measure-preserving or topological group action
together with a sofic approximation. It is not an invariant of one braid
word. The present result supplies the finite models; a source-specific entropy
question still requires a stationary braid process, subshift, or other
declared `B3` action.

## Research target

For a stationary packet process, compare along this congruence approximation:

1. the Shannon entropy of mod-prime pair-winding blocks;
2. the residual entropy in the Dehn-matrix coordinate; and
3. the entropy retained after adjoining the central exponent coordinate.

The commutator and central-kernel fixtures show that all three channels can
carry different information. No Ginibre entropy law is proved here.
