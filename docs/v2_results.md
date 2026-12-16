# Results: complexity-profile framework v2.0

Generated: `2026-12-15T16:01:11.812381+00:00`

## 1. What v2 changed (versioned revision; additions only)

1. **$k_1^{v2}$ = minimal reduced Mealy-automaton state count.** Explicit sweep/champion transducers are minimized by partition refinement in Python; generalized Grigorchuk words and named FR groups use `FR.Minimized` in GAP; one trivial identity fixed-state class is removed (replaced by the identity word in $F(S)$). Distribution over 518 automaton records: `[0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 16]` (symmetry-class consistency: 208 classes checked, 0 inconsistent). Champion `champ_m4` reduces from 16 raw to 8 states, matching `champ_m3` (both 8), removing the v1 residual outlier.
2. **$k_2^{v2,\theta}$ = prime-dependent factor description length.** For cyclic prime factors use $\ell(C_p)=\log_2 p$; for non-cyclic simple factors use $\ell(Q)=d(Q)$ (minimal generator number). For solvable quotients with normal maximal cyclic-prime chains, $k_2^{v2,\theta}=(1-\theta)\,\Omega/\log_2|G_n|+\theta$. Results: **61** original automaton records now have $k_2^{v2,0}\ne k_2^{v2,1/2}$ (non-degenerate theta on mixed-prime quotients); pure 2-groups remain at $k_2=1$ inherently.
3. **Extrapolation pilots + pilot operator** (new groups, not original atlas records) and **projection sensitivity** added; nothing existing was overwritten.

## 2. v2 atlas cloud results

- Cloud rows: **514** (518 automaton records; 4 trivial order-1 records remain `AMBIGUOUS` 0/0).
- Distinct profile points (6-decimal rounding): **49**; fibers: **49**; mixed fibers: **9** (v1 was 41 points / 8 mixed).
- Projection residual (leave-one-out, $w_1=1/16$, $w_2=1$): median **0.000000**, mean **0.000283**, p95 **0.000000**, p99 **0.011422**, max **0.017794**, zero fraction **0.953** (v1 max was 2.0; v2 max is a >100x reduction).
- Region boxes v2:

| label | count | min k1 | max k1 | min k2 | max k2 | centroid (k1,k2) |
|---|---:|---:|---:|---:|---:|---|
| solvable | 84 | 2 | 12 | 0.815465 | 1.000000 | (3.4524, 0.987221) |
| self-similar-branch | 10 | 2 | 4 | 0.815465 | 1.000000 | (3.6000, 0.950151) |
| self-similar-nonbranch | 1 | 2 | 2 | 1.000000 | 1.000000 | (2.0000, 1.000000) |
| finite-other | 28 | 1 | 3 | 0.815465 | 1.000000 | (2.0714, 0.934338) |
| other | 391 | 2 | 16 | 0.815465 | 1.000000 | (9.6496, 0.988147) |

Region-box overlap still fails on v2: all present boxes overlap (minimum pairwise distance 0). Mixed fibers v2:

| profile (k1_v2, k2_v2^1/2) | size | labels | group ids (first 20) |
|---|---:|---|---|
| (2, 0.815465) | 8 | finite-other, other, self-similar-branch, solvable | 9,508,510,517,519,525,531,577 |
| (2, 1.000000) | 35 | finite-other, self-similar-nonbranch, solvable | 2,6,12,13,14,15,19,23,24,37,50,51,91,131,132,253,374,380,381,382,... |
| (3, 0.815465) | 3 | other, self-similar-branch | 8,563,576 |
| (3, 0.840606) | 2 | other, solvable | 592,602 |
| (3, 0.847531) | 2 | other, solvable | 579,580 |
| (3, 1.000000) | 51 | finite-other, other, solvable | 377,378,379,383,384,385,386,387,388,389,391,392,393,394,395,397,398,399,400,401,... |
| (4, 1.000000) | 29 | other, self-similar-branch, solvable | 1,3,16,17,18,20,21,22,29,31,35,39,43,45,61,71,81,101,111,121,... |
| (8, 1.000000) | 22 | other, solvable | 4,5,10,11,25,26,27,28,30,32,33,34,36,38,40,41,42,44,46,47,... |
| (12, 1.000000) | 90 | other, solvable | 133,134,135,136,138,140,141,142,144,145,150,152,156,158,159,160,162,163,168,169,... |

