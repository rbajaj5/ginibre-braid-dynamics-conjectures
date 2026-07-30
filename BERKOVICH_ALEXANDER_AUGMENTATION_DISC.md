# Berkovich Alexander Augmentation Disc

## T79: the open augmentation disc is Alexander-zero-free

Let `K` be a knot and let `Delta_K(t)` be any integral Laurent
normalization of its Alexander polynomial. For every prime `p` and every
point `x` of the Berkovich open disc

```text
|t-1|_x < 1
```

over `Q_p`,

```text
|Delta_K(t)|_x = 1.
```

Consequently `Delta_K` has no zero in this disc, and a square Alexander
presentation is analytically invertible there.

## Proof

Multiply by a power of `t` to clear negative exponents. This changes neither
zeros nor absolute values on the disc because the ultrametric inequality
gives `|t|_x=|1+(t-1)|_x=1`.

Write the resulting polynomial at `t=1+u` as

```text
P(1+u) = P(1) + b_1 u + ... + b_d u^d,
```

where every `b_j` is integral. The knot normalization gives

```text
P(1)=Delta_K(1)=+-1.
```

Thus `|P(1)|_p=1`, while every nonconstant term has norm strictly below one
whenever `|u|_x<1`. The strong triangle inequality therefore gives
`|P(1+u)|_x=1`.

Equivalently, every closed Berkovich subdisc of radius `r<1` has Gauss norm
one and contains no Alexander zero.

## Relation to T76

T76 says algebraically that the Alexander module vanishes after localization
at `(p,t-1)` and modulo every power of that maximal ideal. T79 is the
non-Archimedean analytic geometry of the same obstruction: the entire open
augmentation branch of the Berkovich line is disjoint from Alexander
support.

The Berkovich closed disc is an `R`-tree built from nested discs. Congruence
depths therefore acquire a geometric interpretation as common initial
segments in the branch toward `t=1`.

## Scope

This is a standard-derived analytic restatement of
`Delta_K(1)=+-1`. It does not:

- distinguish prime from composite knots;
- see Alexander-polynomial-one knots;
- strengthen the Alexander polynomial as a knot invariant;
- make the Habiro completion into an affinoid algebra; or
- identify the repository's whole braid congruence tree with a Berkovich
  analytic space.

The notes of Murayama from Jonsson's Berkovich-spaces course provide the
multiplicative-seminorm definition, the closed-disc tree structure, residue
fields, and spectral-radius background used in this interpretation.
