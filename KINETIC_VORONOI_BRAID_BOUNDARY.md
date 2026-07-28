# Kinetic Voronoi and Delaunay Braid Boundary

## Cells, cycles, and time

For a generic finite set of planar sites, the Voronoi diagram partitions the
plane into convex cells. Its straight-line dual is the planar Delaunay
triangulation. Every simple cycle in that triangulation is a simple
polygonal Jordan curve, so it separates the plane into a bounded inside and
an unbounded outside.

This is useful for local spectral pockets:

- Voronoi adjacency identifies geometrically local competitors.
- Cell inradii and Delaunay edge lengths supply clearance diagnostics.
- Simple Delaunay cycles define adaptive regions in which local winding can
  be measured.
- Kinetic edge flips give a sparse event stream as points move.

Jordan separation is not yet winding or braiding. A simple oriented cycle
has winding `+1` or `-1` inside and `0` outside, but a self-intersecting or
multiply traversed loop requires the degree of the normalized displacement
map. A braid additionally retains the time order and signs of exchanges.

## T82. Delaunay flip histories do not determine braid class

Take three labelled vertices of an equilateral triangle.

1. Keep the triangle stationary for one time period.
2. Rigidly rotate the entire triangle once through `2 pi`.

In both cases the labelled Delaunay graph is `K3` at every time and no
Delaunay edge flip occurs. The stationary path is the identity braid. The
rotating path is the central full twist

```text
Delta^2 = (sigma_1 sigma_2)^3,
```

whose total exponent sum is 6 and whose three labelled-pair windings are all
one. Thus the time series of Delaunay graphs, even with its full flip log,
does not determine braid class.

**Status:** `proved_exact_from_standard_results`.

The executable witness is in
`scripts/check_circular_dyson_path_boundary.py`.

## C60. Voronoi-local winding cover for sparse braid diagnostics

For a collision-free planar particle path with a uniform clearance bound,
construct an overlapping time cover on which the Delaunay graph is constant.
On each interval record:

- labelled Delaunay adjacency;
- signed pair-angle increments on Delaunay edges;
- the ordered kinetic-event boundary; and
- transition maps for edges entering and leaving the graph.

Can a compatibility rule on these local records recover a declared finite
braid quotient with work proportional to the kinetic event count rather than
all `n choose 2` pairs?

**Status:** `open`.

A successful theorem needs a coverage lemma ensuring that every quotient-
relevant exchange is represented in some local chart. T82 shows that the
flip sequence alone is insufficient. Pair-angle increments and transition
ordering cannot be dropped.

## Computational-geometry precedent

Kinetic Delaunay structures for continuously moving points are standard.
For algebraic trajectories, their discrete changes are governed by
geometric certificate failures such as cocircularities and convex-hull
collinearities. This supports the proposed data structure, not the braid
reconstruction conjecture.

## Reference

- Haim Kaplan, Natan Rubin, and Micha Sharir, "A kinetic triangulation
  scheme for moving points in the plane," *Computational Geometry* 44
  (2011), 191-205.
  https://doi.org/10.1016/j.comgeo.2010.11.001
