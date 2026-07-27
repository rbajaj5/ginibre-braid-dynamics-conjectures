# Standard Torus B3 Distortion Bound

## Scope

This note makes partial progress on C50. It proves a growing lower bound for
every member of a natural two-radius family of embeddings of `T(3,n)`. It
does not prove a lower bound for arbitrary embeddings and therefore does not
prove that the knot invariant `delta(T(3,n))` diverges.

For `R>r>0`, `n>=4`, and `gcd(3,n)=1`, consider

```text
gamma(t)=((R+r cos(3t))cos(nt),
          (R+r cos(3t))sin(nt),
          r sin(3t)),
0 <= t < 2pi.
```

Depending on the meridian-longitude convention this is written `T(n,3)`;
it is isotopic to `T(3,n)`.

## T62. Uniform Standard-Embedding Lower Bound

Every displayed embedding satisfies

```text
distortion(gamma)
  >= pi sqrt(2/(sqrt(3) sin(3pi/n)))
  >= sqrt(2pi n/(3sqrt(3))).
```

In particular, the distortion of this entire torus-of-revolution family
tends to infinity at least as `sqrt(n)`, uniformly over `R/r`.

## Proof

The speed is

```text
|gamma'(t)|^2
  = 9r^2+n^2(R+r cos(3t))^2.
```

Set

```text
x=(R-r)/r > 0.
```

### Major-angle sectors

Partition the parameter circle into the `n` intervals

```text
[2pi k/n, 2pi(k+1)/n].
```

Choose one whose image has minimum arclength. Since it is the shortest of
`n` arcs, its length is no greater than one `n`th of the total length; its
complement is therefore at least as long. This chosen arc realizes the
intrinsic distance between its endpoints.

On every such interval,

```text
|gamma'(t)| >= n(R-r),
```

so the intrinsic distance is at least `2pi(R-r)`. The endpoints have the
same major angle and their minor angles differ by `6pi/n`, hence their
Euclidean distance is exactly

```text
2r sin(3pi/n).
```

Therefore

```text
distortion(gamma) >= pi x/sin(3pi/n).
```

### Inner-equator arcs

The three parameter values

```text
t=pi/3, pi, 5pi/3
```

map to the inner equator of the torus. They partition the curve into three
arcs. Again choose one of minimum arclength, which realizes the intrinsic
distance between its endpoints.

Since `|gamma'(t)|>=3r`, this arc has length at least `2pi r`. Coprimality
implies `n` is `1` or `2` modulo `3`, so adjacent inner-equator points differ
in major angle by `2pi/3` up to orientation. Their chord length is

```text
sqrt(3)(R-r).
```

Consequently

```text
distortion(gamma) >= 2pi/(sqrt(3)x).
```

### Eliminate the aspect ratio

Combining the two witness pairs gives

```text
distortion(gamma)
  >= max(pi x/sin(3pi/n), 2pi/(sqrt(3)x)).
```

For positive `a,b,x`,

```text
max(ax,b/x) >= sqrt(ab).
```

Using

```text
a=pi/sin(3pi/n), b=2pi/sqrt(3)
```

proves the first claimed bound. Finally,

```text
sin(3pi/n) <= 3pi/n
```

proves the square-root corollary.

## What This Does To C50

T62 rules out bounded distortion inside the complete two-parameter
torus-of-revolution family above. It also identifies the competing geometric
mechanisms:

- a thick inner radius makes the repeated major-angle sectors expensive;
- a thin inner radius makes the three inner-equator bottlenecks expensive.

The balance occurs at

```text
x=sqrt(2 sin(3pi/n)/sqrt(3)).
```

This does not control embeddings that leave the standard torus, which is the
essential quantifier in C50. A hypothetical bounded-distortion sequence for
`T(3,n)` would now have to use genuinely nonstandard geometry rather than
only retuning `R/r`.

## Literature Boundary

Pardon proves the all-embeddings lower bound

```text
delta(T(p,q)) >= min(p,q)/160
```

and discusses torus-of-revolution upper constructions with dimensions chosen
from a Bezout relation. His published lower bound is constant for `T(3,n)`.
Hill (2019) explicitly says fixed-`p` divergence appears likely and proves
that for each fixed `p` and all sufficiently large coprime `q`,

```text
delta(T(p,q)) < 7q/log(q).
```

Thus C50 is a specialization of an explicit literature expectation, not an
original conjecture of this repository. Vasudevan's 2025 survey of the
distortion problem still describes the fixed-index `T(2,q)` divergence
question as open and explains why standard algebraic knot invariants do not
supply distortion lower bounds.

The targeted search found no source stating the exact two-witness,
uniform-in-`R/r` inequality above. In particular, Hill's logarithmic-spiral
construction leaves the torus-of-revolution family. Absence from this search
is not a proof of literature novelty. The correct label is:

```text
proved_restricted_repository_result;
literature_novelty_not_established
```

Primary sources:

- John Pardon, *On the distortion of knots on embedded surfaces* (2011),
  <https://arxiv.org/abs/1010.1972>.
- Luca Studer, *Note on the distortion of (2,q)-torus knots* (2017),
  <https://arxiv.org/abs/1502.01919>.
- Zander Hill, *Upper Bound on the Distortion of Cabled Knots* (2019),
  <https://math.mit.edu/research/highschool/primes/materials/2019/Hill.pdf>.
- Sahana Vasudevan, *Extrinsic systole of Seifert surfaces and distortion of
  knots* (2025), <https://arxiv.org/abs/2510.01095>.

## Reproducible Check

Run:

```bash
python scripts/check_standard_torus_b3_distortion.py
python -m unittest tests.test_standard_torus_distortion -v
```

The generated table evaluates the closed-form identities over a bounded
parameter range. It is a regression check, not the proof.
