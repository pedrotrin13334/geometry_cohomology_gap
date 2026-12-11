# Atlas v0: sharded invariant fingerprints of self-similar presentations

This directory is the first phase of the invariant atlas described in the
programme.  The atlas is not an enumeration of automata.  It stores a
curated set of presentations together with their level-wise invariant
fingerprints, and it is designed so that every level is written to disk as
soon as it is computed.

The information-expanded atlas, the three-axis theory, the Gibbs and Fisher
computations, and the associated scripts live in `information/`.

## Files

- `atlas_run.py`: the shard driver.  It generates one GAP script per
  presentation, runs them in a pool of eight processes, monitors the load
  average and available memory every ten seconds, and collects the shard
  tables into `atlas_v0.json`.
- `scripts/<name>.g`: the generated GAP script for each presentation.
  Regenerated on every run from `atlas_run.py`.
- `shards/<name>.tsv`: the checkpoint table of one presentation.  One line
  is appended per completed level, so a timeout or crash loses only the
  level that was running.
- `shards/<name>.log`: the GAP output of the shard.
- `atlas_v0.json`: the collected atlas with the per-presentation level
  records and the certificate block.
- `atlas_summary.tsv`: the flat summary table, one row per
  presentation-level.
- `monitor.log`: the load-average and memory trace of the run.
- `status.json`: the exit status and wall time of every shard.
- `family_sweep.py`: the hour sweep of all 363 words over `{1,2,3}` of
  length 1 to 5, levels 1 to 5, with the same shard protocol and a
  3600-second deadline.
- `shards_family/`, `family_sweep.json`, `monitor_family.log`: its
  checkpoints, collected records and monitor trace.
- `site_pass.py`: computes the orbital rank and the Gibbs barcode at
  every collected level for a chosen source.
- `shards_sites/`, `sites_v0.tsv`, `sites_family.tsv`,
  `sites_automata3.tsv`, `sites_automata2t.tsv`, `sites_towers.tsv`,
  `monitor_sites.log`: the site-pass checkpoints, merged tables and
  monitor trace.
- `automata3_sweep.py`: the exhaustive 3-state binary universe, 5832
  automata at levels 1 to 4, with batch checkpoints and a fingerprint
  collector.
- `shards_a3/`, `automata3_sweep.json`, `monitor_a3.log`: its batch
  tables, collected fingerprints and monitor trace.
- `automata_scan.py`: the generalized exhaustive scan for any
  `n`-state, `d`-letter Mealy universe, with the count
  `(d! n^d)^n`.
- `shards_scan/`, `scripts_scan/`, `automata2t_sweep.json`,
  `monitor_scan_a2t.log`: the 2-state ternary run.
- `automata_scan_c.py`: the C-core fast path for large universes, with
  a configurable screen horizon (levels 1-3 by default) and the
  follow-up level for the shortlist.
- `shards_scan_c/`, `automata4b_sweep.json`,
  `monitor_scan_c_a4b.log`: the four-state binary C scan.
- `automata_3_3_sweep.json`, `monitor_scan_c_a3t.log`: the 4,251,528
  three-state ternary screen, levels 1-2 for all and level 3 for the
  shortlist.
- `enrich_a3t.py`: the GAP enrichment of the 43 three-state ternary
  fingerprints with the full level data and the orbital and Gibbs
  sites.
- `automata_3_3_enriched.json`, `sites_automata3t.tsv`,
  `shards_enrich_a3t*/`: its enriched table, site rows and
  checkpoints.
- `enrich_a4b.py`: the GAP enrichment of the 25 four-state
  fingerprints with the full level data and the orbital and Gibbs
  sites.
- `automata4b_enriched.json`, `sites_automata4b.tsv`,
  `shards_enrich_a4b*/`: its enriched table, site rows and
  checkpoints.
- `classpoor_census.py`: the finite-group class-poor census up to order
  255, with the class exponent `log k / log |G|` for every group.
- `classpoor_census.json`, `classpoor_census.tsv`, `shards_census/`,
  `monitor_census.log`: its collected table, records and checkpoints.
- `classpoor_towers.py`: the iterated wreath-product tower scan over
  the transitive groups of degree 2 to 8.
- `classpoor_towers.json`, `shards_towers/`, `monitor_towers.log`: its
  towers, exponents and checkpoints.
- `wreath_profiles.g`: the Burnside centralizer profile of a top
  group, reused for every class-poor base, with the exact class
  number of `A wr B`.
- `wreath_profiles.tsv`, `wreath_analyze.py`, `wreath_class.json`: the
  profiles, the analysis and the exact class numbers of the level-2
  and level-3 wreath families.
- `wreath_rank.py`, `wreath_rank.json`: the growing-rank formula
  `k(A wr S_n) = p_c(n)`, the coloured partition numbers and the
  alpha curves up to `n = 200`.
- `a5_tower.g`, `a5_tower_profile.tsv`, `a5_tower_results.tsv`,
  `a5_tower_analyze.py`, `a5_tower.json`: the weighted
  centralizer-class profile of `A5 wr A5`, the level-3 class number of
  the A5-iterated tower and the mixed simple-base products.
- `a6_tower_parallel.py`, `a6_parallel/`: the 8-worker A6 tower
  profile.  The class representatives are cached in
  `a6_parallel/classes.tsv`, each worker shard is cached as
  `a6_parallel/profile_<w>.tsv`, and the merged profile is
  `a6_parallel/a6_profile.tsv`.  A rerun skips every shard whose
  `PROFDONE` count is complete, so the expensive scan is never redone
  from scratch.
- `a6_classgen.py`, `a6_base_formula.py`, `structural_base_formula.py`,
  `structural_general_formula.py`, `a6_hybrid_parallel.py`,
  `a6_final_combine.py`, `a6_formula_full.json`,
  `a6_formula_full.tsv`, `run_a6_tower.sh`: the reproducible A6
  structural pipeline.  The general sigma-orbit formula computes all
  2,744 classes; the base formula and the parallel hybrid profile are
  independent cross-checks.  A rerun through `run_a6_tower.sh` reuses
  the class representatives and every cached shard.
- `a7_lib.py`, `a7_classgen.py`, `structural_general_formula_a7.py`,
  `a7_parallel/a7_classes.tsv`, `a7_formula_full.json`,
  `a7_formula_full.tsv`, `run_a7_tower.sh`: the A7 tower profile.  The
  22,095 class representatives are generated by decoration-orbit
  enumeration and cached; the general formula evaluates all classes
  with a `cB = 1` normalization check.
- `a7_level4.py`, `a7_level4.json`, `run_a7_level4.sh`: the A7 level-4
  class number by the double-wreath reduction, with `S = k(A7 wr A7)`
  = 22,095 and the exact 186-digit result at order `2520^400`.
- `wreath_group.py`, `level4_row.py`, `level4_row.json`,
  `a4_g2_classes.tsv`, `a5_g2_classes.tsv`, `run_level4_row.sh`: the
  full level-4 row for A4, A5, A6 and A7, with level-3 and `S`
  validations for every base.
- `growing_rank_census.py`, `growing_rank_census.json`,
  `growing_rank_census.tsv`, `run_growing_rank_census.sh`: the
  composition-factor census of the 529 level groups of the 144
  representatives of the four small universes, levels 1 to 4, order
  cap `1e16`.
- `aleshin/aleshin_levels.g`, `aleshin/aleshin_levels.json`,
  `aleshin/aleshin_levels.tsv`, `aleshin/run_aleshin_levels.sh`: the
  level-group test of the 3-state binary Aleshin automaton, levels 1
  to 8, all 2-groups.
- `fixed_alphabet_barrier.md`: the composition-factor theorem that
  bounds the alternating degree of a level group by the alphabet size,
  the growing-root construction that escapes it, and the open problem.
- `growing_root_family.py`, `growing_root_family.json`,
  `growing_root_family.tsv`, `growing_root_validation.py`,
  `growing_root_validation.json`, `growing_root_validation.tsv`: the
  level degrees `m_d = k_{d-1}`, with exact levels 1 to 4, the
  saddle-point asymptotics and the exact level-2 validation.
- `growing_root_automata.g`, `growing_root_automata_analyze.py`,
  `growing_root_automata.json`, `growing_root_automata.tsv`,
  `run_growing_root.sh`: the level-2 and level-3 automata
  verification.
- `growing_alternating_base.md`, `growing_alternating_base.g`,
  `growing_alternating_base_level3.g`,
  `growing_alternating_base_g3_trials.g`,
  `run_growing_alternating_base.sh`: the growing-alternating-base
  family, its two-generator recursion and the generation tests.
- `infinite_group_growth.py`, `infinite_group_growth.json`,
  `infinite_group_growth.tsv`, `run_infinite_group_growth.sh`: the
  inverse-limit orbit growth of the same family, showing exponential
  word growth.
- `grigorchuk_infinite_growth.md`: the infinite-group subexponential
  conjugacy growth theorem for the standard Grigorchuk group, its
  level-quotient cube-root contrast, and the five-site records.
- `hybrid_both.md`, `hybrid_orbit_growth.py`,
  `hybrid_orbit_growth.json`, `hybrid_orbit_growth.tsv`: the
  Grigorchuk-alternating hybrid, its polynomial orbit growth, and the
  lamplighter obstruction.
- `diagonal_tied_growth.py`, `diagonal_tied_growth.json`,
  `diagonal_tied_growth.tsv`: the diagonal tying, with polynomial
  orbit growth and quotient exponent tending to zero.
- `diagonal_product.md`, `diagonal_product_words.py`,
  `diagonal_product_words.json`, `diagonal_product_words.tsv`,
  `diagonal_product_law.py`, `diagonal_product_law.json`,
  `diagonal_product_law.tsv`, `diagonal_product_chain.g`: the diagonal
  product group, its word search, the law
  `(x^-1 y x y^-1)^2 = 1`, the `A_4`/`A_5` chain, and the open growth
  bound.
- `alternating_top.md`, `alternating_top_check.g`: the alternating-top
  family, perfect at every level, with the finite lamplighter
  `C_2 wr C_5` witness in `A_5 wr A_6`.
- `imprimitive_barrier.md`, `imprimitive_stall.py`,
  `imprimitive_stall.json`, `imprimitive_stall.tsv`,
  `imprimitive_generation_check.g`, `imprimitive_diagonal_check.g`:
  the block-diagonal imprimitive fallback and its exact class-number
  stall, and the block-preserving generator search that reaches the
  full alternating group from random block systems at degree 24 and
  above.
- `imprimitive_diagonal_product.md`, `imprimitive_diagonal_product.py`,
  `imprimitive_diagonal_product_check.g`,
  `imprimitive_diagonal_generators.json`,
  `imprimitive_diagonal_words.json`, `imprimitive_diagonal_words.tsv`,
  `imprimitive_diagonal_lamplighter.py`,
  `imprimitive_diagonal_ball.py`, `imprimitive_diagonal_ball.json`,
  `imprimitive_diagonal_ball.tsv`,
  `imprimitive_diagonal_ball50.json`,
  `imprimitive_diagonal_ball50.tsv`: the imprimitive diagonal product,
  the full alternating factors, the shift word `(xy)^4 x`, the
  short-base lamplighter search, and the direct ball bound to length
  50.
- `fiber_product_family.md`, `fiber_product_check.g`,
  `fiber_product_orbit.py`, `fiber_product_orbit.json`,
  `fiber_product_orbit.tsv`, `fiber_product_ball.py`,
  `fiber_product_ball.json`, `fiber_product_ball.tsv`: the
  `A_5`-fibered growing-alternating-base family, with bounded
  lamplighter, decreasing class bound, the two-generation check at
  level 3, the orbit growth to six stages, and the direct ball bound
  to length 40.
