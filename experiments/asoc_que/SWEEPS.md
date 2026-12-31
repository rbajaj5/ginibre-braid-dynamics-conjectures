# Small-chain guided sweeps

Does agreement between cuts certify the observable on the Ising model itself? This independent NumPy test of the guided projection in [Chi et al., Fig. S1 and Supplement I](https://arxiv.org/pdf/2612.46167v1#page=9) shows that the answer can be no even with converged operators.

Run from this directory with NumPy (tested with 2.3.5) and assertions enabled.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python dense_asoc.py
```

## Tight convergence check

The second experiment reruns four selected cases at T = 1 and bond cap 1. Each starts from an independent forward truncation and stops when the largest absolute Frobenius change over every forward and backward operator falls below 1e-11 from one full cycle to the next. This deliberately allows up to 100 cycles. Results are in [fixed_points.csv](fixed_points.csv).

| Sites | Input | Cycles | Spread across cuts | Guided estimate | Exact circuit | Absolute error |
|---:|:---:|---:|---:|---:|---:|---:|
| 4 | +x | 17 | 9.68e-14 | 0.779501 | 0.618874 | 0.160627 |
| 4 | +y | 16 | 2.90e-14 | -0.579703 | -0.367911 | 0.211792 |
| 6 | +x | 18 | 2.45e-14 | 0.789752 | 0.549275 | 0.240477 |
| 6 | +y | 18 | 4.35e-14 | -0.538300 | -0.114799 | 0.423500 |

These are numerical fixed points at an intentionally tiny bond cap. They illustrate the distinction between convergence and accuracy. They give no estimate of the error at the paper's larger bond dimensions.

## Grid and reproducibility

[dense_asoc.csv](dense_asoc.csv) contains the full 48-case grid. We use open L = 4, 6 chains, all spins polarized along +x (paper) or +y (control), bond caps 1, 2, 4 and T = 0.5, 1, 2, 4. The fields are (1.05, -0.5), the ZZ interaction is -1, each symmetric step of 0.05 has the local fields on the outside and the observable is X at site L/2, indexed from zero. The independent reference powers the uncompressed one-step matrix. For both four-site inputs a full cap of 16 recovers T = 1 within 1e-10.

Each target starts afresh with one unguided TT-SVD forward pass. We alternate up to five backward-forward cycles, checking successive forward means over all cuts starting at the second guided cycle. The 0.001 threshold is met in 22 of 48 cases. The other runs hit this test's cap of 11 half-sweeps including initialization. SVD choices and near degeneracies can affect individual trajectories.

Each update conjugates a dense matrix, expands it in normalized Pauli products and alternates spatial sweep direction with layer parity. The left singular vectors of the guide unfolding give a basis for its left block. Contracting these into the current target M produces the guided rows EM. Retain their row space, fill remaining capacity with right singular vectors of the perpendicular residual, and reorthogonalize. The numerical cutoff is 1e-12 relative to the largest guide singular value for the guide rank and relative to the target norm for guided and filler rows. This uses an explicit full left operator basis. The fill rule, initialization, sweep schedule and dense implementation can differ from the authors' factorized algorithm. No continuation across target times, random SVD, trace normalization or positivity repair is used.

## Error accounting

Let W be one-step unitary conjugation, r[k] = Wρ[k−1] − ρ[k], and s[k] = W†O[k] − O[k−1]. The stored O[k] are precisely the guides used for the reported forward pass. Set d[0] = 0 and d[k] = Wd[k−1] + r[k]. Telescoping gives

```text
exact − estimate = first + mixed
first = Σ_k <O[k], r[k]>
mixed = Σ_k <s[k], d[k−1]>
```

The inner product is the unnormalized Hilbert–Schmidt product. The maximum single linear overlap in the final grid sweeps was 3.58e-15 or less. The maximum absolute error in the displayed identity was below 3.84e-15. The mixed term accounts for the nonzero bias. Evaluating it this way requires dense propagation and serves as a diagnostic.

- `unguided` is the final overlap of a forward TT-SVD evolution. `corrected` adds its first-order term using independent backward TT-SVD guides.
- `mean_change` is the absolute change of the mean cut overlap. `spread` is the largest minus smallest overlap at a single sweep.
- `signed_error` is the guided estimate minus the exact value, opposite the sign on the left of the displayed identity. `max_linear` and `defect` are the largest single absolute linear overlap and the absolute identity discrepancy.
