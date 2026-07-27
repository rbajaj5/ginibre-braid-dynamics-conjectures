# An Arnold-Style Geometric Reading of Pardon

## Why This Lens

Pardon's distortion theorem is filed under geometric topology, but its
working mechanism is not primarily a decomposition of the knot complement.
The proof combines:

1. an integral-geometric estimate that bounds average intersection counts
   of a sweepout by curve length;
2. an integer intersection obstruction on an embedded surface; and
3. a contraction argument showing that too little distortion would force
   the full genus into arbitrarily small regions.

That organization is close to V. I. Arnold's geometric style: begin with a
concrete configuration and functional, exploit a symmetry or sweepout,
extract a qualitative obstruction from an integral quantity, and only then
translate the result into topology. This is a methodological comparison,
not a claim that Pardon's theorem is an Arnold theorem.

The immediate research objects should therefore be:

- action-like line integrals and winding coordinates;
- coarea and Crofton-type averages;
- min-max or sweepout intersection counts;
- singular sets where coordinates or projections fail; and
- variational bounds that remain meaningful before knot identification.

Hyperbolic volume, JSJ decomposition, and other complement invariants can
still identify or organize knots, but they are not the primary engine here.

## T63. Axis-Action/Distortion Lemma

Let `gamma` be a rectifiable closed curve in Euclidean three-space, disjoint
from the `z` axis. In cylindrical coordinates, set

```text
alpha_z = rho dtheta = (-y dx + x dy)/sqrt(x^2+y^2).
```

This one-form has Euclidean comass one. Define its signed axis action by

```text
A_z(gamma) = integral_gamma alpha_z.
```

If `D=diameter(gamma)`, then

```text
distortion(gamma) >= |A_z(gamma)|/(2D).
```

### Proof

Unit comass gives

```text
length(gamma) >= |integral_gamma alpha_z| = |A_z(gamma)|.
```

Choose two points separated by half the total arclength. Their intrinsic
distance is half the length, while their Euclidean distance is at most the
diameter. Hence

```text
distortion(gamma)
  >= length(gamma)/(2D)
  >= |A_z(gamma)|/(2D).
```

The action is geometric, not topological. The form is singular on the axis
and is not closed away from it:

```text
d(rho dtheta) = d rho wedge dtheta.
```

Consequently the action can change under an isotopy that changes the radial
profile. This limitation is essential.

## Standard `T(p,q)` Corollary

For `R>r>0` and coprime nonzero integers `p,q`, consider

```text
gamma_(p,q)(t)=((R+r cos(pt))cos(qt),
                (R+r cos(pt))sin(qt),
                r sin(pt)),
0 <= t < 2pi.
```

This is a standard torus-knot embedding. Direct integration gives

```text
A_z(gamma_(p,q))
  = integral_0^(2pi) q(R+r cos(pt)) dt
  = 2pi qR.
```

The curve lies in the ball of radius `R+r`, so its diameter is at most
`2(R+r)`. T63 therefore gives

```text
distortion(gamma_(p,q))
  >= pi |q| R/(2(R+r))
  >  pi |q|/4.
```

This generalizes the length-diameter part of T62 from standard `T(3,n)` to
all standard `T(p,q)` torus-of-revolution curves. It also explains that
bound as a period/action estimate rather than a lucky speed calculation.

The standard-embedding linear order is already known from Pardon's
discussion. The explicit axis-action formulation and constant are repository
derivations whose literature novelty has not been established.

## Reading Pardon's Proof This Way

Pardon's integral estimate has the schematic form

```text
integral #(curve intersect sweepout level) d(level)
  <= local curve length
  <= constant * distortion.
```

The surface topology supplies a lower threshold `I(F,beta)`: below that
many intersections, the sweepout cuts are inessential. A carefully chosen
cut then preserves the genus-bearing component while shrinking its ambient
region. Repetition contradicts the positive scale of the embedded surface.

In Arnold-style language:

- the intersection count is an observable;
- its sweepout integral is controlled by geometric action;
- `I(F,beta)` is a discrete obstruction;
- the shrinking box is a renormalization step; and
- the contradiction is a qualitative compactness statement.

