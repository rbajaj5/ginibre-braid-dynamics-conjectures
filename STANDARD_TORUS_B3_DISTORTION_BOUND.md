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
  >= pi n/4.
```

In particular, the distortion of this entire torus-of-revolution family
tends to infinity linearly, uniformly over `R/r`.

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

### Arclength antipodes and diameter

Because `R+r cos(3t)>0`,

```text
|gamma'(t)| >= n(R+r cos(3t)).
```

If `L` is the total length, integration gives

```text
L >= 2pi nR.
```

Choose two points that are separated by `L/2` in arclength. Their intrinsic
distance is `L/2`. The curve lies in the closed ball of radius `R+r`, because

```text
|gamma(t)|^2 = R^2+2Rr cos(3t)+r^2 <= (R+r)^2.
```

Their Euclidean distance is therefore at most `2(R+r)`, and

```text
distortion(gamma)
  >= L/(4(R+r))
  >= pi nR/(2(R+r))
  > pi n/4.
```

This proves the linear theorem. The next two witness pairs provide an
independent bound that is sometimes stronger for the smallest admissible
`n`.

The same length estimate can be written as the period of the unit-comass
angular one-form `rho dtheta`. That action formulation extends verbatim to
every standard `T(p,q)` torus-of-revolution curve and is recorded as T63 in
`ARNOLD_GEOMETRIC_READING_OF_PARDON.md`.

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

Combining all three bounds gives the more detailed estimate

```text
distortion(gamma) >= max(
  pi nR/(2(R+r)),
  pi x/sin(3pi/n),
  2pi/(sqrt(3)x)
).
```

## What This Does To C50

T62 rules out sublinear distortion inside the complete two-parameter
torus-of-revolution family above. The main obstruction is global: total
length grows at least linearly while the curve remains inside a ball whose
diameter is controlled by the torus radii. The auxiliary witnesses identify
two additional competing mechanisms:

- a thick inner radius makes the repeated major-angle sectors expensive;
- a thin inner radius makes the three inner-equator bottlenecks expensive.

The auxiliary balance occurs at

```text
x=sqrt(2 sin(3pi/n)/sqrt(3)).
```

This still does not control embeddings that leave the standard torus, which is the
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

Pardon's expository slides already state that a standard embedding of
`T(p,q)` has distortion comparable to `max(p,q)`. The length-diameter proof
above is therefore best treated as an explicit, radii-uniform elementary
version of a known standard-embedding estimate, not as a new literature
theorem. The targeted search found no source stating the exact auxiliary
two-witness inequality. In particular, Hill's logarithmic-spiral construction
leaves the torus-of-revolution family. Absence from this search is not a proof
of literature novelty. The correct label is:

```text
proved_restricted_repository_result;
standard_linear_order_known;
auxiliary_formula_novelty_not_established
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
python scripts/check_arnold_action_distortion.py
python -m unittest tests.test_standard_torus_distortion -v
python -m unittest tests.test_arnold_action_distortion -v
```

The generated table evaluates the closed-form identities over a bounded
parameter range. It is a regression check, not the proof.
