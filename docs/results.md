# Results: effective complexity-profile framework on the atlas

Generated: `2026-12-15T16:01:00.786734+00:00`

## 1. Summary block

- Records processed: **605** (automaton-datum records: **518**; flagged presentation-only non-automaton records: **87**).
- 2-axis cloud rows: **514** (518 automaton records with defined numeric profile; 4 trivial order-1 records excluded with `AMBIGUOUS` 0/0 normalization and listed in `data/cloud_summary.json`).
- Distinct profile points (rounded to 6 decimals): **41**; fibers: **41**; mixed-label fibers: **8**.
- Minimum pairwise region-box separation distance: **0.000000** (boxes overlap: solvable/self-similar-branch, solvable/self-similar-nonbranch, solvable/finite-other, solvable/other, self-similar-branch/self-similar-nonbranch, self-similar-branch/finite-other, self-similar-branch/other, self-similar-nonbranch/finite-other, self-similar-nonbranch/other, finite-other/other).
- Projection residual (leave-one-out, weighted metric): median **0.000000**, mean **0.006320**, p95 **0.000000**, max **2.000000**, zero fraction **0.951**.
- k3 collapse: automaton-class records with k3 != 0: **0 / 518**; flagged non-automaton records with k3_level=unknown: **87** (excluded from collapse claim).
- Schema fit (Step 0): records **605**, presentation fields **8**, direct **3**, derived **12**, missing/partial **5**.
- Datum encoding: finite-state datum present for **518/605** records (reconstructed from sweep JSON `trans`/`outs`, champion JSON, FR named constructors, FR.GrigorchukGroups words); branch subgroup K **absent** from the atlas (branch_depth/extension_index null; internal FR machine auxiliary states not counted in k1); flagged non-automaton records: **87** (ids 417-502, 605; 86 `wreath_tower` + 1 `alternating_tower`).
- Write-back status: **success**; tables added: complexity_profiles=605, profile_fibers=41, region_boxes=5, region_separation=10, projection_residuals=514, generative_parameters=22, framework_notes=1; backup: `atlas_backup/atlas.sqlite`; original sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`; modified sha256 `9d566dcca69d0ae34d32c493713370026dc953afa57d1100a33ef5b679cea2ae`.

## 2. Mixed fibers (fiber purity failure)

Fiber purity requires each profile point's fiber to be contained in one structural label.  It **fails** on this atlas: 8 of 41 fibers mix labels.  The complete mixed list is:

| profile (k1, k2^1/2 rounded 6dp) | fiber size | structural labels | group ids (first 30) |
|---|---:|---|---|
| (2, 0.630930) | 9 | finite-other, other, self-similar-branch, solvable | 8,9,506,508,510,517,519,525,531 |
| (2, 1.000000) | 8 | finite-other, self-similar-nonbranch, solvable | 6,504,511,512,513,518,523,530 |
| (3, 0.630930) | 4 | finite-other, other | 563,573,576,577 |
| (3, 0.681213) | 2 | other, solvable | 592,602 |
| (3, 0.695061) | 2 | other, solvable | 579,580 |
| (3, 0.872417) | 2 | finite-other, solvable | 598,599 |
| (3, 1.000000) | 51 | finite-other, other, solvable | 375,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,... |
| (4, 1.000000) | 392 | finite-other, other, self-similar-branch, solvable | 1,2,3,4,5,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,... |

Root causes: (i) `other` (391 cloud records, unlabelled infinite automaton groups under the evidence-only policy) shares (k1, k2^1/2) with finite/solvable/branch records; (ii) k2^theta is forced to Omega(|G_n|)/log2|G_n| on solvable level quotients, so binary-tree groups all sit at k2=1 and ternary-tree groups at k2=1/log2(3)=0.63093 when the deepest quotient is a p-group; (iii) k1 takes only discrete values {2,3,4,8,16}.  The two largest mixed fibers are (4, 1.0) with 392 records and (3, 1.0) with 51 records.  Empty structural region: `simple` (count 0).

## 3. Region boxes, separation and colliding groups

| label | count | min k1 | max k1 | min k2 | max k2 | centroid (k1, k2) |
|---|---:|---:|---:|---:|---:|---|
| solvable | 84 | 2 | 16 | 0.630930 | 1.000000 | (3.5476, 0.974443) |
| self-similar-branch | 10 | 2 | 4 | 0.630930 | 1.000000 | (3.5000, 0.900302) |
| self-similar-nonbranch | 1 | 2 | 2 | 1.000000 | 1.000000 | (2.0000, 1.000000) |
| finite-other | 28 | 2 | 4 | 0.630930 | 1.000000 | (2.8929, 0.868676) |
| other | 391 | 2 | 4 | 0.630930 | 1.000000 | (3.8363, 0.976293) |

All present boxes overlap pairwise (minimum box distance 0.000000 for every pair); region separation **fails** on boxes as well as fibers.  Colliding groups in the intersections (from `output/region_separation.json`):

- solvable ↔ self-similar-branch: box intersection k1 [2.0, 4.0], k2 [0.6309297535714575, 1.0]; **508** groups in intersection (sample: grig012, grig0, grig01, grig001, grig002, basilica, hanoi3, fg, grig_1, grig_2, grig_3, grig_11,...).
- solvable ↔ self-similar-nonbranch: box intersection k1 [2.0, 2.0], k2 [1.0, 1.0]; **8** groups in intersection (sample: basilica, a2t_c15a83795b, a2t_0692245f3f, a2t_cf9be944d3, a2t_5cc3f2be66, a2t_963ba94b4c, a2t_06f2a7088a, a2t_c07f1a1f96).
- solvable ↔ finite-other: box intersection k1 [2.0, 4.0], k2 [0.6309297535714575, 1.0]; **508** groups in intersection (sample: grig012, grig0, grig01, grig001, grig002, basilica, hanoi3, fg, grig_1, grig_2, grig_3, grig_11,...).
- solvable ↔ other: box intersection k1 [2.0, 4.0], k2 [0.6309297535714575, 1.0]; **508** groups in intersection (sample: grig012, grig0, grig01, grig001, grig002, basilica, hanoi3, fg, grig_1, grig_2, grig_3, grig_11,...).
- self-similar-branch ↔ self-similar-nonbranch: box intersection k1 [2.0, 2.0], k2 [1.0, 1.0]; **8** groups in intersection (sample: basilica, a2t_c15a83795b, a2t_0692245f3f, a2t_cf9be944d3, a2t_5cc3f2be66, a2t_963ba94b4c, a2t_06f2a7088a, a2t_c07f1a1f96).
- self-similar-branch ↔ finite-other: box intersection k1 [2.0, 4.0], k2 [0.6309297535714575, 1.0]; **508** groups in intersection (sample: grig012, grig0, grig01, grig001, grig002, basilica, hanoi3, fg, grig_1, grig_2, grig_3, grig_11,...).
- self-similar-branch ↔ other: box intersection k1 [2.0, 4.0], k2 [0.6309297535714574, 1.0]; **512** groups in intersection (sample: grig012, grig0, grig01, grig001, grig002, basilica, hanoi3, gs3, fg, grig_1, grig_2, grig_3,...).
- self-similar-nonbranch ↔ finite-other: box intersection k1 [2.0, 2.0], k2 [1.0, 1.0]; **8** groups in intersection (sample: basilica, a2t_c15a83795b, a2t_0692245f3f, a2t_cf9be944d3, a2t_5cc3f2be66, a2t_963ba94b4c, a2t_06f2a7088a, a2t_c07f1a1f96).
- self-similar-nonbranch ↔ other: box intersection k1 [2.0, 2.0], k2 [1.0, 1.0]; **8** groups in intersection (sample: basilica, a2t_c15a83795b, a2t_0692245f3f, a2t_cf9be944d3, a2t_5cc3f2be66, a2t_963ba94b4c, a2t_06f2a7088a, a2t_c07f1a1f96).
- finite-other ↔ other: box intersection k1 [2.0, 4.0], k2 [0.6309297535714575, 1.0]; **508** groups in intersection (sample: grig012, grig0, grig01, grig001, grig002, basilica, hanoi3, fg, grig_1, grig_2, grig_3, grig_11,...).

## 4. Projection residuals

Weights: `w1 = 1/max k1 = 0.0625` (max k1=16), `w2 = 1`.  Largest residuals:

| group_id | name | residual | nearest_neighbor_id | nearest name |
|---:|---|---:|---:|---|
| 11 | champ_m4 | 2.000000 | 10 | champ_m3 |
| 10 | champ_m3 | 1.000000 | 1 | grig012 |
| 526 | a2t_dc924f78c6 | 0.063123 | 520 | a2t_42bd0fb0b7 |
| 584 | a3t_682e300674 | 0.035588 | 598 | a3t_23245363e4 |
| 532 | a2t_9dc6a3e85e | 0.023693 | 505 | a2t_04519ae175 |

The zero median is dominated by exact duplicate profile points (alias/symmetry and fingerprint duplicates).  The maximum residual 2.0 comes from `champ_m4` (k1=16, k2=1) whose nearest cloud point is `champ_m3` (k1=8, k2=1); `champ_m3` has residual 1.0 to the k1=4 cluster. Excluding these two isolated state-count outliers, the largest residual is 0.063123.  Thus the cloud approximates duplicate-dominated points exactly but leaves the high-k1 champions isolated.

## 5. Axis audit findings

- **k3 collapse holds on the automaton class**: 518/518 finite-state automaton records have l=0 and k3=0 by GNS; 0 exceptions.  The 87 flagged presentation-only records have k3_level=unknown (no atlas metadata) and are not included in the collapse claim.
- **k2 theta degeneracy**: all level quotients of the 518 automaton records are finite solvable (degree-2 binary tree 2-groups; degree-3 tree {2,3}-groups solvable by Burnside).  Normal maximal-subgroup chains have cyclic prime factors; with k1(Q_i)=min generator number=1 (user decision), k2^theta = Omega(|G_n|)/log2|G_n| is identical for theta=0, 1/2, 1.  The theta axis is therefore degenerate on this atlas; reported as a definition/atlas finding, not silently adjusted.
- **Maximal-chain non-uniqueness / normal-step issue**: arbitrary maximal chains can include non-normal steps where M_i/M_{i+1} is not a group.  GAP `MaximalSubgroups` verification (158 tasks within order bound 5000; 26 rows above the bound recorded TIMEOUT) found 158/158 normal chains matching the prime factorization of the order, and 134 tasks where an alternative chain differs (including non-normal steps with composite indices).  Full data in `data/gap_maximal_chains.json`.
- **Wreath-recursion layer**: branch subgroup K is absent from the atlas, so branch_depth and extension_index are null for all 605 records; regular_branch/contracting are filled only for documented named groups; self_replicating is null everywhere.  The layer is not folded into k2.
- **Structural labels**: evidence-only; no per-record structural type column in the atlas.  391 cloud records remain labelled `other` (unclassified under evidence-only rules); finite-other=28, solvable=84, self-similar-branch=10, self-similar-nonbranch=1, simple=0.
- **Non-automaton records (87)**: 86 `wreath_tower` ids 417-502 and 1 `alternating_tower` id 605; flagged in `output/non_automaton_records.csv` and retained in `output/profiles_3axis.csv` with blanks/unknown.  No silent conversion.
- **Trivial presentations**: 4 automaton records have order 1 at all levels (`a3_1255ef6a97`, `a2t_1255ef6a97`, `a4b_3ffe1e8301`, `a3t_c1a94be37d`); k2/k1_norm normalization 0/0 is `AMBIGUOUS`; listed in `data/cloud_summary.json` and notes.

## 6. Per-column null / TIMEOUT / AMBIGUOUS counts (`profiles_3axis`)

| column | null | TIMEOUT | AMBIGUOUS | unknown |
|---|---:|---:|---:|---:|
| `group_id` | 0 | 0 | 0 | 0 |
| `name` | 0 | 0 | 0 | 0 |
| `order_or_growth` | 0 | 0 | 0 | 0 |
| `k1` | 87 | 0 | 0 | 0 |
| `k1_norm` | 91 | 0 | 4 | 0 |
| `k2_theta0` | 91 | 0 | 4 | 0 |
| `k2_theta05` | 91 | 0 | 4 | 0 |
| `k2_theta1` | 91 | 0 | 4 | 0 |
| `k3_level` | 0 | 0 | 0 | 87 |
| `k3` | 87 | 0 | 0 | 0 |
| `branch_depth` | 605 | 0 | 0 | 0 |
| `extension_index` | 605 | 0 | 0 | 0 |
| `regular_branch` | 594 | 0 | 0 | 0 |
| `contracting` | 596 | 0 | 0 | 0 |
| `self_replicating` | 605 | 0 | 0 | 0 |
| `structural_label` | 0 | 0 | 0 | 0 |
| `level_n` | 87 | 0 | 0 | 0 |
| `notes` | 0 | 0 | 4 | 0 |

Note: GAP verification has 26 additional `TIMEOUT` rows (order bound 5000 exceeded) recorded in `data/gap_maximal_chains.json`; no profile row carries a `TIMEOUT` string because k2 is exact by the solvable normal-chain theorem from exact level orders.

## 7. Decision evidence for the extrapolation step

- **Fiber purity fails**: 8 mixed fibers; therefore a profile point does not determine a structural type on this atlas under the current coordinate definitions/labelling.
- **Region separation fails**: all present bounding boxes overlap; minimum pairwise box distance 0.
- **Projection residuals**: median 0.000000, p95 0.000000, max 2.000000; duplicates are exact but k1=8/16 champions are isolated; the weighted metric is dominated by k2 differences except for k1 jumps.
- **k3 collapse succeeds** on the automaton class (0 exceptions) and the 87 non-automaton records are flagged separately.
- **What would need revision (not silently changed here)**: a non-degenerate theta/factor metric (e.g., factor description length beyond minimal generator number), structural labels actually present in the atlas or a coarser/alternate stratification, a k1 that distinguishes infinite automaton groups beyond generator count, or a level-dependent normalization; the current failure is reported as the task result.  Only the generative-parameter seed table was produced; no new groups were generated.

## 8. Files

- Docs: `docs/atlas_discovery.md`, `atlas_notes_summary.md`, `atlas_schema.md`, `schema_mapping.md`, `definitions.md`, `framework.md`, `results.md`, `environment.md`, `atlas_writeback.md`.
- Outputs: `output/profiles_3axis.{csv,json}`, `profiles_2axis.{csv,json}`, `region_boxes.{csv,json}`, `region_separation.{csv,json}`, `fibers.{csv,json}`, `projection_residuals.{csv,json}`, `generative_parameters.{csv,json}`, `non_automaton_records.{csv,json}`, `plot_2axis.png`, `plot_3axis.png`, `summary.json`.
- Data: `data/extracted_datum.json`, `data/profiles_full.json`, `data/cloud_summary.json`, `data/gap_maximal_chains.json`, `data/step0_summary.json`, `data/writeback_summary.json`, `data/atlas_schema.json`.
