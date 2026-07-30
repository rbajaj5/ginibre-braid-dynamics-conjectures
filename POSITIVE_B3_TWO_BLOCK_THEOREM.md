# Positive B3 Two-Block Coefficient Theorem

## Statement

For nonnegative integers `a,b`, consider the positive three-braid

```text
w(a,b) = sigma_1^(2a+1) sigma_2^(2b+1).
```

Its permutation is a 3-cycle, so its standard closure is a knot. Let `h_(a,b)`
be the polynomial in Dunfield--Tiozzo Conjecture 7.10. Every coefficient of
`h_(a,b)` is strictly positive.

More precisely, define

```text
V_n(y) = sum_(k=0)^floor(n/2) C(n-k,k)y^(n-2k).
```

For `b>=1`,

```text
h_(a,b)(y) = V_a(y)V_(b+1)(y) + V_(a-1)(y)V_(b-2)(y),
```

where a term with a negative index is zero. For `b=0`,

```text
h_(a,0)(y) = V_(a+1)(y).
```

## Proof

Let `U_n` denote the Chebyshev polynomial of the second kind, normalized by

```text
U_0(x/2)=1,
U_1(x/2)=x,
U_n(x/2)=xU_(n-1)(x/2)-U_(n-2)(x/2).
```

The normalized Alexander polynomial of the `(2,2r+1)` torus knot, written in
the coordinate `x=t+t^-1`, is

```text
delta_r(x)=U_r(x/2)-U_(r-1)(x/2).
```

The closure of `w(a,b)` is the connected sum of the corresponding two torus
knots. Alexander-polynomial multiplicativity and the three-braid determinant
factor therefore give

```text
f_(a,b)(x)=(x+1)delta_a(x)delta_b(x).
```

Directly from the displayed formula for `U_n`,

```text
i^(-n) U_n(iy/2) = V_n(y),
```

and the recurrence becomes

```text
V_(n+1)=yV_n+V_(n-1).
```

Set `A=V_a`, `A'=V_(a-1)`, `B=V_b`, and `B'=V_(b-1)`. Since

```text
delta_a(iy)=i^a(A+iA'),
delta_b(iy)=i^b(B+iB'),
```

taking the real part in the definition of `h`, with `m=a+b+1`, gives

```text
h_(a,b)=AB'+A'B+y(AB-A'B').
```

For `b>=1`, group the terms and use the recurrence:

```text
h_(a,b)
 = A(yB+B') + A'(B-yB')
 = V_a V_(b+1) + V_(a-1)V_(b-2).
```

When `b=0`, the same direct calculation gives `h_(a,0)=V_(a+1)`.

Every displayed coefficient of every `V_n` is positive. The first product
contains every allowed parity degree except possibly the constant term. That
exception occurs only when `a` is odd and `b` is even; then the second product
has a positive constant term. Hence every coefficient of `h_(a,b)` is
strictly positive.

## Scope

This proves Conjecture 7.10 for the two-block family only. It does not prove
the full conjecture for arbitrary positive three-braid words.

The argument is elementary once the torus-knot Alexander formula and
connected-sum factorization are supplied. Morton's 1979 split-braid result and
Murasugi's closed-three-braid classification make that topological
decomposition classical. A targeted search did not find the displayed
`h_(a,b)` formula in the coordinates of the 2025 conjecture.

**Novelty classification:**
`apparently_unrecorded_specialization_pending_specialist_confirmation`.

This is not a claim of publication-level novelty. The exact boundary,
sources, citation-graph check, and search limitations are recorded in
`POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`.
