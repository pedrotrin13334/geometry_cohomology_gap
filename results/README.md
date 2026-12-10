# Results

## Grigorchuk group

- `grigorchuk/spectra.csv`: centralizer spectra of the level quotients
  `G_n` for `n = 1..6`. Columns: level, group order, number of conjugacy
  classes, centralizer size, multiplicity.
- `grigorchuk/orbitals.csv`: orbital ranks of the level actions on
  `X^n` for `n = 2..9`.
- `grigorchuk/twist_pairs_levels_2_5.csv`: twist pairs of the level
  extensions `1 -> N -> G_n -> G_{n-1} -> 1`. Levels 2 and 3 split. Levels 4
  and 5 do not split, with faithful action defects `I_alpha = 7` and
  `I_alpha = 12`. Their cocycle defects are not evaluated, since the section
  counts `32^127` and `1024^4095` are out of reach of enumeration.
- `grigorchuk/section_profile_level3.csv`: the full section profile of the
  level-3 extension, computed by the C kernel. All `268435456` normalized
  sections were evaluated: the minimum is one distinct cocycle value,
  attained by 16 sections, with profile `[[128,64]]`.
- `grigorchuk/barcodes_levels_7_10.csv`: Gibbs barcodes of the transitive
  level actions of degree `128` to `1024`. Since the action is transitive,
  the Gibbs weights are uniform and the barcode is degenerate in weight; the
  table benchmarks the kernel.
- `grigorchuk/barcodes_pairs_levels_4_5.csv`: barcodes of the non-transitive
  action on level points together with their 2-subsets. The level-5 case has
  528 vertices, 6 orbits, and 368 bars.
- `nonabelian_extensions/profiles_order64.csv`: exact profiles of two
  non-split extensions of order 64 with non-abelian kernel and `2^21`
  normalized sections. `SmallGroup(64,31)` has kernel `Q8` and quotient
  `C8`. `SmallGroup(64,97)` has kernel `D8` and quotient `C4 x C2`. In both,
  the minimum number of distinct cocycle values is 2, every value is
  central, and the GAP reference refuses the instance by its section-count
  guard.
- `searches/nottingham/`: Nottingham quotient class numbers and abundances,
  the export script, the standalone OpenMP enumerator, and the
  reproduction instructions. The enumerator reproduces Palfy's published
  abundance formula exactly on its whole proven range, `n <= 10` for
  `p=3` and `n <= 16` for `p=5`, including the new `p=5` value `n=11`
  (413 classes, abundance 3). The `p=3` table extends to exponent 18
  with 1161 classes and abundance 68, giving abundances `0, 0, 0, 1, 1,
  2, 5, 6, 9, 11, 14, 18, 24, 25, 37, 56, 68`. The density is `0.3691`
  at exponent 16, `0.3678` at 17 and `0.3569` at 18, so it is not
  monotonically flattening and no clean limit has emerged. Beyond
  Palfy's range the deviation `d = a - A` is `1, 1, 4, 7, 7, 16, 34, 43`
  at exponents 11 to 18, with increments `1, 0, 3, 3, 0, 9, 18, 9`.
  The increments are `1/8` of the extra split classes. The T=18 value
  rejected the cubic prediction of 755 and the period-3 prediction of
  819. The T=19 value gives 1161, against 3465 for the base-12 cloud
  tower at the same order, so the natural Nottingham tower is far ahead
  in absolute class number. The density staying between `0.36` and
  `0.45` over the computed range favors a positive limit over decay to
  zero, but the split counts oscillate and the asymptotics remain open.
  Both readings are subexponential. The caveat is that
  Jaikin-Zapirain's `r_n` is the maximum over all quotients of index
  `n`, and the level quotients are a subsequence, so the pro-p question
  is not settled by this alone. A `T=20` run would take about nine
  hours with the current p=3 code and is postponed. The `p=2` tower is
  a cheaper probe, extended to exponent 29. Its densities fall from
  `0.4418` at exponent 20 to `0.3808` at 28 and `0.3677` at 29, close
  to the p=3 value `0.3569`.
- `searches/lamplighter/`: the exact class number formula for the
  wreath products `C_p wr C_{p^n}`. The formula gives
  `k(L_n) = sum phi(p^r) N_p(p^(n-r))`, reproduces the computed values
  `13, 56, 4192`, and predicts `134224064` at level 5. The density tends to
  one, so permutation-module designs have maximal class growth.
