# Atlas v0: sharded invariant fingerprints of self-similar presentations

This directory is the first phase of the invariant atlas described in the
programme.  The atlas is not an enumeration of automata.  It stores a
curated set of presentations together with their level-wise invariant
fingerprints, and it is designed so that every level is written to disk as
soon as it is computed.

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
  the levels-1-3 screen and the level-4 shortlist.
- `shards_scan_c/`, `automata4b_sweep.json`,
  `monitor_scan_c_a4b.log`: the four-state binary C scan.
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
    [states] [alphabet] [batch] [class_cap] [screen_rate]
python3 -u enrich_a4b.py [workers] [nmax] [cap]
python3 -u classpoor_census.py [seconds] [workers] [max_order]
python3 -u classpoor_towers.py [seconds] [workers] [nmax] [cap]
python3 atlas_db.py atlas_v0.json family_sweep.json \
    automata3_sweep.json classpoor_towers.json automata2t_sweep.json \
    automata4b_enriched.json
```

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
is 2.2 MB against 2.9 MB.  The final 561-presentation database is 9.6
MB, a 4.7x reduction, and builds in 2.2 seconds including VACUUM.  The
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

The population is gated on the prefilter.  Only entries with
`may_be_subexponential = 1` receive relations and class rows, because
the request was to spend the relation work on the plausible
non-exponential entries and not on the exponential-like ones.  The
current atlas has zero candidates, so the relation tables are empty by
construction.  The machinery is tested on a copy of the database with a
few entries forced plausible, and it produces the alias and symmetry
maps and both class partitions correctly.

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
0.640, all heuristic_rate.  The remaining small space is the 4,251,528
three-state ternary automata, which needs symmetry reduction before a
full pass.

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

The phase-two conclusion is that class-poor wreath towers reduce the
class exponent but do not cross into subexponential growth at the
measured depth.  The next construction step is the extension recursion
(`ConjugacyLiftProfile`) for the deep class-poor seeds, or a
growing-rank construction whose level quotients are simple-like groups
with `k = |G|^{o(1)}`.

## Provenance

The shards use GAP 4.12 or newer, the FR package for the level quotients,
and the `geometry_cohomology_gap` package for `CentralizerSpectrum`.  The
champion tables are read from
`results/searches/cloud_selection/champion_m3.json` and
`champion_m4.json`.  Every shard line records the wall time of its level.
