# Cross-study analysis: profiles, class-rich/class-poor, type-poor, subexponential work

Generated: `2026-12-16T01:20:04.455675+00:00`

## 1. Prior atlas bottleneck (read before building this layer)

The prior programme aimed at exponential-word-growth groups with subexponential conjugacy growth, via the class-poor / type-poor sieve (see `no_automaton_survives.md`, `counterexample_candidates.md`, `ATLAS_SYNTHESIS.md`, `GENERAL_PATH.md`, `GENERAL_PLAN.md`, `ball_fiber_census.md`, `automata_ball_census.md`):

- **Sieve stages:** exponential word growth (ball ratio > 1.5, beta > 0.6), type-poor ball (small h_type = log(types)/R, small margin beta-gamma_max), small/decaying level class budget (class_rate, alpha_trend), and exact ball classes.
- **Bottleneck findings:** all fully swept automata classes (3,2), (2,3), (2,4), (3,3), (4,2) have no class-poor fingerprint (minimum alpha 0.242-0.525, minimum class rate 0.223-0.545). The one sieve survivor `a3_cf9be944d3` is a 3-state duplicate of the 2-state binary lamplighter C2 wr Z: class-rich and exponential conjugacy growth (plateau artifact of quotient exact-class counting). The type-poor candidate `a2t_ef03468c01` was rejected at stage 4 (exact classes class-rich). The class-poor tower winners (`tw_3_2`, `tw_4_4`, `tw_5_2`, `tw_6_2`) are type-rich at ball level (margins 0.17-0.36). Engineered PSL/alternating simple-factor towers are both class-rich and type-rich (positive margins).
- **Open gap:** no uniform alpha-gap or type-poor structure theorem; the finite automaton universe is infinite; the profile tool cannot prove the conjecture, but can organize candidate search and extrapolation if candidate metrics are computed explicitly on new seeds.

## 2. Seed-ingestion layer

`scripts/seed_ingest.py` ingests explicit new automaton seeds (`kind=mealy` with `transitions`/`outputs`, or `kind=finite_group` with permutation generators as trivial-section automata), computes from scratch:

- v2 profile (`k1_v2`, `k2_v2_theta0/05/1`, `k3_level=0`, `k3=0`, `level_n`);
- GAP level quotients (order, classes, derived2, center, abelian invariants, simple/solvable flags, normal-maximal or simple-composition chain); bounds ORDER_BOUND/POINT_BOUND and p-group theorem fallback recorded, never dropped;
- structural label (simple/solvable/finite-other/other) and provenance;
- prior-atlas growth-prefilter metrics (`class_rate`, `class_rate_prev`, `order_rate`, `abelian_rate`, `alpha`, `alpha_g`, `alpha_trend`, `orbit_ratio`, `metabelian`, `finite`, `heuristic_label`, `excluded_reason`, `may_be_subexponential`, `class_regime`);
- optional ball census (`beta`, `gamma_max`, `gamma_mean`, `margin`, `h_type`, `ball`, `types`, `max_fiber`) for candidate screening;
- unified seed cloud update (atlas cloud + pilots + direction groups + seeds) with boxes, fibers, residuals; validation report; and additions-only atlas tables.

Schema and usage: `docs/seed_format.md`.

## 3. Initial ingested seed batch

