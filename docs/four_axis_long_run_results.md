# Four-axis long run results (2026-12-15)

Run ID `20261215T175911Z`, fresh start 17:59 UTC, resumed 18:06 UTC after
adding `post_run_filter.py`, finished 21:56 UTC (~14168 s search + ingestion).

## Search totals

- 8 shards (one worker per core, `nice(10)`, single-threaded BLAS/OpenMP).
- 28,075 batches; 22,790,300 automata screened; 32,479 promising records;
  11,801 ball censuses.
- Alerts: 181 total (118 novel, 63 known-fingerprint); all 181 were
  `class_poor` alerts (`alpha_class <= 0.35` under stage-1 growth). No strict
  ball/type-poor alert (`h_type <= 0.35` and `margin <= 0.05`) fired.
- Best alpha_class: `a3t4_u` hash `07b5c300f5b8d57a257d2e89fd772f876397ed45`,
  `alpha_class = 0.2294`, `comp_rate = 1.9069`, `k1_v2 = 3` (no ball census OK
  for this record in top; individual alert records carry balls).
- Best margin in top: `a4b_mut` hash `f5ea26f7b2e1b30c8e39da4c1f26711d665ea19b`,
  `margin = 0.0349`, `h_type = 0.4073`.
- Best h_type in top: `a3t_mut` hash `0e255624c530b6f44c5ac4a53b46f2e8552a4949`,
  `h_type = 0.1373`, `margin = 0.0866` (known atlas fingerprint).

## Post-run novelty filter

Raw batch: 48 candidates (all flagged novel in the search). Filter report:
`data/post_run_filter_report.json` / `output/post_run_filter_report.json`.
- 48 input → 4 kept, 44 dropped.
- Drops: 31 candidate level-signature duplicates, 12 candidate profile
  duplicates, 1 canonical Mealy duplicate; no atlas/registry collisions among
  the raw 48.
- There were 47 distinct canonical reduced tables among 48 raw seeds but only
  4 distinct evaluated level `(n, order, classes)` signatures; the filter kept
  one representative per distinct level signature (top raw priority order).
- Caveat: invariant-based novelty (canonical reduced automaton + level
  profile + `k1_v2`), not a general isomorphism decision.

## Kept and ingested seeds (4 new)

| seed | S,A | k1_v2 | comp_rate (axis1) | alpha_class (axis2) | d(G_n) level 2 (axis4) | class_rate | alpha_g | alpha_trend | beta | gamma_max | margin | h_type | class_regime |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `longrun_01_9555f936` | 3,4 | 2 | 1.000 | 0.3493 | 2 | 1.1513 | 0.4064 | -0.5376 | 0.9126 | 0.7330 | 0.1797 | 0.3206 | class_rich |
| `longrun_02_126734cb` | 3,4 | 2 | 0.8074 | 0.3124 | 2 | 1.0296 | 0.4076 | -0.1912 | 1.0550 | 0.9080 | 0.1470 | 0.4024 | class_rich |
| `longrun_03_d7a1e5a3` | 4,3 | 3 | 1.8074 | 0.2842 | 2 | 1.2562 | 0.3396 | -0.6367 | 1.1354 | 0.9806 | 0.1548 | 0.4332 | class_rich |
| `longrun_04_14d9a2ab` | 4,3 | 3 | 1.8074 | 0.2930 | 2 | 1.2951 | 0.3469 | -0.6289 | 1.1513 | 0.9823 | 0.1690 | 0.4332 | class_rich |

All four are recorded with `structural_label=other`, `class_regime=class_rich`
by the existing heuristic screen (`class_rate > 0.02` sustained) even though
`alpha_class < 0.35`; the run therefore did not produce a class-poor/high-order
or type-poor winner, only low-`alpha_class` class-rich automata with
`k1_v2 = 2–3`. GAP level data are truncated by `chain_order_cap=5000` at level 3
for seeds 1, 3, 4 (`ORDER_BOUND`), so axis1/axis4 use the feasible levels 1–2.

## Atlas write-back

`seed_ingest.py -> candidate_study.py -> writeback_seeds.py ->
report_seeds.py` completed. Registry: 8 initial + 4 new = 12 seeds; seed cloud:
567 rows; cross_study_profiles: 530 rows. Write-back status success;
existing 37 tables unchanged; original backup hash verified unchanged.
Modified atlas sha256: `ff0f298b600dd7d52ce0cf4c8e85806d4bdd47b050a391846f59de77b62204fa`.
