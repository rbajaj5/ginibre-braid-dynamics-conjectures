# ZDD Variable-Order Model Selection

Candidate variable orders were selected using exact
nonterminal-node counts at lengths 2, 4, and 6. Length 8
was held out until the selection rule was frozen.

Calibration scores:
- `position_major_fifo`: 80 nodes
- `reverse_position_major_lifo`: 80 nodes
- `symbol_major`: 488 nodes

Selected calibration strategy or tie set:
- `position_major_fifo`
- `reverse_position_major_lifo`

Holdout scores:
- `position_major_fifo`: 72 nodes
- `reverse_position_major_lifo`: 72 nodes
- `symbol_major`: 2076 nodes

Minimum holdout node count: 72.
Forward and reverse position-major orders tie. The
identity-shadow language is reversal symmetric enough that
direction is erased in this fixture, while grouping all
choices for each position remains strongly preferable to
grouping by symbol.

This is structural representation selection, not a
psycholinguistic fit and not statistical evidence about
human working memory. The linguistic paper motivates
testing locality instead of treating crossings themselves
as the resource cost.
