# Circular Dyson Path and Winding Boundary

## Exact endpoint witness

The identity braid and the positive B3 full twist
`(sigma_1 sigma_2)^3` have the same endpoint permutation.
The executable rank-collision check returns `True`.
Their exponent sums are 0 and 6, and their labelled-pair
winding vectors are `(0,0,0)` and `(1,1,1)`.

This is the concrete B3 instance of the standard exact
sequence `1 -> P_n -> B_n -> S_n -> 1`. Any observation
that keeps only endpoint ranks factors through `S_n` and
cannot recover pure-braid history.

## Exact kinetic-Delaunay witness

A stationary labelled triangle and the same triangle
rigidly rotated once through `2 pi` both retain the
labelled Delaunay graph `K3` with zero edge flips. The
stationary path is the identity braid; the rotating path
is the B3 full twist. Therefore Delaunay flip history alone
does not determine braid class.

Simple cycles in each planar Delaunay triangulation are
Jordan polygons, so they provide inside/outside and local
patch certificates. General winding still requires signed
degree, and braid reconstruction also requires temporal
ordering.

## Literature boundary

Buijsman's circular-Dyson algorithm is useful when only
the evolved endpoint is wanted. It is therefore a fast
endpoint null baseline, not a trajectory or braid sampler.

Abuzaid, Olsiewski Healey, and Peltola prove a finite-time
large-deviation principle in an ordered cyclic chamber.
Its Dyson-Dirichlet energy is a strong control template,
but the ordered model does not itself permit Artin
exchanges. A braid-valued use requires a separately
defined transverse, weakly nonnormal lift.

Hannay proves that raw planar Brownian-loop winding about
one point has infinite mean square, while the correlation
between windings about two distinct points is finite.
Consequently T78 cannot be applied to raw point-puncture
windings. It requires bounded, truncated, mollified,
finite-core, or otherwise square-integrable observables.

## Novelty status

T80 and T82 are standard-derived observability
consequences. T81 is an exact scope correction derived
from Hannay's published result. C59-C60 are open. No new
Dyson, winding, SLE, or last-passage-percolation theorem is
claimed.
