# ZDD Compression for Finite Braid-Shadow Families

## Representation

A zero-suppressed decision diagram represents a family of subsets of an
ordered finite universe. The low branch omits a variable; the high branch
includes it. Reduction uses:

1. merge nodes with the same `(variable, low, high)` triple; and
2. replace a node whose high branch is false by its low branch.

For a fixed word length `L` and alphabet

```text
Sigma = {sigma_1, sigma_1^-1, sigma_2, sigma_2^-1},
```

use `4L` Boolean variables, one for each position-letter choice. A valid word
selects exactly one variable in each position block.

## T85. Linear-size ZDD for fixed-length finite-shadow languages

Let a deterministic finite automaton have state set `Q`, alphabet `Sigma`,
initial state `q_0`, and accepted set `A`. The family of one-hot encodings of
accepted words of length `L` has an ordered ZDD with at most

```text
L |Q| |Sigma|
```

nonterminal nodes.

**Proof.** For every reachable pair `(position,state)`, create a chain of at
most `|Sigma|` decision nodes. The low edge tries the next symbol at that
position. The high edge selects the current symbol and enters the next
position at the deterministic successor state. At position `L`, return true
exactly for states in `A`. This represents precisely one symbol per position
and accepts exactly the DFA language. There are at most `L|Q|` layered
states and at most `|Sigma|` nodes per layer-state pair. Standard ZDD
reduction can only decrease the count.

**Status:** `proved_exact_from_standard_results`.

Every fixed finite congruence shadow of B3 is a DFA: quotient elements are
states and right multiplication by an Artin letter is the transition.
Consequently T85 applies directly to the finite-shadow languages in T77.

## Why FIFO and LIFO both appear

- Enumerating the quotient image uses FIFO breadth-first search so every
  stored representative is shortest.
- Constructing the ZDD uses memoized recursive depth-first evaluation so
  child nodes are interned before their parent.

Neither choice changes the represented family.

## T86. Exact uniform generation from a ZDD

Every finite family represented by a ZDD can be sampled exactly uniformly
without rejection, assuming access to a uniform integer generator.

**Proof.** Cache the family count below every node. Given a uniform rank in
`{0,...,N-1}`, follow the low edge when the rank is below the low-subtree
count. Otherwise subtract that count, include the node variable, and follow
the high edge. Induction on the DAG shows that each rank reaches one distinct
family member and every family member has one rank.

The implementation exposes the deterministic `unrank_set`; a caller chooses
the source of the uniform integer. This separates exact combinatorial
generation from claims about cryptographic entropy.

The same manager also implements exact union, intersection, and difference.
These operations let later experiments conjoin independently constructed
finite families before counting or generation.

**Status:** `proved_exact_from_standard_results`.

## T92. Oracle-uniform generation for bounded braid witnesses

A bounded braid-word family accepted by a polynomial-time finite-shadow
verifier is an NP-witness relation. The theorem of Bellare, Goldreich, and
Petrank therefore gives exact uniform generation over accepted words,
conditioned on nonfailure, in probabilistic polynomial time with an NP
oracle.

This does not replace T86. The ZDD route pays an explicit compilation cost and
then supports exact rejection-free unranking. The oracle route keeps a
succinct verifier but pays for NP-oracle calls and has a separately reported
failure event.

Uniformity applies to witnesses. Its pushforward to braid elements, conjugacy
classes, or closures is generally multiplicity-biased. See
`NP_WITNESS_BRAID_GENERATION_BOUNDARY.md`.

**Status:** `proved_exact_from_published_result`.

## T87. FIFO minimizes nonlinear dependency retention

Open items `1,...,k` in that order, then close them in any permutation. If
item `i` closes in slot `k+pi(i)`, its retention time is

```text
r_i = k + pi(i) - i.
```

Every closure order has total linear retention `sum_i r_i=k^2`. FIFO gives
`r_i=k` for every item. It therefore uniquely minimizes maximum retention at
`k`, and Jensen's inequality shows that it minimizes every strictly convex
sum `sum_i phi(r_i)`. LIFO has retention vector
`(2k-1,2k-3,...,1)`, maximum `2k-1`, and quadratic cost
`k(4k^2-1)/3`.

This is the precise resource-drain statement suggested by the FIFO/LIFO
reading. A linear total cannot distinguish the orders; maximum lifetime or a
nonlinear memory penalty can.

**Status:** `proved_exact_from_standard_results`.

## T88. Bounded variable-order model selection

For the declared modulo-2 B3 identity-shadow family, exact calibration on
word lengths 2, 4, and 6 selects both forward and reverse position-major
orders with 80 total nodes. Symbol-major ordering uses 488. At held-out
length 8, the two position-major orders again tie at 72 nodes, while
symbol-major uses 2076.

**Status:** `verified_bounded_exhaustive`.

Locality grouping matters in this finite fixture. Forward versus reverse
direction is erased by the symmetric accepted language, so this fixture does
not reproduce the human FIFO/LIFO separation.

## C63. Directional order selection under asymmetric braid grammar

After adding source constraints that break word-reversal symmetry, does a
position-major direction selected at short lengths continue to minimize ZDD
size on held-out longer lengths?

**Status:** `open`.

The model-selection protocol must keep calibration and holdout lengths
separate. Node count is an exact representation cost, not evidence about
human comprehension.

## C62. Subexponential ZDD growth for local braid grammars

For a fixed finite braid quotient and a source-defined accepted state set,
does there exist a position or block variable order for which the reduced
ZDD node count of length-`L` reliable local-braid words is subexponential in
`L`, while the accepted word count is exponential?

**Status:** `open`.

T85 already gives a linear bound when acceptance depends only on a fixed
finite quotient state. C62 is intended for richer conjunctions involving
motif support, reliability gates, Delaunay-local event constraints, and
bounded memory. Its content depends on fixing those constraints and the
variable order.

## Black-noise boundary

ZDDs can encode finite families of local crossing or connectivity events,
but sparse representation is unrelated to Tsirelson blackness. A black-noise
claim additionally requires a domain-indexed Boolean algebra of local
sigma-fields, factorization/independence for disjoint domains, a nontrivial
scaling limit, and proof that the linear sector is trivial.

## Audio-codec and encrypted-radio boundary

Digital radio separates speech source coding, channel coding/interleaving,
encryption, authentication, and replay protection. ZDDs can represent finite
frame grammars, anti-replay windows, and permitted protocol traces. They do
not establish key entropy or cryptographic hardness.

The 2025 TETRA disclosures concern a reduced effective key length and
replay/injection behavior, not a break of the speech codec. Any future codec
benchmark must preserve that layer boundary.

## References

- Ben Lynn, "Families and ZDDs."
  https://crypto.stanford.edu/pbc/notes/zdd/
- Mihir Bellare, Oded Goldreich, and Erez Petrank, "Uniform Generation of
  NP-witnesses using an NP-oracle."
  https://cseweb.ucsd.edu/~mihir/papers/ug.pdf
- Donald E. Knuth, *The Art of Computer Programming*, Volume 4, Fascicle 1.
- Himanshu Yadav, Stefan L. Frank, Richard Futrell, and Samar Husain,
  "Revisiting processing complexity of nested and cross-serial
  dependencies," *Glossa Psycholinguistics* 4(1), 2025.
  https://doi.org/10.5070/G6011209162
- TCCA, "TETRA security disclosures," updated August 2025.
  https://tcca.info/tetra/tetra-documentation/research_disclosures/
