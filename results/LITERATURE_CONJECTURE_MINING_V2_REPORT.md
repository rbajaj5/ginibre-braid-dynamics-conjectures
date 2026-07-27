# Literature Conjecture Mining V2

## Result

The literature search found twelve concrete targets with primary-source
provenance. They are indexed in
`references/conjecture_source_index_v2.csv` and ranked in
`LITERATURE_CONJECTURE_QUEUE_V2.md`.

The strongest immediate target is Dunfield--Tiozzo Conjecture 7.10 because it
can be tested using exact integer polynomial arithmetic in the existing B3
setting.

## Exact Bounded Check

The new checker enumerated every positive 3-braid word of each even length
from 2 through 20. It retained exactly the words whose standard closures have
one component and computed the conjectured transformed Alexander coefficients
using the polynomial reduced Burau representation.

- positive words enumerated: 1,398,100
- one-component words tested: 932,060
- transformed coefficients tested: 5,343,830
- smallest coefficient observed: 1
- counterexamples: 0
- evidence status: `no_counterexample_within_bound`

This is exact bounded evidence, not a proof of Conjecture 7.10. It also does
not establish a new theorem. The result is useful because it validates the
implementation against a large exhaustive domain and gives a concrete target
for an invariant-cone proof.

Detailed output:
`results/positive_b3_coefficient_positivity/`.

## What The Search Changed

The repository previously contained many internally generated conjectures
about Ginibre braid dynamics. Those remain legitimate research proposals, but
they are not substitutes for a map of published open problems.

The new queue adds:

- precise positive-B3 Alexander-polynomial conjectures;
- nonlocal random-knot primeness, hyperbolicity, alternation, crossing, and
  finite-type scaling questions;
- random-polygon knot-entropy and probability-scaling conjectures;
- meander-link crossing, hyperbolicity, fragment, and volume questions;
- three-dimensional percolation-knot scaling conjectures; and
- a random-space-curve slipknotting conjecture whose diagram analogue is
  already proved.

## Recommended Next Work

1. Search for an invariant cone behind positive-B3 coefficient positivity.
2. Implement exact small-size meander enumeration for Question 4.8.
3. Derive low-order Petaluma finite-type moments by symbolic permutation sums.
4. Defer GPU geometry until the three-colour percolation or polygon model is
   frozen and topology-backend failure policy is explicit.

The queue deliberately avoids claiming that random-knot asymptotics transfer
to Ginibre eigenvalue braids. Any such bridge is a new derived target and must
be tested model by model.

