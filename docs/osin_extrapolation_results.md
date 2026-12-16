# Osin-layer extrapolation search (2026-12-16)

Script: `scripts/osin_extrapolation_search.py`; 16 Osin-eligible base
parents; target extrapolated jointly in q-distortion/ball coordinates from
`p1=5307b4a81992` to `p2=0a5720270f67`:
`h_type=0.3213, margin=0.0275, delta=0.702`. 8 generations, 6 spawn
workers at nice 19 with two cores reserved; 33.9 s.

## Results

- 480 unique ball-evaluated records; stage 1: 301; stage-2 proxy: 6;
  stage 1&2: 0; stage 3: 469.
- The 6 stage-2 proxy hits (`4d4d2ab4db`, `22a291198c`, `17afcf633c`,
  `0021813d46`, `84b1e4341a`, `d84ab67a88`; parent `21d111d4b9a3`) had
  capped ball censuses (cap 5000 reached at R=6 with beta cap value 1.065).
- Verification with larger cap (`cap=80000`, R=8, 3-state ternary m=3):
  all reach ball 19683 and plateau (last ratio ~1.04), beta=1.236,
  gamma_max=1.185, margin=0.051, h_type=0.347, capped=False. Thus stage 1
  fails by plateau (ratio ~1.04) and stage 2 fails narrowly
  (margin 0.051>0.05, h 0.347); exact stage-4 at level-2 quotient
  (order 81, 17 classes) gives h_exact=0.567, class-rich.
- Best stage-1 uncapped mutations: `c825283e11`/`96ba4ba42a` (parent
  `21d111d4b9a3`/`a4a4cfb2410b`, S=4,A=3, k1=2, alpha=0.398,
  trend=-0.535): h=0.321, margin=0.103, beta=0.973, ratio=2.16;
  exact level-2 stage-4 h_exact=0.472 (class-rich).
- Lowest-h stage1: `09591838ef` h=0.224, margin=0.105, beta=0.924,
  ratio=1.83.

Files: `output/osin_extrapolation_results.json/.csv`,
`data/osin_extrapolation_results.json`,
`data/osin_extrapolation_stage2_verify.json`,
`output/osin_extrapolation_stage2_verify.json`.

## 10-minute continuation (2026-12-16)

Ran `osin_extrapolation_search.py` for 600s (completed 610.9s, 30
generations, 6 spawn workers nice 19, two cores reserved), with ball cap
25000 (capped hits excluded from stage 2), all Osin-eligible parents and
profile-diverse selection.

- 1,238 unique ball-evaluated records; **1,019 stage 1, 0 stage 2,
  0 stage-1&2**, 1,110 stage-3.
- Closest result yet: family from parent `ab556bc5c08b`
  (top hash `4e11231eff`, S=3,A=4,k1=2, alpha_class=0.429,
  class_rate=1.648, alpha_trend=-0.500):
  - **h_type=0.329882**, **margin=0.050127** (uncapped, only 0.000127
    above the 0.05 cutoff), beta=1.084, ratio=1.70, stage 1 true,
    stage 3 true.
  - Exact level-2 stage-4: quotient order 27, classes 11; ball reaches
    all 27 elements by R=4, exact classes 11, h_exact=0.599 (small-quotient
    saturation; class-rich).
- No confirmed stage-2 or stage-1&2 survivor; the near-miss remains a
  proxy-boundary hit with class-rich small quotient.

Files: `output/osin_extrapolation_results.json/.csv`,
`data/osin_extrapolation_results.json`,
`data/osin_extrapolation_live.json`.

## Round 2 seeded from the 8 new Osin seeds (10 min)

`osin_extrapolation_search.py --tag round2 --include-osin-seeds` ran
619.4 s (26+ generations, 6 spawn workers nice 19, two cores reserved).
1,303 unique ball-evaluated records; 763 stage 1, 3 stage-2 hits (all
non-stage-1 near-miss variants such as `4413a0622c` S=4,A=4,h=0.288,
margin=0.0487, ratio=1.26; `2ca656955e` h=0.137, margin=0.0435, beta=0.354),
0 stage-1&2. Best stage-1 remains `4e11231eff` (h=0.3299, margin=0.050127,
beta=1.084, ratio=1.70). No survivor.

Files: `output/osin_extrapolation_round2_results.json/.csv`,
`data/osin_extrapolation_round2_results.json`,
`data/osin_extrapolation_round2_live.json`.
