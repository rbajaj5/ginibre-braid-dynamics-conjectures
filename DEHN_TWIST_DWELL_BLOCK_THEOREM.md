# Two-Block Dehn-Twist Phase Diagram

## Statement

Use the Dehn-twist/Burau convention

```text
A = rho(sigma_1) = [[1,1],[0,1]],
B = rho(sigma_2) = [[1,0],[-1,1]].
```

For every pair of integers `a,b`,

```text
A^a = [[1,a],[0,1]],
B^b = [[1,0],[-b,1]],
A^a B^b = [[1-ab,a],[-b,1]].
```

Consequently,

```text
det(A^a B^b) = 1,
trace(A^a B^b) = 2-ab.
```

For nonzero `a,b`, the genus-one mapping-class type is:

| Exponent product | Absolute trace | Shadow |
| --- | ---: | --- |
| `ab in {1,2,3}` | `<2` | elliptic/periodic |
| `ab=4` | `=2` | parabolic/reducible |
| `ab<0` or `ab>4` | `>2` | hyperbolic/pseudo-Anosov |

In the hyperbolic cases the stretch factor and entropy are

```text
lambda(a,b) =
    (|2-ab| + sqrt((2-ab)^2-4))/2,

h(a,b) = log(lambda(a,b)).
```

These are properties of the punctured-torus mapping-class shadow. They are not
claims about the knot type, primeness, hyperbolicity, or minimal diagram of the
closed braid.

## Proof

The rank-one twist formula gives `A^a` and `B^b` for arbitrary signed powers.
Multiplying the two displayed triangular matrices gives the formula. The
determinant and trace follow immediately.

For a determinant-one integral torus action, absolute trace less than, equal
to, or greater than two gives the elliptic, parabolic, or hyperbolic genus-one
classification. Solving

```text
x^2 - trace(A^a B^b)x + 1 = 0
```

gives the spectral radius displayed above.

## Fixed Dwell Budget

Assume `ab<0` and fix

```text
L = |a| + |b|.
```

Then `trace=2+|ab|`, and the stretch factor is strictly increasing in
`|ab|`. The integer product at fixed sum satisfies

```text
|ab| <= floor(L^2/4),
```

with equality exactly at the balanced split, up to exchanging the blocks.
Therefore balanced opposite-sign dwell maximizes the homological stretch
factor among all opposite-sign two-block words of absolute length `L`.

## Driver-Motif Consequence

The exact table prevents an easy interpretive mistake:

- `1122` has `ab=4` and is parabolic;
- `1222` has `ab=3` and is elliptic;
- `-1 -1 -1 -2` and `-1 -2 -2 -2` also have `ab=3` and are elliptic;
- `11 -2 -2` has `ab=-4` and is hyperbolic.

Long same-generator dwell and target-motif hits can be useful grammar
features, but sign organization determines whether this two-block
mapping-class shadow stretches.

## Novelty Boundary

The torus Dehn-twist action and trace classification are classical. The
two-block multiplication is elementary and closely related to standard
continued-fraction descriptions of `SL(2,Z)`. The motif translation and
fixed-budget corollary appear useful for this repository, but no
literature-new theorem is claimed.

Relevant sources include:

- Benson Farb and Dan Margalit, *A Primer on Mapping Class Groups*, Chapter 3.
- Sudipta Kolay, "Subgroups of the mapping class group of the torus generated
  by powers of Dehn twists," 2019, [arXiv:1909.07360](https://arxiv.org/abs/1909.07360).
