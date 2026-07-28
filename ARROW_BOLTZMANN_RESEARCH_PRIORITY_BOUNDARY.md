# Arrow and Boltzmann Research-Priority Boundary

## Question

The repository maintains a ranked queue of knot and braid research targets.
Could several reviewers or metrics be combined into one canonical ranking?
Could a Boltzmann distribution allocate effort more coherently?

These are different mathematical problems:

- Arrow's theorem concerns aggregation of complete ordinal preferences into a
  complete social ordering.
- A Boltzmann rule allocates a divisible budget from declared cardinal scores.

The second construction does not refute the first theorem. It leaves Arrow's
hypothesis class.

## T93. Arrow Obstruction for Unrestricted Priority Rankings

Let at least two reviewers rank at least three research targets. If every
profile of complete transitive reviewer rankings is admissible, then no
aggregation rule can simultaneously produce a complete transitive social
ranking, satisfy weak Pareto and independence of irrelevant alternatives, be
non-dictatorial, and retain the usual unrestricted domain.

This is a direct specialization of Arrow's impossibility theorem. The research
labels do not change the proof.

The checker retains the canonical three-reviewer Condorcet fixture:

```text
reviewer 1: A > B > C
reviewer 2: B > C > A
reviewer 3: C > A > B
```

Pairwise majority gives `A > B`, `B > C`, and `C > A`. Majority comparison is
not a transitive priority ranking on this profile.

## Why the Current Queue Is Not an Arrow Social-Welfare Function

The current queue is a documented research schedule. It uses:

- hard admissibility and proof-status gates;
- literature provenance;
- cardinal evidence such as runtime, sample count, and theorem coverage;
- abstention and unranked infrastructure;
- partial comparisons and explicit scope boundaries; and
- a declared editorial decision when a total schedule is needed.

It does not claim unrestricted-domain neutrality or independence of irrelevant
alternatives. A new conjecture can legitimately change opportunity cost,
portfolio coverage, or the value of a shared proof tool. Arrow therefore does
not invalidate the queue.

A proof checker is also not automatically a preference dictator. It enforces
an admissibility predicate. The distinction should remain explicit: factual
validity gates precede preference aggregation.

## T94. Entropy-Regularized Cardinal Allocation

For declared finite scores `s_i` and `beta > 0`, consider

```text
maximize  sum_i p_i s_i + H(p)/beta
subject to p_i >= 0 and sum_i p_i = 1,
```

where `H(p) = -sum_i p_i log p_i`.

Strict concavity gives a unique optimizer. The KKT stationarity equations give

```text
p_i(beta) = exp(beta s_i) / sum_j exp(beta s_j).
```

The rule has exact identities:

```text
p_i / p_j = exp(beta (s_i-s_j)),
d E_beta[s] / d beta = Var_beta(s) >= 0,
d H(p_beta) / d beta = -beta Var_beta(s) <= 0.
```

It is invariant under a common additive shift of all scores. At `beta = 0`
the continuous limit is uniform allocation; as `beta` tends to infinity, mass
concentrates uniformly on the score maximizers.

These facts are standard convex optimization and exponential-family
identities. Park et al. use the same positive-exponent Boltzmann form for a
fair-division proposal. Their distributive interpretation is not required for
T94.

## T95. Fixed-Score Mirror-Ascent Improvement Identity

Asad et al.'s stateless-bandit SPMA update has an elementary exact consequence
for a research allocation with fixed declared scores. Let
`mu = sum_i p_i s_i` and set

```text
p_i^+ = p_i (1 + eta (s_i-mu)).
```

Whenever every multiplier is nonnegative, `p^+` remains in the simplex and

```text
sum_i p_i^+ s_i - sum_i p_i s_i = eta Var_p(s).
```

Thus a nondegenerate fixed-score allocation improves its declared expected
score at each admissible step. This is the discrete replicator identity behind
the bandit update, not a new convergence theorem.

