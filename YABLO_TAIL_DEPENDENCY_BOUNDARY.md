# Yablo Tail-Dependency Boundary

## Source

Stephen Yablo's *Paradox without Self-Reference* considers an infinite
sequence in which statement `S_n` says every later statement is untrue:

```text
x_n = AND_{k>n} NOT x_k.
```

The dependency graph has no directed cycle, but it has infinite forward
chains. Primary source: https://www.mit.edu/~yablo/pwsr.pdf

## T75: bounded-horizon escape

For the length-`N` operator

```text
(F_N x)_n = AND_{n<k<=N} NOT x_k,
```

where the empty conjunction is true:

1. `F_N` has the unique fixed point `x^(N)=(0,...,0,1)`.
2. If `M>N`, the restriction of `x^(M)` to its first `N` coordinates is all
   zero and therefore differs from `x^(N)`.
3. Each fixed coordinate converges to zero as the horizon tends to infinity.
4. The coordinatewise all-zero limit violates every infinite equation.
5. The infinite system has no Boolean solution.

### Proof

The final finite equation forces `x_N=1`. Every earlier right side includes
`NOT x_N`, so every earlier coordinate is zero. This proves finite existence,
uniqueness, restriction incompatibility, and coordinatewise convergence.

For the infinite system, suppose `x_n=1`. Its equation forces every later
value to zero. Then all values later than `n+1` are zero, so the next equation
forces `x_(n+1)=1`, contradicting the forced value zero. Thus all values would
have to be zero. But then every tail conjunction is true and every value is
forced to one, another contradiction.

## Systems interpretation

A dependency relation can be acyclic yet fail to support infinite recursive
evaluation when it is not well-founded in the evaluation direction.
Bounded-horizon checks may all return unique answers while their terminal
conditions migrate outward and prevent a compatible infinite limit.

For actor or runtime-assurance models, this separates:

- finite-horizon satisfiability;
- compatibility under horizon extension;
- a terminal, discounting, or well-foundedness condition.

This is a logic boundary, not a knot theorem. It does not alter any braid,
Ginibre, Pardon, or stochastic-winding claim in this repository.

## Provenance and novelty

T75 is a direct finite-truncation corollary of Yablo's published construction.
The explicit compatibility fixture is useful engineering bookkeeping. No
literature novelty is claimed.
