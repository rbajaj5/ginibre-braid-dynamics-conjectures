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

The implemented detector recovers crossing sites from pixels. It does not read
the caption to obtain the count. The source Gauss codes are used only as an
independent answer key and topology input.

## Current Gate

The calibration has three layers:

1. Raster morphology finds every orthogonal crossing site and its apparent
   over-strand orientation.
2. The source Gauss code must contain exactly two visits to every crossing,
   with opposite over/under signs.
3. Regina must import the code as a one-component diagram whose complement is
   a solid torus.

Passing all three layers establishes fixture readiness. It does not prove that
the image path has recovered the Gauss code, and it does not compute
Reidemeister height.

## Why Caption Text Is Not the Input

PDF text extraction inserted a line-number token into the PZ78 caption. The
result had 157 integers rather than 156 and repeated one crossing label three
times. This is precisely the encoding failure that motivates image-first
mining. Structural code validation caught the corruption; it should remain
mandatory even after image-to-code traversal exists.

## Next Exact Step

The next implementation target is component traversal on the skeletonized
projection:

- pair each detected crossing with its four incident arms;
- follow rounded corners between crossings;
- record the continuous over-strand versus gapped under-strand;
- emit a signed Gauss code up to basepoint and orientation;
- compare it with the independent fixture modulo cyclic shift and reversal;
- reconstruct the diagram in Regina.

Only after this passes on D28, D43, and PZ78 should the pipeline ingest figures
whose codes are not printed in the paper.