| name | kind | k1_v2 | k2_v2^1/2 | structural | class_regime | class_rate | alpha_g | ball R | h_type | margin |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|
| counterex_01_b4b718cd | mealy | 2 | 0.936209 | other | insufficient | - | - | 8 | 0.5032 | 0.1721 |
| counterex_02_1999c776 | mealy | 3 | 0.874738 | other | class_rich | 1.5404 | 0.4076 | 8 | 0.3973 | 0.1499 |
| counterex_03_27537034 | mealy | 3 | 0.874738 | other | class_rich | 1.5530 | 0.4304 | 8 | 0.3106 | 0.1665 |
| counterex_04_00ef2b66 | mealy | 3 | 0.936209 | other | insufficient | - | - | 8 | 0.6212 | 0.2597 |
| counterex_05_3a3f5fbd | mealy | 3 | 0.918414 | other | class_rich | 2.1401 | 0.3114 | 8 | 0.5430 | 0.2501 |
| counterex_06_41fd1da6 | mealy | 3 | 0.918414 | other | class_rich | 2.3514 | 0.3300 | 8 | 0.5597 | 0.1860 |
| counterex_07_85ea89e5 | mealy | 3 | 0.874738 | other | class_rich | 1.5379 | 0.3841 | 8 | 0.4371 | 0.1794 |
| counterex_08_4b106533 | mealy | 4 | 0.874738 | other | class_rich | 1.0588 | 0.3800 | 8 | 0.4332 | 0.1886 |
| counterex_09_26766ffb | mealy | 3 | 0.936209 | other | insufficient | - | - | 8 | 0.5705 | 0.1960 |
| counterex_10_6fdea22e | mealy | 3 | 0.874738 | other | class_rich | 1.5404 | 0.4076 | 8 | 0.4165 | 0.1682 |
| counterex_11_f8945264 | mealy | 3 | 0.874738 | other | class_rich | 1.5530 | 0.4304 | 8 | 0.3106 | 0.1665 |
| counterex_12_53be0c7f | mealy | 3 | 0.936209 | other | insufficient | - | - | 8 | 0.5974 | 0.2850 |
| counterex_13_ddba8801 | mealy | 3 | 0.918414 | other | class_rich | 2.1401 | 0.3114 | 8 | 0.5984 | 0.2739 |
| counterex_14_13f0e576 | mealy | 3 | 0.874738 | other | class_rich | 1.5379 | 0.3841 | 8 | 0.4514 | 0.1864 |
| counterex_15_18353d87 | mealy | 3 | 0.936209 | other | insufficient | - | - | 8 | 0.5953 | 0.1848 |
| counterex_16_1de1e453 | mealy | 3 | 0.874738 | other | class_rich | 1.5404 | 0.4076 | 8 | 0.3745 | 0.2062 |
| counterex_17_0cc12ffe | mealy | 3 | 0.936209 | other | insufficient | - | - | 8 | 0.6084 | 0.2782 |
| counterex_18_d0423a5f | mealy | 3 | 0.918414 | other | class_rich | 2.1401 | 0.3114 | 8 | 0.6035 | 0.3142 |
| counterex_19_7108e41d | mealy | 3 | 0.874738 | other | class_rich | 1.5379 | 0.3841 | 8 | 0.4479 | 0.1995 |
| longrun_01_9555f936 | mealy | 2 | 0.859719 | other | class_rich | 1.1513 | 0.4064 | 8 | 0.3206 | 0.1797 |
| longrun_02_126734cb | mealy | 2 | 0.874738 | other | class_rich | 1.0296 | 0.4076 | 8 | 0.4024 | 0.1470 |
| longrun_03_d7a1e5a3 | mealy | 3 | 0.874738 | other | class_rich | 1.2562 | 0.3396 | 8 | 0.4332 | 0.1548 |
| longrun_04_14d9a2ab | mealy | 3 | 0.874738 | other | class_rich | 1.2951 | 0.3469 | 8 | 0.4332 | 0.1690 |
| osin_01_4e11231e | mealy | 2 | 0.815465 | other | class_rich | 1.6479 | 0.5000 | 8 | 0.3299 | 0.0501 |
| osin_02_7b2ade7a | mealy | 2 | 0.815465 | solvable | class_rich | 1.4722 | 0.6134 | 8 | 0.2997 | 0.0509 |
| osin_03_6ccf71fc | mealy | 2 | 0.815465 | solvable | class_rich | 0.8673 | 0.6447 | 8 | 0.2747 | 0.0516 |
| osin_04_49a8115a | mealy | 2 | 0.815465 | solvable | class_rich | 1.7346 | 0.6447 | 8 | 0.3806 | 0.1014 |
| osin_05_7ecf8567 | mealy | 3 | 0.840606 | other | class_rich | 1.5455 | 0.3960 | 8 | 0.2878 | 0.1135 |
| osin_06_658d1b44 | mealy | 2 | 0.815465 | other | class_rich | 1.6479 | 0.5000 | 8 | 0.3106 | 0.0501 |
| osin_07_6819746a | mealy | 2 | 0.815465 | solvable | class_rich | 0.8673 | 0.6447 | 8 | 0.2599 | 0.0511 |
| osin_08_6fa2d888 | mealy | 2 | 0.815465 | other | class_rich | 1.6479 | 0.5000 | 8 | 0.3206 | 0.0511 |
| seed_A5 | finite_group | 2 | 0.253941 | simple | finite | - | - | - | - | - |
| seed_A5xC2^3 | finite_group | 3 | 0.505227 | finite-other | finite | - | - | - | - | - |
| seed_A6 | finite_group | 2 | 0.176640 | simple | finite | - | - | - | - | - |
| seed_A7 | finite_group | 2 | 0.132753 | simple | finite | - | - | - | - | - |
| seed_C7 | finite_group | 1 | 0.678104 | solvable | finite | - | - | - | - | - |
| seed_S3_trivial_sections | mealy | 2 | 0.886853 | solvable | finite | 0.0000 | 0.6131 | 4 | 0.2747 | 0.1733 |
| seed_adding_machine_2state | mealy | 1 | 1.000000 | solvable | class_rich | 0.6931 | 1.0000 | 8 | 0.2012 | 0.0942 |
| seed_lamplighter_2state | mealy | 2 | 1.000000 | solvable | class_rich | 0.6404 | 0.6167 | 8 | 0.2432 | 0.1586 |
| synth_01_76df65d8 | mealy | 2 | 0.815465 | solvable | class_rich | 2.2443 | 0.7265 | 8 | 0.3106 | 0.0989 |
| synth_02_e7b553b6 | mealy | 4 | 0.840606 | other | class_rich | 1.4663 | 0.5042 | 8 | 0.4209 | 0.1457 |
| synth_03_7425d622 | mealy | 4 | 0.840606 | other | class_rich | 1.4663 | 0.5042 | 8 | 0.4611 | 0.1478 |
| synth_04_20ef5646 | mealy | 4 | 0.840606 | other | class_rich | 1.4663 | 0.5042 | 8 | 0.4547 | 0.1510 |
| synth_05_b96d9a33 | mealy | 5 | 0.815465 | solvable | class_rich | 1.2993 | 0.7276 | 8 | 0.3806 | 0.0544 |
| synth_06_5f29ce83 | mealy | 5 | 0.815465 | solvable | class_rich | 1.2993 | 0.7276 | 8 | 0.3806 | 0.0542 |
| synth_07_d83cc363 | mealy | 5 | 0.815465 | solvable | class_rich | 1.2993 | 0.7276 | 8 | 0.3745 | 0.0527 |

