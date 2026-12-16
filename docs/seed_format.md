# Seed ingestion format and workflow

This layer adds new explicit automaton seed data to the effective complexity-profile cloud, computes v2 profiles and structural/screening certificates, and stores everything in additions-only atlas tables. Existing atlas records/tables are never modified.

## Input JSON format

A batch file contains `{"seeds": [ <seed>, ... ]}` (default `data/seed_batch_initial.json`). Each seed has:

Common fields:
- `name` (unique string), optional `seed_id`, `family`, `notes`
- `kind`: `"mealy"` or `"finite_group"`
- optional `structural_label` (otherwise computed)
- optional `horizon` (default 4), `class_cap` (default 200000), `chain_order_cap` (default 5000), `max_points` (default 20000)
- optional `ball_census`: `{"level": m, "R": radius, "cap": 20000}` for `mealy` seeds
- optional `provided_certificates` (stored verbatim with provenance)

### `kind = "mealy"`: explicit finite-state Mealy automaton

Fields:
- `degree` / `alphabet` = $d$ (number of tree letters)
- `states` = $n$; `transitions` = $n \times d$ integer table (1-based state indices for sections)
- `outputs` = list of $n$ root permutation cycle strings on `[1..d]` (e.g. `"()"`, `"(1,2)"`, `"(1,2,3)"`)

Example (2-state binary lamplighter presentation):
```json
{
  "seed_id": "SEED_LAMP2",
  "name": "seed_lamplighter_2state",
  "family": "mealy_2state_binary",
  "kind": "mealy",
  "degree": 2, "states": 2, "alphabet": 2,
  "transitions": [[2,1],[2,1]],
  "outputs": ["(1,2)","()"],
  "horizon": 4, "class_cap": 200000, "chain_order_cap": 5000,
  "ball_census": {"level": 6, "R": 8, "cap": 20000}
}
```
The ingestion builds `MealyElement(transitions, outputs, s)` for every state and `ActivityPerm(g, n)` at levels `1..horizon` in GAP (`geometry_cohomology_gap`, `FR`). It computes per-level order, classes (when order ≤ `class_cap`), derived2, center, abelian invariants, simple/solvable flags, and a maximal-normal chain (preferring normal maximal subgroups; for simple/non-solvable factors a composition factor step is used) with factor orders and minimal-generator numbers.

### `kind = "finite_group"`: finite permutation group as trivial-section automaton

Fields:
- `degree` = faithful permutation degree $d$
- `generators` = list of cycle strings generating the finite group
The datum has one state per generator with that root permutation and trivial (identity-word) sections; level quotients are isomorphic to the finite group at every level. `k1_v2` equals the number of given non-identity generator states (supply a minimal generating set). GAP computes order/classes/structure/chain as above.

Example:
```json
{
  "name": "seed_A5", "family": "finite_perm_group_trivial_sections",
  "kind": "finite_group", "degree": 5,
  "generators": ["(1,2,3)", "(1,2,3,4,5)"],
  "structural_label": "simple",
  "horizon": 4, "class_cap": 200000, "chain_order_cap": 5000
}
```

## What is computed

1. **v2 profile**:
   - `k1_v2`: nontrivial states of the minimal reduced Mealy automaton (partition refinement; trivial identity fixed-state class removed; for `finite_group`, number of generator states);
   - `k2_v2_theta0/05/1`: maximal-normal-chain formula
     $$k_2^{v2,\theta}=\frac{1}{\log_2|G_n|}\sum_i\bigl((1-\theta)+\theta\,\ell(Q_i)\bigr),$$
     with $\ell(C_p)=\log_2 p$ for cyclic prime factors and $\ell(Q)=d(Q)$ for non-cyclic factors. For solvable quotients this is $(1-\theta)\Omega/\log_2|G_n|+\theta$;
   - `k3_level=0`, `k3=0` for every finite-state automaton datum;
   - `level_n`: deepest level with a computable numeric profile; for `finite_group`, level 1 (constant all levels).
   - Bounds: GAP levels above `chain_order_cap` are recorded `ORDER_BOUND` (if the order is a prime power, the exact p-group theorem is used: factors $C_p$, length exponent); levels with $d^n >$ `max_points` are `POINT_BOUND`; levels above `class_cap` have classes uncomputed. No row is silently dropped.
