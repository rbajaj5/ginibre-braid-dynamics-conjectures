# Braid-Language Learnability Boundary

## From gesture strings to quotient languages

Write signed B3 words over

```text
Sigma = {sigma1, sigma1^(-1), sigma2, sigma2^(-1)}.
```

Fix a finite congruence shadow

```text
phi_r : B3 -> Q_r
```

from the faithful matrix-plus-exponent signature modulo `p^r`. For a subset
`S` of `Q_r`, define

```text
L_S = {w in Sigma* : phi_r(w) in S}.
```

These are finite-shadow languages. They remember exact quotient state but
not the full braid.

## T77: finite-shadow braid languages are learnable

### Identification from positive text

For every nonempty `S`, the class of languages `L_S` is identifiable in the
limit from positive text. The learner outputs the set of quotient states seen
so far.

A Gold text for `L_S` eventually presents every word in `L_S`. Since every
state in `S` has at least one representative and `S` is finite, there is a
finite stage by which every state in `S` has appeared. After that stage the
learner's hypothesis is exactly `S` and never changes.

The finite quotient is doing all the work. The unrestricted collection of
braid languages is not thereby learned.

### Labeled PAC bound

With IID labeled examples and the realizable concept class consisting of all
subsets of `Q_r`, there are `2^|Q_r|` hypotheses. A consistent learner has
failure probability at most

```text
2^|Q_r| exp(-epsilon m).
```

Therefore it suffices that

```text
m >= (|Q_r| log 2 + log(1/delta))/epsilon
```

to obtain error at most `epsilon` with confidence at least `1-delta`.

This is the standard finite-class union bound, specialized to braid
congruence shadows.

## Relation to syntactic congruence

Clark and Eyraud show that identifying an appropriate syntactic congruence
can make a substitutable context-free class learnable from positive data.
The braid construction here is simpler: `phi_r` supplies a finite congruence
in advance, so each `L_S` is regular.

That distinction matters for gesture learning. A finite shadow can learn a
coarse acceptance language efficiently, but it cannot by itself recover:

- full braid equivalence across all congruence levels;
- material or force context;
- long-range mildly context-sensitive dependencies;
- closure topology discarded by the selected quotient.

## Relation to Kanazawa's parameter

Kanazawa's `k` bounds lexical ambiguity: a terminal receives at most `k`
categories. Carroll's exposition gives the Gold-style learnability argument
for rigid and fixed-`k` categorial grammars under finite elasticity and
finite interpretability. The `k=1` endpoint is the unique-category case.

Vishnikin and Okhotin revisit that endpoint and show that unique category
assignment can homomorphically encode every context-free language. Their
new result concerns expressive power, not a new proof that arbitrary braid
languages are learnable.

A possible braid translation would bound by `k` the number of admissible
crossing interpretations assigned to one observed event. Establishing
finite elasticity for such a grammar is a separate problem from T77: the
finite quotient in T77 supplies a regular language and avoids categorial
grammar inference entirely.

## C57: compatible inverse-limit grammar learning

Can a learner combine the nested shadows

```text
Q_1 <- Q_2 <- Q_3 <- ...
```

and identify a target braid/gesture language when:

1. hypotheses are compatible under quotient projection;
2. the target has a finite characteristic level or a declared approximation
   modulus;
3. positive and negative evidence, membership queries, or a sampling
   distribution are specified; and
4. material/context annotations are represented separately from word
   equivalence?

Without finite determination or an approximation criterion, success at every
fixed finite level does not imply identification of the inverse-limit target.
This is analogous to the horizon-compatibility warning in T75.

## Evidence boundary

The motivating discussion page points to Gold, PAC learning, Clark's
distributional lattice grammars, and Clark-Eyraud substitutable languages.
Carroll is a useful expository bridge to Kanazawa. The primary papers,
rather than the discussion page, support the learning claims.

T77 is standard-derived. It is not a new grammatical-inference theorem, and
it does not prove that human gesture learning or unrestricted braid-language
learning is finite-state.
