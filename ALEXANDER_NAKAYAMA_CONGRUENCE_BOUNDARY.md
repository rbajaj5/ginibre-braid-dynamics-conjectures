# Alexander-Nakayama Congruence Boundary

## The distinction

A prime knot is indecomposable under connected sum. A prime modulus is an
ordinary prime integer. There is no automatic bridge between these notions.
Nakayama's lemma can control localized Alexander modules, but it cannot turn
a congruence calculation into a proof that a knot is prime.

Let

```text
Lambda = Z[t,t^(-1)]
```

and let `A_K` be the Alexander module of a knot `K`. A Seifert matrix gives a
square presentation whose determinant is `Delta_K(t)` up to a unit.

## T76: augmentation-tower vanishing and local support

Fix a prime `p`.

### Augmentation vanishing

At the maximal ideal

```text
m_(p,1) = (p,t-1),
```

the Alexander module vanishes after localization:

```text
(A_K)_(m_(p,1)) = 0.
```

Indeed, every knot satisfies `Delta_K(1)=+-1`. The determinant of the
Alexander presentation is therefore a unit in the local ring
`Lambda_(m_(p,1))`, so the presentation matrix is invertible.

The stronger finite-level statement also follows:

```text
A_K / m_(p,1)^r A_K = 0
```

for every `r>=1`, because the determinant remains a unit in each local
Artinian quotient. Thus a naive `(p,t-1)` Alexander "supercongruence tower"
is identically trivial for every knot.

### Non-augmentation support

Let `f` be an irreducible polynomial over `F_p` with nonzero constant term,
and let `m_(p,f)=(p,f(t))`. Reduction of a square Alexander presentation to
the residue field `k_f=F_p[t]/(f)` gives

```text
(A_K)_(m_(p,f)) / m_(p,f)(A_K)_(m_(p,f)) != 0
```

if and only if

```text
f divides Delta_K(t) mod p.
```

The forward direction is the determinant criterion over the residue field.
Nakayama's lemma then gives

```text
(A_K)_(m_(p,f)) != 0
iff
the residue fiber is nonzero.
```

Once the first fiber is nonzero, every higher quotient by
`m_(p,f)^r` is nonzero because it surjects onto the first fiber.

## Connected sums and prime-knot limits

Alexander modules split under connected sum:

```text
A_(K#J) = A_K direct_sum A_J.
```

Therefore the residue-fiber dimension

```text
beta_(p,f)(K)
 = dim_(k_f)(A_K tensor_Lambda k_f)
```

is additive:

```text
beta_(p,f)(K#J)=beta_(p,f)(K)+beta_(p,f)(J).
```

This is a factor-support sieve, not a primality test. If
`beta_(p,f)(K)=1`, then at most one summand in any connected-sum
decomposition carries that particular support. Arbitrarily many summands
with Alexander polynomial one remain invisible. Reducibility of
`Delta_K` also does not imply that `K` is composite.

## Exact fixtures

Modulo two, both

```text
Delta_(3_1)=t^2-t+1
Delta_(4_1)=t^2-3t+1
```

reduce to the irreducible polynomial `t^2+t+1`. Their declared cyclic
Alexander modules each have first residue dimension one, while their
connected sum has dimension two. At the augmentation factor `t-1`, all
fixture knots have zero support for every tested prime, as T76 requires.

## Quantum-invariant direction

The Alexander no-go result points away from augmentation-local Alexander
data and toward cyclotomic or Frobenius-compatible quantum invariants.
Garoufalidis and Wheeler construct a lift of the colored Jones polynomial to
a Habiro ring with Frobenius lifts `t -> t^p`. That is a mathematically
appropriate setting for genuine knot supercongruence questions.

The next open gate is whether a canonically normalized Frobenius-defect
profile is compatible with connected sum and detects Alexander-invisible
prime summands. This must be proved inside the relevant Habiro completion
before any computation is interpreted as a primality signal.

## Status

T76 is an exact consequence of the square Alexander presentation,
`Delta_K(1)=+-1`, linear algebra over the residue field, and Nakayama's
lemma. It is standard-derived and is not presented as a new knot theorem.
