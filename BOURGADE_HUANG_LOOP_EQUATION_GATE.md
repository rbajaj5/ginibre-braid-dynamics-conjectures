# Bourgade-Huang Loop-Equation Gate

## Source

Paul Bourgade and Jiaoyang Huang, *Loop Equations Characterize Random Matrix
Statistics*, arXiv:2607.07617v1, submitted July 8, 2026:
https://arxiv.org/abs/2607.07617

## Reading

The paper gives a rigorous characterization program for local Hermitian
random-matrix statistics:

```text
resolvent identity
  + integration by parts or cumulant expansion
  + single-entry stability
  + local law and Ward estimates
  + microscopic rescaling
  + uniqueness of the loop hierarchy.
```

For rational `beta > 0`, the resulting bulk and edge hierarchies characterize
`Sine_beta` and `Airy_beta`, respectively.

The paper attributes this rationality restriction to its construction of
exponential observables and states the all-`beta>0` extension as Conjecture
1.13. Since GOE and GUE correspond to `beta=1` and `beta=2`, this restriction
does not block those background ensembles.

The supplied excerpt is especially useful because it exposes the error
budget. The formal derivative identities are not enough. The proof needs
single-entry Woodbury stability, cumulant remainder estimates, high-probability
resolvent control, and, for some variance profiles, quantum unique ergodicity
to recover a cancellation.

The later branch-factor excerpt exposes a different layer of the uniqueness
proof. It constructs sectorial rays that remain separated from collisions
and branch cuts, reduces square-free derivatives to a radial block system,
and obtains a uniform spectral gap. A Volterra contraction supplies the
normalized solution in each sign sector.

For `beta=2`, a mixed Vandermonde gauge factor reduces the system to scalar
A-type Calogero-Moser-Sutherland equations. The displayed collision
exponents are integral. Consequently those explicit scalar bulk branches are
single-valued around the collision hyperplanes. This is analytic branch
bookkeeping, not a source of nontrivial scalar braid monodromy.

## Terminology Boundary

Here a loop equation is a Schwinger-Dyson identity for resolvent correlation
functions. It is unrelated, without additional construction, to:

- a closed knot or braid diagram;
- a planar loop in a Gram representation;
- a Brownian winding sector;
- a Wilson loop.

Similarity of terminology is not a transfer theorem.

## Relevance To This Repository

The paper supplies a proof architecture that may help analyze local
Hermitian backgrounds in the GOE/GUE branches. It does not presently control
the driven braid grammar or nonnormal Ginibre paths.

For Ginibre dynamics, hermitization can restore a Hermitian resolvent, but it
does not remove the main difficulty: eigenvalue motion depends on nonnormal
left/right eigenvector overlaps. A winding or braid-word projection discards
variables that may be required for closure of the hierarchy.

The random-regular-graph application also shows that the integration-by-parts
mechanism is ensemble-specific. Discrete graph switchings can replace
entrywise cumulants, provided the switching derivative is linearized and its
errors are controlled. Likewise, a GOE/GUE sample conditioned on a detected
spectral pocket is no longer the unconditional Gaussian ensemble. Any
post-selection loop equation needs conditional integration by parts or
selection-boundary corrections.

The proposed next symbolic target is therefore a stopped, hermitized
two-point loop identity with overlap-dependent remainder terms. A braid or
winding statement should come only after those terms are bounded.

## Reproducible Gate

Run:

```powershell
py -3.12 -m pytest tests/test_loop_equation_transfer_gate.py -q
py -3.12 scripts/check_bourgade_huang_loop_equation_gate.py
```

The checker uses exact rational arithmetic for the differentiated resolvent
and Woodbury identities. It also verifies the ordered derivative contraction
and divided-difference trace identity behind equations (2.44)-(2.49). Its
artifacts inventory the hypotheses that remain missing for a nonnormal
braid-law transfer.

## Claim Status

- finite resolvent algebra: `exactly_checked_on_fixtures`
- explicit `beta=2` scalar collision monodromy: `trivial_on_checked_formula`
- Bourgade-Huang theorem: `cited_not_reproved`
- transfer to nonnormal Ginibre braids: `blocked`
- literature novelty: `not_assessed`
- new theorem claim: `none`
