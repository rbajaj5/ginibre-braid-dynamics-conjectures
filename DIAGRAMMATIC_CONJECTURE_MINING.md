# Diagrammatic Conjecture Mining

## Research Shift

Earlier branches preferred braid words because they are already machine-readable.
The present branch instead treats published knot projections as data:

```text
paper PDF or vector figure
    -> rendered projection
    -> crossing localization
    -> component traversal and over/under recovery
    -> independently checked Gauss/PD code
    -> Regina/Spherogram/SnapPy computation
    -> bounded evidence about a stated conjecture
```

The crucial distinction is between a diagram-reading result and a topology
result. A vision system may propose crossings or a code. It cannot certify that
two projections represent the same knot. Exact code validation and topology
software form a separate gate.

## First Target: Hard Unknot Diagrams

Burton, He, de Paiva, and Hui study hard diagrams of the unknot in
[Hard Diagrams of the Unknot](https://arxiv.org/abs/2104.14076). Their D28,
D43, and PZ78 figures are unusually strong automation fixtures:

- the diagrams are rendered as orthogonal curves with visible gaps at
  undercrossings;
- expected crossing counts are 28, 43, and 78;
- the source supplies independent signed Gauss codes compatible with Regina;
- all three represent the unknot;
- the exact Reidemeister height of PZ78 remains open in the paper; and
- the authors point toward possible infinite families with unbounded temporary
  crossing increase.

The implemented detector recovers crossing sites from pixels and traverses the
skeleton to propose signed Gauss codes. It does not read the caption to obtain
the count or traversal. The source Gauss codes are used only as independent
fixture answers and topology inputs.

## Reconstructed Fixtures

The image-first pipeline now gives the following results:

- **D28:** one valid image-derived Gauss code, equivalent to the paper code up
  to basepoint and crossing relabeling.
- **D43:** one valid image-derived Gauss code, equivalent after reversing the
  traversal orientation and relabeling crossings.
- **PZ78:** two locally balanced image-derived Gauss sequences. One is
  equivalent to the paper code; Regina rejects the alternate pairing with
  `fromGauss(): non-bipartite graph`.

The PZ78 ambiguity is not merely low confidence. The raster image has erased
which strand continues through the overlap. The geometrically smoother pairing
is not the paper code, so smooth continuation cannot be used as a hidden
topological oracle. Exact automation must branch or reject at such contacts.
Here the global classical-realizability check resolves the branch within the
implemented one-corridor model: precisely one of its two candidates imports as
a classical diagram, without using the caption as the selector.

The paper codes import in Regina as one-component diagrams with solid-torus
complements. D28 and D43 image codes inherit that certificate through exact
Gauss-code equivalence and also pass direct candidate-level Regina imports.
The selected PZ78 candidate is first selected by classical realizability and
its direct Regina reconstruction has a solid-torus complement.

## Why Caption Text Is Not the Input

PDF text extraction inserted a line-number token into the PZ78 caption. The
result had 157 integers rather than 156 and repeated one crossing label three
times. This is precisely the encoding failure that motivates image-first
mining. Structural code validation caught the corruption; it should remain
mandatory even after image-to-code traversal exists.

## Paper-Wide Benchmark

The same extractor was calibrated on all 21 source figures whose captions
contain Gauss codes. The image reconstruction now runs without using the
caption count as a gate, but this remains an in-sample supervised fixture set
rather than an independent generalization benchmark:

- 13 figures yielded at least one structurally balanced candidate, including
  two incomplete partial-diagram rows;
- 11 contained a candidate exactly equivalent to the caption fixture;
- 10 of those reference recoveries were unique;
- PZ78 supplied the remaining two-candidate reference recovery;
- the FHW pair exposed a mixed-geometry failure: one diagonal crossing is
  missed while one tangential four-way contact is falsely counted;
- Haken and PZ120 use a crossing style for which horizontal and vertical ink
  supports tie at most intersections, so over/under orientation is not
  recoverable by the current gap detector; and
- six curved or non-orthogonal figures remain outside the detector's declared
  input class.

These failures are retained as negative capability evidence. No row is repaired
from its caption.

## Next Exact Step

The next topology target is a bounded Reidemeister-graph search on a supported,
uniquely reconstructed fixture. D28 is the calibration case because the paper
proves its Reidemeister height is three. Reproducing that known result from the
image-derived code is required before attempting the open exact height of
PZ78. The PZ78 raster ambiguity is now resolved at the
classical-realizability gate, but this does not supply any Reidemeister-height
bound.
