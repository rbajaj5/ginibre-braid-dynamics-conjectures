# Four Color / Goemans Conflict Audit

## Result

This pass identifies the likely "recent Goemans result" as the circulating
July 2026 candidate counterexample to Goemans' cost-preserving
single-source-unsplittable-flow conjecture. The public report gives fractional
cost 58 and minimum congestion-admissible unsplittable cost 60. It is an
announced, unreviewed finite certificate, not a settled literature theorem.
The exact seven-vertex witness was not imported here.

The peer-reviewed planar context is Traub, Vargas Koch, and Zenklusen,
*Single-source unsplittable flows in planar and bounded-genus graphs*,
Mathematical Programming (2026), DOI 10.1007/s10107-026-02365-x. Their proof
uses noncrossing path decompositions and structured discrepancy. It does not
invoke the Four Color Theorem.

## Exact Conditional Transfer

Let `H` be a finite planar conflict graph whose vertices are candidate local
route choices or diagram operations, and let `w(v) >= 0`. The Four Color
Theorem partitions `V(H)` into at most four independent sets. By averaging,
one color class has weight at least

```text
sum_v w(v) / 4.
```

Thus one conflict-free round retains at least one quarter of the declared
nonnegative value. Equivalently, all operations can be scheduled in at most
four conflict-free rounds. This is an immediate standard corollary of the
Four Color Theorem, not a new Four Color proof and not a proof of Goemans'
conjecture.

## Exact Fixtures

| Fixture | Planar | Exact chromatic number | Best color-class weight | Exact MWIS weight |
| --- | --- | ---: | ---: | ---: |
| reported_dgg_three_choice_conflict_abstraction | True | 3 | 1 | 1 |
| alternating_four_detours | True | 2 | 6 | 6 |
| tetrahedral_local_patch_conflicts | True | 4 | 1 | 1 |
| k5_planarity_gate_control | False | 5 | 1 | 1 |

The first row is only a `K3` abstraction of three pairwise-incompatible
binary choices reported around the candidate counterexample. It is not the
counterexample certificate. Its exact chromatic number is three and its
maximum independent set has one vertex, so Four Color reasoning adds no
resolution to the reported cost obstruction.

The tetrahedral `K4` fixture shows that four conflict-free rounds can be
necessary even for a planar conflict graph. The `K5` control needs five colors
and fails the elementary Euler planarity bound. It records the crucial scope
gate: planarity of the underlying flow network or knot projection does not
imply planarity of an arbitrary graph of route or patch conflicts.

## Upgrade To Existing Partial Work

The conditional theorem upgrades one operational part of C35 and C60:
whenever their local monitor or Voronoi-chart conflict graph is separately
proved planar, the local work can be scheduled in four rounds and a
nonnegative-weight conflict-free subfamily captures at least one quarter of
the total weight. It does not prove that the local certificates compose into
global braid safety, nor that the augmented charts recover braid class.

C69 records the genuinely open bridge: define a useful subclass of nice
noncrossing planar SSUF path decompositions whose binary-detour conflict graph
is planar. A single `K5` or `K3,3` minor inside that declared subclass would
falsify the planarity claim.

## Evidence Boundary

- New Four Color proof: `false`
- Proof or disproof of Goemans' conjecture: `false`
- Independent audit of the circulating seven-vertex witness: `false`
- Exact conditional planar conflict-selection corollary: `passed`
- Exact finite fixture checks: `passed`
- New knot-equivalence theorem: `false`

## Sources

- Traub, Vargas Koch, and Zenklusen (2026):
  https://doi.org/10.1007/s10107-026-02365-x
- Dinitz, Garg, and Goemans (1999), original unsplittable-flow theorem:
  https://doi.org/10.1145/301250.301262
- Unreviewed candidate report and explicit caution:
  https://vibemathed.com/problem/dinitz-garg-goemans-unsplittable-flow
