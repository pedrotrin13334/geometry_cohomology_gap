# 4-hour sharded candidate-aimed seed run

## What is running

Command (launched 2026-12-15 16:09 UTC):

```bash
nohup bash scripts/run_4h_candidate_search.sh --fresh \
  > data/long_run_4h_driver.log 2>&1 &
```

- Duration: 4 hours (14400 s total; the search stops ~240 s before the target
  so the final seed-ingestion/atlas write-back completes within the 4-hour
  window).
- 8 shards, one worker process per CPU core (`os.sched_setaffinity` pins
  shard `i` to core `i`); each worker runs single-threaded (`OMP_NUM_THREADS=1`,
  `OPENBLAS_NUM_THREADS=1`, etc.) and at `nice +10` so interactive/notebook
  processes stay responsive while all idle CPU capacity is used (observed
  aggregate 100% CPU, 0% idle; ~87% nice + ~13% system/user).
- Screening filters combine the previous atlas pipeline with the v2 seed
  ingestion layer:
  - C core level screening: order/classes at levels 1..screen with order cap
    200000, class cap 200000; class rate, previous class rate, order rate,
    alpha_g, alpha_trend, decaying step, finite flag, heuristic label;
  - extra levels for the top flagged fraction (`extra_cap` per batch);
  - numpy ball census (`ball_level`, R=8, cap=10000-15000) on top promising
    fingerprints: beta, gamma_max, gamma_mean, margin=beta-gamma_max,
    h_type=log(types)/R, types, ball, capped;
  - candidate alert when `h_type <= 0.35` **and** `margin <= 0.05` **and**
    stage-1 growth (`beta > 0.6` and `ball_last_ratio > 1.5`) for a non-finite
    fingerprint; alerts are also flagged `known_atlas_fingerprint` so known
    fingerprints (e.g., adding-machine-like classes) are tracked separately
    from novel alerts; best-margin/h_type tracking always runs.

## Universe / mutation shards

| shard | universe | S states | A alphabet | screen levels | horizon | extra cap | ball level | batch |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | a5b random sample | 5 | 2 | 4 | 5 | 40 | 8 | 800 |
| 1 | a4t3 random sample | 4 | 3 | 2 | 3 | 50 | 3 | 250 |
| 2 | a3t4 random sample | 3 | 4 | 2 | 3 | 40 | 3 | 250 |
| 3 | a2t5 random sample | 2 | 5 | 2 | 3 | 40 | 2 | 300 |
| 4 | a3 mutations around candidate neighborhoods | 3 | 2 | 4 | 6 | 50 | 8 | 2000 |
| 5 | a4b mutations | 4 | 2 | 4 | 5 | 50 | 8 | 800 |
| 6 | a2t mutations | 2 | 3 | 3 | 5 | 40 | 6 | 250 |
| 7 | a3t mutations | 3 | 3 | 2 | 4 | 40 | 4 | 250 |

Mutation pool: representatives of the prior shortlist and low-margin /
low-class-rate atlas candidates (`a3_af24d37a59`, `a2t_ef03468c01`,
`a3t_cc348c382f`, ...).

## Partial output and resumability

Every worker continuously writes, and atomically updates:

- `data/long_run/shard_<i>_state.json` — next iteration index, counts,
  best margin/h_type, elapsed; loaded on resume.
- `data/long_run/shard_<i>_fingerprints.jsonl` — appended promising records.
- `data/long_run/shard_<i>_alerts.jsonl` — appended candidate alerts with
  explicit automaton table.
- `data/long_run/shard_<i>_top.json` — top candidate records with tables
  (atomic rewrite).
- `data/long_run/shard_<i>.log` — per-shard progress lines.

The parent merges every ~8 s into:

- `data/long_run/state.json` (totals, per-shard state, best margin/h_type)
- `data/long_run/progress.log` (same line printed to driver log)
- `data/long_run/top_candidates.json`
- `data/long_run/alerts.jsonl`

If the run is interrupted (or the machine restarts), resume with:

```bash
nohup bash scripts/run_4h_candidate_search.sh --resume \
  > data/long_run_4h_driver_resume.log 2>&1 &
```

