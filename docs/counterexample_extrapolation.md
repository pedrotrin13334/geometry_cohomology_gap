# Counterexample extrapolation apparatus and smoke test

Objective: move in the four-axis effective profile space toward the
Guba-Sapir counterexample candidate region (exponential word growth,
subexponential conjugacy growth / type-poor and class-poor sieve) and
realize explicit automata, then apply the refined sieve.

## Extrapolation targets

Axis 2 (`alpha_class = class_rate/order_rate`) is the direct
class-poorness axis; the other axes are frozen at the low-alpha
endpoint p2.  Linear axis-2 extrapolation `p3 = p2 + (p2 - p1)`:

| target | p1 | p2 | p1 alpha_class | p2 alpha_class | target alpha_class | axis1 | axis3 | axis4 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `TARGET_K1_2` | `a2t_ef03468c01` | `longrun_01_9555f936` | 0.5407 | 0.3493 | 0.1579 | 1.000 | 2 | 2 |
| `TARGET_K1_3` | `a3t_cc348c382f` | `longrun_03_d7a1e5a3` | 0.4449 | 0.2842 | 0.1234 | 1.807 | 3 | 2 |

Files: `output/counterexample_extrapolation_targets.json/.csv`.

## Search and refined sieve

`scripts/counterexample_extrapolation.py` runs parallel Mealy
mutation/random search, C-core level screening, numpy ball census,
target-distance + stage 1/2/3 scoring, GAP axis4 (`MinimalGeneratingSet`)
on top records, and Python exact-stage4 class counting on small level
quotients.  Smoke invocation (45 s, 8 workers, `--tag smoke`) produced
227 records with explicit tables, of which 28 pass stage 1 and all 28
also pass the stage-3 class budget; 0 pass stage 2 type-poor ball.
The smoke apparatus works end to end; no atlas write-back was done.

Closest-profile smoke records (actual Mealy groups):
- `TARGET_K1_2`: hash `eaa621e2...`, S=3,A=4, k1=2, comp_rate=1.907,
  alpha_class=0.229, distance 0.584 (anchor p2 distance 0.957), but
  stage1 false (ball h_type 0.606, margin 0.325).
- `TARGET_K1_3`: hash `48f5f041...`, S=3,A=4, k1=3, comp_rate=1.907,
  alpha_class=0.229, distance 0.555 (anchor p2 distance 0.804), but
  stage1 false.

Stage-1-passing smoke leaders are e.g. `ca1b32f1...` (S=2,A=3, k1=2,
alpha_class=0.329, comp=1.807, ball h_type=0.407, margin=0.197, GAP
axis4 d=2 at level 2, exact stage4 h_exact=0.330 at R=8), still not
type-poor.  A longer run with deeper per-family ball levels is needed
to test whether the target neighborhood crosses stage 2.

Outputs: `data/counterexample_search_smoke.json`,
`output/counterexample_sieve_candidates_smoke.json/.csv`,
`output/counterexample_extrapolation_targets.json/.csv`.

## Targeted 10-minute run and re-ingestion as seeds

Run `targeted10m` (605 s, 8 workers, active workers renice 19 and pinned
to 6/8 cores leaving two desktop cores free; future default is 6 workers
nice 19 reserving two cores):

- 853 candidate records; 127 pass stage 1 (exponential word growth);
  0 pass stage 2 type-poor ball (`h_type <= 0.35`, `margin <= 0.05` under
  stage-1 growth); all 127 stage-1 records pass the stage-3 class-budget
  flag. Lowest stage-1 `h_type` was 0.260 with `margin = 0.189`; closest
  profile records (distance 0.555/0.584) failed stage 1.
- No strict type-poor/class-poor counterexample survivor emerged; the
  extrapolated neighborhood reproduces known shallow profiles and
  class-rich behavior.

Re-ingestion as seeds (per user direction):
`scripts/ingest_counterexample_candidates.py --tag targeted10m --max-raw 80
--max-seeds 20 --max-per-signature 3` selected 55 distinct canonical
candidates diversified across 16 level signatures, then ran
`post_run_filter.py` with `--max-per-signature 3 --no-two-level-k1-match`
(keeping up to 3 distinct canonical tables per level signature and
dropping exact canonical/>=3-level atlas collisions):
- 55 input -> 19 kept, 36 dropped: 15 atlas level-profile collisions,
  8 registry level-profile collisions, 9 signature-duplicate cap,
  4 canonical-mealy atlas matches.
- 19 new seeds were profiled by GAP and written through
  `seed_ingest.py -> candidate_study.py -> writeback_seeds.py ->
  report_seeds.py`.
- After ingestion: `seed_registry` 31 (12 + 19 new), `seed_cloud` 586 rows
  (93 points, 15 mixed fibers), `cross_study_profiles` 549.
- New seeds (names `counterex_01..19_*`, source batch
  `data/counterexample_seed_batch.json`): k1_v2 in {2,3,4}, median
  `alpha_class = 0.339` (range 0.242–0.506), median ball generator rank
  axis4 = 1 (range 1–2 at levels 2), 13 class_rich and 6 insufficient by
  the seed-ingest heuristic; none is a stage-2 type-poor survivor.
- Atlas write-back verified: existing 37 tables unchanged, original backup
  sha256 unchanged (`192184bf...8555`), modified atlas sha256
  `d0336a45b5e312f55f99e99e5617151920d376ed61e4cd3f8b55f06cd31efa22`.

Files: `data/counterexample_search_targeted10m.json`,
`output/counterexample_sieve_candidates_targeted10m.*`,
`data/counterexample_seed_batch_raw.json`,
`data/counterexample_seed_batch.json`,
`data/post_run_filter_report.json`,
`output/counterexample_ingestion_summary.json`.

## Larger-(S,A) structured beam rerun

Hardened `scripts/smart_large_sa_search.py` (spawn workers, table
validation, live checkpoint JSON, mutation dimension fix, 6 workers
nice 19 reserving two cores) reran successfully in 46.9 s:

- initial structured pool: 1,618 unique tables from 26 parents
  (type-poor anchors + 19 counterexample seeds + a4b shortlist);
- 6 beam generations, 42 ball-evaluated tables per generation
  (252 unique ball-evaluated total);
- coverage reached S up to 6 and A up to 5 (`(4,4),(5,4),(6,2),(5,3),
  (2,5)` etc.);
- 86 stage-1 exponential records, 0 stage-2 type-poor records,
  233 stage-3 records, 0 stage-1&2 survivors;
- best score/margin progression: h=0.260→0.354→0.311→0.288 margin
  0.189→0.105→0.106→0.103; best neighbor at gen5
  `d4a8d07752` (S=4,A=4,k1=2, comp=1.661, alpha_class=0.408,
  h_type=0.2878, margin=0.1032, beta=0.864, ratio=1.97; stage1 true,
  stage2 false).
- This matches the local-neighborhood result: larger structured moves
  preserve exponential growth and reduce type entropy toward ~0.29
  but do not cross the 0.35/0.05 stage-2 boundary.

Files: `output/smart_large_sa_results.json/.csv`,
`data/smart_large_sa_results.json`, `data/smart_large_sa_live.json`.