### Why purity still fails on the original atlas

- 391 cloud records remain labelled `other` (no per-record structural column in the atlas; evidence-only policy), and they share profiles with finite-other/solvable/branch records.
- All original finite records in the atlas are still labelled `finite-other` (precedence rule from v1); `simple` is absent in the original atlas. v2 did not change the evidence-only label rules for original records, only the coordinates. The pilots below show that once simple/solvable finite groups are included, the low-k2 region separates cleanly at the point/fiber level.

## 3. Projection-metric sensitivity (v2 cloud)

| variant | x | y | w1 | w2 | median | mean | p95 | max | zero fraction |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| v2_primary_raw_w1_1max | k1_v2 | k2_v2_theta05 | 0.0625 | 1 | 0.000000 | 0.000283 | 0.000000 | 0.017794 | 0.953 |
| v2_unit_weights | k1_v2 | k2_v2_theta05 | 1 | 1 | 0.000000 | 0.000283 | 0.000000 | 0.017794 | 0.953 |
| v2_k2_only | k1_v2 | k2_v2_theta05 | 0 | 1 | 0.000000 | 0.000061 | 0.000000 | 0.007953 | 0.975 |
| v2_k1_norm_unit | k1_norm_v2 | k2_v2_theta05 | 1 | 1 | 0.000000 | 0.002793 | 0.012733 | 0.266667 | 0.926 |

The raw weighted metric is dominated by k2 differences; the `k1_norm` variant raises the max residual to 0.267 because normalization removes the duplicate-block coincidence. Median stays 0 under all variants because ~95% of records are exact duplicate profile points.

## 4. Extrapolation pilots (new automaton groups)

- Pilots generated: **39**, all trivial-section finite-state automata ($k_3=0$), **0 in the original atlas seed set**; k1_v2 values [1, 2, 3, 4]; structural regions: {'solvable': 8, 'simple': 13, 'self-similar-branch': 0, 'self-similar-nonbranch': 0, 'finite-other': 18, 'other': 0}; k2_v2^1/2 range [0.0141, 0.7153].
- Families: simple alternating $A_n$ (n=5..30, 13 pilots, k1=2, k2=1.5/log2(n!/2) from 0.254 down to 0.014); finite direct products $A_n\times C_2^k$ (k=3,4, 18 pilots, k1=k, k2=(k+1.5)/(log2(n!/2)+k)); cyclic $C_p$ (8 pilots, k1=1, k2=0.5+0.5/log2 p).
- GAP verification of permutation generator groups (degree <= 20): order matches **25/25**, minimal generator number matches **25/25**.
- Extended cloud (original v2 + pilots): **553 rows**, **88 distinct profile points** (from 49), mixed fibers **9**. Pilots introduce no new mixed fibers: every pilot profile point is pure. Simple region box is k1=2, k2 in [0.0141, 0.2539], disjoint in k2 from solvable/branch/other/nonbranch boxes (all k2>=0.815); its bounding box touches only finite-other because the finite-other bbox spans both high-k2 original points and low-k2 k1=3,4 pilots (a bounding-box hull artifact; no actual finite-other points lie in the simple box).

Sample pilots:

| name | degree | k1_v2 | k2_v2^1/2 theta=0.5 | structural_label | in_seed_set |
|---|---:|---:|---:|---|---|
| pilot_A5 | 5 | 2 | 0.253941 | simple | False |
| pilot_A9 | 9 | 2 | 0.085866 | simple | False |
| pilot_A12 | 12 | 2 | 0.053888 | simple | False |
| pilot_A25 | 25 | 2 | 0.018142 | simple | False |
| pilot_A30 | 30 | 2 | 0.014057 | simple | False |
| pilot_A5_x_C2^3 | 11 | 3 | 0.505227 | finite-other | False |
| pilot_A12_x_C2^3 | 18 | 3 | 0.145936 | finite-other | False |
| pilot_A5_x_C2^4 | 13 | 4 | 0.555169 | finite-other | False |
| pilot_A12_x_C2^4 | 20 | 4 | 0.172763 | finite-other | False |
| pilot_C5 | 5 | 1 | 0.715338 | solvable | False |
| pilot_C31 | 31 | 1 | 0.600925 | solvable | False |
| pilot_C1009 | 1009 | 1 | 0.550107 | solvable | False |

### Pilot realization operator R(p,d)

- Target grid points: **23**; profile preserved within 0.01 in k2: **15/23**; outputs outside seed set: **23/23**; median absolute residual **0.004064**.
- This is a pilot, not the full operator R(p,d): feasibility holds on the tested grid; larger residuals occur where the finite pilot grid is sparse (e.g., k1=4, k2 near 0.5). All 23 selected pilots are outside the atlas seed set, satisfying the non-seed image condition on the grid.

## 5. Generative-parameter seed validation (measured)

| region | parameter | range / measurement | profile_changes |
|---|---|---|---|
| solvable | state_count | observed minimal-reduced state counts [2, 3, 4, 8, 12] (min=2 max=12 n=84) | true (k1_v2 is the state count by definition; k1_v2 takes 5 distinct observed values) |
| solvable | recursion_type | 84 distinct presentation/transducer parameterizations in v2 cloud | true |
| solvable | level_n | observed level_n values [3, 4, 5, 6]; measured k2_v2 variation across atlas levels | true |
| solvable | branch_subgroup_choice | not supplied by atlas schema (K MISSING) | unknown |
| solvable | cocycle_extension_choice | not represented in atlas datum | unknown |
| simple | group_order_q | no simple records in original atlas cloud (count=0); populated by extrapolation pilots (see extrapolation_pilots) | true (pilot: varying simple group order changes k2=1.5/log2\|S\|) |
| self-similar-branch | state_count | observed minimal-reduced state counts [2, 3, 4] (min=2 max=4 n=10) | true (k1_v2 is the state count by definition; k1_v2 takes 3 distinct observed values) |
| self-similar-branch | recursion_type | 10 distinct presentation/transducer parameterizations in v2 cloud | true |
| self-similar-branch | level_n | observed level_n values [4, 5, 6]; measured k2_v2 variation across atlas levels | true |
| self-similar-branch | branch_subgroup_choice | not supplied by atlas schema (K MISSING) | unknown |
| self-similar-nonbranch | state_count | observed minimal-reduced state counts [2] (min=2 max=2 n=1) | true (k1_v2 is the state count by definition; k1_v2 takes 1 distinct observed values) |
| self-similar-nonbranch | recursion_type | 1 distinct presentation/transducer parameterizations in v2 cloud | unknown |
| self-similar-nonbranch | level_n | observed level_n values [6]; k2_v2 constant across measured atlas levels | false (on measured atlas levels) |
| self-similar-nonbranch | branch_subgroup_choice | not supplied by atlas schema (K MISSING) | unknown |
| finite-other | state_count | observed minimal-reduced state counts [1, 2, 3] (min=1 max=3 n=28) | true (k1_v2 is the state count by definition; k1_v2 takes 3 distinct observed values) |
| finite-other | recursion_type | 28 distinct presentation/transducer parameterizations in v2 cloud | true |
| finite-other | level_n | observed level_n values [3, 4]; measured k2_v2 variation across atlas levels | true |
| finite-other | branch_subgroup_choice | not supplied by atlas schema (K MISSING) | unknown |
| other | state_count | observed minimal-reduced state counts [2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 16] (min=2 max=16 n=391) | true (k1_v2 is the state count by definition; k1_v2 takes 11 distinct observed values) |
| other | recursion_type | 391 distinct presentation/transducer parameterizations in v2 cloud | true |
| other | level_n | observed level_n values [3, 4, 5, 6]; measured k2_v2 variation across atlas levels | true |
| other | branch_subgroup_choice | not supplied by atlas schema (K MISSING) | unknown |