- `searches/maximal_class/`: maximal class towers for `p = 3, 5, 7`, the
  exact formula `k(G_n) = 3^(n-2) + 8` for the `p = 3` main line, the
  abundance-zero chains and Poland's theorem, affine unitriangular
  extensions, and congruence subgroups of `SL_2` and `SL_3`. All tested
  towers have exponential class growth.
- `searches/coclass2/`: coclass-two groups at orders `3^5` to `3^7` and
  `5^5` to `5^6`, with their derived lengths and class numbers. The
  non-metabelian low-class-number branches are terminal, and the
  surviving mainline settles at positive density. Shalev's coclass bound
  and the metabelian cube-root bound together rule out this finite
  coclass route to subexponential growth.
- `searches/restricted_nottingham/`: the Nottingham subgroups with
  degrees `1 mod k`, a structurally new infinite coclass family. The
  `k = 2` class numbers match the full Nottingham class numbers at the
  same orders, so the family does not improve the growth. The C
  enumerator and the corrected data table are included.
- `searches/vector_nottingham/`: the Nottingham group over `F_q` with a
  field-arithmetic C enumerator. The densities are about `0.7` for
  `q = 9` and `0.8` for `q = 27`, higher than the prime-field
  Nottingham values. The larger kernel defeats the larger unit orbit.
- `searches/ggs/`: the GGS scan data and the Gupta-Sidki level-4 test.
  The standard Gupta-Sidki type has `eta3 = 0.321` at order `3^9` and
  level-4 order `3^23`. The FR package group is a different
  normalization, with level-4 class number `18091` and `eta4 = 0.434`.
- `searches/augmentation_affine/`: affine groups `(I/I^k) x Q` built
  from the augmentation filtration of the group ring. The Heisenberg
  case has module dimension 6, order `3^8`, class number 417, and
  density `0.685`. The group-ring conjugation action is too large.
