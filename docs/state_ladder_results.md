# Structured state-ladder pilot up to 1000 raw states (2026-12-16)

Script: `scripts/state_ladder_search.py`; 120 unique tasks generated from
5 parents (`a2t_ef03468c01`, `a3t_d50e0cd179`, `a4b_3d21cab95a`,
`counterex_03_27537034`, `counterex_05_3a3f5fbd`) and target raw sizes
`10, 30, 100, 300, 1000` (families: copy_periodic, copy_periodic_twist,
cyclic_machine, sparse_spinal, block_lift). All 120 completed in 5.1 s
using 6 nice-19 workers reserving two cores.

## Findings

- **Genuine large reduced states exist in the structured families.**
  Myhill-Nerode minimization gave reduced states up to 1000 (`sparse_spinal`,
  `block_lift`, `cyclic_machine`; `k1_v2 = 1000` for several tables).
- **Raw states can collapse completely.** `copy_periodic` variants of the
  same parents minimized back to `k1_v2 = 2-4` at every target N including
  1000, so raw state count alone is not meaningful.
- **Sieve counts:** 10 stage-1 records, 0 stage-2, 0 stage-1&2, 90 stage-3;
  all stage-1 records have small reduced states (e.g. `k1_v2=3`, h=0.311,
  margin=0.167).
- **Important ball-census caveat:** 20 of 23 records with reduced states
  >=100 hit the ball cap (`cap=4000`, `R=8`, deduplicated generator cap 16
  of up to 78 distinct state permutations). Their beta is the cap value
  ~1.037 and their type entropy/margin are cap-biased; stage-1=false for
  those records is not evidence against exponential growth. The three
  uncapped large-reduced records (e.g. `953560a959`, S=1000,A=3,
  reduced=1000, h=0.374, margin=0.154, ratio=1.5) approximate slow growth
  near the stage-1 boundary.
- No stage-2 type-poor ball appeared among the structured ladder samples;
  large reduced-state candidates need larger-cap/dedicated ball censuses
  (and/or direct q-distortion / exact-quotient checks) to classify.

Files: `output/state_ladder_results.json/.csv`,
`data/state_ladder_results.json`, `data/state_ladder_live.json`.

## Expanded large-state round (targets 100,300,1000,2000)

Script rerun with extra families (`delay_chain`, `affine_machine`,
`block_twist`, `active_core_chain`), ball cap 8000 and max 12
deduplicated generators, 172 tasks, 34.0 s on 6 nice-19 workers.

- Findings per target N: 43 tasks each; reduced states ranged up to raw
  N (100, 300, 1000, 2000); 22-23 per N hit the ball cap; stage1=3 per N,
  stage2=0, stage1&2=0.
- Overall: 12 stage1, 0 stage2, 0 stage1&2, 132 stage3.
- Among 79 records with reduced states >=100: 60 hit ball cap, **0 stage1,
  0 stage2**. Uncapped large-reduced examples:
  - `f86438d411` (a4b parent, block_lift, S=300,A=2, reduced=299, alpha=0.543, h=0.243, margin=0.159, beta=0.780, ratio=1.00, stage1 false)
  - `52c663c041` / `ac5992f24b` (delay_chain_0, S=2000/1000, A=4, reduced=2000/1000, h=0.173, margin=0.173, beta=0.173, ratio=1.00, stage1 false)
  - `104ad52049` / `6b33037d1c` (delay_chain_0, S=2000/1000, A=3, reduced=2000/1000, h=0.26, margin=0.26, beta=0.26, ratio=1.00, stage1 false)
- The best stage-1 records remain small reduced-state copies (`k1_v2=3-4`,
  h=0.311, margin=0.167). Larger reduced states in these structured families
  either have slow/trivial ball growth or hit the capped branching ball;
  none produced a type-poor stage-2 ball.

Files: `output/state_ladder_more_results.json/.csv`,
`data/state_ladder_more_results.json`, `data/state_ladder_more_live.json`.
