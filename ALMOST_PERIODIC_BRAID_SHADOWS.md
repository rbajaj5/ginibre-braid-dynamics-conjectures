# Almost Periodicity for Braid Shadows

## Exact corollary

For `m` pure three-braid blocks, concatenate the three pair-winding
coordinates of each block and reduce modulo a prime:

```text
q_p : P3^m -> F_p^(3m).
```

Let `A1,A2,S` be subsets of the target vector space with
`mu(A1),mu(A2)>=alpha`. Wigderson's finite-field almost-periodicity theorem
gives a subspace `V` satisfying

```text
codim(V) <= C epsilon^-2 log(2/alpha)^4
```

and

```text
|<mu_V*mu_A1*mu_A2,1_S>-<mu_A1*mu_A2,1_S>| <= epsilon.
```

This is a direct specialization of the published theorem. It is not a new
almost-periodicity theorem.

## Why block concatenation matters

One B3 pair-winding vector has dimension three. The theorem's codimension
bound can therefore leave only the zero subspace. Concatenating `m` local
blocks raises the dimension to `3m`, while the codimension bound depends on
density and tolerance rather than directly on `m`. A nontrivial
high-dimensional almost-period space is plausible only when the projected
support remains sufficiently dense.

## Nonabelian obstruction

The pure commutator

```text
[sigma1^2,sigma2^2]
```

has pair-winding vector `(0,0,0)` but standard Dehn-twist matrix

```text
[[13,8],[8,5]],
```

with trace 18. Consequently pair-winding almost-periods organize only the
abelian shadow. A full braid model must retain an ordered nonabelian channel.

## Research target

The unresolved source-specific problem is to prove that local spectral-packet
supports have density bounded away from zero, or satisfy a suitable
small-doubling or high-energy hypothesis, after mod-prime pair-winding
projection. Without that input, almost-periodicity is a rigorous diagnostic
framework rather than a theorem about Ginibre or bridge-generated braids.

No random-number-generator security, knot classification, or asymptotic
spectral claim follows from this note.