The wrapper passes `--resume` (or the parent auto-detects an unfinished
`run_state.json` if no `--fresh` is given); workers reload `next_iter` and
seen candidate hashes from their state/top/fingerprint files and continue the
remaining wall-clock budget. `--fresh` starts over and clears the partial
files.

## End-of-run ingestion into the atlas

At the search deadline the parent:

1. merges all shard top candidates and writes
   `data/seed_batch_longrun.json` with up to 24 novel seeds (candidate alerts
   first, then best combined class+ball score, capped at 3 per universe for
   diversity, up to 24 total); each seed carries explicit Mealy
   `transitions`/`outputs`, screen features, and provided ball-census metrics;
2. with `--ingest-at-end` runs, logging to `data/long_run/ingest.log`:
   - `python3 scripts/seed_ingest.py data/seed_batch_longrun.json`
   - `python3 scripts/candidate_study.py`
   - `python3 scripts/writeback_seeds.py`
   - `python3 scripts/report_seeds.py`
3. adds new seed profiles/certificates/screening records to the atlas via the
   existing additions-only `seed_registry` / `seed_cloud` / cross-study tables
   (original backup unchanged; existing tables re-hashed unchanged).

## Autonomous supervisor

`scripts/supervise_long_run.py` runs alongside the search (every 60 s):
- validates partial shard JSON/table/ball/alert data and logs new novel vs
  known alerts to `data/long_run/supervisor.jsonl` and `supervisor_events.jsonl`;
- checks liveness/monotonic progress/CPU/memory/disk, automatically resumes
  with `--resume` if all processes die before the target, and restarts stalled
  workers after repeated no-progress checks;
- after the search ends, verifies `data/seed_batch_longrun.json`, runs any
  missing `seed_ingest -> candidate_study -> writeback_seeds -> report_seeds`
  step idempotently, verifies the original atlas backup hash and
  write-back status, and writes `data/long_run/supervisor_report.md`.

## Checking progress

```bash
tail -20 data/long_run/progress.log
python3 -c "import json; s=json.load(open('data/long_run/state.json')); print(s['totals']); print(s.get('best_margin')); print(s.get('best_h_type'))"
ls data/long_run/alerts.jsonl data/long_run/top_candidates.json
```

## Four-axis v3 run (current)

After the user changed the objective to **subexponential class-poor automaton
approximants**, the old v2-axis run was stopped and archived to
`data/long_run_v2_aborted_20261215T175541Z/`. See
`docs/four_axis_framework.md` for definitions and strategy.

- Axes: (1) composition-length rate `comp_rate` (slope of `log2 ell(G_n)`;
  on `A<=4` shards `ell = Omega(|G_n|)` exactly), (2) class-poorness
  `alpha_class = class_rate/order_rate` (fallback `alpha_g`), (3) minimal
  reduced Mealy states `k1_v2`, (4) minimal level/ball generator rank
  `ball_generator_rank` from GAP `MinimalGeneratingSet` (option (a); ball
  restricted rank secondary).
- Shard shard 3 changed from `a2t5_u` (A=5, non-solvable levels) to `a6b_u`
  (S=6,A=2), keeping all shards at `A<=4`.
- Alerts fire under stage-1 growth if ball/type-poor
  (`h_type<=0.35, margin<=0.05`) **or** class-poor (`alpha_class<=0.35`);
  `alert_kind`, four-axis estimates, `k1_v2` and `comp_rate` are stored.
- `seed_ingest.py` adds per-level composition length / generator counts,
  `comp_length_sequence`, `comp_rate`, `alpha_class`, `ball_generator_rank`
  and sequence; write-back schema `seed_registry` and `seed_cloud` include the
  four-axis columns; framework note v3 is appended additions-only.

### Post-run novelty filter

`scripts/post_run_filter.py` filters the raw 48-candidate batch into up to 20
kept novel seeds before ingestion; see `docs/four_axis_framework.md`. The
parent runs it automatically at finalization; the supervisor re-runs it if a
crash left `data/seed_batch_longrun_raw.json` without a newer filtered batch.
Reports: `data/post_run_filter_report.json`,
`output/post_run_filter_report.json`.
