# Overnight Monte Carlo sweep

Adaptive Monte Carlo over automata, pro-p presentation
towers, permutation groups, named self-similar groups and
exact wreath products. The allocator expands the frontier
from small to large parameters and keeps cells with a high
yield of feasible, nontrivial groups.

## Counts

* 67 Monte Carlo attempts, 35 ok (52.2%).
* Status: {'ok': 35, 'order_cap': 25, 'timeout': 2, 'trivial': 5}.
* Plus 266 exact wreath reference points (266 grid rows).
* Pro-p levels among ok: 27 (77.1%).
* Self-similar levels among ok: 20 (57.1%).
* Feasible for the maximal-merging line: 18 (51.4%).
* Wreath median distance 0.020; within 0.10 74.3%.

## By kind

| kind | ok rows | mean alpha | mean iota | pro-p fraction |
|---|---|---|---|---|
| automaton | 12 | 0.778 | 0.241 | 92% |
| fr | 8 | 0.637 | 0.451 | 88% |
| perm | 6 | 0.414 | 0.000 | 0% |
| presentation | 9 | 0.957 | 0.000 | 100% |

## Prospective order forecast (L3, fitted on the atlas)

| kind | n | MAE (bits) | median | within 2 |
|---|---|---|---|---|
| automaton | 12 | 1.387 | 0.962 | 83% |
| fr | 8 | 1.285 | 0.973 | 88% |
| perm | 6 | 11.781 | 12.464 | 0% |
| presentation | 9 | 1.385 | 1.204 | 78% |
| all | 35 | 3.145 | 1.199 | 69% |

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
| fr_hanoi3_n2 | fr | 0.408 | 1.000 | 2.408 | 0 |
| auto_000065 | automaton | 0.506 | 0.564 | 1.634 | 0 |
| fr_basilica_n3 | fr | 0.617 | 0.500 | 1.617 | 2 |
| fr_grigorchuk_n3 | fr | 0.617 | 0.429 | 1.475 | 2 |
| auto_000042 | automaton | 0.617 | 0.429 | 1.475 | 2 |
| fr_grigorchuk_n2 | fr | 0.774 | 0.333 | 1.441 | 2 |
| fr_basilica_n2 | fr | 0.774 | 0.333 | 1.441 | 2 |
| auto_000046 | automaton | 0.774 | 0.333 | 1.441 | 2 |
| auto_000048 | automaton | 0.774 | 0.333 | 1.441 | 2 |
| fr_gs3_n2 | fr | 0.728 | 0.333 | 1.394 | 3 |

## Best cells

| cell | attempts | ok | success | mean alpha | mean iota |
|---|---|---|---|---|---|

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

The campaign feed was skipped.

Tables: `sweep_samples`, `sweep_cells`, `sweep_summary` in
`data/sweep.sqlite`.
