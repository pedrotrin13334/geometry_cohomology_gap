# Direction extrapolation in the effective complexity-profile space

Generated: `2026-12-15T16:01:16.329645+00:00`

## Method (pilot, effective geometry)

Coordinates are the v2 profile coordinates: $k_1^{v2}$ = nontrivial states of the minimal reduced Mealy automaton; $k_2^{v2,1/2}$ with factor description length $\ell(C_p)=\log_2 p$ for cyclic prime factors and $\ell(Q)=d(Q)$ for non-cyclic simple factors. Given two datum-generated profiles $p_1,p_2$ in a parametric chart, the **direction** is $\Delta=p_2-p_1$ and the extrapolated third target is $p_3=p_2+\Delta$. The datum-dependent realization operator $R(p,d)$ searches the requested chart's datum family for the group minimizing $|k_2(p_3)\text{ residual}|$, constructs the explicit trivial-section Mealy automaton datum, recomputes its profile from the datum, and checks the image is outside the original atlas seed set and the prior 39-pilot set.

This is a **computable affine step in the effective profile coordinates**, not a manifold tangent/connection; realization is not unique group recovery.

## Experiments

| id | chart | p1 | p2 | direction | target p3 | datum chosen by R | realized group | realized profile | k2 residual | preserved <=0.01 | outside seed+pilots | GAP order/min-gen |
|---|---|---|---|---|---|---|---|---|---:|---|---|---|
| EXP_SIMPLE_A | simple_A (A_n trivial-section automata) | (2, 0.104901) | (2, 0.072146) | (0.000000, -0.032755) | (2, 0.039392) | {"n": 15} | extrap_A15 (deg 15, 2 states) | (2, 0.038216) | 0.001175 | True | True | True / True |
| EXP_PRODUCT_AxC2 | product_AxC2 (A_n x C2^k trivial-section automata at fixed n, varying k) | (3, 0.145936) | (4, 0.172763) | (1.000000, 0.026827) | (5, 0.199591) | {"n": 12, "k": 5} | extrap_A12_x_C2^5 (deg 22, 5 states) | (5, 0.197957) | 0.001634 | True | True | True / True |

### Experiment A — simple alternating chart

- $p_1$ = `extrap_A8` = (2, 0.104901); $p_2$ = `extrap_A10` = (2, 0.072146); $\Delta$ = (0.000000, -0.032755); target $p_3$ = (2, 0.039392).
- R selected datum `{"n": 15}` -> new group `extrap_A15` (degree 15, 2 states); realized profile (2, 0.038216, theta=0/1 values 0.025478/0.050955); residual 0.001175.
- The target lies beyond the two anchors along the chart's decreasing-$k_2$ direction; the realized group is outside both the atlas seed and the prior pilot set (A_15 was not in the 13 simple pilots).

### Experiment B — direct-product chart at fixed n=12

- $p_1$ = `extrap_A12_x_C2^3` = (3, 0.145936); $p_2$ = `extrap_A12_x_C2^4` = (4, 0.172763); $\Delta$ = (1.000000, 0.026827); target $p_3$ = (5, 0.199591).
- R selected datum `{"n": 12, "k": 5}` -> new group `extrap_A12_x_C2^5` (degree 22, 5 states); realized profile (5, 0.197957, theta=0/1 values 0.182729/0.213184); residual 0.001634.
- The direction changes both $k_1$ (3 -> 4 -> extrapolated 5) and $k_2$; R found new k=5 datum `extrap_A12_x_C2^5` (A_12 x C2^5, 5 generator states, degree 22), outside both the atlas seed and prior pilots (prior pilots only k=3,4).

## Verification and extrapolation conditions

- **Profile preservation (pilot tolerance 0.01 in $k_2$):** both realized profiles pass (0.001175, 0.001634).
- **Image outside seed and prior pilots:** both new groups are outside the original atlas cloud seed and the 39-pilot set.
- **GAP permutation-group verification:** order and minimal generator number match for both realized groups (rows in `data/extrapolation_direction_verification.json`).
- **Defined on a chart region:** both directions are in one-parameter chart families (A_n and A_n x C2^k) on which R is defined over n=5..120; this is a grid/chart pilot, not a proof of region-wide definition.

## New realized groups

| experiment | name | family | degree | states | order | k2 theta=0 / 1/2 / 1 | target | residual |
|---|---|---|---:|---:|---|---|---|---:|
| EXP_SIMPLE_A | extrap_A15 | simple_alternating_trivial_sections | 15 | 2 | 653837184000 | 0.025478 / 0.038216 / 0.050955 | (2, 0.039392) | 0.001175 |
| EXP_PRODUCT_AxC2 | extrap_A12_x_C2^5 | finite_direct_product_trivial_sections | 22 | 5 | 7664025600 | 0.182729 / 0.197957 / 0.213184 | (5, 0.199591) | 0.001634 |

## Caveats

- The anchor profiles $p_1,p_2$ are datum-generated pilot profiles (the original atlas has no simple-record profiles and no low-$k_2$ k1=3/4 points); they are valid points of the effective profile cloud.
- The operator uses the datum family $d$ as an input: different charts realize the same profile space by different group families; profile alone does not select a group.
- Both realized groups are finite trivial-section automata with $k_3=0$; this does not realize infinite branch/core groups or certify structural purity on the original atlas (which remains 9 mixed fibers).
- This is a pilot; a full operator needs enumeration/search over (states, degree, transitions), held-out target tests, and certified structural invariants.

## Files and atlas write-back

- Outputs: `output/extrapolation_directions.{csv,json}`, `output/extrapolation_direction_groups.json`, `output/plot_extrapolation_directions.png`.
- Data: `data/extrapolation_directions_full.json`, `data/extrapolation_direction_verification.json`.
- Atlas write-back: status **success**; tables extrapolation_directions=2, extrapolation_direction_groups=2; backup `atlas_backup/atlas.sqlite` (sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`); modified sha256 `26e11622681c734aab6cd8ece75b1349c03ab5b7b10fee4e9584457f2a660f01`; existing tables verified unchanged: 42. Details: `docs/atlas_writeback_extrapolation.md`.
