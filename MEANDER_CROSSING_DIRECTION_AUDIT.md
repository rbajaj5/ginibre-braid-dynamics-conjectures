# Meander Crossing-Number Direction Audit

## Source

Owad and Tsvietkova, *Random Meander Model for Links*, Discrete &
Computational Geometry 72 (2024), 1417-1436:

- https://arxiv.org/abs/2205.03451
- https://doi.org/10.1007/s00454-024-00663-9

## Printed Statement

The paragraph before Question 4.8 says that extending the knot-counting
argument to links requires a bound on the crossing count of a meander
presentation in terms of the link's crossing number. In the notation used
there, this is the direction

```text
m(L) <= F(c(L), r, ...).
```

Question 4.8 then asks for an upper bound on the minimal crossing number
`c(L)` given the meander-diagram crossing count `m(L)`. Read literally, that
direction already has the universal bound

```text
c(L) <= m(L),
```

because minimal crossing number is the minimum over all diagrams and the
declared meander diagram is one such diagram.

The same wording appears in both arXiv v2 and the published journal version.
A later author presentation phrases the goal as finding a bound on meander
link crossing number in terms of crossing number, which agrees with the
preceding paragraph's converse direction:

- https://sites.rutgers.edu/anastasiia-tsvietkova/wp-content/uploads/sites/265/2025/02/FOCM_25min.pdf

## Audit Decision

There are two distinct targets:

1. **Literal printed direction.** `c(L) <= m(L)` is immediate and does not
   justify a computational research program.
2. **Contextual intended direction.** An upper bound for the least meander
   presentation size in terms of ordinary minimal crossing number would
   support the counting argument and appears nontrivial.

The repository must not silently substitute the second statement for the
first. `LQ2` is retained as a published question with a direction ambiguity
and moved below the well-specified symbolic targets until its intended
quantifiers and invariant are frozen.

## Required Formulation Gate

Before enumeration, define

```text
mu_r(L) = minimum m such that L has an (r,m)-meander presentation,
```

or another explicit meander complexity. Then ask for a bound such as

```text
mu_r(L) <= F_r(c(L), number_of_components(L)).
```

The definition must specify whether `r` is fixed, minimized, or allowed to
depend on `L`. Catalan enumeration can test a frozen finite formulation, but
diagram simplification cannot resolve an ambiguity in the invariant itself.

## Status

- Printed Question 4.8 solved by this audit: `false`
- Literal inequality newly discovered: `false`
- Intended converse proved: `false`
- Ranking changed: `true`
- Computation launched: `false`