2. **Structural label** (unless supplied): finite simple nonabelian → `simple`; finite solvable → `solvable`; other finite → `finite-other`; infinite with all computed level quotients metabelian → `solvable` (level-wise evidence caveat); otherwise `other`. Provenance stored in `label_source`.
3. **Prior-atlas growth-prefilter metrics** (same formulas as `atlas_db.py`): `order_rate`, `class_rate`, `class_rate_prev`, `abelian_rate`, `alpha`, `alpha_g`, `alpha_trend`, `orbit_ratio`, `metabelian`, `finite`, `heuristic_label`, `excluded_reason`, `may_be_subexponential`, and `class_regime` (`finite`, `class_rich`, `class_poor_candidate`, `insufficient`).
   - Note: `may_be_subexponential = 1` is the atlas's own slow/decaying prefilter survivor flag; `class_rich` means the atlas prefilter labels the level class growth exponential (heuristic_rate or orbit_bound).
4. **Optional ball census** (`mealy` seeds only): BFS the ball of radius $R$ in the level-$m$ action (generators and inverses, capped at `cap`) and compute $\beta=\log|B(R)|/R$, $\gamma_{\max}=\log(\max\text{ fiber})/R$, $\gamma_{\rm mean}$, `margin = beta - gamma_max`, `h_type = log(types)/R`, `last_ratio`, `capped`. These match the prior `automata_fiber_sweep.py` / `counterexample_candidates.md` screening coordinates.
5. **Validated unified cloud**: the seed cloud combines original v2 atlas cloud rows + 39 pilots + direction groups + ingested seeds, and recomputes region boxes, fibers, mixed-label flag, and leave-one-out weighted residuals.

## Running and outputs

```bash
python3 scripts/seed_ingest.py [extra_batch.json ...]
python3 scripts/candidate_study.py
python3 scripts/writeback_seeds.py
python3 scripts/report_seeds.py
```
`scripts/run_all.sh` runs all stages.

Outputs:
- `data/seed_registry.json` (cumulative registry), `data/seed_registry_detail.json`
- `output/seed_registry_v2.{csv,json}`
- `output/seed_cloud_v2.{csv,json}`, `output/seed_cloud_region_boxes_v2.{csv,json}`, `output/seed_cloud_region_separation_v2.{csv,json}`, `output/seed_cloud_fibers_v2.{csv,json}`, `output/seed_cloud_projection_residuals_v2.{csv,json}`, `data/seed_cloud_summary_v2.json`
- `output/seed_validation_report.json`
- cross-study outputs from `candidate_study.py` (see `docs/cross_study_analysis.md`)

Atlas additions-only tables (`writeback_seeds.py`): `seed_registry`, `seed_cloud`, `cross_study_profiles`, `class_regime_profile_stats`, `prior_candidates_profiles`, `candidate_aim_ranking`, `candidate_direction_proposal`, plus a new `framework_notes` row and `meta` key. Original backup `atlas_backup/atlas.sqlite` is never overwritten and all pre-existing tables are re-hashed unchanged.

## How to aim at better class-rich/class-poor/type-poor candidates

- Add new explicit automata with `ball_census` and enough levels for class-rate trends; look at `class_rate`, `alpha_g`, `alpha_trend`, `h_type`, `margin`, and the stored flags (`type_poor_h_type_flag`, `margin_alert_flag`, `combined_candidate_alert`).
- Profile coordinates are useful for organizing the cloud and extrapolating datums, but the cross-study join shows they are weak predictors of class-poor/type-poor metrics; always evaluate the candidate metrics directly on the seed.
- Treat `margin > 0` (with type-poorness) as a necessary boundary check; a candidate must survive exact stage-4 ball-class counts (the cycle-type proxy produced false positives such as `a2t_ef03468c01`).
- New seeds are new constructions, not recoveries of atlas groups; all are clearly separated in the new tables.
