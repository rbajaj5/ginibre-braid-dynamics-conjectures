# Projective-Character Certificates for Random Braid Laws

## T74: a finite representation lower bound

Let `mu` and `nu` be probability laws on `B3`. Reduce the standard Dehn
matrix representation modulo a prime `p` and let it act on

```text
P^1(F_p),  |P^1(F_p)| = p+1.
```

The normalized permutation character is

```text
phi_p(beta) = #Fix(rho_p(beta) on P^1(F_p)) / (p+1).
```

Because `0<=phi_p<=1`, the indicator-test characterization of total
variation gives the sharper bound

```text
TV(mu,nu)
 >= |E_mu[phi_p] - E_nu[phi_p]|.
```

This is an exact certificate that two proposed braid generators induce
different laws. It requires neither braid-word canonicalization nor closure
classification. The implementation nevertheless uses the faithful
matrix-plus-exponent signature when exact total variation of finite fixtures
is reported, so equivalent word presentations are aggregated.

## Pair-winding-blind witness

Consider

```text
u = (-2,-1,-2, 1,2,1),
v = (-2, 1,-2, 1,-2,1).
```

The first word is the identity by the braid relation. Both are pure, both
have exponent sum zero, and both have pair-winding vector `(0,0,0)`.
Nevertheless, `v` is nontrivial and their projective characters differ:

```text
p=3: phi_p(u)=1, phi_p(v)=0,
p=5: phi_p(u)=1, phi_p(v)=1/6,
p=7: phi_p(u)=1, phi_p(v)=0.
```

For the two deterministic laws, the resulting character lower bounds on
total variation are `1`, `5/6`, and `1`, respectively. Their exact
group-level total variation is one, so the primes 3 and 7 certify it sharply.

This gives a concrete hierarchy:

```text
pair winding -> finite projective character -> faithful B3 signature.
```

The first layer misses the witness, the second detects it, and the third
certifies exact inequality.

## Relation to representation theory

The result uses only the elementary representation-theory principle that a
character is a bounded class function. It is compatible with the
representation/character framework in Etingof et al., but the particular
braid quotient and projective action require additional braid-group input.

For topological quantum computing this remains a classical prescreen. It is
not an anyon representation, a quantum gate, or a replacement for
representation-specific compilation.

## Scope

- T74 is standard-derived, not a new representation-theory theorem.
- A zero character gap does not prove equality of braid laws.
- A positive gap proves the laws differ but need not identify why their knot
  closures differ.
- Closure conditioning can change the law and must be declared separately.
