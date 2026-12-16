# Level-m generator reduction audit (2026-12-16)

Script: `scripts/level_state_reduction_audit.py`
Output: `output/level_state_reduction_audit.json`

## Lemma 14

For a Mealy automaton with states `S` and alphabet `A`, let `φ_m(s)` be
the permutation induced by state `s` on the `A^m` leaves. Define

`g_m = |{ φ_m(s) : s ∈ S, φ_m(s) ≠ id }|`.

Removing duplicate or identity level-`m` generator permutations does not
change the group `G_m`, the ball support `B_R`, cycle-type fibers, or the
conjugacy classes of `G_m` met by `B_R`. Therefore every level-`m` filter
statistic depends only on `g_m`.

## Audit on the 70 exact stage-1 unsaturated examples

| corpus | `n` | `g1` distribution | `g2` distribution | `g3` distribution | max `g3` | `g3 < S` |
|---|---:|---|---|---|---:|---:|
| atlas26 | 26 | `{1:4, 2:18, 3:4}` | `{2:20, 3:6}` | `{2:20, 3:6}` | 3 | 6 |
| census44 | 44 | `{1:16, 2:28}` | `{2:44}` | `{2:44}` | 2 | 0 |

All 70 stage-1 unsaturated survivors have `g3 ≤ 3`, despite some having
raw `S=4`. This is rigorous and invariant, unlike raw state count.

## Target reformulation

Formulate the small-state dichotomy in terms of `g3` (or the corresponding
filter-depth reduced generator count):

> For `g3 ≥ 4` (or `≥5`), either the stage filters fail or `E_cl(B_8) ≥ 17`.

The `g3≤3` strata can be combined with exhaustive census and cohomological
arguments. States that agree at depth 3 but differ deeper are invisible to
level-3 filters by definition, which is consistent with Lemma 14.

## Follow-up: exact-rerank and higher-state g3

- The 120 `ranked_unsaturated_exact_l3` cores have `g3` distribution
  `{2:78, 3:40, 4:2}`.
- The two `g3=4` cores (`6d8bf16dd2b9`, `d43cff8e0445`, both `A=3`, order
  39366) are already class-rich exact:
  - `E_cl=52`, `h_exact=0.494`, ball 4003;
  - `E_cl=57`, `h_exact=0.505`, ball 6958.
- Higher-state synthetic stage1-proxy records (7 recoverable tables) had
  `g3=4` for 6 and `g3=3` for 1 before exact l3 testing.

Revised empirical threshold: exact unsaturated survivors have `g3≤3`;
stage1-proxy records have `g3≤4`; every tested exact `g3=4` core already
has `E_cl≥17`.