- `contracting_top_family.md`, `contracting_top_class.py`,
  `contracting_top_orbit.py`, `contracting_top_ball.py`,
  `contracting_split_ball.py`: the contracting alternating-top family,
  the class exponent for linear and fast degrees, the orbit growth
  with large degrees, and the direct word balls against `C_3 * Z` and
  `F_2`.
- `grigorchuk_fiber_family.md`, `grigorchuk_fiber_class.py`,
  `grigorchuk_fiber_recursive_class.py`, `grigorchuk_fiber_check.g`,
  `grigorchuk_fiber_ball.py`, `grigorchuk_tower_orbit.py`,
  `grigorchuk_contraction_test.py`, `grigorchuk_contraction_test3.py`,
  `grigorchuk_sections_to_gap.py`, `grigorchuk_level3_sections.g`,
  `grigorchuk_six_to_gap.py`, `grigorchuk_six_level3.g`,
  `grigorchuk_kernel_generator_to_gap.py`,
  `grigorchuk_kernel_level3.g`: the Grigorchuk-fibered alternating
  family, the non-nested pure-Gamma sequence, the corrected recursive
  class exponent, the level-2 two-generation check and word ball, the
  recursive fibered tree orbit to six stages, the level-2 and level-3
  contraction and ball tests, the GAP generation correction that shows
  the four fixed generators miss the new `A_5^2` kernel, the
  six-generator check that the extra sequences do not break the graph,
  and the kernel-generator check that repairs the generation.
- `kernel_generator_tower.md`: the five-generator finite generation of
  the full fibered tower, the level-3 GAP orders and class numbers, the
  class exponent trade-off, and the open infinite-growth step.
- `conjugacy_growth_route.md`, `grigorchuk_five_ball_classes.py`: the
  conjugacy depth route, the Osin quotient construction, and the
  five-generator level-3 ball and cycle-type census.
- `bishop_schesler_tower.md`, `bishop_schesler_class.py`: the
  Bishop-Schesler wreath tower, the decaying class exponent with a
  fixed top degree, the absolute class number growth, and the H-norm
  contraction obstacle.
- `infinite_side_theorem.md`: the H-norm argument for subexponential
  conjugacy growth and its base-case obstruction.  The bound is not
  proved.  The normal-series bound giving class-poor level groups is
  separate.
- `formal_conjugacy_growth_proof.md`: the formal proof attempt, the
  failure of the H-conjugacy lemma at the base case, and the correction.
- `bishop_g1_case.md`, `bishop_g1_ball_classes.py`, `.json`, `.tsv`,
  `bishop_g1_level3_ball_classes.py`, `.json`, `.tsv`: the finite-base
  `G=1` case, its exponential word growth, and the level-2 and level-3
  ball and cycle-type censuses.  The level-3 type count grows steeply,
  a negative diagnostic for the finite-base candidate.
- `alt_block_growth.md`, `alt_block_growth.py`, `.json`, `.tsv`: the
  local alternating block ball growth, the exponential ratios, the
  linear diameters, and the correction of the quadratic fit.  The fiber
  tower has exponential word growth.
- `construction_inventory.md`: the inventory of constructions since
  2026-12-10, what is proved, what was killed, and what each is
  meaningful for.
- `pingpong_status.md`, `pingpong_sections.py`, `.json`, `.tsv`,
  `pingpong_pair.py`, `.json`, `.tsv`: the free-subgroup question for
  the Bishop-Schesler group, the symbolic multi-spine search, the pair
  search, and the open boundary test.
- `free_subgroup_theorem.md`: the Neumann-Segal subgroup inside the
  Bishop-Schesler group and the free subgroup on two generators.  This
  gives exponential word growth.  The subexponential conjugacy growth
  side is not proved.
- `fiber_product_generation_barrier.md`: the graph lemma and the
  theoretical proof that a graph subgroup of a fiber product misses the
  new base kernel, together with the kernel-generator repair.
- `simple_wreath_census.py`, `profiles_census/`,
  `simple_wreath_census.json`: the 18-top, 180-pair census of
  class-poor simple-group wreath products.
- `atlas_db.py`: the SQLite build with the growth prefilter, the
  class-growth prediction and the five-site necessity layer.
- `atlas.sqlite`: the database built from the collected JSON files.

## Schema of `atlas_v0.json`

```
{
  "generated": ISO timestamp,
  "nmax": highest level requested,
  "class_cap": order cap for the class computation,
  "presentations": {
    "<name>": [
      {"n": level, "order": |G_n|, "classes": k(G_n),
       "abelian": "invariants as comma list",
       "derived2": |(G_n)''|, "center": |Z(G_n)|,
       "spectrum": "centralizer:classCount;...",
       "seconds": wall time, "status": "OK" | "ORDERCAP"}
    ]
  },
  "certificates": {
    "grig012_level4_classes": 61,
    "grig01_level4_classes": 73,
    "grig001_level4_classes": 73,
    "grig002_level4_classes": 73,
    "grig001_equals_grig002": true,
    "paper_expectation": {...}
  }
}
```

The spectrum string is the centralizer spectrum of the package function
`CentralizerSpectrum`: each `c:m` means `m` classes with centralizer size
`c`.  The abelian invariants are the elementary divisors of `G_n/G_n'`.
The second derived subgroup order is the metabelianity test: `1` means the
level group is metabelian.

## The presentations of the first hour

| name | construction | role |
|---|---|---|
| grig012 | `GrigorchukGroups([1,2,3])` | standard Grigorchuk, the reference |
| grig0 | `GrigorchukGroups([1])` | infinite dihedral member of the family |
| grig01 | `GrigorchukGroups([1,2])` | the level-4 strict-gain partner |
| grig001 | `GrigorchukGroups([1,1,2])` | the duplication control |
| grig002 | `GrigorchukGroups([1,1,3])` | equal to grig001 |
| basilica | `BasilicaGroup` | binary non-metabelian contrast |
| hanoi3 | `HanoiGroup(3)` | ternary level-transitive contrast |
| gs3 | `GuptaSidkiGroups(3)` | ternary branch group |
| fg | `FabrykowskiGuptaGroups(3)` | second ternary branch group |
| champ_m3 | `champion_m3.json` | metabelian control, 8 states |
| champ_m4 | `champion_m4.json` | metabelian control, 16 states |

The five Grigorchuk presentations are the validation set: the paper gives
level-4 class counts 61, 73, 73 for the standard, `(01)^∞` and
`(001)^∞ = (002)^∞`.  The atlas must reproduce these numbers and must
merge `grig001` and `grig002` at every computed level.

## The shard protocol and failure handling

Each shard is one GAP process.  For every level it builds the level
quotient (`SelfSimilarLevelQuotient` for FR groups, `ActivityPerm` plus
`IsomorphismPcGroup` for the champion tables), computes the order, and if
the order is at most the class cap computes the class number, the
abelianization, the second derived subgroup, the center and the spectrum.
The line is appended immediately.  If the order exceeds the cap the line
records `ORDERCAP` and the shard moves on.  The driver runs at most eight
shards at once, so the machine is not overloaded, and the monitor log
records the load average and available memory throughout.

## Running

```
cd results/atlas
python3 -u atlas_run.py [nmax] [class_cap] [workers]
python3 -u family_sweep.py [seconds] [workers] [nmax]
python3 -u site_pass.py v0|family|automata3|automata2t|towers [workers]
python3 -u automata3_sweep.py [seconds] [workers] [nmax] [cap]
python3 -u automata_scan.py [seconds] [workers] [nmax] [cap] \
    [states] [alphabet] [batch]
python3 -u automata_scan_c.py [seconds] [threads] [nmax] [cap] \
    [states] [alphabet] [batch] [class_cap] [screen_rate] \
    [screen_levels]
python3 -u enrich_a4b.py [workers] [nmax] [cap]
python3 -u enrich_a3t.py [workers] [nmax] [cap]
python3 -u classpoor_census.py [seconds] [workers] [max_order]
python3 -u classpoor_towers.py [seconds] [workers] [nmax] [cap]
gap -q -b wreath_profiles.g
python3 -u wreath_analyze.py
python3 -u wreath_rank.py [nmax]
python3 atlas_db.py atlas_v0.json family_sweep.json \
    automata3_sweep.json classpoor_towers.json automata2t_sweep.json \
    automata4b_enriched.json automata_3_3_enriched.json
```

The three-state ternary screen is
`python3 -u automata_scan_c.py 3600 8 3 1000000 3 3 20000 1000000 0.8 2`,
which sets the screen to levels 1 and 2 and the follow-up to level 3.
The wreath profile scan is `gap -q -b wreath_profiles.g` followed by
`python3 -u wreath_analyze.py`, and the growing-rank computation is
`python3 -u wreath_rank.py 200`.

The defaults of `atlas_run.py` are `nmax = 6`, `class_cap = 1000000`,
`workers = 8`.  The driver removes the old shard TSVs at the start, so
a rerun is clean.  The first-hour run is
`python3 -u atlas_run.py 6 1000000 8`.  The database reflects exactly
the JSON sources passed to `atlas_db.py`, so rerunning with only one
source rebuilds a smaller atlas.  The site pass reads the level horizon
from the matching JSON, so it must run after the sweep it extends.

## Known limitations of the first hour

The run covers levels 1 to 6 and stops the class computation above one
million elements.  The level-4/5 class counts of the branch groups and the
ternary groups can be expensive, and a shard that exceeds its 900 second
timeout keeps only its checkpointed levels.  The orbital rank and the
Gibbs barcode are now computed by `site_pass.py`, while the exact cloud
kernel and the non-abelian extension profile are still the next layer.
The family sweep covers words up to length five, so the atlas does not
yet contain the tied-growth pairs that the finer sites are meant to
resolve.


## First-run observations

The smoke test at two levels ran all eleven shards in ten seconds and
confirmed the (001) = (002) identity at the computed levels.  The
six-level first-hour run then produced, for the standard Grigorchuk
group, level 4 with order 4096 and exactly 61 classes, matching the
paper's certificate, with the spectrum
`16:1792;32:768;64:768;128:608;256:112;512:32;1024:12;2048:2;4096:2`.
Levels 5 and 6 exceed the one-million class cap (orders 2^22 and 2^42)
and are recorded as `ORDERCAP`.  Hanoi level 2 gives order 648, 14
classes and a second derived subgroup of order 108.  Gupta-Sidki level
3 gives order 2187, 59 classes and a second derived subgroup of order
3.  Fabrykowski-Gupta level 5 has order about 1.33e39 and is recorded
as `ORDERCAP`.  The (001) = (002) identity holds at every computed
level.