- `searches/cloud_selection/`: the exact central `C_p` lift calculus
  `k(E) = k(Q) + (p-1)(1+|S|)`, the parametrized cloud, the Fisher mass
  identity `1-BC =` the element mass of the splitting set, the linear
  cocycle scan, and a custom tower from the Gupta-Sidki level-2
  quotient. It also contains the option A capacity construction: a scan
  of all groups of order `3^4` to `3^6` for the landscape of `k` against
  `D = dim H^2(Q,F_3)`, a C scanner for high-dimensional cohomology, and
  capacity-guided towers. The best tower starts at `SmallGroup(81,12)`
  with `k=33`, `D=7`, rank 3, and reaches density `0.388` at order
  `3^17`, against `0.453` for the Gupta-Sidki path. Its asymptotic
  growth exponent is `0.30`, the slowest of all computed towers, and at
  order `3^6` it reaches `k=41`, the absolute minimum class number
  among all 504 groups of that order. The `r`-window minimum growth
  rises with the window length, so the exponential is robust and
  quantified, not borderline subexponential. Maximising child
  `H^2` alone is less reliable than the Fisher tie-break. A two-level
  lookahead that minimizes the next-level splitting set lowers the
  class numbers at `s=10,11,12` to `297, 523, 577`, against
  `313, 603, 657` for the Fisher path, before a sampling-limited jump
  at `s=13`. A beam of three group paths ties Fisher through `s=7`,
  wins at `s=8` to `11`, and loses at `s=13` to `16`, so the split
  delay is bounded by about four levels. The greedy Fisher tower
  remains the best long-run tower. Two exhaustive forced-jump probes
  show that all optimal children at the base have next-level splitting
  2 and all optimal children at the order-729 group have 26, so the
  jump is a property of the group geometry. The full trade-off map at
  that level has `(S0,S1) = (0,26), (8,18), (40,2)`, so the two-level
  sum is at least 26. The split can be moved between levels but not
  reduced, which is a two-level conservation law. The lift is an exact
  Wasserstein transport, with the class increment equal to the
  transport cost, and the two-level conservation extends to three
  budgets: total W1 56, moved mass 0.551440 and centralizer load 11178.
  At the critical group every class-optimal two-step lift lands on the
  same final cloud. The
  2186 candidates at the critical group collapse to four
  non-isomorphic child clouds, and the number of distinct clouds among
  the minimum-split ties stays at 1 or 2 along all computed paths, so
  the tower admits a finite-state cloud automaton description. The
  first transition tables of the automaton are recorded, and an
  exhaustive two-level scan of all order-81 groups finds exactly two
  minimum ties, with the tied profiles sharing the endpoint and both
  budget sums in each case. The order-243 scan (59 groups, 21904
  cocycles) finds five minimum ties. The strong endpoint law holds at
  only one of them and the weak common-endpoint law at three, so
  endpoint sharing is not general. The class-budget identity is
  general. In the order-729 landscape the minimal-class sector reaches
  `k=49` at order 6561, against 97 for the best tower, but a tower from
  that base is overtaken by a forced split and reaches 4347 against
  1227 at order `3^15`. The optimal transports, the
  moment recursions and the four-state kernel geometry are documented
  in the directory README. Module lifts of
  dimension 2 and 3 are worse. The directory README includes a full
  reproduction guide with the scanner build, the validation scripts,
  the landscape, every tower and every probe. The 2026-12-09 extension
  replaces the GAP cocycle scan with the C kernel `scan_splitting2`
  (single pass, bit-identical, 3.7 times faster) and lifts the base-12
  tower past level 18, reaching level 19 with `k=6507` and level 20
  with `k=8721`. It introduces the constraint spectrum
  `d_C = rank(H^2(Q) -> F_p^{|C_Q(x)|})`. Classes with `d_C=0` are
  forced. The big base-12 split at level 18 is exactly the forced count
  1034 at level 17, and level 18 has 1252 forced classes. The
  Nottingham quotient of order 729 is `SmallGroup(729,34)`. Its 72
  minimal lifts split into type A (`D(E)=5`, no forced classes, next
  split 2, `k=49`) and type B (`D(E)=4`, 18 forced, next split 18,
  `k=81`). The spectrum-guided glue reproduces the recorded group-34
  path and reaches an all-forced level-12 group with spectrum
  `[272,0,0]`. The exact two-level rule over all minimal candidates
  reproduces the recorded choices at the base and level 7, and an exact
  rebuild of the base-12 tower reproduces 35, 41, 43, 97 with no
  improvement. The early towers were already exact two-level optimal.
  The level-11 exact test then closed the glue: all 54 minimal lifts
  over the order-177147 group give a 273-class child with 272 forced
  classes and next split 272, so the glue reaches 819 at `3^13` against
  339 for the natural tower. The true Nottingham quotients N6 to N12
  were then constructed independently as left regular substitution
  groups (`make_nott_perms.py`). Their natural splits (8, 26, 8, 26,
  16, 26, 32) are far from the true minimum splits (0, 2, 8, 2, 16, 2,
  8). Two exact central C_p deviations beat the natural tower at
  `3^13`: the true N11 minimal lift gives 225 and 243 at `3^12` and
  `3^13`, and the true N12 minimum split 8 gives 291, against 339. The
  data are in `searches/cloud_selection/true_quotients.csv`. The
  symbolic substitution model then reproduced the GAP class data
  exactly at orders 729 and 2187, and the N12 arrangement was exported
  for a continuous relaxation (L-BFGS-B with a smooth mod-p penalty) as
  the first classical optimization formulation of the split-count
  problem. The first N12 run found the exact minimum split 8 in 12 s. The N12 S=8 and S=32 minimal lifts are being swept in
  parallel shards, with best splits 50 and 26, both giving 393 at
  `3^14` against the natural 441. The C scan's 256-code sample
  diverges from the full GAP path at level 19, giving 6507 against the
  headline 4779.
- `benchmarks.csv`: wall time, CPU time, and peak RSS for the large
  calculations.
- `raw/`: raw GAP outputs. The level-6 spectrum took about 111 seconds and
  produced 61,216 conjugacy classes and 37 distinct centralizer sizes.

## Reproduce

From the package root:

```bash
gap -q -A results/grigorchuk/export_spectra.g
gap -q -A results/grigorchuk/export_orbitals.g
gap -q -A results/grigorchuk/export_section_profile.g
gap -q -A results/grigorchuk/export_barcodes.g
```

The section-profile script requires the kernel extension. Build it first
with `make`.

The scripts assume the package is installed in `~/.gap/pkg` or otherwise
visible to GAP.


## Atlas (self-similar invariant database)

`atlas/` is the invariant-first database of self-similar presentations:
the shard driver, the checkpointed level fingerprints, the 363-word
family sweep, the SQLite atlas with the exponential-growth prefilter,
the class-growth prediction layer and the five-site necessity layer,
and the separation certificates.  See `atlas/README.md`.

## Notes

The level-6 calculation is the first value beyond the earlier paper. It uses
conjugacy classes of the pc group, not element enumeration of the
`2^42` elements.

## Automata, C core, relative action