The published SPMA convergence results assume bandit or tabular-MDP structure
and exact policy gradients. They do not apply automatically to uncertain,
nonstationary research assessments. In this repository, the update remains a
synthetic fixture until scores, uncertainty, exploration floors, and a
reassessment protocol are declared.

## T96. Differentially Private Boltzmann Selection

Suppose a utility `u(x,r)` for target `r` depends on a sensitive database `x`
and has global sensitivity

```text
Delta_u = max_r max_(adjacent x,y) |u(x,r)-u(y,r)|.
```

For `Delta_u > 0`, selecting one target according to

```text
P(M(x)=r) proportional to exp(epsilon u(x,r)/(2 Delta_u))
```

is `epsilon`-differentially private. This is Dwork and Roth's exponential
mechanism. In the notation of T94 it is a Boltzmann allocation with

```text
beta = epsilon/(2 Delta_u).
```

The factor of two protects both the selected target's utility term and the
database-dependent normalization. On a finite target set `R`, the mechanism
also has the standard utility tail

```text
P[u(x,M(x)) <= OPT_u(x) - (2 Delta_u/epsilon)(log |R| + t)]
  <= exp(-t).
```

This supplies a rigorous privacy-utility interpretation for `beta` only when
the adjacency relation, utility function, sensitivity bound, and privacy
budget are all declared. It does not protect public scores that have already
leaked private information, and repeated selection consumes privacy through
composition.

## What Boltzmann Allocation Does Not Establish

Calling `p_i` fair requires normative assumptions not supplied by entropy
maximization:

- which dimensions become scores;
- how dimensions are normalized and combined;
- who sets `beta`;
- whether all targets have equal minimum support;
- whether a score is manipulable; and
- whether exploration value is represented.

Feeding ordinal ranks directly into softmax silently asserts cardinal spacing
between adjacent ranks. The repository must not do this.

The pairwise odds `p_i/p_j` do not depend on other alternatives, but absolute
shares do. This property is useful for an allocation rule; it is not Arrow's
IIA axiom for a social ordering.

## Recommended Research-Portfolio Protocol

1. Apply factual gates: valid statement, source status, proof status, and
   computational feasibility.
2. Retain a Pareto frontier on separately reported cardinal dimensions.
3. Let reviewers abstain and preserve incomparability.
4. If ordinal ballots are collected, report Condorcet cycles rather than
   concealing them in a forced consensus.
5. If a divisible compute or attention budget is allocated, use only
   predeclared cardinal scores and publish a `beta` sensitivity sweep.
6. Reserve a minimum exploration share for admitted targets when appropriate.
7. Report rank or allocation changes when targets are added or removed.

## Scope

T93 is Arrow's published theorem applied to research priorities. T94 is a
standard KKT calculation. Neither is a new social-choice theorem, a proof that
Boltzmann allocation is ethically fair, or evidence for any knot conjecture.

## Sources

- Kenneth J. Arrow, "A Difficulty in the Concept of Social Welfare," *Journal
  of Political Economy* 58(4), 328-346 (1950),
  https://doi.org/10.1086/256963.
- Ji-Won Park, Jaeup U. Kim, Cheol-Min Ghim, and Chae Un Kim, "The Boltzmann
  fair division for distributive justice," *Scientific Reports* 12, 16179
  (2022), https://doi.org/10.1038/s41598-022-19792-3.
- Reza Asad, Reza Babanezhad Harikandeh, Issam H. Laradji, Nicolas Le Roux,
  and Sharan Vaswani, "Fast Convergence of Softmax Policy Mirror Ascent,"
  *Proceedings of AISTATS*, PMLR 258, 3943-3951 (2025),
  https://proceedings.mlr.press/v258/asad25a.html.
- Cynthia Dwork and Aaron Roth, *The Algorithmic Foundations of Differential
  Privacy*, Foundations and Trends in Theoretical Computer Science 9(3-4),
  211-407 (2014), https://doi.org/10.1561/0400000042.