Two fixes came out of the first run.  GAP's `Print` wraps very long
integers across lines, which corrupted the TSV rows for the huge
orders; every numeric field is now written through `String(...)`, so a
row stays on one line.  The shard time column is GAP `Runtime` in
milliseconds; the collector converts it to seconds in `atlas_v0.json`.
The first-hour process was launched with the pre-fix scripts, so its
`ORDERCAP` rows with huge orders may be split; the rerun with the
fixed writer is the clean version, and a targeted class cap will let
the Grigorchuk level 5 (order 2^22, the paper's 619 classes) compute.

## SQLite atlas and the exponential-growth prefilter

`atlas_db.py` builds `atlas.sqlite` from the collected JSON files.  The
schema has six main layers: `presentation` (the recipe), `level`
(order, classes, abelianization, derived data, center, spectrum,
status), `growth` (the derived features and the prefilter flags),
`prediction` (the class-growth rate forecast), `site_level` (the five
site payloads per level) and `site_summary` (the per-site comparison
signature).  The derived layers are the packed separation table `pair`,
`site_necessity`, `site_value` and `site_level`, and the relation layer
`presentation_class` and `relation`.  Every site row is tagged `group`
or `presentation`.  The order is stored three ways, `order_text`,
`order_bits` and the prime exponent, so a 2-group of order 2^42 costs
two small integers.  The abelian invariants and the centralizer
spectrum are stored as canonical strings, and the derived order is
`order / abelian_order`.

### Storage and compression

The first 536-presentation build was 45 MB, and 42 MB of it was the
long-format `pair_site` table: one row per pair and site, with the site
name and the status text repeated.  The `pair` table now stores one row
per unordered pair with five status codes (0 agrees, 1 separates, 2
undecidable) and five level counts.  Pair storage fell from 42 MB to
6.4 MB.  The `site_level` table now stores a reference into
`site_value`, which holds the 1353 unique `(site, signature, payload)`
triples instead of 11760 repeated rows; `site_level` plus `site_value`
is 2.2 MB against 2.9 MB.  The 561-presentation build was 9.7
MB, a 4.6x reduction, and built in about 4.5 seconds including the
construction relations and VACUUM.  The current 604-presentation
build with the ternary source is 11.7 MB and builds in 2.3 seconds.  The
views `v_site_separation` and `v_pair_summary` unpack the packed pair
table, so the query interface is unchanged.  The remaining large
objects are the pair table (6.4 MB) and the site value/level pair (2.2
MB).  Packing the five statuses and level counts into bitfields could
halve the pair table, and normalizing the `site_summary` signatures
would save about 0.5 MB, but these are small compared with the first
4.7x.

The `growth` row stores `order_rate`, `class_rate`, `class_rate_prev`,
`abelian_rate`, `alpha = log k / log |G'|`, `alpha_g = log k /
log |G|`, `alpha_trend`, `abelian_rank` (the number of invariant
factors of the last abelianization), the orbit ratio `k |A|^2 / |G|`,
the metabelian and finite flags, and the prefilter decision.  Across
the 426 presentations with a level exponent, the smallest `alpha_g` at
depth at least two is 0.351 (the A4 tower), and only the finite class
has an order rate at most 0.02.  The correlation of `alpha_g` with the
order rate is -0.67 and with the abelian rank is -0.57, so faster order
growth and a larger abelianization both lower the exponent without
producing a slow-order-growth group with growing classes.  The three
exclusion rules are:

- `finite`: the order and the class number are constant in the last
  two levels.
- `orbit_bound`: the presentation is metabelian, the derived subgroup
  grows at a rate above 0.02, and the abelianization does not keep
  pace.  The metabelian orbit bound `k >= |G'|/|A|` then forces
  exponential class growth.  This is a hard rule.
- `heuristic_rate`: the local class rate exceeds 0.02 and is not
  decaying relative to the previous window.  This is a heuristic.

The survivors are the rows with `may_be_subexponential = 1`, exposed
by the view `v_candidates`.  The prefilter queries are:

```sql
SELECT name, family, class_rate, alpha, orbit_ratio
FROM v_growth WHERE may_be_subexponential = 1
ORDER BY class_rate;

SELECT name, excluded_reason FROM v_excluded;

SELECT name, orbit_ratio, alpha FROM v_growth
WHERE metabelian = 0 ORDER BY orbit_ratio;
```

The first-hour v0 build has eleven presentations and no candidates.
The two champions and the infinite dihedral presentation are excluded
by the orbit bound, and the branch groups (Grigorchuk, Basilica, Hanoi,
Gupta-Sidki, Fabrykowski-Gupta) by the class rate.  The collected
family sweep adds 363 presentations and the full 374-presentation
build still has no candidates: 24 presentations are excluded by the
orbit bound (the metabelian family class, `grig0` and the two
champions) and 350 by the class rate.  The 13 family classes are all
exponential at levels 1 to 5, so the candidate view remains the
search-space output and the family sweep produces no subexponential
candidate.

## Predicted exponential class-growth rates

The `prediction` table stores one row per presentation.  The fitted
class-growth rate is the slope of `log k` against the level over the
last `min(5, levels)` OK levels.  Two models compete on that window:

- `level_linear`: `log k = a + b n`, with rate `b` per level.
- `order_power`: `log k = a + alpha log |G'|`, with rate
  `alpha * derived_rate`, where `derived_rate` is the slope of
  `log |G'|` against the level.  This is the power-law model in the
  derived subgroup, the finite-level form of the paper's `alpha`.

The model with the higher `R2` on the window supplies `rate_pred`.
The quadratic next-step forecast is kept in `rate_quad` as a trend
diagnostic, not as the headline.  The columns are:

- `rate_obs`: the prefilter's local class rate on the four-level
  window.
- `rate_lin`, `rate_power`, `alpha_hat`, `rate_quad`: the competing
  estimates.
- `rate_pred`: the selected rate per level, clipped to
  `[0, order_rate]` because `k <= |G|`.
- `rate_lo`, `rate_hi`: twice the standard error of the selected
  slope.
- `lambda_pred = exp(rate_pred)` and
  `doubling_levels = log 2 / rate_pred`: the factor and the number of
  tree levels per doubling of the class number.
- `k_last`, `k_pred`: the last class number and the one-level
  forecast.
- `trend`: `accelerating`, `stable`, `decaying`, `too_short` or
  `unknown`, from the curvature of the quadratic fit.
- `rate_derived`, `slack_rate`: the derived growth rate and the rate
  of the orbit-bound slack `log(k |A| / |G'|)`.
- `rate_floor_meta`: for metabelian groups, the orbit-bound floor
  `derived_rate - abelian_rate`, because `k >= |G'|/|A|`.
- `rate_eventual`: the larger of `rate_pred` and the floor, with
  `floor_binds = 1` when the theory exceeds the fit.
- `confidence`: the selected `R2`, penalized by the disagreement
  between the two models and scaled by the window length.

Examples:

```sql
SELECT name, rate_pred, lambda_pred, doubling_levels, trend, confidence
FROM v_predictions ORDER BY rate_pred DESC;

SELECT name, class_rate, rate_pred, rate_eventual, floor_binds
FROM v_growth_full ORDER BY rate_pred DESC;

SELECT name, rate_pred, rate_eventual, rate_floor_meta, floor_binds
FROM v_candidates_rates ORDER BY rate_pred DESC;

SELECT name, k_last, k_pred, rate_lo, rate_hi
FROM v_predictions WHERE model = 'order_power';
```

## Querying the groups where the five sites are necessary

`site_pass.py` fills the orbital and Gibbs payloads; the three cheap
sites are built directly from the level table.  The comparison
signatures per level are:

| site | signature | scope |
|---|---|---|
| `level_growth` | order, class number | group |
| `cloud` | centralizer spectrum | group |
| `extension` | abelian invariants, `|G''|`, `|Z(G)|` | group |
| `orbital` | orbital rank of the level action | group |
| `gibbs` | bar count, sorted barcode births, total persistence, entropy | presentation |

The orbital signature uses only the rank.  The colored Betti numbers
are stored in the site payload but not compared, because their colors
depend on the chosen generating tuple, like the barcode.  The Gibbs
signature is presentation-level for the same reason.

A site is **necessary** for a presentation `A` when another
presentation `B` exists such that the site separates `A` from `B` on
their common levels and every other site agrees.  A witness is
**full** when all five sites are populated for both presentations.  It
is **provisional** when some site is unpopulated, because a missing
site might also separate the pair.  Only a full witness of a
group-level site certifies non-isomorphism.  Comparisons are made only
between presentations over the same tree degree (`presentation.degree`).
The orbital rank is an invariant of the action on the level points, so
a binary and a ternary presentation at the same level index are not
comparable.  Cross-degree pairs are marked undecidable and never
produce witnesses.

The views are:

- `v_site_summary`: site, kind, populated, fires, level count.
- `v_site_witness`: `witnesses_full`, `witnesses_provisional`, and one
  `example_a`/`example_b` pair per presentation and site.
- `v_group_sites`: the number of populated, firing, necessary and
  provisionally necessary sites for each group.
- `v_all_sites_necessary`: groups with all five sites necessary.
- `v_all_group_sites_necessary`: groups with the four group-level
  sites necessary.  This is the non-isomorphism version.
- `v_all_sites_provisionally_necessary`, `v_all_sites_populated`,
  `v_all_sites_firing`: the coverage versions.
- `v_group_five_site`: per group, the number of presentations that it
  meets in a pair where all five sites separate.
- `v_site_separation`: the pairwise separation matrix.
- `v_pair_summary`: the number of separating, agreeing and undecidable
  sites for each pair.

The queries are:

```sql
SELECT name, site, witnesses_full, example_a, example_b
FROM v_site_witness WHERE witnesses_full > 0;

SELECT * FROM v_all_sites_necessary;

SELECT * FROM v_all_group_sites_necessary;

SELECT * FROM v_all_sites_firing;

SELECT name, populated_sites, firing_sites, necessary_sites
FROM v_group_sites ORDER BY necessary_sites DESC;

SELECT name_a, name_b, site FROM v_site_separation
WHERE status = 'separates';

SELECT * FROM v_pair_summary WHERE separating_sites = 1;

SELECT * FROM v_pair_summary WHERE separating_sites = 0
AND undecidable_sites = 0;
```

The last two queries are the search interface.  A pair with exactly
one separating site names the site that is doing the work, and a pair
with no separating site is an unresolved tie at the current level
horizon, the natural place to compute the next site or run a deeper
level.

## Relations between entries, gated to the plausible set

The relation layer stores typed maps between presentations:

- `presentation_class`: `site` classes are the connected components of
  the zero-separation graph, and `symmetry` classes are the components
  of the alias and letter-symmetry relations.
- `relation`: `alias` (same GAP construction, identity map),
  `letter_symmetry` (primitive-period reduction plus a letter
  permutation, with the permutation in the `map` field), and the kinds
  reserved for the next phases, `level_isomorphic`, `embedding`,
  `quotient` and `direct_product`.

The relation layer has two tiers.  The construction tier is populated
for all 604 presentations: 5 alias relations and 305 letter-symmetry
relations, with 242 site classes and 294 symmetry classes.  The
candidate tier is the search-relation gate, and it is empty because
there are no candidate entries.  The construction relations are the
concrete maps.  An alias is the identity on the same GAP construction.
A letter symmetry is the primitive-period reduction plus a letter
permutation, and the `map` field gives the permutation; the views emit
both directions, so a query on one group entry sees every relation
that touches it.  For example `grig_113` maps to `grig_112` by
`period 113; letters 1->1,2->3,3->2`, and the site class of `grig_113`
contains `grig001`, `grig002`, `grig_112`, `grig_221` and the rest of
the 32-presentation class.

The views are:

- `v_relations`: source, target, kind, scope, level, evidence, map.
- `v_group_relations`: one row per endpoint and relation, with
  `direction` `out` or `in`, so a query on a single group entry sees
  every relation that touches it.
- `v_group_classes`: the class assignment and representative for a
  group.
- `v_class_members`: the other members of the class of a group.
- `v_group_relation_counts`: relations per group and kind.

The per-entry queries are:

```sql
SELECT * FROM v_group_relations WHERE name = 'grig_112';

SELECT * FROM v_group_classes WHERE name = 'grig_112';

SELECT member FROM v_class_members
WHERE name = 'grig_112' AND kind = 'site';
```

The symmetry analysis of the 363 family words gives 58 classes under
period reduction and letter relabelling.  The five-site zero graph
merges those 58 classes into the 13 site classes, so the site classes
are coarser than the explicit construction symmetries.  The extra
merges are empirical, not proven isomorphisms, which is why the
`site` class is tagged separately from the `symmetry` class.

A site **fires** for a group when its content is non-degenerate: the
class growth changes at the last two levels, the last spectrum has at
least two centralizer sizes, some level kernel is non-abelian
(`|G''| > 1`), some orbital rank exceeds one, or some barcode has at
least two bars with positive entropy.  Firing is a coverage flag; it
is not the same as necessity.

## Results: the 363-word family, the prediction table and the site partition

The family sweep collected all 363 words over `{1,2,3}` of length 1
to 5 at levels 1 to 5 in 461 seconds with no failed shard.  The
fingerprints collapse to 13 classes, with sizes 54, 30, 30, 30, 30,
24, 24, 24, 24, 24, 24, 24, 21.  The class names show the
letter-relabelling symmetry, and repetitions of a period merge because
they define the same infinite sequence.  The grouping is the cheap
fingerprint's equivalence at levels 1 to 5.  All five sites agree
within each class, which is consistent with the classes being
isomorphism classes but does not prove it.

The site pass computed the orbital rank and the Gibbs barcode at every
collected level: 50 level rows for the eleven v0 presentations in 6
seconds and 1,815 rows for the 363 family presentations in 223 seconds,
with no failure.  The full database has 374 presentations, 9,325
site-level rows and 348,755 pair-site comparisons, and builds in about
three seconds.  All five sites are populated for all 374
presentations.

The class-growth predictions, one representative per family class
(rate is the natural log per level, lambda the factor per level,
doubling the number of levels per class-number doubling):

| class | representative | size | rate | lambda | doubling | model | trend | floor | eventual | conf |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | grig_122 | 54 | 1.231 | 3.42 | 0.56 | power | accelerating | - | 1.231 | 0.87 |
| 1 | grig_12 | 30 | 1.440 | 4.22 | 0.48 | level | accelerating | - | 1.440 | 0.92 |
| 2 | grig_112 | 30 | 1.678 | 5.36 | 0.41 | power | accelerating | - | 1.678 | 0.98 |
| 3 | grig_121 | 30 | 1.159 | 3.19 | 0.60 | level | decaying | - | 1.159 | 0.96 |
| 4 | grig_123 | 30 | 1.397 | 4.04 | 0.50 | level | accelerating | - | 1.397 | 0.92 |
| 5 | grig_1112 | 24 | 1.452 | 4.27 | 0.48 | power | accelerating | - | 1.452 | 0.96 |
| 6 | grig_1122 | 24 | 1.114 | 3.05 | 0.62 | power | accelerating | - | 1.114 | 0.95 |
| 7 | grig_1123 | 24 | 1.397 | 4.04 | 0.50 | power | accelerating | - | 1.397 | 0.95 |
| 8 | grig_1213 | 24 | 1.415 | 4.12 | 0.49 | level | accelerating | - | 1.415 | 0.92 |
| 9 | grig_1222 | 24 | 0.925 | 2.52 | 0.75 | level | decaying | - | 0.925 | 0.97 |
| 10 | grig_1232 | 24 | 1.422 | 4.14 | 0.49 | level | accelerating | - | 1.422 | 0.92 |
| 11 | grig_1233 | 24 | 1.176 | 3.24 | 0.59 | level | accelerating | - | 1.176 | 0.97 |
| 12 | grig_1 | 21 | 0.529 | 1.70 | 1.31 | level | decaying | 0.555 | 0.555 | 0.97 |

The metabelian class 12 is the only one whose orbit-bound floor binds.
The deeper v0 window for the same group (`grig0`, levels 1 to 6) gives
rate 0.489 and floor 0.693, so the six-level estimate raises the floor.
The champions `champ_m3` and `champ_m4` have rates 0.270 and 0.233 per
level, doubling times 2.57 and 2.98 levels, and floors 0.139 and 0.208
that do not bind at this horizon.

The pairwise site separation has a rigid structure.  Every pair is
separated by 0, 2, 4 or 5 sites, never by 1 or 3:

| separating sites | combination | pairs |
|---|---|---|
| 0 | none | 5,455 |
| 2 | level_growth + cloud | 6,001 |
| 4 | level_growth + cloud + extension + orbital | 56,072 |
| 4 | level_growth + cloud + extension + gibbs | 535 |
| 5 | all five | 1,688 |

The 5,455 zero-separation pairs are exactly the within-class pairs of
the 13 Grigorchuk fingerprint classes: the connected components of the
zero graph are those 13 classes with the v0 aliases merged
(`grig012 = grig_123`, `grig01 = grig_12`, `grig001 = grig_112`,
`grig002 = grig_113`, `grig0 = grig_1`), plus the six non-family v0
presentations as singletons (`basilica`, `hanoi3`, `gs3`, `fg`,
`champ_m3`, `champ_m4`).  The growth and cloud sites separate exactly
the same 64,296 pairs, and no finer site splits a growth+cloud tie.
Therefore no site is a unique separator anywhere:
`v_all_sites_necessary` is empty under the strict definition.  The
finer sites add redundant evidence on pairs that the cheap pair
already separates, not new classes.  At levels 1 to 5 the growth
fingerprint alone is already a complete invariant for the 13 classes
of this family, which is the precise sense in which the five-site
layer is not yet forced.

The coverage picture is different from the necessity picture: 350 of
the 374 presentations have all five sites firing, and the 24 exceptions
are the metabelian class (the 21 family names, `grig0`, and the two
champions), where the level kernel is abelian and the extension site
has only its abelian data.  All 374 groups participate in at least one
pair where all five sites differ.

## The five sites in the atlas: roles and caveats

The five constructions are not equally useful for the atlas, and two of
them are not group invariants.  The roles are:

1. **Extension site, highest value.**  The level kernel
   `1 -> N -> G_n -> G_{n-1} -> 1` is a genuine finite extension, and
   the package's non-abelian coefficient machinery
   (`ExtensionProfile`, `SectionProfileC`, `TwistPair`, `ResidualLoss`)
   sees the kernel and its cocycle.  This is the capability that
   `cohomolo` and HAP do not have, it is a group-level certificate, and
   it is tied directly to the class-growth mechanism through the level
   splitting.  It separates towers with identical cloud and class data,
   as the `D_8` and `Q_8` product family shows.
2. **Centralizer spectrum, already in the level body.**  It refines the
   class number and different spectra at one level prove
   non-isomorphism.  It costs the same class enumeration, so it is
   nearly free.  The exact cloud kernel `|C(g^{-1}h)|` is the exact
   certificate but is limited to groups of order at most 20000.
3. **Orbital site, action-level.**  `OrbitalRank`, `OrbitalComplex` and
   `ColoredBettiNumbers` are canonical action invariants.  The strict
   gain is over the uncolored two-point partition: the Grigorchuk and
   `(01)^infty` presentations share the five orbitals at level 4 but
   have different colored complexes.  In the atlas the class counts
   already differ (61 against 73), so the orbital site is worth
   computing where the cheap data tie, not everywhere.  Its pair action
   is more expensive than the class count.
4. **Cloud geometry.**  `CloudDistanceMatrix` gives the exact Hellinger
   distances and the transport data, but only for small groups.  It is
   the right object for the small-level geometry showcase and the
   transport story, not for the bulk fingerprints.
5. **Gibbs barcode and residual loss, presentation-level.**  The
   barcode depends on the generating tuple, not only on the abstract
   group.  The paper's own example is decisive: `(001)^infty` and
   `(002)^infty` are the same subgroup, and the presentation barcode
   distinguishes them, while the group invariants must merge them.
   Store the barcode as a presentation label and never as a
   non-isomorphism certificate.

The practical rule for the second phase: the extension site and the
centralizer spectrum are the high-value group-level additions, the
orbital site is the targeted action-level filter for ties, and the
barcode is a presentation label.  Conflating the presentation
invariants with the group invariants would corrupt the certificate
layer, so the schema must tag every site datum as `group` or
`presentation`.

## Next layers

The database now has the growth prefilter, the class-growth prediction
and the five-site separation layer.  The remaining work is the exact
cloud geometry (`CloudDistanceMatrix`, small groups only), the
non-abelian extension profile and twist pair for the level kernels
(`ExtensionProfile`, `SectionProfileC`, `TwistPair`), the growth
classifier trained on the exhaustive m=2/m=3 ground truth, and the
longer-word and deeper-level sweeps that create the tied-growth pairs
where the finer sites become necessary.  The view
`v_pair_summary` is the guide: pairs with `separating_sites = 1` name
the site that is doing the work, and pairs with
`separating_sites = 0` are the unresolved ties where the next site
should be computed.

### Small automata universes

`automata3_sweep.py` exhausts the 3-state binary universe.  A state of
a binary Mealy automaton has one root permutation (two choices) and a
transition into the three states for each of the two letters, so the
number of automata is `(2 * 3^2)^3 = 5832`.  The sweep evaluates levels
1 to 4 with an order cap of one million, in batches of 200 automata,
eight workers, and a per-batch TSV checkpoint.  The collector groups
the automata by their full level fingerprint and writes
`automata3_sweep.json` with the unique fingerprints, the representative
automaton tables, the prefilter labels and the candidate list.  The
database ingests it with `python3 atlas_db.py atlas_v0.json
family_sweep.json automata3_sweep.json` as the source `automata3`.

The run covered all 5832 automata in 72 seconds and produced 42 unique
fingerprints.  The prefilter labels 6 finite, 23 orbit_bound and 13
heuristic_rate, with no candidate.  The lowest rates are 0.693 for the
adding machine, then 0.807, 0.837 and 0.948, so the complete 3-state
binary universe is exponential at levels 1 to 4.  The site pass on the
42 representatives (168 level rows, 22 seconds) completed the
five-site data for all 416 presentations.  The Gibbs site became the
unique separator for 94 pairs and 49 presentations, with full
witnesses, for example `a3_0692245f3f` against the metabelian
Grigorchuk class and `a3_d6047acb3c` against `basilica`.  In those
pairs the four group-level sites agree and the barcode differs, so the
first full site-necessity witnesses are presentation-level.  The
strict view `v_all_sites_necessary` remains empty at this horizon.

`automata_scan.py` generalizes the sweep to any `n`-state, `d`-letter
universe, with the count `(d! n^d)^n`.  The 2-state ternary universe is
complete: 2304 automata, 34 unique fingerprints, 20 heuristic_rate, 9
finite and 5 orbit_bound, no candidates, in 42 seconds.  The 4-state
binary universe (1,048,576 automata) is complete at levels 1 to 3 with
a level-4 pass on the shortlist: 25 unique fingerprints, 0 candidates,
in 35 seconds.  The lowest class rates are 0.534, 0.545, 0.552 and
0.640, all heuristic_rate.  The 4,251,528 three-state ternary
automata were then screened with levels 1 and 2 for every automaton
and level 3 only for the shortlist (`SCREEN_LEVELS=2`).  The run
covered the whole universe in 294 seconds with eight threads and
wrote 43 unique fingerprints, 0 candidates and 98,397 level-3
shortlist evaluations.  The lowest class rate is 0.458 over the
class `a3t_f4dd6405e3`, a class of 2,124 automata with order sequence
2, 4, 8 and class numbers 2, 4, 5.  The next rates are 0.602, 0.602,
0.693 and 0.693.  The collector crashed after the last batch because
the scan function had no return statement, and the shards were
collected directly after the fix, so the screen did not have to be
rerun.  The 43 representatives were then enriched with GAP at levels
1 to 3, including the orbital and Gibbs sites: 129 level rows and 126
site rows in 24 seconds, with all 43 jobs exiting zero and the level
data matching the C screen on all 108 comparable order and class rows.
The enriched source `automata3t` is ingested in the database, which now
has 604 presentations with all five sites populated.  The 1,806 pairs
between the ternary tree and the binary tree are marked undecidable,
and the 1,462 pairs between the two ternary sources are compared.  The
database is 11.7 MB and builds in 2.3 seconds.

The 2-state 4-letter universe (147,456 automata on the 4-ary tree)
was screened at levels 1 and 2 with an order cap of 100,000.  The run
covered all automata in 436 seconds with six threads and produced 117
unique fingerprints and 0 candidates.  The lowest two-level class
rate is 0.223 over the class `a2t4_826bf27d8f`, a class of 1,632
automata.  The exact depth check refutes it: the level groups have
order `2^(n+1)` and class numbers 4, 5, 7, 11, 19, 35 and 67 at levels
1 to 7, so `k_n = 3 + 2^(n-1)` and the class exponent tends to 1.  The
low two-level rate was a small-order transient, and the class rate per
level approaches log 2.  The C core stops at level 7 because level 8
acts on 65,536 points and the point encoding is 16-bit.  The 4-ary
family is exponential like the binary and ternary universes.

`automata_scan_c.py` is the fast path for the large universes.  It uses
the C core of the search (`automata_core.c`), which enumerates the level
groups and counts conjugacy classes with an orbit method and OpenMP.  On
the same 2000 four-state automata the C core reproduces the GAP level
data exactly, with 0 mismatches over 83,681 checked level rows, and
takes about one second at level 4 instead of 107 seconds.  The screen
evaluates levels 1 to 3 for every automaton and level 4 only for the
shortlist whose three-level class rate is at most 0.8 or is decaying.
That flagged 162,192 of the 1,048,576 automata, 15.5 percent, and cut
the full universe from a projected three hours of GAP work to 35
seconds.  The spectrum, abelianization and derived data are not
computed at the screen stage; they are left to a GAP pass on the
shortlist and the unique fingerprints.

The 25 four-state fingerprints were enriched with GAP at levels 1 to 4
and at the orbital and Gibbs sites (`enrich_a4b.py`, 100 level rows and
100 site rows, 14 seconds).  The enrichment matches the C screen on
every checked order and class number.  The enriched classes are
ingested as the source `automata4b`, bringing the database to 561
presentations.  The Gibbs site then has 250 full witnesses over 106
presentations, all same-degree; the extension site keeps its
`tw_8_2`/`tw_8_3` witness and the orbital site has none.  The strict
all-five view remains empty.

### Depth verification of the near-miss classes

`depth_pass.py` extended 58 near-miss classes from the 3-state binary,
2-state ternary and 4-state binary screens from level 5 to level 8,
with an order cap of ten million, two niced GAP workers and 112
seconds.  Seven of the four-state classes labeled slow by the raw class
rate were finite: their orders and class numbers both stabilize, and
the prefilter tags them finite.  The metabelian near miss
`a4b_3d21cab95a` has rate 0.230 against 0.623 but is excluded by the
orbit bound.  One non-metabelian class survived: `a3_cafed8347d`, with
class rate 0.241 over levels 5 to 8 against 0.711 earlier, a quadratic
forecast of 0.131 and confidence 0.99.  It became the first entry in
`v_candidates`.

The decisive test extended it to level 16.  The class numbers continue
148, 188, 244, 356, 532, 884, 1492 and 2708 at levels 9 to 16, and the
last four levels give a class rate of 0.543, not 0.241.  The last step
rates rise from 0.40 to 0.51 to 0.52 to 0.60, and the prediction now
reports an accelerating trend with rate 0.509 and quadratic forecast
0.653.  The prefilter excludes the class as heuristic_rate, and
`v_candidates` returns to zero.  The apparent decay was a four-level
window artifact: a finite-window candidate is a hypothesis, and the
deep verification settles it.  This is a clean negative result and the
reason the depth pass exists.

### Phase two: class-poor census and wreath towers

The census `classpoor_census.py` evaluated all 7011 SmallGroups groups
of order 2 to 255 in 221 seconds and recorded the class exponent
`alpha = log k / log |G|`.  The class-poor record holders are

| order | SmallGroup | classes | alpha | note |
|---|---|---|---|---|
| 168 | (168,42) | 6 | 0.350 | PSL(2,7) |
| 200 | (200,44) | 8 | 0.392 | second derived order 25 |
| 60 | (60,5) | 5 | 0.393 | A5 |
| 168 | (168,43) | 8 | 0.406 | second derived order 8 |
| 120 | (120,34) | 7 | 0.406 | second derived order 60 |

The p-groups sit higher.  The best order 128 group has alpha 0.544 and
the best order 243 group has alpha 0.536, so the class-poor seeds are
the simple and near-simple groups, not the p-groups.

The tower scan `classpoor_towers.py` ran all 86 transitive groups of
degree 2 to 8 as bases, with `G_n = A wr G_{n-1}` (the level quotients
of the self-similar closure), levels 1 to 6 and order cap five
million.  There are no prefilter candidates.  Eleven towers have a
decreasing class exponent.  The lowest last-level exponents are A4 at
0.351 (trend -0.207, class rate 2.97), the degree-5 dihedral base at
0.386 (-0.216, rate 3.95), the degree-6 base of index 2 at 0.411
(-0.202, rate 4.06) and S3 at 0.431 (-0.182, rate 1.99).  The largest
drops are C3 at -0.480, C2 at -0.477 and C4 at -0.354, but their last
exponents are still 0.52 to 0.65.  Every measured tower keeps a
positive class rate between 1.56 and 7.19, so the class-poor mechanism
lowers the exponent without reaching subexponential growth at this
depth.  The seeds with the lowest alpha, PSL(2,7) and A5, have level-2
orders far beyond the five-million cap and cannot be reached by direct
class enumeration.

The site pass on the 86 tower representatives (100 level rows, 54
seconds) completed the five-site data for all 502 presentations.  The
2-state ternary sweep then added 34 more presentations, and its site
pass (119 rows, 54 seconds) brought the database to 536 presentations
with all five sites populated.  Site comparisons are restricted to
presentations over the same tree degree, because the orbital rank is
an invariant of the action on the level points: a binary and a ternary
presentation at the same level index act on different point sets.
Cross-degree pairs are marked undecidable in `pair_site` and never
produce witnesses.  The `presentation.degree` column records the tree
degree.  The
extension site gained a full group-level witness: `tw_8_2` against
`tw_8_3`.  Both are order-8 abelian level groups with eight classes,
the same spectrum, the same orbital rank and the same barcode, but
their abelian invariants are C2 x C4 against C2^3, so the extension
site is the unique separator.  The Gibbs site has 124 full witnesses
over 76 presentations.  The strict `v_all_sites_necessary` view is
still empty, but the per-site layer now contains both a group-level
witness (extension) and presentation-level witnesses (Gibbs).

### Site refinement and the independent triple

The five sites are not five independent invariants.  The pair table
gives a refinement hierarchy, and the database now stores it.

- **level_growth is a shadow of cloud.**  The centralizer spectrum
  determines the order and the class number: the spectrum entries give
  the number of elements with each centralizer size, so the order is
  their sum and the class number follows.  Empirically, growth
  separates in 95,210 pairs and cloud agrees in none of them.
- **orbital is a shadow of extension or Gibbs.**  In all 83,777
  orbital-separating pairs, extension or Gibbs also separates, with no
  exception.
- **cloud, extension and Gibbs are pairwise independent.**  Cloud
  separates without extension in 6,659 pairs and extension without
  cloud in 21.  Cloud separates without Gibbs in 62,106 pairs and Gibbs
  without cloud in 169.  Extension separates without Gibbs in 56,105
  pairs and Gibbs without extension in 806.

The correct necessity layer is therefore the independent triple
(cloud, extension, Gibbs).  Among those three:

- cloud is the unique separator in 6,002 pairs, over 222 presentations,
- extension in 1 pair, `tw_8_2` against `tw_8_3`, over 2 presentations,
- Gibbs in 149 pairs, over 136 presentations.

The witness presentation sets are disjoint: no presentation has two
independent witnesses, and none has all three.  The strict
`v_all_sites_necessary` view is empty for two structural reasons:
level_growth and orbital cannot be unique separators while their
refiners are populated, and the independent witnesses never share a
presentation.

The database stores `site_refinement` (the implication counts) and
`site_necessity_independent` (the per-presentation witnesses), with the
views `v_site_refinement`, `v_independent_site_witness`,
`v_independent_site_coverage` and `v_all_independent_sites_necessary`.
The paper's claim should be the hierarchy: the five constructions
reduce to three independent axes, each realized by concrete witnesses,
with level_growth and orbital as derived shadows.  The strict "all five
necessary for one group" claim is not achievable and should be retired.

The phase-two conclusion is that class-poor wreath towers reduce the
class exponent but do not cross into subexponential growth at the
measured depth.  The exact centralizer profile then extended the
computations to order 1.85e74, and the growing-rank family gave the
clean limit: with a fixed class-poor base and a growing symmetric top,
the class number is the number of coloured partitions of the rank, and
the exponent tends to zero.  The remaining step is a self-similar
realization of the growing rank.

### Exact class numbers at challenging orders

The five-million order cap of the tower scan is not intrinsic.  The
class number of `A wr B` follows from the class structure of `B`.  For
a top group `B` of degree `d` with a class representative `sigma`, a
centralizer `C(sigma)` acting on the cycles of `sigma`, and a base
with `c_A` classes,

    k(A wr B) = sum over classes [sigma] of B
                  (1/|C(sigma)|) * sum_{c in C(sigma)} c_A^{n(c)},

where `n(c)` is the number of cycles of `c` on the cycle set.  The
expensive object is the profile of `B`, the histogram of `n(c)` over
each centralizer.  It depends only on `B`.  The 78 classes of
`G2 = A4 wr A4`, order 248832, were profiled once in 3.2 seconds and
reused for every base.  `wreath_profiles.g` writes the profiles and
the results to `wreath_profiles.tsv`, and `wreath_analyze.py` builds
`wreath_class.json`.

The formula agrees with GAP's own class enumeration on C2 wr C2 (5),
C3 wr C2 (9), A4 wr A4 (78) and A4 wr S3 (40), and the same profile
recomputes `k(A4 wr G2) = 3105414`, the class number of the A4 tower
level 3.  The level-2 simple-base products are exact without any cap:

| base A | order | classes | alpha |
|---|---|---|---|
| A5 | 4.6656e10 | 337 | 0.2369 |
| PSL(2,7) | 6.3456e17 | 5856 | 0.2116 |
| A6 | 7.8364e17 | 2744 | 0.1922 |
| A7 | 1.6263e27 | 22095 | 0.1597 |
| A8 | 5.5007e38 | 681240 | 0.1506 |
| M11 | 6.0912e46 | 13380040 | 0.1523 |

The level-3 products over the A4 level-2 group reach much larger
orders:

| base A | order | classes | alpha |
|---|---|---|---|
| A4 | 4.6005e22 | 3105414 | 0.2865 |
| A5 | 7.0198e33 | 32080370 | 0.2218 |
| PSL(2,7) | 1.0020e41 | 250038828 | 0.2048 |
| A6 | 1.9804e46 | 1579224199 | 0.1987 |
| A7 | 6.5813e59 | 39171127914 | 0.1771 |
| A8 | 1.8525e74 | 18847387381914 | 0.1787 |
| M11 | 5.9636e67 | 161569571290 | 0.1654 |

The level-3 exponent falls from 0.2865 for A4 to 0.1654 for M11, with
a shallow plateau at A7 and A8 (0.1771 and 0.1787).  The exponents
stay positive, so these finite groups do not settle the subexponential
question for the infinite tower.  They do move the exact class data
from order 4.6e22 to order 1.85e74, and they show that the class-poor
simple bases suppress the exponent more than A4 does in the same
construction.

### Growing rank

The growing-rank family grows the top instead of the depth.  For a
fixed finite group `A` with `c = c_A` classes and the symmetric group
`S_n` acting on `n` points, the class number of `A wr S_n` is the
number of `c`-coloured partitions of `n`,

    k(A wr S_n) = p_c(n),
    sum_n p_c(n) x^n = prod_{l>=1} (1 - x^l)^(-c).

The Burnside profile of `S_n` gives the formula.  A class of `S_n` is
a partition `lambda`, the cycles of a representative are its parts,
and the centralizer permutes the parts of equal length.  A decoration
of the `m_l` parts of length `l` by `c` colours is a multiset, so
there are `C(c + m_l - 1, m_l)` choices.  The product over `l` is the
coefficient of `x^n` in `prod_l (1-x^l)^(-c)`.  The recurrence
`n p_c(n) = c sum_{k=1}^n sigma(k) p_c(n-k)` evaluates the numbers
exactly.

The formula matches GAP's own class enumeration on eleven small cases:
C2 wr C2 = 5, C3 wr C2 = 9, A4 wr A4 = 78, A4 wr S3 = 40,
A4 wr S4 = 105, A4 wr S5 = 252, A5 wr S3 = 65, and C2 wr S_n for
`n = 3..6` (10, 20, 36, 65).  The profile engine also gives
`k(A5 wr S5) = 506`, `k(PSL(2,7) wr S7) = 6372` and
`k(A6 wr S6) = 4522`, each equal to the corresponding coloured
partition number.  `wreath_rank.py` computes eight bases up to
`n = 200` in 0.09 seconds and writes `wreath_rank.json`.

The order is `|A|^n n!`, so the class exponent is

    alpha_n = log p_c(n) / (n log |A| + log n!).

The coloured partition numbers satisfy
`log p_c(n) ~ pi sqrt(2 c n / 3)` and `log |G| ~ n log n`.  Hence
`alpha_n = O(1/(sqrt(n) log n))` and tends to zero: the growing-rank
wreath products have `k = |G|^{o(1)}`.  The computed curves are
monotone.  For A5, alpha is 0.2966 at `n = 3`, 0.1845 at `n = 10`,
0.0844 at `n = 50` and 0.0403 at `n = 200`, where the order is
`1e730`.  For M11, alpha is 0.136 at `n = 10` and 0.036 at `n = 200`.
The thresholds for A5 are `n = 9` for alpha below 0.2, `n = 36` for
alpha below 0.1 and `n = 135` for alpha below 0.05.

The exact formula separates the mechanism from the self-similar
realization.  The growing-rank family is not a tower of level
quotients of a single self-similar group, so it does not by itself
produce a subexponential self-similar group.  It does show that a
fixed class-poor base with growing rank has class number `|G|^{o(1)}`,
which is the target the tower searches have not reached at finite
depth.  The natural next step is a self-similar construction whose
level quotients contain these growing-rank wreath products as
sections.

### Growing-rank census of the level groups

The growing-rank formula is a finite-group theorem.  A self-similar
realization would need level groups whose sections contain `A_k wr S_m`
with `k` growing with the level.  A necessary condition is a
nonabelian simple alternating composition factor `A_k` whose degree
grows with the level.

The census factors the exact level groups of all 144 representatives
of the four exhaustive small universes: 42 three-state binary
automata, 34 two-state ternary, 43 three-state ternary and 25
four-state binary.  The level actions are computed by FR's
`ActivityPerm` and GAP's `CompositionSeries` gives the factor orders,
at an order cap of `1e16`.  The 529 level groups run to level 4,
except four two-state ternary representatives and the three-state
ternary universe, which stop at level 3.  All are within the cap.  The
largest has order 7,412,080,755,407,364.

Every composition factor has order 2 or 3.  There are 1,458 factors of
order 2 and 759 of order 3 among the 514 nontrivial level groups, and
15 level groups are trivial.  No level group has a nonabelian simple
factor, so no level group has an `A_k` section with `k >= 5`, and the
maximum alternating degree is 0 in every one of the 529 rows.  The
screened universes are solvable at these depths.

The deep towers give the constant-degree controls: the `A5` tower has
an `A5` factor at degree 5, the `A6` tower `A6` at 6 and the `A7`
tower `A7` at 7, each fixed at every level.  The `A4` tower is
solvable, like the screened universes.  The census is negative at the
computed depth: the growing-rank mechanism is not realized by any
representative of the four exhaustive small universes.  A realization
with a larger alphabet, more states or deeper levels is not excluded,
but the natural small candidates are ruled out as sections of their
level groups.

The computation takes 82 seconds with 8 niced GAP workers.
`run_growing_rank_census.sh` reproduces it, and
`growing_rank_census.py` writes `growing_rank_census.json` and
`growing_rank_census.tsv`, with one row per level group.

### The fixed-alphabet barrier

The negative census is a special case of a structural theorem.  Let
`G` act on the rooted `m`-ary tree and let `G_n` be its level-`n`
quotient.  Then `G_n` is a subgroup of the `n`-fold wreath product of
`S_m`.  A subgroup of a wreath product has composition factors of
subgroups of the two factors, and a subgroup of a direct product has
factors of subgroups of the factors.  Hence every composition factor
of `G_n` is a factor of a subgroup of `S_m`.  If `A_k` is a factor,
then `k <= m`, independent of the level and the number of states.  For
`m <= 4` every level group is solvable.

The growing-rank wreath `A wr S_n` has an `A_n` factor, so it cannot
be a section of an `m`-ary level group once `n > m`.  No
fixed-alphabet self-similar group can realize the `|G|^{o(1)}`
mechanism through growing alternating factors.  The census's factors
of order 2 and 3 are the factors of `S_2` and `S_3`.  The A5, A6 and
A7 towers attain the bound at degrees 5, 6 and 7, and the A4 tower is
the solvable `m = 4` case.

The Aleshin automaton, the 3-state binary automaton generating the
free group `F3`, confirms the binary case.  Its level groups at levels
1 to 8 are all 2-groups, with orders 2, 4, 16, 128, 1024, 16384,
2097152 and 17179869184.  The test takes about 1.4 seconds and is in
`aleshin/`.

The escape is to grow the alphabet with the level.  On a spherically
homogeneous tree with root degree `n` and a fixed binary group `A`
below, the level-2 quotient is `A wr S_n`, with `k = p_{c_A}(n)` and
`alpha = O(1/(sqrt(n) log n))` tending to zero.  The full proof, the
growing-root construction and the open problem are in
`fixed_alphabet_barrier.md`.

### The growing-root family

The self-referential choice `m_1 = 2` and `m_d = k_{d-1}` gives a
spherically homogeneous tree whose level groups

    W_d = W_{d-1} wr S_{m_d}

have

    k_d = p_{k_{d-1}}(m_d),
    |W_d| = |W_{d-1}|^{m_d} m_d!.

The exact levels 1 to 4 are 2, 5, 506 and `p_506(506)` (367 digits).
The saddle point of the coloured partition generating function gives
`log p_c(c) = kappa c + o(c)` with `kappa = 1.6776014`, and

    alpha_d ~ kappa/(log|W_{d-1}| + log k_{d-1} - 1) -> 0.

The computed sequence is 1, 0.773976, 0.410053, 0.0817292,
1.50113e-4, 10^-370.56, 10^{-10^366.60}.  The exact level-4 value and
the saddle data are saved in `growing_root_family.json`.  The next
exact value `p_{k_4}(k_4)` is beyond exact enumeration, so the higher
levels use the saved asymptotic instead.  The computation takes 0.08
seconds and 11 MB.

The level-2 to level-4 quotients are realised by explicit
level-dependent automata: the root `n`-cycle, the root transposition,
and the local lift of the block group into the first block.  The GAP
verification with `C2`, `A4` and `A5` passes every order check
`|B|^n n!`, and all five class numbers that are cheap to compute match
`p_{c_B}(n)`.  The level-4 binary checks give orders 12,582,912 and
6,442,450,944, with predicted class numbers 1,960 and 13,685.  The
verification takes about 1.2 seconds and 143 MB.

The decay is validated at fixed level and in the asymptotic constant.
The exact level-2 table for `A = C2, A4, A5` gives alpha at `n = 200`
of 0.0423, 0.0446 and 0.0403, still falling.  The saddle constant is
confirmed by exact `p_c(c)` up to `c = 2000`, where `log p_c(c)/c` is
1.67504 against `kappa = 1.67760`.  The level-4 binary checks extend
the automata pattern one level deeper.  The validation takes 0.61
seconds.  The pipeline is `run_growing_root.sh`, and the proof and
tables are in `fixed_alphabet_barrier.md`.

### The growing-alternating-base family

The full growing-root groups are ruled out as finitely generated.
Their level groups `W_d = W_{d-1} wr S_{m_d}` have
`W_d^ab = C_2^d`, so `W_d` needs at least `d` generators and the
inverse limit has abelianization `C_2^N`.  GAP confirms
`W_2^ab = [2,2]` and `W_3^ab = [2,2,2]`.

The survivor puts the growing alternating group in the base:

    G_1 = A_5,
    G_d = A_{m_d} wr G_{d-1},    m_d -> infinity.

Since `A_{m_d}` is perfect for `m_d >= 5`, every `G_d` is perfect and
the abelianization obstruction disappears.  With `N_{d-1}` the degree
of `G_{d-1}`,

    p(m_d)^{N_{d-1}} / |G_{d-1}|
      <= k(G_d) <=
    p(m_d)^{N_{d-1}} k(G_{d-1}),

so `alpha_d ~ log p(m_d)/log|A_{m_d}|` tends to zero when `m_d` grows
fast enough, for example `m_d >= N_{d-1}`.

The two-generator recursion is explicit.  With
`A_{m_d} = <a_d,b_d>` and `G_{d-1} = <x_{d-1},y_{d-1}>`,

    x_d = (a_d,1,...,1) x_{d-1},
    y_d = (b_d,...,b_d) y_{d-1}.

The projections are compatible, the sections at block 1 generate the
base, and the top is transitive, so `G_d = <x_d,y_d>`.  The inverse
limit contains the two compatible sequences, and the group
`G = <x,y>` is two-generated, level-transitive, and has level
quotients `G_d`.

The level-2 exact alphas from the simple-group census decrease with
the base: A5 0.236916, A6 0.207104, A7 0.181478, A8 0.178992,
A9 0.165360, A10 0.157510.  GAP verifies two-generation at level 2
for `A6 wr A5` and `A7 wr A5`, at level 3 for the `A5`-tower group of
order `60^31`, and for `A7 wr (A6 wr A5)` of order `3.9965e116`.  The
explicit level-2 pair generates `A6 wr A5`.

The infinite orbit of the zero vertex was computed directly in the
inverse limit for `m_d = d+4`.  At word radius 40 the ball has
2,072,450 vertices, and the ratio `B(R)/B(R-1)` stays between 1.198
and 1.201 from `R = 35` to `39`.  The orbit growth is exponential, so
the word growth of `G` is exponential.  The easy bound conjugacy
growth `<=` word growth gives nothing, and subexponential conjugacy
growth of the infinite group needs a direct class bound.  The
computation takes 111 seconds and 1.0 GB.

This is a level-dependent self-similar group, not a fixed-alphabet
one, which the barrier theorem forbids.  The construction, proof and
tables are in `growing_alternating_base.md`.

### The Grigorchuk group and the infinite-group target

The infinite-group version of the target is met by the standard
Grigorchuk group, the 4-state binary self-similar group (`grig012`,
`GrigorchukGroups([1,2,3])`).  Its conjugacy growth is intermediate,
with

    (1/n) exp(n^0.5) < f(n) < (1/n) exp(n^0.767)

up to constants, so `f(n) = exp(o(n))`.  The lower bound is the
branch-group estimate and the upper bound uses Bartholdi's
word-growth bound (arXiv:1409.8222).

The quotient is different.  The level class numbers of `grig012` are
2, 5, 20, 61, 619 and 61,216 at orders 2, 8, 128, 4096, `2^22` and
`2^42`.  The ratio `k(G_n)/|G_n|^{1/3}` is nearly constant near 3.8,
and the cube-root conjecture gives `k(G_n) = Theta(|G_n|^{1/3})`, so
the level-quotient exponent tends to 1/3, not 0.  The Grigorchuk
group is subexponential for the infinite group, not at the quotient.

The two targets are therefore genuinely different.  The
growing-alternating-base family is the quotient candidate and has
exponential word growth.  The Grigorchuk group is the infinite-group
example and has a positive quotient exponent.  The paper should state
both measures and use the Grigorchuk group for the infinite-group
claim and the level-wise five-site data for the atlas.  The full note
is `grigorchuk_infinite_growth.md`.

The Grigorchuk-alternating hybrid `G_d = A_{m_d} wr Gamma_{d-1}` was
the first attempt at both properties at once.  Its orbit growth is
polynomial: at `d = 18` the ball at radius 120 is 7,249 with ratio
1.009, and the ball grows by about 660 vertices per 10 steps after
radius 50.  But the hybrid is a full wreath product, so the
alternating base is an independent lamplighter layer.  The number of
base configurations grows like `(m!)^B(R)` with `B(R)` polynomial,
which is exponential in the word length.  The hybrid therefore fails
the infinite-group criterion.  The both construction remains open: the
alternating action must be tied to the self-similar structure, not an
independent base.  The note is `hybrid_both.md`.

The diagonal tying removes the lamplighter.  Let `A_{m_d}` act by the
same element in every Grigorchuk block, with `m_d = 2^d`.  The level
group is `A_{m_d} x Gamma_{d-1}`, a single diagonal copy of the
alternating group.  The orbit growth is polynomial (ball 20,201 at
`d = 11`, radius 100, ratio 1.020), and the quotient exponent falls
from 0.72453 at `d = 2` to 0.06329 at `d = 7`.  This is the first
construction with both numerical signatures.  The open point is a
word-growth proof for the inverse limit.  The files are
`diagonal_tied_growth.py`, `.json` and `.tsv`.

The direct-product diagonal model does not nest, so the valid
finitely generated version is the diagonal product
`G = <x,y> <= prod A_{2^i}` with level quotients the full products.
The quotient exponent falls from 0.648 at `d = 2` to 0.0676 at
`d = 7`.  A word search at length 12 finds `x^3 = 1` and 404 extra
kernel words beyond `C_3 * Z`, so `G` is not free.  The first extra
relation is the law `(x^-1 y x y^-1)^2 = 1`, verified in `A_m` up to
`m = 1024`.  The law identifies the structure as the lamplighter-type
extension `A_infinity x| Z`: consecutive conjugates generate `A_4`,
`A_5`, and so on.  The diameter of the level-`d` product gives a
subexponential lower bound on the word growth, but the upper bound is
false.  The group contains `C_2 wr Z`: the disjoint double
transpositions `(p_(2k) q_(2k))(p_(2k+1) q_(2k+1))` are shifted by
`y^2`, giving the lamplighter subgroup and exponential word growth.
The diagonal product is not the both construction; the both
construction remains open.  The files are `diagonal_product.md`,
`diagonal_product_words.py`, `.json`, `.tsv`, the law check
`diagonal_product_law.py`, and the chain check
`diagonal_product_chain.g`.

The alternating-top family `G_d = G_{d-1} wr A_{m_d}` fixes the
abelianization obstruction: every level group is perfect.  The
quotient exponent still decreases (0.2369 at A5, 0.2178 at A6, 0.2037
at A7, 0.1925 at A8, 0.1831 at A9, 0.1751 at A10).  But the
lamplighter survives: in `A5 wr A6` the base double transposition and
a top 5-cycle generate `C2 wr C5` of order 160.  The infinite family
is expected to have exponential word growth.  The next construction is
the imprimitive fallback.  The note is `alternating_top.md`.

The imprimitive block-diagonal fallback was then tested:
`G_d = (G_{d-1} wr A_{b_d})^2`, with the top fixing two orbits of
`b_d` base blocks.  The class exponent stalls at 0.21443 for fixed
`b_d = 5`, at 0.19403 for `b_d = d + 4`, and at 0.16505 for the degree
choice `b_d = N_{d-1}`, while the finite lamplighter size `b_d` grows
without bound in the last two cases.  The quotient criterion and a
bounded lamplighter pull in opposite directions.  The note is
`imprimitive_barrier.md`.

The block-preserving generator search then produced a live candidate.
Random pairs with `x` a product of disjoint 3-cycles and `y` a product
of disjoint transpositions generate the full alternating group from
degree 24 up.  The imprimitive diagonal product uses `m_i = 24 * 2^i`,
so the level factors are full alternating groups and the quotient
exponent decreases (0.1361, 0.0993, 0.0703, 0.0487, 0.0333, ...).  The
word search finds the fixed shift word `(xy)^4 x`, with maximum cycle
lengths 17, 32, 57, 130 at degrees 24, 48, 96, 192, so the group is
infinite.  No short involutive base has commuting conjugates under the
shift, so the obvious lamplighter is absent.  The direct word-growth
bound evaluates all reduced words of `C_3 * C_2` in `A_24 x A_48`.  At
length 50 the free product ball has 8,745,210 words and the pair
separates all of them, so the ball in `G` has at least that many
elements and grows at the plastic constant 1.3247.  The random
construction suggests the group is almost surely the free product, so
the word-growth route does not support the candidate.  The note is
`imprimitive_diagonal_product.md`.

The next construction is the `A_5`-fibered growing-alternating-base
family: `G_1 = A_5` and `G_d = G_{d-1} x_{A_5} (A_{m_d} wr A_5)`.  The
kernel is only `A_{m_d}^5`, so the finite lamplighter is bounded by
`C2 wr C5`.  The class-number upper bound decreases (0.207104,
0.203520, 0.199571, 0.191944, 0.184738 for `m_d = d + 4`), and the
level-3 fiber product is two-generated with the exact order
`|G_2||G_3|/60`.  The zero-vertex orbit saturates at 7,875, 86,625 and
1,126,125 vertices for four, five and six stages, but the level-3
fiber product separates the entire free-product ball to length 40
(525,449 distinct elements).  The direct bound is exponential, so the
word-growth route does not support the family.  The note is
`fiber_product_family.md`.

The contraction lesson points to the contracting alternating-top
family: `G_1 = A_5` and `G_d = G_{d-1} wr A_{m_d}`, with
`x_t = (x_{t-1}, 1, ..., 1) alpha_t` and
`y_t = (1, y_{t-1}, 1, ..., 1) beta_t`.  The sections are the previous
generators, so words split among the branches.  With `m_d = d + 4` the
class exponent stalls at 0.1671.  With `m_d = k_{d-1}` it drops to
0.0570701 at d=3, 1.6022e-4 at d=4 and 4.737e-250 at d=5.  The orbit
with degrees 5, 11, 101, 1001 is 145,561 at R=60, rate 0.198, against
0.422 for the fiber product and 0.363 for the growing base.  This is
the strongest orbit contraction signal so far, but the direct
`C_3 * Z` ball at level 2 is nearly free: 501,605 distinct permutations
against a free ball of 531,097 at length 15.  The split-section
variant `x = (x_1, y_1, 1, ...)`, `y = (y_1, x_1, 1, ...)` was also
tested: at level 2 the ball at N=12 is 1,046,327 against a free-group
ball of 1,062,881, a deficit of 1.6 percent.  The contraction still
does not show in the word metric.  The note is
`contracting_top_family.md`.

Another contracting source was the Grigorchuk group.  The corrected
tower is `G_1 = D_8` and `G_d = G_{d-1} x_{C_2} (A_{m_d} wr C_2)`, with
`m_d = |G_{d-1}|`.  The quotient side is strong: the class exponent is
0.773976, 0.324092, 2.15185e-6 and `exp(-6.796e10)`.  But GAP shows
that the four fixed generators generate only order 28,800 at level 3,
not the full level-3 group of order 103,680,000.  The missing index
3,600 is exactly `|A_5|^2`, the new kernel.  The four sequences
generate a diagonal copy of `G_2`.  The graph lemma in
`fiber_product_generation_barrier.md` proves the obstruction: the four
fixed lifts form a graph of a homomorphism from `G_2` to
`A_5 wr C_2`, and a graph subgroup misses the new base `A_5^2`.  The
natural six-generator repair also fails: GAP gives
`|<A,B,C,D,X,Y>| = 28,800` at level 3, not 103,680,000, so the extra
sequences do not break the graph.  A kernel generator does break it.
A compatible sequence whose new top section is a kernel element joins
the four lifts.  GAP gives order 103,680,000 for the full level-3
group for each of four kernel choices.  The full group has 1,325
classes against 65 for the graph.  The five compatible sequences
generate the full tower at every level.  The class exponent of the
growing tower decays, so the quotient criterion holds for the full
tower.  The infinite conjugacy growth is open.  The level-2 and
level-3 balls and the recursive orbit computed earlier are for the
four-generator diagonal subgroup.  The notes are
`grigorchuk_fiber_family.md` and `kernel_generator_tower.md`.

### The Bishop-Schesler group: what is proved

The Bishop-Schesler construction with the Grigorchuk base gives a
finitely generated branch group with class-poor level groups.  The
level groups are iterated wreath products of alternating groups with
growing degrees.  The normal series gives

    k(W_n) <= prod_i p(d_i)^{N_i},

where `N_i` is the number of level-`i` vertices.  The class exponent is
a weighted average of the local exponents `log p(d_i)/log|Alt(d_i)|`.
The weights are dominated by the deepest level, and the local exponents
tend to zero, so `k(W_n) = |W_n|^{o(1)}`.

The free subgroup proof gives exponential word growth.  The alternating
level groups contain the Neumann-Segal group, and the Neumann-Segal
theorem gives `F_2` because the degrees are unbounded.  See
`free_subgroup_theorem.md`.

The subexponential conjugacy growth bound is not proved.  The H-norm
recursion fails at the base case: the rooted alternating factors mix
the `A`-part of `H = G x A`, so the H-norm 1 classes are not controlled
by the base growth.  The formal proof attempt and the obstruction are
in `formal_conjugacy_growth_proof.md`.  The group is not yet a
counterexample to the residually finite branch form of Guba-Sapir.  Its
conjugacy growth remains open and may be exponential, since it contains
`F_2`.

The construction does not give a finite presentation, so the finitely
presented Guba-Sapir conjecture is not addressed.  The group is
non-amenable.

### The A5-iterated tower

The A4 tower ended at level 3 because the next top group has order
4.6e22 and its centralizers cannot be enumerated.  The A5 tower has
the same shape, but its level-2 group is only order 4.6656e10 with 337
classes, so the profile is reachable.  The new engine computes the
class profile through the conjugacy classes of the centralizers
instead of enumerating centralizer elements.  For a class of the top
group `G` with representative `g`, the Burnside average over `C_G(g)`
is computed as

    (1/|C|) * sum over [c] in Cl(C) of |c^C| * c_A^{n_g(c)},

where `n_g(c)` is the number of cycles of `c` on the cycles of `g`.
The weighted histogram of `n_g(c)` depends only on `G`, so one profile
gives the class number of `B wr G` for every base `B`.  The engine
reproduces `k(A4 wr G2) = 3105414` from the A4 level-2 profile, the
known A4 tower level 3 value.

The A5 tower is `G_1 = A5`, `G_2 = A5 wr A5` (order 4.6656e10, 337
classes) and `G_3 = A5 wr G_2` (order 60^31 = 1.3264e55).  The class
numbers and exponents are

| level | order | classes | alpha |
|---|---|---|---|
| 1 | 60 | 5 | 0.3931 |
| 2 | 4.6656e10 | 337 | 0.2369 |
| 3 | 1.3264e55 | 72,523,097,253 | 0.1970 |

The same profile gives the mixed products over the A5 level-2 group:

| base | order | classes | alpha |
|---|---|---|---|
| A4 | 4.4508e37 | 2,240,356,608 | 0.2484 |
| A5 | 1.3264e55 | 72,523,097,253 | 0.1970 |
| PSL(2,7) | 2.0028e66 | 1,431,366,453,288 | 0.1833 |
| A6 | 3.7711e74 | 19,892,900,712,104 | 0.1783 |

The A5 exponent falls from 0.2369 at level 2 to 0.1970 at level 3,
against the A4 fall from 0.3507 to 0.2865.  The A5 exponent is lower
at every level.  Whether it reaches zero remains open, but the level-3
class number now exists at order 1.3e55.  The profile took 6 minutes
and 143 MB.  `a5_tower.g` writes the profile and results, and
`a5_tower_analyze.py` builds `a5_tower.json`.

### Simple-group wreath census

The weighted profile engine also gives a census of finite wreath
products `A wr B` over class-poor simple tops.  Eighteen tops were
profiled (S3 to S7, A4 to A10, PSL(2,7), M11, M12, M22, M23, M24) in
36 seconds, and all 180 base-top pairs were evaluated exactly.  The
five small validations pass: A4 wr S4 = 105, A4 wr S5 = 252,
A5 wr S5 = 506, PSL(2,7) wr S7 = 6372 and A6 wr S6 = 4522.

The lowest exponents are

| pair | order | classes | alpha |
|---|---|---|---|
| A10 wr A10 | 7.0156e68 | 341,341,920 | 0.1239 |
| M12 wr A10 | 1.0909e56 | 11,695,749 | 0.1261 |
| A10 wr A9 | 3.8666e61 | 79,652,928 | 0.1283 |
| A9 wr A10 | 7.0156e58 | 41,608,476 | 0.1295 |
| M12 wr A9 | 1.1479e50 | 3,506,320 | 0.1307 |
| M11 wr A10 | 1.7619e45 | 833,144 | 0.1309 |

The self-wreath sequence falls with the alternating rank: A4 0.3507,
A5 0.2369, A6 0.1922, A7 0.1597, A8 0.1506, A9 0.1342 and A10 0.1239.
M11 is 0.1523, M12 0.1414 and PSL(2,7) 0.2116.  The Matthieu groups
are heavier as tops: the best M23 pair is 0.1639 at order 1e151 and
the best M24 pair is 0.1531 at order 1e102.

The census is the finite-group shadow of the growing-rank mechanism.
The exponent falls as the alternating rank grows, and A10 is the best
top for nearly every base.  The record, A10 wr A10 at order 7.0156e68
with 341,341,920 classes, has a lower exponent than any level-2 pair in
the tower families.  The profiles are in `profiles_census/`, the driver
is `simple_wreath_census.py` and the table is
`simple_wreath_census.json`.

### The A6 tower pipeline

The A6 tower level 3 is the profile of `A6 wr A6` (2,744 classes,
degree 36).  The general sigma-orbit formula computes every class
without GAP's centralizer class enumeration.  For `g = (a; sigma)`,
let `C` run over the cycles of `sigma` and let `P_C` be the product of
the `a`'s around `C`.  The centralizer is an extension of
`K = prod C(P_C)` by
`T = {tau in C_A(sigma) : P_{tau(C)} conjugate to P_C}`.  Along a
`tau`-orbit of sigma-cycles the conjugating products give `q` in
`C(P_C)`, so

    N(g) = (1/|T|) sum_{tau in T}
              prod_{cycles of tau on sigma-cycles} M(P_C),
    M(P) = (1/|C(P)|) sum_{q in C(P)}
              c_B^(cycles of q on cycles of P).

For `sigma = id` this reduces to the base-element formula.  The general
formula was validated against all cached GAP rows (267 at the first
full run and 282 at the timed rerun) with 0 mismatches.  The full
2,744-class pass takes 11 seconds and 17 MB.

The pipeline is reproducible with `./run_a6_tower.sh`:

1. `a6_classgen.py` writes `a6_parallel/classes.tsv` with the 2,744
   representatives, once.
2. `structural_general_formula.py` computes all 2,744 classes, checks
   them against every cached GAP shard row, and writes
   `a6_formula_full.json` and `a6_formula_full.tsv`.

The GAP scripts `a6_tower_parallel.py`, `a6_base_formula.py` and
`a6_hybrid_parallel.py` remain independent cross-checks, with their
class representatives and shards cached under `a6_parallel/` and
`a6_hybrid/`.

The resulting A6 tower is

| level | order | classes | alpha |
|---|---|---|---|
| 1 | 360 | 7 | 0.3306 |
| 2 | 7.8364e17 (360^7) | 2744 | 0.1922 |
| 3 | 8.3370e109 (360^43) | 1,185,821,062,914,350,688 | 0.1644 |

and the mixed products over the A6 level-2 group are

| base | order | classes | alpha |
|---|---|---|---|
| A4 | 5.50e56 | 4.57e12 | 0.2232 |
| A5 | 8.16e81 | 5.37e14 | 0.1798 |
| PSL(2,7) | 1.02e98 | 3.24e16 | 0.1684 |
| A6 | 8.34e109 | 1.19e18 | 0.1644 |
| A7 | 2.19e140 | 5.62e20 | 0.1479 |
| A8 | 7.24e172 | 7.59e25 | 0.1497 |
| M11 | 1.78e158 | 8.46e21 | 0.1386 |
| M12 | 1.26e197 | 5.39e26 | 0.1356 |

The A6 exponent is lower than A5 at every level (0.3306 against
0.3931, 0.1922 against 0.2369, 0.1644 against 0.1970), and the level-3
fall A6 to A5 is from 0.1970 to 0.1644.  The pure tower sequence
A4, A5, A6 at level 3 is 0.2865, 0.1970, 0.1644.

### The A7 tower

The A7 level-3 group is `A7 wr (A7 wr A7)`.  The 22,095 class
representatives of `A7 wr A7` are generated combinatorially: A7 has 9
classes, a class is a decoration of the cycles of `sigma` by the 9
classes modulo the centralizer, the decorations are encoded in base 9,
and a bitset orbit enumeration under the centralizer image produces
the representatives.  The total matches the known `k(A7 wr A7)` =
22,095.  The general sigma-orbit formula then evaluates every class,
and the `cB = 1` normalization returns exactly 22,095.

| level | order | classes | alpha |
|---|---|---|---|
| 1 | 2520 | 9 | 0.2805 |
| 2 | 1.6263e27 (2520^8) | 22,095 | 0.1597 |
| 3 | 7.5828e193 (2520^57) | 1,020,135,896,696,093,192,851,031,685 | 0.1393 |

The mixed products over the A7 level-2 group are

| base | order | classes | alpha |
|---|---|---|---|
| A4 | 1.23e80 | 3.39e16 | 0.2064 |
| A5 | 2.19e114 | 1.55e19 | 0.1679 |
| PSL(2,7) | 1.78e136 | 3.09e21 | 0.1577 |
| A6 | 2.95e152 | 3.31e23 | 0.1543 |
| A7 | 7.58e193 | 1.02e27 | 0.1393 |
| A8 | 1.35e238 | 4.57e33 | 0.1413 |
| M11 | 1.78e218 | 3.39e28 | 0.1307 |
| M12 | 1.35e271 | 5.75e34 | 0.1282 |

The pure level-3 tower sequence is now A4 0.2865, A5 0.1970, A6
0.1644, A7 0.1393, and the level-2 sequence is A4 0.3507, A5 0.2369,
A6 0.1922, A7 0.1597.  The successive level-3 drops are 0.0642, 0.0399,
0.0326 and 0.0251: the exponent keeps falling, but the decrements are
shrinking.  Whether the limit is zero remains open.

The pipeline is reproducible with `./run_a7_tower.sh`:

1. `a7_classgen.py` generates `a7_parallel/a7_classes.tsv` with the
   22,095 representatives, once; later runs reuse the cache when the
   file has 22,095 rows.
2. `structural_general_formula_a7.py` evaluates all 22,095 classes,
   checks the `cB = 1` normalization, and writes
   `a7_formula_full.json` and `a7_formula_full.tsv`.

The A7 utilities are in `a7_lib.py`.  The class representative cache and
the per-class profile are the reusable artifacts.  With the cache in
place, the timed rerun takes 3.15 seconds and 48 MB, and needs no GAP.

### Level 4 and the double-wreath reduction

Level 4 of the A7 tower would seem to require the \(10^{27}\) centralizer
profiles of `G_3`.  The double-wreath identity removes that:

    k(A wr (A wr B)) = sum over classes [h] of B of Z(C_B(h); S),
    Z(C; S) = (1/|C|) sum_{tau in C} S^(cycles of tau on the cycles of h),
    S = sum over classes c of A of M_A(c) = k(A wr A).

The sum runs over the classes of `B`, not over the intermediate wreath
product.  The identity was validated on the C2 tower, where the full
level-4 group has order 32768 and both sides give 230.

For A7, `A = A7`, `B = G_2 = A7 wr A7`, and `S = k(G_2) = 22,095`.  The
sum over the 22,095 classes of `G_2` gives

    k(G_4) =
    456252931825428457252573999068139464743030848406648545937658739416784192150805654848564974122331999549804147364198631937137592915484670911186431336576860294380750241186869044664657067130

of order `2520^400 = 1e1360.56`, with alpha4 = 0.13646.  The A7 tower
exponents are now 0.2805, 0.1597, 0.1393 and 0.1365, and the successive
drops are 0.1208, 0.0204 and 0.0028.  The A7 exponent is nearly flat at
level 4, which points to a positive limit rather than subexponential
growth.

The pipeline is `./run_a7_level4.sh` (cached class representatives plus
`a7_level4.py`); the S-based local averages and the exact result are in
`a7_level4.json`.  The timed rerun takes 2.36 seconds and 34 MB.

### The full level-4 row

The same reduction gives level 4 for A4, A5, A6 and A7.  For every base
the level-3 class number is recomputed from the same `G_2` data, and
`S` is checked against the level-2 class number:

| tower | S = level-2 classes | level-3 check | level-4 classes | level-4 order | alpha4 |
|---|---|---|---|---|---|
| A4 | 78 | 3,105,414 | 7,749,912,163,343,953,325,022,378 | 12^85 | 0.27133 |
| A5 | 337 | 72,523,097,253 | 3.3437e52 | 60^156 | 0.18935 |
| A6 | 2744 | 1.1858e18 | 7.7235e105 | 360^259 | 0.15993 |
| A7 | 22,095 | 1.0201e27 | 4.5625e185 | 2520^400 | 0.13646 |

All four level-3 recomputations are exact and `S` matches the level-2
class number in every case.  The A7 generic run also reproduces the
independent `a7_level4.py` result exactly.

The level-3-to-4 drops are

| tower | level 3 | level 4 | drop |
|---|---|---|---|
| A4 | 0.2865 | 0.27133 | 0.0152 |
| A5 | 0.1970 | 0.18935 | 0.0076 |
| A6 | 0.1644 | 0.15993 | 0.0045 |
| A7 | 0.1393 | 0.13646 | 0.0028 |

The level-4 exponent keeps falling with `n`, but the drops are
shrinking.  The row points to a positive limit, not to subexponential
class growth in the finite towers.  The growing-rank construction
remains the only mechanism with a proof of `k = |G|^{o(1)}`.

The pipeline is `./run_level4_row.sh`; `level4_row.py` writes
`level4_row.json`.  The A4 and A5 `G_2` representatives are cached as
`a4_g2_classes.tsv` and `a5_g2_classes.tsv`; A6 and A7 use their
existing class caches.

## Provenance

The shards use GAP 4.12 or newer, the FR package for the level quotients,
and the `geometry_cohomology_gap` package for `CentralizerSpectrum`.  The
champion tables are read from
`results/searches/cloud_selection/champion_m3.json` and
`champion_m4.json`.  Every shard line records the wall time of its level.
