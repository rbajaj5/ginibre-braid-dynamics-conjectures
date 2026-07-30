# KZ Algebraic-Geometry Gate

## Result

The checker constructs the factor-swap residues `t_ij = P_ij` on
`V^tensor n` and verifies, with exact integer matrices,

```text
[t_ij,t_kl] = 0
[t_ij,t_ik+t_jk] = 0.
```

All **3** positive fixtures pass. On rational points of
the configuration-space complement, every component of the curvature of

```text
A = sum_(i<j) t_ij dlog(z_i-z_j)
```

vanishes exactly. Scaling only `t_13` by two breaks the infinitesimal braid
relations and produces nonzero curvature, so the gate detects a plausible
normalization error rather than merely returning success.

## Algebraic-geometric meaning

`Conf_n(C)` is the complement of the discriminant hyperplane arrangement
`prod_(i<j)(z_i-z_j)=0`. The KZ connection is logarithmic along that
divisor. Flatness is the algebraic consistency condition that permits
homotopy-invariant parallel transport and hence monodromy representations of
the pure braid group.

This is the appropriate role for algebraic geometry in the audit: check the
discriminant complement, residue relations, logarithmic singularities, and
flatness before interpreting monodromy. It does not prove that a proposed
physical string background exists.

## Nonabelian order channel

For `V=C^2` and three strands,

```text
[t_12,t_23]
```

has exact rank **4** and squared Frobenius norm
**12**. Thus ordered local packets can
agree at additive pair-winding level while differing in the degree-two
noncommutative channel. This implements the missing finite-dimensional test
from `CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md`.

## Collision-divisor channel gate

Near `z_1=z_2`, the singular part is `t_12 dlog(z_1-z_2)`. For the swap
residue, the exact projectors

```text
Pi_plus  = (I+t_12)/2
Pi_minus = (I-t_12)/2
```

split the tensor space into symmetric and antisymmetric channels. All
**3** fixtures pass projector orthogonality, completeness,
and rank checks. On `V^tensor n`, the ranks are

```text
dim(Pi_plus)  = d^(n-1)(d+1)/2
dim(Pi_minus) = d^(n-1)(d-1)/2.
```

This is a local collision-residue factorization check. It is not the full
factorization theorem for sheaves of conformal blocks over the boundary of
the moduli space of stable curves.

## Physics and rigor boundary

The KZ equations arise in Wess-Zumino-Witten conformal field theory, and
Kohno identifies their integrable-connection monodromy with braid-group and
Yang-Baxter representations. Conformal blocks on families of stable curves
provide a genuine algebraic-geometric route toward worldsheet CFT.

This finite-matrix gate is not a construction of the quantum field theory in
the constructive-QFT sense. It verifies one algebraic consistency layer. It
also does not validate generic string phenomenology.

## String/knot research queue

1. **Completed gate:** KZ residues, infinitesimal braid relations, and
   rational-point flatness.
2. **Partial boundary gate completed:** symmetric/antisymmetric residue
   channels at a simple collision. Full conformal-block factorization over
   stable-curve boundary divisors remains open here.
3. **Knot/string gate:** framing-normalized HOMFLY data before testing
   Ooguri-Vafa or LMOV integrality transforms.
4. **Stochastic gate:** derive a stopped covariant generator for KZ holonomy
   only after augmenting Ginibre eigenvalues by overlap data.
5. **Constructive boundary:** do not infer a probability measure or
   Osterwalder-Schrader reconstruction from formal monodromy alone.

## Primary sources

- Knizhnik and Zamolodchikov, *Current Algebra and Wess-Zumino Model in Two
  Dimensions* (1984):
  https://inspirehep.net/literature/210258
- Kohno, *Monodromy Representations of Braid Groups and Yang-Baxter
  Equations* (1987): https://doi.org/10.5802/aif.1114
- Tsuchiya, Ueno, and Yamada, *Conformal Field Theory on Universal Family of
  Stable Curves with Gauge Symmetries*:
  https://archive.mpim-bonn.mpg.de/id/eprint/2838/
- Witten, *Quantum Field Theory and the Jones Polynomial* (1989):
  https://doi.org/10.1007/BF01217730
- Ooguri and Vafa, *Knot Invariants and Topological Strings*:
  https://arxiv.org/abs/hep-th/9912123
