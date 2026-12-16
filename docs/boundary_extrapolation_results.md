# Boundary-extrapolation round with the new seeds (2026-12-16)

Script: `scripts/boundary_extrapolation_search.py`; 35 parents (all 19
ingested counterexample seeds, 8 near-miss anchors, top stage-1 smart-large
records); 240 s budget, completed in 35.7 s using 6 spawn workers at nice 19
reserving two cores.

## Extrapolated target

Extrapolated in actual sieve ball coordinates from the near-miss frontier:
- p1 = `a3t_cc348c382f`: h_type=0.3385, margin=0.1115
- p2 = `a2t_ef03468c01`: h_type=0.2079, margin=0.0408
- target p3 = p2 + (p2-p1): h_type=0.0774, margin=-0.0299.

## Results

- 7 generations; 420 unique ball-evaluated records.
- Stage 1: 123; **stage 2: 0; stage 1&2: 0**; stage 3: 417.
- Best stage-1 records:
  - `9e1581ece0` and several distinct near-copies (parent
    `counterex_16_1de1e453`, S=4,A=3, k1=3, alpha_class=0.329,
    class_rate=1.54, alpha_trend=-0.206): beta=0.679, ratio=1.63,
    h_type=0.347, margin=0.163; perimeter distance to extrapolated target
    ~3.0. Exact stage-4 at level-2 quotient (order 648, 14 classes):
    R=8 ball 155, exact_classes=12, h_exact=0.311 (above-threshold check
    passes simple stage-4 threshold, but level-2 quotient has only 14
    classes; ball 155 saturates the small quotient, so this is a small-
    quotient plateau, not a definitive class-poor certificate).
  - `42be54b859` (from a3_cf9be944d3 mutation): h_type=0.26, margin=0.189,
    beta=0.909, ratio=1.69; exact level-2 h_exact=0.402.
- Lowest h/margin records remain the known small anchors (`a2t_ef03468c01`
  h=0.224 margin=0.050; `a3t_cc348c382f` h=0.339 margin=0.136); no mutation
  crossed the stage-2 boundary or approached the negative-margin extrapolated
  target while retaining stage-1 growth.

Files: `output/boundary_extrapolation_results.json/.csv`,
`data/boundary_extrapolation_results.json`,
`data/boundary_extrapolation_live.json`.