Notable controls: `seed_lamplighter_2state` reproduces the prior lamplighter level orders/classes exactly (2,8,32,64 / 2,5,11,13 at levels 1-4) as a 2-state minimal presentation, `class_rich` with ball h_type=0.243, margin=0.159; `seed_adding_machine_2state` has type-poor-ish ball (h_type=0.201, margin=0.094) but non-exponential word growth / cyclic class-rich levels (linear-growth boundary, not exponent 0); the finite seeds populate `simple` (A5,A6,A7), `solvable` (S3 minimal-reduction, C7) and `finite-other` (A5 x C2^3).

Seed registry: 46 seeds; unified seed cloud: 601 rows, 95 distinct points, 15 mixed fibers; cohorts: {'atlas': 514, 'direction_group': 2, 'ingested_seed': 46, 'pilot': 39}. Direction validation after pipeline: True.

## 4. Cross-study join: what the profile tells us about the prior metrics

- Atlas automaton rows joined: 518; with sweep_fiber ball metrics: 112; seeds: 46.
- Atlas class regimes: {'class_rich': 486, 'finite': 32}; ingested seeds: {'class_rich': 34, 'finite': 6, 'insufficient': 6}.
- `may_be_subexponential` atlas automata: 0 (none; the atlas prefilter has no automaton candidate). Type-poor h_type<=0.35: 36; combined candidate alerts (nonfinite, exponential level label, h_type<=0.35, margin<=0.05): ['a3_af24d37a59', 'a2t_ef03468c01'].
- Prior class-poor towers (tw_3_2 etc.) are presentation-only and have no v2 profile (excluded from the 2-axis cloud); their profile-space analogue cannot be read off directly without a finite-state datum.

### Key profile-vs-prior correlations (atlas automata)

| profile coord | prior metric | n | Pearson | Spearman |
|---|---|---:|---:|---:|
| k2_v2_theta05 | alpha_trend | 417 | -0.812 | -0.556 |
| k1_v2 | alpha_g | 514 | -0.543 | -0.428 |
| k1_v2 | class_rate | 518 | 0.501 | 0.420 |
| k1_v2 | alpha_trend | 417 | -0.654 | -0.292 |
| k1_v2 | h_type | 112 | 0.201 | 0.144 |
| k2_v2_theta05 | alpha_g | 514 | -0.094 | -0.115 |
| k2_v2_theta05 | margin | 112 | 0.017 | -0.066 |
| k2_v2_theta05 | class_rate | 514 | 0.037 | 0.062 |
| k2_v2_theta05 | h_type | 112 | 0.027 | -0.037 |
| k1_v2 | margin | 112 | 0.034 | -0.032 |

