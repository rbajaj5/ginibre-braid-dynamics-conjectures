# LDA and Mahalanobis Boundary for C50 Covariates

## Purpose

The C50 extended-`q` GPU table contains repeated optimization runs with
categorical configuration information, learned deformation parameters, and
continuous geometric outcomes. This branch asks whether a latent discrete
regime description helps organize those rows.

It does not use LDA to discover knot types. Each optimization row is treated as
a "document" only in the formal bag-of-tokens sense.

## Token and Covariate Separation

LDA tokens are formed from:

- the exact `q` configuration;
- quintile bins for initial aspect ratio and baseline geometry;
- quintile bins for the three learned log-scale parameters; and
- quintile bins for the six learned shear-layer Frobenius norms.

The following outcomes are excluded from topic construction and retained for
post-fit covariate analysis:

- final sampled distortion;
- baseline/final improvement ratio;
- sampled action bound;
- minimum axis radius; and
- minimum nonlocal chord.

This prevents the topic model from defining a "good outcome" token and then
rediscovering that same label as an association.

Topic count is selected from `K=2,...,6` by mean leave-one-`q`-value-out
perplexity. This is a descriptive model-selection rule, not proof that the
selected number of physical deformation regimes is true.

## T100. Topic Proportions Require Simplex Coordinates

Let `theta` be a random LDA topic-proportion vector in the interior of the
`K`-simplex. Because

```text
sum_i theta_i = 1,
```

its ordinary `K x K` covariance has the all-ones vector in its kernel and rank
at most `K-1`. A raw covariance inverse for Mahalanobis distance is therefore
undefined.

Let `H` be a `(K-1) x K` matrix whose rows are an orthonormal basis of the
zero-sum subspace. The isometric log-ratio coordinates

```text
z = H log(theta)
```

lie in `R^(K-1)`, and Euclidean distance between two such coordinates equals
their Aitchison distance:

```text
||z(theta)-z(phi)||_2
  = ||clr(theta)-clr(phi)||_2.
```

Ordinary covariance and Mahalanobis analysis can then be performed in ILR
space. The experiment uses Ledoit-Wolf shrinkage because finite-sample
covariance can still be ill-conditioned after the geometric singularity is
removed.

This is a standard compositional-data result. Regularization is an estimator
choice, not part of the exact isometry.

## LDA Boundary

LDA assumes exchangeability of tokens conditional on latent topic proportions.
Our binned optimization tokens are an engineered representation, not natural
language and not a claim that the optimizer literally generated them through
the LDA graphical model.

The output distances mean:

- **topic distance:** unusual mixture of learned token regimes;
- **joint distance:** unusual topic mixture and/or unusual continuous outcome;
- **neither:** proof of a topology failure, knot-type novelty, or a C50
  counterexample.

Repeated restarts share configurations and seeds. Leave-one-`q`-out selection
reduces direct configuration leakage but does not make rows independent.
Associations and outlier ranks are therefore descriptive.

## Sources

- David M. Blei, Andrew Y. Ng, and Michael I. Jordan, "Latent Dirichlet
  Allocation," *Journal of Machine Learning Research* 3, 993-1022 (2003),
  https://www.jmlr.org/papers/v3/blei03a.html.
- Juan Jose Egozcue, Vera Pawlowsky-Glahn, Gloria Mateu-Figueras, and Carles
  Barcelo-Vidal, "Isometric Logratio Transformations for Compositional Data
  Analysis," *Mathematical Geology* 35, 279-300 (2003),
  https://doi.org/10.1023/A:1023818214614.

