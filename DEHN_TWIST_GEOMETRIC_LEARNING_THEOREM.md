# Dehn-Twist Geometric-Learning Interface

## Exact statements

Let

```text
A = [[1,1],[0,1]], B = [[1,0],[-1,1]]
```

be the standard Dehn-twist representation of the `B3` generators.

1. Every linear map between standard feature channels that is equivariant
   under both generators has the form `K tensor I_2`. An equivariant affine
   translation is zero.
2. The four anchored traces
   `tr(M), tr(MA), tr(MB), tr(MAB)` recover every `2x2` matrix `M` exactly.
3. The pair `(rho(w), exp(w))`, where `exp` is total exponent sum, is faithful
   on `B3`.
4. The commutator `[sigma1,sigma2]` has zero value under every additive
   homomorphism from `B3`, but has matrix `[[1,1],[1,2]]`, with hyperbolic
   trace three.

## Proofs

Write `L=[[x,y],[z,w]]`. The equation `LA=AL` gives `z=0,w=x`, and
`LB=BL` gives `y=0`. The common fixed subspace of `A` and `B` is zero, proving
the affine statement. Applying the same calculation to each channel block
gives `K tensor I_2`.

For `M=[[a,b],[c,d]]`, let the four traces be `(t0,tA,tB,tAB)`. Direct
multiplication gives

```text
c=tA-t0, b=t0-tB, d=tAB+b-c, a=t0-d.
```

The standard homology representation has

```text
ker(rho) = <(sigma1 sigma2)^6>.
```

The kernel generator has exponent sum 12. If two matrix-plus-exponent
signatures agree, their quotient is the `k`th power of this generator and
has exponent sum `12k=0`; hence `k=0`.

Finally, the abelianization of `B3` is total exponent sum, so every additive
homomorphism kills the commutator subgroup. Direct multiplication evaluates
the displayed commutator as `[[1,1],[1,2]]`. A word ledger with unequal
generator weights also vanishes on this fixture, although such unequal
weights do not themselves respect the braid relation.

## Scope

These are exact consequences of standard `B3` and `SL(2,Z)` facts. No
literature-new theorem is claimed. The five-scalar signature is faithful for
braid elements, not invariant under Markov stabilization and therefore not a
complete invariant of closure knots. The additive-versus-holonomy fixture is
a structural analogy to geometric arbitrage, not a market model or an
arbitrage result.