## 6. Branch-recursion layer probe (still null where not supplied)

The atlas schema still has no branch subgroup K column. FR `BranchingSubgroup` availability probe:

| construction | branching subgroup in FR | index in group | generators |
|---|---|---:|---:|
| GrigorchukGroups([1,2,3]) | absent | - | - |
| BasilicaGroup | absent | - | - |
| HanoiGroup(3) | absent | - | - |
| GuptaSidkiGroups(3) | available | 9 | 9 |
| FabrykowskiGuptaGroups(3) | absent | - | - |
| GrigorchukGroup(global standard) | available | 16 | 3 |

Only `GuptaSidkiGroups(3)` and the global standard `GrigorchukGroup` expose K in FR; the generalized Grigorchuk/Basilica/Hanoi/FG constructors do not. `branch_depth` and `extension_index` therefore remain null in both v1 and v2 complexity tables; no branching depth/extension index was guessed.

## 7. Decision evidence after v2

- **Residual issue fixed**: v2 max residual 0.0178 (from 2.0); median 0; p99 0.0114. The champion state-count artifact is gone because minimal state counts of champ_m3/champ_m4 both equal 8.
- **Theta degeneracy partially fixed**: 61 mixed-prime atlas records now have distinct theta endpoints; pure 2-groups remain degenerate at k2=1 by definition (not adjustable within [0,1] without changing cost scale).
- **Simple/low-k2 stratum populated**: 13 simple pilots give k1=2 at k2 from 0.254 to 0.014, separated in k2 from all original strata; k1=3,4 low-k2 finite-other and k1=1 solvable points also added; all pilot points pure and outside seed set.
- **Purity still fails on the original atlas cloud** (9 mixed fibers): this is a labelling/stratification failure (`other` unlabelled 391 records + missing structural column), not a coordinate failure alone. Effective remedy: either populate certified strata (finite simple/solvable tests + branch/contracting where decidable) or introduce a certified structural coordinate; until then the purity claim is explicitly reported false on the atlas cloud.
- **Region boxes still overlap** on the original atlas (all present regions share k1 values and k2 near 1). Pilot simple region is separated in k2 from high-k2 regions, showing the directions that work when empty strata are populated.

## 8. Files and write-back

- v2 outputs: `output/profiles_v2_3axis.{csv,json}`, `profiles_v2_2axis.{csv,json}`, `region_boxes_v2.{csv,json}`, `region_separation_v2.{csv,json}`, `fibers_v2.{csv,json}`, `projection_residuals_v2.{csv,json}`, `generative_parameters_v2.{csv,json}`, `projection_sensitivity_v2.{csv,json}`, `extrapolation_pilots.{csv,json}`, `realization_operator_pilot.{csv,json}`, `region_boxes_extended_v2.{csv,json}`, `region_separation_extended_v2.{csv,json}`, `fibers_extended_v2.{csv,json}`, `plot_2axis_v2.png`, `plot_2axis_extended_v2.png`, `summary_v2.json`.
- v2 data: `data/minimal_automata.json`, `data/profiles_v2_full.json`, `data/cloud_summary_v2.json`, `data/pilots_full.json`, `data/pilot_generator_verification.json`, `data/cloud_summary_extended_v2.json`, `data/branch_subgroup_probe.json`, `data/writeback_v2_summary.json`.
- Atlas write-back v2: status **success**; 13 new tables; backup `atlas_backup/atlas.sqlite` (sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`); modified db sha256 `156a886260b9d342175a4d850eae9a489ef450a7d15b0deb965107b7ee273fe7`; existing tables verified unchanged: 31. Details in `docs/atlas_writeback_v2.md`.
