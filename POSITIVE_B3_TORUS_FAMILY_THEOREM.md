# Positive B3 Torus-Family Coefficient Theorem

## Statement

Let `n` be a positive integer not divisible by three. The closure of

```text
(sigma_1 sigma_2)^n
```

is the torus knot `T(3,n)`, and it satisfies Dunfield--Tiozzo Conjecture 7.10.

## Proof

For this word, direct multiplication in the reduced Burau representation, or
the standard torus-knot Alexander formula, gives

```text
g_n(t) = det(B_t((sigma_1 sigma_2)^n)-I)
       = 1+t^n+t^(2n).
```

Writing `x=t+t^-1`,

```text
t^(-n)g_n(t) = 1+t^n+t^(-n) = 1+S_n(x),
```

where

```text
S_n(x)=t^n+t^(-n)=2T_n(x/2)
```

and `T_n` is the Chebyshev polynomial of the first kind.

Define the positive Lucas polynomial by

```text
L_0(y)=2,
L_1(y)=y,
L_n(y)=yL_(n-1)(y)+L_(n-2)(y).
```

The usual explicit formula for `S_n` shows

```text
i^(-n)S_n(iy)=L_n(y).
```

Consequently, taking the real part prescribed in Conjecture 7.10 gives

```text
h_n(y)=L_n(y)                         when n is odd,
h_n(y)=L_n(y)+(-1)^(n/2)             when n is even.
```

Every nonzero coefficient of `L_n` is positive. If `n` is even, its constant
coefficient is 2, so the constant coefficient of `h_n` is either 1 or 3.
Thus every coefficient allowed by the parity of `n` is strictly positive.

The condition `3` not dividing `n` is exactly the condition that `T(3,n)` is
a knot rather than a three-component link. This proves the claim.

## Scope

This proves Conjecture 7.10 for the torus family only. It does not prove the
full conjecture for arbitrary positive three-braid words.

The argument is an elementary consequence of standard torus-knot and
Chebyshev formulas. Alexander and Chebyshev formulas for `T(n,3)` were
published before Conjecture 7.10; the contribution here is the short
translation into the conjecture's `h` coordinates and a reproducible exact
base case.

**Novelty classification:**
`standard_torus_formula_in_new_conjecture_coordinates`.

The repository does not claim this as a substantively new knot-theory
theorem. See `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`.
