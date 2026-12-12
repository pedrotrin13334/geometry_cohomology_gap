# Overnight Monte Carlo sweep

Adaptive Monte Carlo over automata, pro-p presentation
towers, permutation groups, named self-similar groups and
exact wreath products. The allocator expands the frontier
from small to large parameters and keeps cells with a high
yield of feasible, nontrivial groups.

## Counts

* 54271 Monte Carlo attempts, 35110 ok (64.7%).
* Status: {'ok': 35110, 'order_cap': 11164, 'timeout': 721, 'trivial': 7255, 'kernel_cap': 21}.
* Plus 266 exact wreath reference points (266 grid rows).
* Pro-p levels among ok: 29135 (83.0%).
* Self-similar levels among ok: 14790 (42.1%).
* Feasible for the maximal-merging line: 30632 (87.2%).
* Wreath median distance 0.000; within 0.10 71.3%.

## By kind

| kind | ok rows | mean alpha | mean iota | pro-p fraction |
|---|---|---|---|---|
| automaton | 14782 | 0.776 | 0.128 | 73% |
| fr | 8 | 0.637 | 0.451 | 88% |
| perm | 2041 | 0.404 | 0.001 | 2% |
| presentation | 18279 | 0.961 | 0.000 | 100% |

## Prospective order forecast (L3, fitted on the atlas)

| kind | n | MAE (bits) | median | within 2 |
|---|---|---|---|---|
| automaton | 14782 | 1.923 | 1.034 | 65% |
| fr | 8 | 1.285 | 0.973 | 88% |
| perm | 2041 | 12.416 | 12.827 | 2% |
| presentation | 18279 | 2.432 | 1.204 | 58% |
| all | 35110 | 2.798 | 1.204 | 58% |

This is a genuine out-of-sample test. The L3 model has three
parameters and was fitted only on the atlas, not on the sweep.
It uses alpha and iota because the sweep does not compute q.

## Extremes

| name | kind | alpha | iota | prime | log2 order |
|---|---|---|---|---|---|
| aleshin_n2 | automaton | 1.000 | 0.000 | 2 | 2.00 |
| auto_000041 | automaton | 1.000 | 0.000 | 3 | 3.17 |
| auto_000047 | automaton | 1.000 | 0.000 | 2 | 2.00 |
| pres_000050 | presentation | 1.000 | 0.000 | 2 | 4.00 |
| pres_000052 | presentation | 1.000 | 0.000 | 3 | 3.17 |
| pres_000054 | presentation | 1.000 | 0.000 | 2 | 2.00 |
| pres_000055 | presentation | 1.000 | 0.000 | 2 | 1.00 |
| pres_000058 | presentation | 1.000 | 0.000 | 2 | 2.00 |
| pres_000059 | presentation | 1.000 | 0.000 | 2 | 1.00 |
| pres_000060 | presentation | 1.000 | 0.000 | 7 | 5.61 |

Top by `alpha + 2 iota`:

| name | kind | alpha | iota | alpha+2iota | prime |
|---|---|---|---|---|---|
| auto_000871 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_001855 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_004383 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_007881 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_011953 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_014766 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_016654 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_020968 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_022553 | automaton | 0.438 | 1.000 | 2.438 | 0 |
| auto_025557 | automaton | 0.438 | 1.000 | 2.438 | 0 |

## Best cells

| cell | attempts | ok | success | mean alpha | mean iota |
|---|---|---|---|---|---|
| perm_m6_g3 | 326 | 326 | 100% | 0.367 | 0.000 |
| perm_m5_g2 | 325 | 325 | 100% | 0.491 | 0.001 |
| perm_m6_g4 | 318 | 318 | 100% | 0.363 | 0.000 |
| perm_m5_g4 | 314 | 314 | 100% | 0.407 | 0.000 |
| perm_m6_g2 | 290 | 290 | 100% | 0.424 | 0.000 |
| perm_m5_g3 | 279 | 279 | 100% | 0.417 | 0.000 |
| auto_d3_s4_n2_uniform | 128 | 128 | 100% | 0.461 | 0.639 |
| auto_d3_s4_n2_permutation | 126 | 126 | 100% | 0.466 | 0.670 |
| auto_d3_s3_n2_constant | 125 | 125 | 100% | 0.624 | 0.375 |
| auto_d3_s3_n2_permutation | 124 | 124 | 100% | 0.536 | 0.540 |
| auto_d4_s3_n2_affine | 124 | 124 | 100% | 0.556 | 0.144 |
| auto_d3_s3_n4_affine | 123 | 123 | 100% | 0.699 | 0.000 |
| pres_r2_m2_L6_p2_c3 | 123 | 123 | 100% | 0.956 | 0.000 |
| pres_r4_m4_L8_p2_c2 | 123 | 123 | 100% | 0.936 | 0.000 |
| pres_r2_m4_L4_p2_c2 | 122 | 122 | 100% | 0.995 | 0.000 |
| pres_r3_m2_L5_p2_c2 | 122 | 122 | 100% | 0.966 | 0.000 |
| pres_r3_m4_L6_p2_c4 | 122 | 122 | 100% | 0.974 | 0.000 |
| pres_r3_m4_L8_p2_c5 | 122 | 122 | 100% | 0.970 | 0.000 |
| auto_d3_s5_n2_affine | 121 | 121 | 100% | 0.617 | 0.102 |
| auto_d3_s5_n2_permutation | 121 | 121 | 100% | 0.455 | 0.706 |
| auto_d4_s2_n3_affine | 121 | 121 | 100% | 0.684 | 0.000 |
| auto_d4_s4_n2_affine | 121 | 121 | 100% | 0.516 | 0.128 |
| pres_r2_m2_L6_p2_c2 | 120 | 120 | 100% | 0.967 | 0.000 |
| pres_r3_m2_L6_p2_c2 | 120 | 120 | 100% | 0.907 | 0.000 |
| pres_r3_m4_L8_p2_c2 | 120 | 120 | 100% | 0.977 | 0.000 |

## Interpretation

* The sweep is deliberately biased to infinite self-similar
  groups (automata and named groups) and to pro-p towers
  (p-class quotients of random presentations).
* Success is a nontrivial level group under the order and
  kernel caps. Over-cap cells are recorded, not hidden.
* The pro-p tag is computed from the order: a prime power
  identifies the self-similar p-groups and the pro-p
  quotients.
* The L3 forecast is the same three-parameter model as the
  parsimony test, using alpha and iota. Its error on the
  sweep is a true external test of the theory.
* The wreath distance checks whether the new points land near
  the non-maximal template or in an exceptional region.

The curated feed added 773 rows to campaign_level tier 15.

Tables: `sweep_samples`, `sweep_cells`, `sweep_summary` in
`data/sweep.sqlite`.
