# Projective-Character Braid-Law Report

## T74 exact certificate

For any two laws `mu,nu` on `B3` and the normalized permutation character
`phi_p` of the projective action,

```text
TV(mu,nu) >= |E_mu phi_p - E_nu phi_p|.
```

The CSV checks a pure-braid pair with equal exponent sum and equal pair
winding `(0,0,0)`. One word is braid-equivalent to the identity; the other
is nontrivial. Projective characters distinguish the deterministic laws at
primes **3, 5, 7, 11**.

At `p=3` and `p=7`, the character lower bound is `1`; at `p=5` it is
`5/6`. Exact group-level total variation is one.

## Meaning

The result supplies a rigorous finite prefilter for comparing stochastic
braid generators. It can detect distributional differences invisible to
pair winding without running closure recognition.

## Scope

- This is a standard bounded-character inequality with exact B3 fixtures.
- A zero gap is inconclusive.
- No knot-type, anyon-gate, or quantum-complexity conclusion follows.
- No stochastic simulation or GPU run was used.
