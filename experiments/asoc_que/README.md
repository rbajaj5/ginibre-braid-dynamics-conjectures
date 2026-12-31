# ASOC, quantum unique ergodicity and a three-level diagnostic

[Read the first report](ASOC-QUE.pdf) for the results, proof and references. This folder is an optional numerical experiment.

## Results

I checked the dephasing argument in [Chi et al.](https://arxiv.org/abs/2612.46167v1) with two separate experiments. The [theory note](THEORY.md) proves a sharp worst-case bound for a spectral approximation. The [guided sweeps](SWEEPS.md) examine the spatial projection used in the paper.

**Spectral test.** Keep the full diagonal and only coherences inside a set of three eigenstates. The three largest populations minimize worst-case absolute error over all norm-bounded Hermitian observables at a fixed time. For one fixed observable and independent uniform phases, a maximum-weight triangle minimizes mean squared error. A four-level counterexample shows that either choice can increase finite-window mean squared error more than twentyfold even when the retained probability approaches one.

**Circuit data.** The independent 12-site calculation agrees with direct gate propagation within 1.2e-12 at the paper's 20 times. For +x, the three most populated eigenstates carry 54.43% of the initial mass. Retaining their mutual coherences lowers RMS from 0.07089 to 0.04689. The authors' ASOC errors at bond 16 give 0.03745. For +y, the spectral improvement falls to 0.66%.

**Generalization.** [pockets.csv](pockets.csv) covers five lengths (4, 6, 8, 10, 12) and 18 product inputs per length. No time values enter the level selection. Cells below count lower / higher / tied RMS for the first method relative to the second, with a 1e-12 tie tolerance.

| Comparison | T = 2, 4, …, 40 | T = 42, 44, …, 80 |
| --- | ---: | ---: |
| Observable-weighted vs largest populations | 46 / 28 / 16 | 47 / 27 / 16 |
| Observable-weighted vs full dephasing | 71 / 19 / 0 | 70 / 20 / 0 |
| Largest populations vs full dephasing | 71 / 19 / 0 | 66 / 24 / 0 |

The two selection rules choose identical triples in 16 cases. For 12-site +x they choose the same levels, with later-window RMS 0.03547 against a dephased 0.05204. The 12-site +y weighted choice loses to full dephasing in that window (0.01678 vs 0.01660). The windows share a circuit. The 90 cases are descriptive comparisons without an independence assumption.

Inputs are +x, −x, +y, equatorial angles 30°, 45°, 60° from +x, +z, −z, an alternating computational-basis state starting with 0, spins along (1,1,1) normalized, and eight products of independent uniform Bloch directions with seed 261246167 + L. Level IDs increase with the one-step phase θ in exp(−iθ), starting at zero. Each share is a fraction of phase-averaged off-diagonal power. Each mass is a sum of initial probabilities.

**Sweep check.** A separate dense implementation of the guided row-space rule tests 48 small-chain cases. At six sites, +x, T = 1 and bond cap 1, repeated sweeps settle with cut spread below 3e-14, yet the absolute magnetization error is 0.24048. This tests an intentionally tiny bond cap. It does not measure the production calculations' error.

## Run

Python 3.12, NumPy 2.3.5 and SciPy 1.17.0 were used. No network, PyTorch or GPU is needed. Run from the experiments/asoc_que directory.

```sh
OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 python chain.py
python verify.py
OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 python pockets.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python dense_asoc.py
python validate.py
```

The first command does dense 4096-dimensional linear algebra. Allow a few GB of working memory. For a quick check of the supplied spectral summary and the two-qubit example, run the second and last commands with the supplied files. Keep assertions enabled. Different BLAS implementations may change low-order digits.

## Scope

- `chain.py` independently implements the Strang circuit of Chi et al., Fig. 6, for 12 sites. It uses a real symmetric sine of the Floquet operator, verifies all eigenpairs against the original complex matrix, and compares spectral and direct single-site / ZZ propagation. It computes diagonal weights, a conserved projection, and a top-population test inspired by §1 of the Ginibre braid repository. The +y polarized input is an additional control. The independent guided sweeps for +y cover only four and six sites.
- `verify.py` recalculates statistics from the authors' released figure CSVs and checks both sweep directions for the illustrative rank-one counterexample. It does not launch ASOC or reproduce any large-scale circuit, quantum hardware experiment or tensor-network contraction. Fig. 4 uses common time stamps and the first peak at bond dimension 2048. Torus fits use positive powers and the five leave-one-out refits at Jt = 5 and 6.
- `spectrum.json` and `exact_chain.csv` contain the independent small-system results. `all_times.csv` gives both exact direct traces and spectral approximations for n = 1,...,800. The all-level diagonal is kept even when only k levels remain coherent. The 20 matched times are n divisible by 40. The 780 other times in the same circuit are correlated, with no statistical independence assumed.
- `checks.json` contains the recalculated statistics. `comparison.csv` combines the 20 matched direct/spectral targets with predictions reconstructed by adding each pair of published signed errors to our exact curve. These reconstructed approximate curves are not independently simulated. RMS totals use the sum of signed errors before squaring.
- The operator diagonal weight is the squared norm fraction in the U basis. The 93.05% figure refers only to the exact operator's diagonal squared norm. The projection coefficient applied to the initial state produces a different statistic, recorded separately.
- No inference about stochastic braid dynamics or generic many-body QUE follows from these finite tests.

## Pinned inputs

Paper v1 <https://arxiv.org/abs/2612.46167v1>

Authors' repository <https://github.com/Chi-RZ/ASOC/tree/2fae999642e1a2602dd2a6f361748fd7675ab34b>. The split is specified in `src/asoc/models/chain.py`. The ten upstream CSVs in `data/` are reproduced with the authors' MIT license in `data/LICENSE`. Paths in that repository follow.

- `figures/fig6/fig6b_diagonal_weight.csv`
- `figures/fig6/fig6c_error_split_chi16.csv`
- `figures/figS2/figS2b_error_split_chi8.csv`
- `figures/figS2/figS2a_midpoint_errors.csv`
- `figures/fig6/fig6a_L30_magnetization.csv`
- `figures/fig2/asoc_11x11.csv`
- `figures/fig4/omega_gamma.csv`
- `figures/fig4/asoc.csv`
- `figures/fig5/asoc_final_cut.csv`
- `figures/figS3/tfim6x6.csv`

The three-level diagnostic and fixed-projector resolvent calculation adapt the block arguments in <https://github.com/rbajaj5/ginibre-braid-dynamics-conjectures/blob/7a74b0cf1c37f69e5ea1367ec5ffb5203ae728d3/BLOCK_PAIR_WINDING_THEOREMS.md>, §§1 and 5. The selection by initial-state weight, complement dephasing, control experiment and analytic two-qubit example are checks for this note, not results ascribed to that repository or the paper.