- `searches/cloud_selection/automata.py`, `automata_core.c` and
  `automata_c.py`: the self-similar automaton family, the exact level
  class evaluator, and the OpenMP C core with the order cap and the
  generator/section split. The engine reproduces the Grigorchuk spectrum
  exactly and matches the GAP binary two-state scan on all 252 values.
- `searches/cloud_selection/automaton_action.py`: growth-law fits, the
  tower-relative action rho, the gauge checks (state relabeling and
  alphabet conjugation), `long_window_certificate`, and the relaxed
  search with the elitist archive.
- `searches/cloud_selection/large_search.py`: the bitwise template
  cross-entropy for large-state machines, with `cert_window` and
  `budget` for long-window selection. It records the top archive
  proposals in the output JSON.
- `searches/cloud_selection/validate_proposals.py`: the validation
  gate for evolutionary proposals. It extends the top proposals with
  the fast GAP method and accepts one only with a better aligned
  relative rate, a passing certificate and a tail plateau of at most
  two levels.
- `searches/cloud_selection/tower_embedding.py`: the tower-guided
  embedding step. It enumerates the new column and selects the
  extension with the smallest next-level class increment. The 19
  nontrivial extensions all tie at increment 16, so the zero-fill is
  already tower-optimal.
- `searches/cloud_selection/tower_search.py`: the full tower-guided
  search, scoring every kept mutant at m=5 by k16 - k15 with a size
  band on the level-15 order. It finds no in-band improvement, and
  the raw unconstrained increment collapses to an abelian order-8
  machine.
- `searches/cloud_selection/ground_truth.py` and
  `ground_truth_m2.json.gz`, `ground_truth_m3.json.gz`: the exhaustive
  template ground truths, stored compressed.
- `searches/cloud_selection/large_search_m10_cloud.json`: the
  economical 1024-state candidate, k19 = 1552 with order 2^24 and a
  positive relative slope of +0.067 over levels 14 to 19.
- `searches/cloud_selection/gap_split_sweep.py`: the central-extension
  split test, `k(E) = k(Q) + (p-1)(1+|S|)`, validated at levels 10 to
  11 where k11 = 92 + 1 + 7. `cloud_split_pilot2.log` holds the
  five-class level-19 pilot, and the four-shard level-19 run failed on
  memory, leaving `split_l19_s0.log` to `split_l19_s3.log`.
- `searches/cloud_selection/gap_champion_fast.py`,
  `gap_seed_m3_activity.py` and `long_window_report.py`: the champion
  profile. The order-first, pc-group version gives the m=3 champion
  order 131072 and 608 classes at level 25, with a relative slope of
  -0.150 over 22 to 25. The ten-level objective is not a valid
  selection criterion because the growth is stepwise.
- `searches/cloud_selection/champion_m3.json` and
  `champion_structure.py`: the self-contained champion record and its
  automaton structure. The transitions are affine over F_2^3, the
  state permutation group has order 8 and the output is the linear
  form s_0 XOR s_1.
- `searches/cloud_selection/gap_champion_invariants.py` and
  `champion_invariants.log`: the level groups at 8 to 24 are
  metabelian with abelianization C_2 x C_8 or C_2 x C_16 of rank two,
  constant at order 32 from level 16 to 24. The derived subgroup
  exponent gains 2 every four levels.
- `searches/cloud_selection/gap_champion_module.py` and
  `champion_module.log`: the conjugation action of the abelianization
  on the derived subgroup has orbit sizes bounded by 16, with 52
  orbits at |A| = 512 and 148 at |A| = 2048. The orbit count grows
  like |A|^0.75 and the class number like |A|^0.6 to 0.8.
- `searches/cloud_selection/search_quick_m4.json` to
  `search_quick_m13.json` and `seed_m11_from_m10.json` to
  `seed_m13_from_m10.json`: the ten-level rungs and the zero-filled
  cross-size seeds. Zero fill is exact only when a[x][m-1] = 0.
- `searches/cloud_selection/scan_binary_d2_fast.csv` and
  `scan_binary_d3_fast.csv`: accelerated exact scans.
- `searches/cloud_selection/large_search_m6.json`: d=64 template
  search history and best parameter point.
- `searches/cloud_selection/template_ce_validation_m2.txt`: the m=2
  exhaustive ground truth and the cross-entropy comparison. The
  cross-entropy missed the exhaustive optimum at the original budget,
  and the entropy floor fixes it only with a larger budget.
- `searches/cloud_selection/scan_ternary_d2_partial.csv`: the preserved
  partial ternary scan. The GAP fallback chunking was the bottleneck,
  and the chunk size is now 8.
