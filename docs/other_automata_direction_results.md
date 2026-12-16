# Other automata direction: targeted A=5 structured census

Script: `scripts/other_automata_direction_search.py`
Outputs: `output/other_automata_direction_results.json` / `.csv`

Two exhaustive two-state A=5 families (36,864 raw tables; 3-level C-core
screen with level-2 cap 20k and level-3 cap 20k):

- **C5 family:** both outputs in the fixed cyclic subgroup C5 (powers of a
  5-cycle), all `2^10` transition rows for each nontrivial output pair
  (24,576 tables). Level-2 quotients are 5-groups.
- **Simple/structured root family:** 12 selected output pairs generating
  A5/S5 subgroups (plus smaller subgroups), all transition rows (12,288
  tables). Root groups include A5 (order 60, classes 5).

## Outcome
- Level-2 completed for 26,940 tables; level-3 completed for 5,566.
- C5 family level-2 order signatures: 15,625/649 classes (17,320 rows),
  3,125/149 (2,080), 5/5 (4,128), 25/25 (760), 625/49 (240), etc.
- The new structured A=5 families give **lower exact class-rate ratios than
  the previous A=3/A=4 plateau**: top `simple_S5`-tagged output pair has level
  rows `(1,24,5),(2,648,14)` with `alpha_class=0.3124` and level-3 bound
  (>20k); top true A5-root row has `(1,60,5),(2,11520,28)` with
  `alpha_class=0.3277`; best completed level-3 profile is
  `(1,12,4),(2,324,13),(3,8748,40)` with `alpha_class=0.3493`.

## Exact follow-up checks on representative tops
- `4692a2ffae` (root 12, profile 12/324/8748, exact level-3 h_exact=0.4209
  on 1482-element ball, saturation 0.169; GAP level-4 order 236196): infinite
  growth candidate, but class-rich exact stage 4 (`h_exact>0.35`) and proxy
  ball margin 0.180 > 0.05.
- `43d44da59b` (true A5 root, profile 60/11520/23040; GAP level-4 order also
  23040): finite/stabilized at level 4; exact h_exact=0.4024, saturation
  0.012; not an infinite candidate.
- `164a887766` (root 24, profile 24/648; GAP level-3 order 4,251,528,
  level-4 order ~1.48e16): strong level growth but ball margin 0.183 >0.05;
  exact level-3 class computation ORDER_BOUND at 50k.

Conclusion: the A=5 structured/simple-root direction reaches a genuinely
different, lower-alpha-class region (alpha_class down to 0.31-0.35) but has
not produced an exact unsaturated class-poor stage-1 candidate; the promising
profiles still fail either exact stage-4 (h_exact ~0.40-0.42) or the proxy
ball-margin threshold (~0.18 vs 0.05), or collapse to finite groups.