**Reading:** profile coordinates alone are weak predictors of candidate metrics: `k2_v2` has near-zero correlation with class_rate/h_type/margin; `k1_v2` correlates moderately with class_rate (+0.50) and alpha_g (-0.54), and strongly negatively with alpha_trend (-0.65) but that mixes order/degree effects; none of the profile coordinates shows a strong direct relation to type-poorness (margin/h_type) or the class-poor screen. The profile space alone does not separate class-rich from class-poor/type-poor within the existing data; candidate aiming requires explicitly computing the level-class and ball metrics on new seeds (now part of the seed record). This is a useful negative result for the cloud: profile and class/type-regime are distinct coordinates.

## 5. Prior shortlist in profile coordinates

| name | profile in v2? (k1,k2) | structural | class_regime | class_rate | h_type | margin | prior note |
|---|---|---|---|---:|---:|---:|---|
| a2t_ef03468c01 | (2, 0.815465) | solvable | class_rich | 1.188 | 0.208 | 0.041 | prior strongest type-poor case (h_type 0.224 per note); rejected at stage 4: exact classes class-rich (metabelian level  |
| a3_cf9be944d3 | (2, 1.000000) | solvable | class_rich | 0.640 | 0.260 | 0.189 | sieve survivor decoded as 3-state duplicate of 2-state binary lamplighter C2 wr Z; exponential conjugacy growth (class-r |
| a2t_79bbe62a34 | (2, 0.830722) | solvable | class_rich | 1.147 | 0.260 | 0.128 | counterexample shortlist, h_type 0.260, class_rate 1.147 trend +0.034 |
| a3_cafed8347d | (3, 1.000000) | other | class_rich | 0.807 | 0.275 | 0.107 | counterexample shortlist, h_type 0.275, class_rate 0.807 |
| a4b_3d21cab95a | (2, 1.000000) | solvable | class_rich | 0.640 | 0.275 | 0.143 | counterexample shortlist, h_type 0.275, class_rate 0.640 |
| a2t_78170470ab | (2, 0.815465) | other | class_rich | 1.748 | 0.311 | 0.106 | counterexample shortlist, h_type 0.311, class_rate 1.748 |
| a3t_f8b0e37818 | (3, 0.836142) | other | class_rich | 1.151 | 0.311 | 0.107 | counterexample shortlist, h_type 0.311, class_rate 1.151, decaying trend -0.381 |
| a3t_cc348c382f | (3, 0.840606) | other | class_rich | 0.733 | 0.339 | 0.112 | strongest combination in prior shortlist: type-poor h_type 0.339, low class_rate 0.733, decaying trend -0.416 |
| a3_51cf03e065 | (3, 1.000000) | solvable | class_rich | 1.022 | 0.354 | 0.150 | counterexample shortlist, h_type 0.354, class_rate 1.022 |
| a3t_4065336a61 | (3, 0.965931) | other | class_rich | 0.996 | 0.354 | 0.227 | counterexample shortlist, h_type 0.354, class_rate 0.996, decaying trend -0.323 |
| tw_3_2 | not in 2-axis cloud (presentation-only non-automaton) | - | class_poor_tower_candidate | 1.992 | - | - | class-poor level tower winner (base S3); ball census margin +0.182 (type-rich) in prior note |
| tw_4_4 | not in 2-axis cloud (presentation-only non-automaton) | - | class_poor_tower_candidate | 2.970 | - | - | class-poor level tower winner (base A4); ball census margin +0.280 (type-rich) in prior note |
| tw_5_2 | not in 2-axis cloud (presentation-only non-automaton) | - | class_poor_tower_candidate | 3.951 | - | - | class-poor level tower winner (base D5); ball census margin +0.173 (type-rich) in prior note |
| tw_6_2 | not in 2-axis cloud (presentation-only non-automaton) | - | class_poor_tower_candidate | 4.060 | - | - | class-poor level tower winner (order 6); ball census margin +0.358 (type-rich) in prior note |

Top candidate-aim ranking (non-finite, exponential level label, ball census present; sorted by h_type then class_rate):

| rank | name | k1 | k2 | h_type | margin | class_rate | alpha_trend | alert |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | a3_af24d37a59 | 3 | 1.0000 | 0.1493 | 0.0252 | 0.693 | - | True |
| 2 | a2t_6265e2c6a7 | 2 | 0.8406 | 0.1733 | 0.0943 | 0.883 | -0.149 | False |
| 3 | a2t_caaaf76272 | 2 | 0.8155 | 0.1733 | 0.0562 | 1.099 | - | False |
| 4 | a4b_896a84ea76 | 4 | 1.0000 | 0.1980 | 0.0602 | 0.760 | - | False |
| 5 | a3t_7f5049ac71 | 3 | 0.8475 | 0.2012 | 0.0955 | 0.805 | -0.178 | False |
| 6 | a2t_ef03468c01 | 2 | 0.8155 | 0.2079 | 0.0408 | 1.188 | - | True |
| 7 | a2t_0692245f3f | 2 | 1.0000 | 0.2240 | 0.1809 | 0.545 | - | False |
| 8 | a3_7797be5f77 | 3 | 1.0000 | 0.2240 | 0.1192 | 0.675 | - | False |
| 9 | a3_06f2a7088a | 2 | 1.0000 | 0.2240 | 0.0905 | 0.693 | - | False |
| 10 | a2t_06f2a7088a | 2 | 1.0000 | 0.2240 | 0.0905 | 0.693 | - | False |

Supplementary profile-space direction proposal (low-margin vs high-margin ball regimes): high-margin centroid (k1=2.7500, k2=0.9442, margin=0.3276), low-margin centroid (k1=2.7500, k2=0.9259, margin=0.0889), direction (0.0000, -0.0184), target p3=(2.7500, 0.9075). This is a suggestion for seed generation, not an extrapolated group; profile alone does not encode class-poorness.

## 6. How this helps aim for better candidates

1. **Separate coordinates:** maintain both the v2 profile point and the prior level/ball metrics (class_rate, alpha/alpha_g/alpha_trend, beta, margin, h_type) in every seed record; treat profile-similarity as a search coordinate, not a candidate verdict.
2. **Use seed registry as the candidate queue:** ingest explicit new automata with `ball_census` and level horizon; the ingestion computes profiles, GAP level class data, screening flags (`class_rich`/`class_poor_candidate`/`finite`), and ball candidate metrics automatically.
3. **Candidate-aim filter:** prioritize seeds with finite=0, exponential level label, and lowering/negative margin (currently 2 alerts: a3_af24d37a59 and the previously rejected a2t_ef03468c01), and separately look for decaying class_rate and/or small alpha_g. Because profile coordinates do not predict these well, sample new explicit automata across the profile cloud and evaluate metrics directly.
4. **Directions to explore next:** (a) mutate/extend the low-margin alert neighborhoods (`a3_af24d37a59`, `a2t_ef03468c01`, `a3t_cc348c382f`) and check whether type-poorness persists while class_rate/alpha decay; (b) try higher-degree or non-solvable level constructions (the PSL/Suzuki designs were class-rich and type-rich; the profile tool can track whether new datums move to the type-poor region while keeping class-poor screens); (c) include the class-poor tower families in a finite-state datum if possible so they gain profiles; (d) validate any alert with exact ball-class counts (stage 4) since the cycle-type proxy produced false positives (a2t_ef03468c01).
5. **Do not extrapolate profile alone to claim a candidate:** the pilot R(p,d) realizes profiles, but the realized automata must be screened with the same class/ball metrics; a group with a candidate-like profile is not thereby a candidate. The bottleneck remains open; this layer makes candidate search reproducible and comparable to the previous studies.

## 7. Files and write-back

- Ingestion: `scripts/seed_ingest.py`, batch `data/seed_batch_initial.json`; schema `docs/seed_format.md`.
- Outputs: `output/seed_registry_v2.{csv,json}`, `output/seed_cloud_v2.{csv,json}`, `output/seed_cloud_*_v2.{csv,json}`, `output/seed_validation_report.json`, `output/cross_study_profiles_metrics.{csv,json}`, `output/cross_study_correlations.{csv,json}`, `output/class_regime_profile_stats.{csv,json}`, `output/prior_candidates_profiles.{csv,json}`, `output/candidate_aim_ranking.{csv,json}`, `output/candidate_direction_proposal.json`.
- Atlas write-back: status **success**; tables seed_registry=46, seed_cloud=601, cross_study_profiles=564, class_regime_profile_stats=11, prior_candidates_profiles=14, candidate_aim_ranking=112, candidate_direction_proposal=1; backup `atlas_backup/atlas.sqlite` (sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`); modified sha256 `bc6d6c20d8685072a1902732b7f9bc9a31d5a37b23b6249f1f445ea314cd9b22`; existing tables verified unchanged: 40. Details: `docs/atlas_writeback_seeds.md`.
