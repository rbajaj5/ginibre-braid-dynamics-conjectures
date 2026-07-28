# B3 p-Adic Ultrametric and Sofic Report

## T70 exact result

The T68 signature

```text
Phi(w) = (rho(w), exp(w)) in SL(2,Z) x Z
```

is faithful. For a prime `p`, reduce both coordinates modulo `p^r`, let
`K_r` be the kernel for `r>=1`, and set `K_0=B3`. The `K_r` form a nested
separating chain of finite-index normal subgroups. Therefore

```text
d_p(x,y) = p^(-max{r : x^-1 y in K_r})
```

is an exact bi-invariant ultrametric on `B3`.

The finite left-regular actions on `B3/K_r` are exact homomorphisms and
separate every nonidentity element. They consequently form a canonical sofic
approximation. This is a specialization of the standard
residually-finite-implies-sofic construction, not a new soficity theorem.
Integral-Burau congruence subgroups of braid groups are already studied in
the literature. The repository contribution is the explicit separating
matrix-plus-exponent specialization and its exact fixtures.

## Why the exponent channel matters

The central word

```text
(sigma1 sigma2)^6
```

has identity Dehn matrix but exponent sum 12. Its measured depths relative to
the identity are:

- `p=2`: depth **2**, distance **1/4**;
- `p=3`: depth **1**, distance **1/3**;
- `p=5`: depth **0**, distance **1**.

A matrix-only congruence metric would incorrectly assign distance zero to
this nontrivial braid.

## Finite-quotient size boundary

The output table records

```text
|SL(2,Z/p^r Z) x Z/p^r Z| = p^(4r-2)(p^2-1).
```

This is an ambient codomain size, not a claim that the B3 image has that
order. The matrix and exponent coordinates can satisfy compatibility
relations. No quotient order was inferred without enumeration or proof.

## Sofic entropy boundary

Sofic entropy is attached to a specified action or stationary process, not to
an isolated braid word. This branch supplies a canonical finite-model
sequence. It does not assign sofic entropy to the Ginibre, GOE/GUE, or bridge
sources because no measure-preserving B3 action or stationary braid subshift
has yet been fixed.

## C54 research question

For a declared stationary spectral-packet process or braid subshift, does
sofic entropy along the congruence quotients decompose into:

1. a mod-prime pair-winding contribution;
2. a nonabelian Dehn-holonomy residual; and
3. a central exponent contribution?

The question becomes meaningful only after the action, measure, and
approximation convention are fixed.

## Literature boundary

- Appel, Bloomquist, Gravel, and Holden:
  https://arxiv.org/abs/2011.13876
- Bloomquist, Patzt, and Scherich:
  https://arxiv.org/abs/2209.09889
- Bowen on sofic actions:
  https://arxiv.org/abs/0804.3582
- Kerr and Li on sofic entropy:
  https://arxiv.org/abs/1005.0399

## Scope

- All arithmetic in this package is exact integer or rational arithmetic.
- No simulation, GPU run, or knot validation was used.
- T70 is standard-derived and is not presented as a literature-new theorem.
- The completion is a closure in `SL(2,Z_p) x Z_p`, not automatically a
  pro-p group.
- Existing knot counts and topology statuses are unchanged.
