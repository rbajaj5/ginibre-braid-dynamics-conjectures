# Candidate Novel Corollary: Review Brief

## The Claim Worth Highlighting

T56-T57 form a **candidate novel corollary** at the interface of
non-Hermitian random-matrix dynamics, stochastic calculus, and braid
topology.

The derivation is complete under its stated circular complex Brownian/OU
convention. A targeted literature review found close ingredients, but did not
find the combined statement. The appropriate public description is:

> This appears to be a novel corollary or synthesis, subject to confirmation
> by a specialist familiar with non-Hermitian eigenvalue dynamics.

That qualifier concerns priority in the literature, not whether the displayed
deduction is mathematically substantive.

## The Three-Step Chain

### 1. Eigenvector overlaps drive eigenvalue covariance

Bourgade and Dubach study left/right eigenvector overlaps for Ginibre
matrices and emphasize that they characterize joint eigenvalue increments
under Dyson-type dynamics. Esaki, Katori, and Yabuoku give the covariance in
the convention used here:

```text
d<M_i,conj(M_j)> = O_ij dt/N,
d<M_i,M_j> = 0.
```

This is the random-matrix input.

### 2. The discriminant angle has one exact overlap clock

Put

```text
b_i = sum_(j != i) 1/(lambda_i-lambda_j),
Q_D = sum_(i,j) b_i O_ij conj(b_j).
```

For the squared Vandermonde discriminant,

```text
Disc(lambda)=product_(i<j)(lambda_i-lambda_j)^2,
```

the continuously lifted angle satisfies

```text
d Theta_D = 2 Im sum_i b_i dM_i,
d<Theta_D> = (2/N) Q_D dt.
```

Thus all pair interactions and all overlap correlations combine into one
nonnegative scalar clock. Matrix OU mass changes only the modulus of the
discriminant, because

```text
sum_i lambda_i b_i=N(N-1)/2.
```

This is T56.

### 3. The clock controls a genuine braid observable

For a closed simple-spectrum loop, discriminant winding is the Artin exponent
sum of the spectral braid. A standard martingale inequality therefore gives,
on a genuine closed-loop event `L_T`,

```text
P(L_T and |exp(beta)|>=k)
  <= P(A_D(T)>v)+2 exp(-2 pi^2 k^2/v).
```

This is T57. It is an abelian braid observable, not a complete knot or braid
classification.

## What Was Already Known

- Bourgade-Dubach develop the Ginibre overlap statistics and their relation
  to eigenvalue diffusion.
- Yabuoku derives a reciprocal-Vandermonde complex local martingale,
  overlap-dependent quadratic variations, and a Brownian time change in an
  elliptic-Ginibre noncollision proof.
- Discriminant winding as braid crossing number or abelianization is
  classical and appears explicitly in non-Hermitian topology.
- Dambis-Dubins-Schwarz and the martingale maximal inequality are standard.

The novelty candidate is not any one ingredient. It is the exact circular
discriminant-angle clock and its explicit conversion into a braid
exponent-sum probability bound.

## Why The Bourgade Connection Matters

The overlap matrix in T56 is the same geometric object studied in the
Bourgade-Dubach Ginibre overlap program at NYU's Courant Institute. Their
results describe overlap distributions and correlations at equilibrium. T56
suggests a new question for that theory:

> What can those overlap estimates say about the distribution or tails of
> the integrated discriminant angular clock?

A result controlling that clock would convert static or local overlap
information into a path-level statement about spectral braid complexity.
That is a concrete research direction rather than a decorative connection.

## Accessible Questions For Review

1. **Literature:** Has the exact `Q_D` discriminant-angle clock appeared under
   different notation?
2. **Normalization:** Does an independent derivation recover the factor
   `2/N` and the covariance index order?
3. **Bridge law:** What angular drift is introduced when the matrix process
   is conditioned to return?
4. **Asymptotics:** Can Bourgade-Dubach overlap estimates control a truncated
   or stopped version of `A_D(T)`?
5. **Topology:** Can a nonabelian observable be coupled to the same overlap
   data without collapsing to exponent sum?

## Software Contributions That Matter

- Symbolically verify the Vandermonde derivative and OU scaling identity.
- Implement pathwise measurement of `Theta_D`, `A_D`, and overlap matrices.
- Test quadratic-variation convergence under finer time discretization.
- Build stopped-process fixtures that avoid near-collision numerical
  singularities.
- Formalize T56-T57 in a proof assistant after the covariance convention is
  independently checked.
- Maintain a searchable prior-art ledger and record specialist feedback.

These tasks do not require pretending that numerical experiments prove the
theorem. They make the exact statement easier to audit and create the
infrastructure needed for the genuinely open clock-distribution problem.

## Important Boundary

An ordinary matrix diffusion almost never returns to exactly the same
unordered spectrum at a fixed time. Conditioning it to close changes the
drift. T57 is therefore a loop-event corollary, not yet a theorem about
matrix Brownian bridges.

That limitation is also the most natural next mathematical problem.

## Primary Entry Points

- Paul Bourgade and Guillaume Dubach, "The distribution of overlaps between
  eigenvectors of Ginibre matrices," arXiv:1801.01219.
  https://arxiv.org/abs/1801.01219
- Satoshi Yabuoku, "Eigenvalue processes of elliptic Ginibre ensemble and
  their overlaps," arXiv:2004.05872.
  https://arxiv.org/abs/2004.05872
- Syota Esaki, Makoto Katori, and Satoshi Yabuoku, "Eigenvalues,
  eigenvector-overlaps, and regularized Fuglede-Kadison determinant of the
  non-Hermitian matrix-valued Brownian motion," arXiv:2306.00300.
  https://arxiv.org/abs/2306.00300
- Heming Wang, Lingling Fan, and Shanhui Fan, "One-dimensional non-Hermitian
  band structures as Riemann surfaces," arXiv:2401.11661.
  https://arxiv.org/abs/2401.11661

The full proof and novelty boundary are in
`DISCRIMINANT_ANGULAR_CLOCK_NOVELTY_AUDIT.md`.
