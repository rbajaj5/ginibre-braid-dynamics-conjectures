# Why General Conway Positivity Does Not Prove C47

## Setup

Dunfield--Tiozzo Conjecture 7.10 concerns a positive three-braid word
`w` of length `2m` whose closure is a knot. If

```text
det(B_t(w)-I) = t^m f(t+t^-1)
```

and

```text
h(y) = Re(i^-m f(iy)) = sum_k b_k y^(m-2k),
```

the conjecture says every `b_k` is positive.

The Conway polynomial of any positive-braid knot has positive coefficients,
with additional general coefficient bounds quoted in Section 6 of the paper.
It is therefore natural to ask whether those general facts already imply
C47. They do not.

## Exact Obstruction

Let `K_q` be the connected sum of `q` positive trefoils. Multiplicativity of
the Conway polynomial under connected sum gives

```text
Conway_Kq(z) = (1+z^2)^q.
```

This is a positive-braid family, and its Conway coefficients are
`C(q,j)`, the lower edge of the general coefficient interval quoted in the
paper.

Set `x=t+t^-1`. The relation between the normalized Alexander and Conway
variables is `z^2=x-2`, while the three-braid determinant contributes the
factor `x+1`. Applying exactly the polynomial transform from Conjecture 7.10
to this coefficient family gives

```text
f_q(x) = (x+1)(x-1)^q.
```

The coefficient of `x^(q+1-2k)` is

```text
C(q,2k)-C(q,2k-1).
```

After the sign in the definition of `h`, this becomes

```text
b_k = (-1)^k [C(q,2k)-C(q,2k-1)].
```

For `k=1`,

```text
b_1 = -[C(q,2)-C(q,1)] = -q(q-3)/2.
```

Therefore `b_1=0` at `q=3` and `b_1<0` for every `q>=4`.

## Interpretation

This is not a counterexample to C47. The family demonstrates that the
coefficient properties shared by positive braids of arbitrary braid index are
insufficient to force the conclusion. The positive-three-braid hypothesis
must supply additional restrictions. Indeed, braid index under connected sum
obeys `b(K#L)=b(K)+b(L)-1`, so the connected sum of `q` trefoils has braid
index `q+1`; the nonpositive cases beginning at `q=3` cannot be three-braid
knot closures.

The connected-sum braid-index input is the Composite Braid Theorem of
Birman--Menasco; the repository references its published erratum.

The proof search should now focus on:

1. inequalities on Conway coefficients special to braid index three;
2. invariant cones preserved by the two polynomial Burau generators;
3. restrictions coming from the positive B3 Garside normal form; or
4. a deletion-contraction recurrence that preserves transformed positivity.

The exact generated table is in
`results/conway_bound_obstruction/CONWAY_BOUND_OBSTRUCTION_REPORT.md`.

## Novelty Boundary

The calculation is exact. Because C47 was published only recently, a targeted
search did not find this particular trefoil-sum no-go observation. Its inputs
are nevertheless elementary consequences of standard Conway
multiplicativity and braid-index additivity.

**Novelty classification:**
`apparently_unrecorded_proof_strategy_observation`.

This is useful evidence about how not to prove C47, not a claim of a new
topological theorem. See `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`.
