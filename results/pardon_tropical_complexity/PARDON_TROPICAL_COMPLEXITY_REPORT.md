# Pardon-Lee-Tropical Complexity Profile Check

## Exact Identities

For both proved positive-B3 families,

```text
Alexander span = Rasmussen s = positive word length - 2.
```

For `T(3,n)`, Pardon's published torus-parameter contribution is
`min(3,n)/160`, so it is constant at `3/160` for `n>=3` even
while the other displayed quantities grow linearly. This says
only that the published lower bound does not detect that growth;
it does not say the actual distortion is bounded.

For a canonical cable with winding `p`,

```text
Newt(Delta_cable)
  = Newt(Delta_T(p,q)) + p Newt(Delta_K),
span(Delta_cable)
  = (p-1)(q-1) + p span(Delta_K).
```

This is the one-dimensional Newton-polytope, or elementary
tropical-support, form of the standard satellite Alexander
formula. Pardon independently supplies the geometric lower bound
`distortion(K_(p,q)) >= p/160` for a nontrivial companion.

## Regression Scope

- Two-block parameter box: `0 <= a,b <= 12`
- Two-block rows: `169`
- Torus powers: `2 <= n <= 60`, `gcd(3,n)=1`
- Torus rows: `39`
- Canonical cable fixtures: `81`
- Positive-B3 profile identities passed: `true`
- Cable Newton identities passed: `true`

## Interpretation

The tables are exact arithmetic regression fixtures for T60-T61.
They do not estimate minimal distortion and do not identify knots.
Newton support can disprove polynomial equality when intervals
differ, but equal intervals do not imply equal polynomials or
equivalent knots. KKT conditions apply only to the local convex
subproblems described in `PARDON_LEE_TROPICAL_COMPLEXITY.md`.
