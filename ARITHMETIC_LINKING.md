# What does a prime orbit remember?

Fix the observed prime at 61. In each of the triples $(5,41,61)$ and
$(5,449,61)$ all six directed quadratic characters are $+1$. The base
period is $\log 61$ in both cases. Yet 61 has residue degree **two** in
the first Rédei extension and **one** in the second. The choice of
cover matters even after the pairwise tests agree.

[Exact output](results/arithmetic_linking/checks.json) |
[Implementation](src/arithmetic_linking.py) |
[Braid proof](BURAU_TRIPLE_LINKING.md)

## Source and scope

[PL's post](https://x.com/plevchen/status/2139216790739660911) prompted
the question and explicitly cautions about inferring linking from the
orbit picture. The [OpenAI guide, Overview](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex)
assigns period $\log q_v$ to a finite place on isomorphism classes of
marked positions. [Deninger, sections 2 and 3](https://arxiv.org/pdf/2301.11643)
discusses reciprocity, the example $(5,41,61)$, and periodic orbits.
[Morishita, section 1.2](https://arxiv.org/pdf/2508.15971) describes
abelian monodromy. The nonabelian calculation below uses the separate
construction in [Kim and Morishita, Definition 2, (6)-(7), Theorem 2](https://arxiv.org/pdf/2407.02063).

Dot supplied the five baseline checks. The finite extensions here are
ordinary number fields. No linking operation on the tensor curve or
stochastic law on Ginibre paths is assumed. The proofs are deductions
from standard tools, with literature priority unassessed.

## Directed data and Dot's baseline

For distinct odd primes label the arrow $p\to q$ by $s_{pq}=(p/q)$.
Equivalently arithmetic Frobenius at $p$ acts by this sign on
$\sqrt{q^*}$, where $q^*=(-1)^{(q-1)/2}q$. Indeed its action on the
quadratic subfield of the $q$th cyclotomic field is the quadratic
character of $p\bmod q$. The star matters for $q=3\bmod4$.

* Euler's criterion and independently enumerated square tables agreed on
  27,722 arrows between the 167 odd primes below 1,000.
* All 13,861 unordered pairs obeyed reciprocity. Both primes were
  $3\bmod4$ in exactly $\binom{87}{2}=3,741$ cases, giving opposite signs.
  A symmetric ordinary linking number cannot recover both arrows there.
* Of 762,355 increasing triples, 357,080 had three symmetric pairs.
  This also follows from $\binom{80}{3}+87\binom{80}{2}$. In pair order
  $(12,13,23)$, map $s$ to $(1-s)/2$. Exactly 46,326 of those triples
  had pattern 101, including $(3,5,13)$. This last example lies outside
  the classical Rédei domain used below.
* For a collision-free labelled eigenvalue loop with extracted pure
  three-braid $w$, take the three relative angle increments divided by
  $2\pi$. With the repository orientation these are the signed crossing
  sums divided by two. Reduce them modulo two. A section sends each bit
  vector to the ordered product of the selected generators
  $\sigma_1^2,\sigma_2\sigma_1^2\sigma_2^{-1},\sigma_2^2$.
  All eight vectors round-trip. In particular 101 selects
  $\sigma_1^2\sigma_2^2$. This is an encoding. Estimating a predictive
  relation would require independently paired arithmetic and braid data.
* Fox counts enumerate all initial triples and require the output to
  equal the input. Use $(a,b)\mapsto(2a-b,a)$ and $(a,b)\mapsto(b,2b-a)$
  modulo 5. For $W=(\sigma_1\sigma_2^{-1})^3$ there are five fixed
  triples. The empty three-braid has 125. Both have zero integral linking.
  [The braid calculation](BURAU_TRIPLE_LINKING.md) gives a control where
  even the Fox counts coincide.

## Compute the extra sign

Require distinct primes $p,q,r=1\bmod4$ with all pairwise signs positive.
Find primitive integers $x,y,z$ with

$$x^2-py^2=qz^2,\qquad 2\mid y,\qquad x-y=1\bmod4.$$

The field is $K_{pq}=\mathbb Q(\sqrt p,\sqrt q,\sqrt{x+y\sqrt p})$.
For $t^2=p\bmod r$, test any nonzero $x\pm yt$ for squareness at $r$.
The sign is $[p,q,r]$. The two conjugates multiply to $qz^2$, a local
square in $\mathbb Q_r$. If one vanishes modulo $r$, the other is a unit
by primitivity, and testing that unit determines splitting by Hensel's
lemma. A zero residue itself gives no sign.

| $p,q,r$ | $(x,y,z)$ | $t$ | Two residues | Sign |
|---|---|---:|---|---:|
| 5, 41, 61 | -11, 4, 1 | 26 | 32, 7 | -1 |
| 5, 449, 61 | -23, 4, 1 | 26 | 20, 56 | +1 |
| 5, 241, 29 | -171, 4, 11 | 11 | 18, 17 | -1 |
| 5, 821, 29 | -29, 2, 1 | 11 | 22, 7 | +1 |

The last two replacement primes coincide even modulo $4\cdot5\cdot29$.
The base period of the **observed** prime is matched. The full three
periods would determine the primes themselves by exponentiation.

Of the 39,294 symmetric 000 triples, 9,100 meet the additional mod-4
condition. Their signs split into **4,684 negative and 4,416 positive**.
All 54,600 ordered evaluations agreed within each triple. There were
489 one-zero-root cases. The search over positive $y,z\le200$ found
witnesses for all 3,056 ordered pairs needed, with largest coordinate
among $y,z$ equal to 159. A failed search raises an error.

For all 9,100 **increasing** triples the chosen witness also had
$r\nmid yz$. This permits a check independent of square testing.
In $\mathbb F_r[T]/(T^4-2xT^2+qz^2)$ the script multiplies by $T$
exactly $r$ times. The result is always $T$ or $-T$, with sign equal
to the computed symbol. Indeed the polynomial is separable under
these conditions and its roots are the square roots of the two units
$x\pm yt$. This checks the same normalized witness by a second route.

## What the compression discards

Designate each member in turn as the observer $r$ and keep the other pair
unordered. This defines a uniform finite sample of 27,300 records. Every
one of the 80 observer groups and all 1,528 fixed-cover groups saw both
signs. A deterministic rule seeing only the base period makes at least
$\sum_r\min(n_r^+,n_r^-)=13,064$ errors (47.85%). Within-group majority
attains the bound. These are dependent records and an in-sample minimum.
For a different question about asymptotic densities see
[The Density of Borromean Primes](https://arxiv.org/abs/2403.17957).

**Local factor.** In the standard faithful two-dimensional representation
of the dihedral group of order eight, the central Frobenius at $r$ maps to
$sI$, $s=[p,q,r]$. It is central because $r$ splits in the biquadratic
subfield. The map to the local polynomial used in
[Langlands local information](https://github.com/rbajaj5/Langlands-Local-Information/blob/main/FROBENIUS.md)
is $M\mapsto\det(I-TM)=(1-sT)^2$. Its reciprocal at $T=r^{-1}$ distinguishes
the signs. Abelianization sends both central elements to the identity.
No global Langlands correspondence is used.

**Eñe product.** In [the determinant convention](https://github.com/rbajaj5/sweep-ene/blob/main/WITT.md),
$[a]=1-aT$ and $[a]\star[b]=[ab]$. Multiplying the two forward and
reverse factors gives only the reciprocity sign. Tensor-squaring the
two-dimensional local factor gives $(1-T)^4$ for either central sign.
Even allowing arbitrary scalar factors $a_r(p),b_r(q)$ gives a rank-one
table for $a_r(p)b_r(q)$. At $r=61$, rows $5,41$ and columns $241,569$
give the Rédei table

$$\begin{pmatrix}-1&-1\\-1&1\end{pmatrix}.$$

Its determinant is $-2$. The five primes are mutually split. The output
records one such minor per observer as $[a,b,c,d,s_{ac},s_{ad},s_{bc},s_{bd}]$,
with $r$ suppressed. The obstruction is to one separated scalar product
over characteristic zero. More general representations can keep extra data.

## Why the rank can grow arbitrarily

Fix a prime $r=1\bmod4$. Choose any finite list of mutually split primes
$p_i=1\bmod4$ split with $r$. For any signs $\epsilon_i$, infinitely many
primes $q$ split with them and $r$ realize $[p_i,q,r]=\epsilon_i$
simultaneously. One may also impose $q=1\bmod M$ for any fixed positive
integer $M$ divisible by four.

**Proof.** Take the compositum of all $K_{p_i r}$ and the cyclotomic
field of conductor $M$. It contains the multiquadratic field generated
by $\sqrt r$ and the $\sqrt{p_i}$. These square classes are independent.
Lift the sign flips of $\sqrt r$ and of each $\sqrt{p_i}$ separately to
the Galois group of the compositum, fixing the other displayed roots.
The commutator of the lift for $r$ with the lift for $p_i$ restricts
to the nontrivial central element of the $i$th dihedral group, since
their images are independent modulo its center. In each other dihedral
factor the second lift is central. All commutators are trivial on the
cyclotomic field. Restriction to the product of these Galois groups
is injective, so these independent commutators are central in the
compositum. Select their product for the desired signs and apply
[Chebotarev](https://encyclopediaofmath.org/wiki/Chebotarev_density_theorem).
The resulting primes split in the multiquadratic field and have the
prescribed central signs. Rédei symmetry moves $q$ into the middle slot.

Choose the rows successively by complete splitting. Apply the construction
once per column, enlarging $M$ by previous column primes to ensure mutual
splitting there too. This gives any finite rectangular sign table, hence
unbounded rank, even with observer period fixed. This corollary uses
standard Galois theory. The finite search gives small explicit witnesses.

## Reproduction

From the repository root run

~~~sh
python scripts/check_arithmetic_linking.py
python -m pytest -q tests/test_arithmetic_linking.py
~~~

All checks use CPU integer arithmetic. The JSON stores counts by observer
in negative, positive order. No GPU, fitting, new knot labels or changes
to historical results are involved.