The hard part of fixed-index torus distortion is not computing another knot
polynomial. It is finding an action or sweepout observable that cannot be
made small by abandoning the standard torus geometry.

## Research Program

### 1. Replace a fixed axis by an optimized geometric certificate

T63 is strong only when a useful axis and radial profile are already
present. For arbitrary representatives of `T(3,n)`, investigate pairs
consisting of the knot and an unknotted braid axis, then optimize a normalized
action over admissible axes. Any claimed lower bound must control both the
action and the diameter without silently fixing the standard embedding.

### 2. Search for a sweepout action that survives isotopy

Pardon's proof succeeds globally because the sweepout is coupled to the
surface intersection number. The fixed-index problem asks for a different
integer obstruction whose forced intersection count grows with `n`, even
when the supporting torus is geometrically distorted or replaced.

### 3. Treat projections through singularity theory

Generic planar projections can be stratified by tangencies, triple points,
and Reidemeister events. Arnold's `J+`, `J-`, and `St` invariants are natural
descriptors of the projected immersion, but they are projection-level data.
They should be tested as complexity controls or event counters, not assumed
to bound three-dimensional knot distortion.

### 4. Couple braid dynamics to action before closure naming

For eigenvalue or particle paths, pairwise angular one-forms provide
continuous pre-discrete observables. Their periods give winding coordinates;
their singularities are collisions. This is the natural interface between
the repository's stochastic angular clocks and geometric knot questions.
Nonabelian braid information still requires ordered encounter data, but the
action variables can supply analytic lower bounds and stopping rules first.

### 5. Use variational optimization only inside certified topology cells

The distortion functional is an `L-infinity` objective and Pardon emphasizes
its noncoercivity. KKT conditions or sequential convexification can produce
local upper-bound constructions, but not all-embedding lower bounds. The
Arnold-style priority is to identify conserved, quantized, or min-max
observables before optimizing coordinates.

## Status and Boundary

```text
T63:
  proved_exact;
  general geometric lemma plus restricted standard-embedding corollary

C50:
  still open;
  no action certificate has been shown to survive arbitrary embeddings
```

No knot count, validation status, or empirical corpus result changes.

## GPU Counterexample Search

The bounded CUDA pilot in `C50_GPU_AMBIENT_ISOTOPY_PILOT.md` complements
the symbolic program. It composes explicit ambient diffeomorphisms and
searches for lower sampled distortion without risking a change of knot type.
The pilot lowers sampled distortion and the fixed-axis action, but its best
distortion still grows across `q=4,7,10,13`.

This supports two methodological conclusions:

1. the fixed-axis action is deformable and cannot by itself settle C50; and
2. GPU optimization is useful for discovering analytic upper constructions,
   not for certifying the all-embeddings lower bound.

## Primary Sources

- John Pardon, *On the distortion of knots on embedded surfaces*,
  Annals of Mathematics 174 (2011), 637-646,
  <https://arxiv.org/abs/1010.1972>.
- V. I. Arnold, *Mathematical Methods of Classical Mechanics*, especially
  the variational and Hamiltonian organization,
  <https://doi.org/10.1007/978-1-4757-1693-1>.
- V. I. Arnold and B. A. Khesin, *Topological Methods in Hydrodynamics*,
  for the geometric use of linking and asymptotic integral invariants,
  <https://doi.org/10.1007/978-1-4757-2063-1>.
- V. I. Arnold, *Topology of Plane Curves, Wave Fronts, Legendrian Knots,
  Sturm Theory and Flattenings of Projective Curves*, for the
  singularity-theoretic projection viewpoint,
  <https://www.mathunion.org/fileadmin/IMU/Publications/Bulletins/1994_1999/39/Arnold.html>.

## Reproducible Check

```bash
python scripts/check_arnold_action_distortion.py
python -m unittest tests.test_arnold_action_distortion -v
```

The generated table checks the closed-form formulas over a bounded set of
winding pairs and aspect ratios. The proof is symbolic and does not depend
on the table.
