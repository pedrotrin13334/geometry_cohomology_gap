# Independent revalidation of round-3 stage-1/stage-2 candidates

Script: `scripts/independent_revalidate_round3.py` (pure Python; imports no
pipeline module, no numpy/C core). It rebuilds the tree action from the raw
`(trans, out)` table, enumerates each level quotient, computes conjugacy
classes, the level-3 word ball B(8) over generators and inverses, cycle-type
fibers, and the exact stage-4 statistic.

Output: `output/independent_revalidate_round3.json`.

## Result: checks reproduce exactly

For raw records `1e8b0b7a45...`, `445a5b0f93...`, their minimized cores, and the
two 2-state cores (`reverse_core_2state`: outputs `[0,1,2],[2,0,1]`;
`forward_core_2state`: outputs `[0,1,2],[1,2,0]`), the independent computation
matches every stored value:

- level signature `(1, 3, 3), (2, 81, 17), (3, 19683, 99)` (orders 3, 3^4, 3^9);
- ball B(8) = 6547 (forward core 5849), `types = 14`, `max_fiber = 4466`
  (forward 3954), `mean_fiber = 503.53846` (forward 449.84615);
- `beta = 1.0983452760551364`, `gamma_max = 1.0505310540500128`,
  `margin = 0.04781422200512364`, `h_type = 0.3298821662019073`,
  `last_ratio = 2.3257548845470692`, uncapped;
- feature values `class_rate = 1.74825378`, `order_rate = 4.39444915`,
  `alpha_class = 0.39783229`, `alpha_trend = -0.53526018`,
  `comp_rate = 1.58496250` (composition lengths 1,4,9 = n^2);
- flags stage1/stage2/stage3 all true;
- exact stage-4 at level 3: 85 conjugacy classes met by B(8),
  `h_exact = log(85)/8 = 0.5553314070612896`, group classes total 99,
  hence `stage4_reject_class_rich = True`.

## Caveats (not bugs)

- Stage 1 is a finite quotient proxy: the level-3 quotient has order 19683,
  while the R=8 ball has 6547 elements. The ball is not capped (`cap=25000 >
  |G_3|`) and has not saturated by R=8, but `beta` is computed at depth 3 and
  does not by itself prove exponential word growth of the infinite group.
- Stage 2 uses the cycle-type proxy (14 types), which is not the exact class
  count; exact stage 4 rejects these as class-rich (`h_exact = 0.555`).
- Observed level orders `3, 3^4, 3^9` suggested `|G_n| = 3^{n^2}` through
  level 3, but a GAP probe gives `|G_4| = 3^24`, so that pattern does not
  continue; see `docs/round3_survivor_structure.md`.

Conclusion: no screening bug detected in the stage-1/stage-2 pass; these are
verified proxy near-misses that fail the exact stage-4 class check.
