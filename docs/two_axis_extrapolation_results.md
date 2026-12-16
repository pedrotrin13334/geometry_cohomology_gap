# Two-axis + stage-2 extrapolation (plateau-excluded, exact-gated)

Scripts:
- `scripts/two_axis_rank.py` (scalar ranking: stage-1 gate + axis-1 comp_rate
  + axis-2 alpha_class + continuous stage-2 score + exact/saturation penalty)
- `scripts/two_axis_extrapolation_search.py` (mutation beam from ranked
  non-plateau canonical cores; 6 workers, nice 19, last two cores reserved)

Run: `--workers 6 --seconds 300 --tag twoaxis5m`
(actual wall 325 s; final exact verification included).

## Seed filter and exact gate
- Parent filter excludes `known_plateau` and
  `profile_matches_round3_plateau`, requires stage-1 proxy and exact level-3
  `status=OK` with `saturation < 0.5`. Selected 12 parents:
  `25e820d68965`, `57d68148d86c`, `09c702dfb496`, `3c48cf3fe277`,
  `a60998907299`, `3caaec4913a4`, `b349ab69fb9b`, `79514156ddf3`,
  `a38d6466791f`, `78f16d3680d5`, `2e28fc44fc7a`, `6ac5a1bccf03`.
- Target (extrapolated improving direction): comp_rate 0.961, alpha_class
  0.252, h_type 0.208, margin 0.0135.
- Plateau-profile candidates filtered from screened pool and archive; 20
  generations completed; archive 1200 records.
- Exact level-3 check on top 8 per generation; final exact verification on
  top 30. Exact gate = stage-1 proxy AND exact unsaturated class-poor
  (`h_exact <= 0.35`, saturation < 0.5).

## Result
- Archive: 1200, stage-1 proxy 708, stage-2 proxy 6, stage-1&2 0,
  **exact gate pass 0**.
- Six stage-2 records are non-stage-1 weak-growth (`beta=0.354`, ratio 1.13,
  alpha=1.0, h=0.137, margin=0.0435, saturation 0.63; parent `3caaec4913a4`).
- Top stage-1 records are redundant-state variants of parent cores
  (`25e820d68965` family profile comp 1.161 / alpha .352 / h .30 / margin
  .099; A=4 parent `09c702dfb496` profile comp 1.0 / alpha .348 / h .33 /
  margin .139). Exact level-3 checks during the run hit the 30k order cap
  (`ORDER_BOUND`) for 25e8-family (order 39366); earlier exact rerank gives
  `h_exact=0.437, sat=0.013` for that core and `h_exact=0.425, sat=0.469`
  for A=4 09c7 family. No new exact class-poor candidate.
