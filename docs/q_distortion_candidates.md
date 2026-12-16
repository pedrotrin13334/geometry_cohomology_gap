# q-distortion pass on extrapolation and neighborhood candidates

Definitions follow the atlas q pass (`Q_DISTORTION_THEOREM.md`):
- `alpha = log2(classes)/log2(order)` at the selected level,
- `iota = ActionDefects(G_n, ker(G_n->G_{n-1})) / log2(order)` (normalized
  conjugation action image; gauge-dependent action-image convention),
- `q = Var(eigenvalues of generating-set Laplacian
  L=I-(1/2k)sum(P_s+P_s^{-1}))`,
- `gap = lambda_1`, `g = -log(lambda_1)/log(degree)`,
- `delta = q - alpha + iota`, `delta_g = g - alpha + iota`, `q<=g`.

Feasibility for this targeted pass: group order <= 100000, kernel order <= 300,
level degree <= 256, with the deepest feasible level selected (preferring
nontrivial kernel <=300). GAP exit 0; all 71 collected candidates computed.

## Summary

| metric | count |
|---|---:|
| unique candidates collected | 71 |
| q computed | 71 |
| delta > 0 | 45 |
| delta_g > 0 | 54 |
| q <= g | 60 |
| with provided exponential ball census | 46 |
| exponential with delta > 0 | 30 |
| exponential with delta_g > 0 | 44 |
| exponential with q <= g | 46 |

Sources: 6 anchors, 19 counterexample seeds, 33 type-poor-neighborhood
records, 13 extrapolation-targeted records. Selected levels span n=1..8;
shallow level-2 ternary entries frequently have `iota = 1.0`, the
gauge-inflated action-defect convention warned about in the atlas ledger.
Those positive margins are therefore weak evidence; deeper-level entries
(n>=3) are more informative.

## Stronger deeper-level examples (n>=3, exponential ball)

| name | S,A | n | order | alpha | iota | q | g | delta | delta_g | q<=g | ball h_type | margin |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `0a5720270f67` | 3,3 | 3 | 13122 | 0.426 | 0.421 | 0.517 | 1.060 | 0.511 | 1.055 | yes | 0.330 | 0.107 |
| `6167532b1c66` | 3,3 | 3 | 13122 | 0.426 | 0.421 | 0.517 | 1.060 | 0.511 | 1.055 | yes | 0.330 | 0.107 |
| `3af54b71de5e` | 3,3 | 3 | 13122 | 0.426 | 0.421 | 0.505 | 0.886 | 0.499 | 0.881 | yes | 0.330 | 0.106 |
| `5dc7e4fc3c63` | 3,3 | 3 | 39366 | 0.396 | 0.481 | 0.357 | 0.828 | 0.442 | 0.913 | yes | 0.347 | 0.177 |
| `80d40de58326` | 3,3 | 3 | 39366 | 0.396 | 0.481 | 0.332 | 0.985 | 0.417 | 1.070 | yes | 0.330 | 0.158 |
| `4bfa03464805` | 3,3 | 3 | 39366 | 0.396 | 0.481 | 0.332 | 0.903 | 0.417 | 0.988 | yes | 0.311 | 0.158 |

Anchor references at their selected deepest feasible levels:
- `a3t_cc348c382f`: n=3 order 162, alpha 0.504, iota 0.352, q 0.295,
  g 0.632, delta 0.143, delta_g 0.480, q<=g.
- `a2t_79bbe62a34`: n=3 order 486, alpha 0.555, iota 0.290, q 0.282,
  g 0.607, delta 0.017, delta_g 0.341, q<=g.
- `a2t_ef03468c01`: n=5 order 19683, alpha 0.608, iota 0.143, q 0.259,
  g 0.472, delta -0.206, delta_g 0.007, q<=g.
- `a3t_d50e0cd179`: n=5 order 6144, alpha 0.583, iota 0.270, q 0.156,
  g 8.365, delta -0.157, delta_g 8.052, q<=g.
- `a3_af24d37a59`: n=8 order 256, alpha 1.0, iota 0, q 0.167,
  g 0.538, delta -0.833, delta_g -0.462, q<=g.

Interpretation: q-distortion positive margins are accessible in the
neighborhood/extrapolation cloud, especially at n=3 3-state ternary groups with
positive delta/delta_g and q<=g. However, their ball type entropies remain
above the stage-2 threshold (h_type ~0.31-0.35 and margin ~0.10-0.18), and
shallow iota=1 entries are gauge-inflated. No stage-1+stage-2+positive-margin
survivor has emerged yet.

Files: `output/q_distortion_candidates.json/.csv`,
`data/q_distortion_candidates.json`.
