# Atlas notes summary (Step 0)

All notes, metadata, free-text columns, READMEs, and documentation in the
package were read before implementing the framework.  This summary records
what the atlas actually encodes and where the prompt's expected fields differ.

## 1. What the atlas contains

- **Primary database** `results/atlas/atlas.sqlite` (schema version 2 in
  `meta.schema`, built 2026-12-11 by `results/atlas/atlas_db.py`; 605
  `presentation` rows, 2,593 `level` rows, 604 `growth` rows, 604 `prediction`
  rows, 3,020 `site_summary` / `site_necessity` rows, 12,390 `site_level`
  rows, 182,106 `pair` rows, 310 construction `relation` rows, 1,208
  `presentation_class` rows, 14 `site_refinement`, plus `ball_census` (498)
  and `fiber_census` (22) and `sweep_fiber` (116) tables, and 27 views).
- **One record** in `presentation` is `id`, `name`, `family`, `params`,
  `source`, `horizon`, `n_levels`, `degree`.  A record is a **presentation
  recipe**, not an explicit group presentation: `family` and `params` select
  how to build it (named FR constructor, generalized Grigorchuk word, Mealy
  automaton sweep representative, wreath tower, alternating tower).
- **Level data** (`level`): for each presentation and level `n`,
  `order_text` (decimal string), `order_bits`, `prime`/`exponent` when the
  order is a prime power, `classes`, `abelian` invariants, `abelian_order`,
  `derived2` = |(G_n)''|, `center`, `spectrum` (centralizer spectrum
  `c:m;...`), `seconds`, `status` (`OK`, `ORDERCAP`, `BALLONLY`).  At level 1
  all 604 presentations with normal level runs have status `OK`; `alt_A7A6A5`
  has only one `n=3` row with status `BALLONLY`.
- **Growth data** (`growth`): order/class/abelian rates, `alpha`,
  `metabelian` (all computed OK level rows have `derived2=1`), `finite`
  (order and class number constant in last two levels), exclusion rules
  (`finite`, `orbit_bound`, `heuristic_rate`), `heuristic_label`,
  `may_be_subexponential`.  `alt_A7A6A5` (id 605) has **no growth row**.
- **Auxiliary information DB** `results/atlas/information/data/atlas_extended.sqlite`
  has the same 604 presentations plus information-layer tables
  (`information_level`, `tree_axis`, `structural_ledger`, `stratified_sample`,
  `family_catalog`, `infinite_constructions`, `growing_rank_axis`, ...).
  It is a derivative and is not modified by this task.  `atlas_info.sqlite`
  is an earlier subset.

## 2. Identifiers and equivalence classes

- `presentation.id` (integer 1..605) is the atlas foreign key used as
  `group_id` throughout (`name` is unique text).
- `presentation_class` has two partitions of the 604 classed presentations:
  - `site` classes (242 classes) = connected components of the zero-separation
    graph of the five-site fingerprints.  The README calls these **empirical**
    merges, not proven isomorphisms.
  - `symmetry` classes (294 classes) = components of the alias and
    letter-symmetry relations; the README calls these explicit construction
    symmetries.
- `relation`: 5 `alias` relations (same GAP construction: `grig012=grig_123`,
  `grig0=grig_1`, `grig01=grig_12`, `grig001=grig_112`, `grig002=grig_113`)
  and 305 `letter_symmetry` relations (primitive-period reduction + letter
  permutation; map stored).
- All 605 presentation rows are processed individually per user decision;
  aliases/symmetry duplicates are retained and fiber inflation from duplicate
  presentations is documented.
- `meta` (61 keys) contains free-text notes including group identifications,
  exact level orders/classes, finite-presentation status, growth observations,
  and proof-status ledgers (`a3_cf9be944d3_identification` = lamplighter
  C2 wr Z; `a2t_lamplighter_profile` corrected metabelian profile;
  `fg_level7` = branch non-solvable; `fg_excluded` intermediate word growth;
  `structural_ledger` notes read from extended DB; etc.).

## 3. How the wreath-recursion datum is encoded (and where it differs from the prompt)

The prompt's datum is a finite state set $S$ with a finite-state wreath
recursion $\Phi: S \to (F(S))^d \rtimes S_d$, plus (if present) a branch
subgroup $K$.  The atlas does **not** store $S$, $\Phi$, or $K$ in columns.
The actual encodings, confirmed from notes, source scripts and JSON, are:

1. **Mealy automata sweeps** (`automata3`, `automata3t`, `automata2t`,
   `automata4b`: 144 records): `results/atlas/*.json` has a
   `representatives` dictionary keyed by record `name` with `trans` (state
   transition table, integers 1..n) and `outs` (root permutation cycle
   strings).  These are explicit finite transducers; the whole state set
   $S$ is the $n$ states ($n=3$ for `automata3`, $3$ for `automata3t`, $2$
   for `automata2t`, $4$ for `automata4b`).  All states generate the group in
   the sweep scripts (`MealyElement` + `ActivityPerm`).
2. **Champions** (`champ_m3`, `champ_m4`: 2 records): explicit transducer
   JSON in `results/searches/cloud_selection/champion_m3.json` and
   `champion_m4.json` (8 and 16 states; `trans`, `out_swap`; `atlas_run.py`
   builds the group from the two generator states 0/1, whose sections
   reference the full state set).  k1 uses the full 8/16 states, which the
   atlas README explicitly calls "8 states"/"16 states".
3. **Generalized Grigorchuk family** (`generalized_grigorchuk`: 368 records):
   `params`/names encode words over `{1,2,3}`; the JSON-free construction is
   `FR.GrigorchukGroups(word)` (for the v0 rows the exact setups are in
   `results/atlas/atlas_run.py`: `grig012 -> [1,2,3]`, `grig0 -> [1]`,
   `grig01 -> [1,2]`, `grig001 -> [1,1,2]`, `grig002 -> [1,1,3]`; for
   `family_sweep` rows the digits of `grig_<word>`).  FR returns a
   4-generator self-similar group (states a,b,c,d) for every word; the raw
   `GrigorchukMachines(word)` MixerMachine has auxiliary states (observed
   `2 + 3*len(word)` for the inspected words, including trivial states) and
   is not minimized, so k1 uses the 4-state generating recursion and the
   raw auxiliary state count is recorded in `data/extracted_datum.json`.
4. **Named FR groups** (`basilica`, `hanoi3`, `gs3`, `fg`: 4 records):
   named FR constructors `BasilicaGroup`, `HanoiGroup(3)`,
   `GuptaSidkiGroups(3)`, `FabrykowskiGuptaGroups(3)` with 2, 3, 2, 2
   generators respectively (confirmed in GAP; underlying FR Mealy machines
   store 3, 4, 4, 3 states including the trivial identity / inverse state).
   k1 uses the generator/state list size 2, 3, 2, 2; the identity state
   included by FR's internal representation is not counted as a state.
5. **Presentation-only tower records** (87 records, **not** finite-state
   automaton data in the atlas):
   - `wreath_tower` (86 records, names `tw_<degree>_<index>`): generated by
     `results/atlas/classpoor_towers.py` as finite iterated wreath products
     $G_1=A=\mathrm{TransitiveGroup}(d,i)$, $G_n=A \wr G_{n-1}$.  This is a
     tower recipe, not a stored finite-state recursion $(S,\Phi)$.
     `classpoor_towers.py` describes the tower as level quotients of a
     self-similar closure, but no finite automaton datum is given or stored.
   - `alternating_tower` (`alt_A7A6A5`, id 605): presentation-only row with
     `params=A7wrA6wrA5`, source `alt_growing_exact_classes`, one level row
     `n=3`, order only (`BALLONLY`, 388 bits), no growth row.  This is the
     finite level-3 alternating wreath product record, not a finite-state
     recursion.
   These 87 records are flagged in `output/non_automaton_records.csv` and
   excluded from the 2-axis cloud; they are never silently converted.

**Branch subgroup $K$:** not stored anywhere in the atlas database.  The
extended-DB `structural_ledger` and notes state branch facts for five named
groups (Grigorchuk regular branch over $K=\langle(ab)^2\rangle^G$ index 16,
Hanoi3 regular branch, GS3 regular branch over $G'$, FG regular branch over
$[G,G]$, Basilica weakly branch over $B'$ not branch), but no usable
subgroup elements/representation are present in the schema.  Therefore
`branch_depth`, `extension_index` are `null` for every record, and
`regular_branch`, `contracting` are recorded only for those named groups
where notes state them; `self_replicating` is `null` everywhere (no atlas
note states it).  No guessing.

## 4. Structural type, order and growth notes

- There is **no per-record structural-type column**.  Evidence available:
  - `growth.finite=1` for 32 automata-sweep records -> labelled `finite-other`
    (precedence over solvable).
  - `structural_ledger` (extended DB) + notes: grigorchuk (standard,
    `grig012` and its explicit symmetry class 45 of 7 presentations),
    basilica (weakly branch, **not** branch), hanoi3, gs3, fg (branch /
    regular branch) -> labelled `self-similar-branch` or
    `self-similar-nonbranch`; propagation only along the explicit
    `symmetry` presentation class.
  - `growth.metabelian=1` for 84 non-finite automaton records (and finite
    ones, where `finite-other` takes precedence) plus meta identifications
    of lamplighter/metabelian profiles -> labelled `solvable` under the
    evidence-only policy, with the caveat that the atlas flag is level-wise
    (`derived2=1` at all computed OK levels).
  - No atlas record is documented as simple -> `simple` has 0 cloud records.
  - All remaining infinite finite-state automaton records -> `other`
    (unlabelled structural type, not guessed).
- `order_or_growth` uses the atlas `growth.heuristic_label` and `finite` flag
  (or "unknown (no growth row)" for `alt_A7A6A5`).  Level statuses
  `ORDERCAP` (114 rows) mean the class computation stopped at the order cap,
  not that the order is unknown: `order_text` is still recorded and exact.
  `BALLONLY` (1 row) has order only.
- Note the atlas README calls some named families "non-automaton families"
  (generalized Grigorchuk classes, alternating wreath towers, growing-rank,
  branch groups, fiber tower, free-like Aleshin) in the information-campaign
  taxonomy (`STRATIFIED_SAMPLE.md`).  That is a **different** sense from the
  automaton-group datum: mathematically the generalized Grigorchuk and named
  FR branch groups are finite-state automaton groups with FR constructors.
  For this framework the datum-encoding criterion is used (finite-state
  recursion present = 518 records).

## 5. Decidability / word problem notes

- The atlas contains no per-record word-problem Turing level.  Individual
  `meta` notes mention finite presentability or non-finite presentability
  for some named/family constructions (e.g., `a3_cf9be944d3_finitely_presented
  = no`, infinite-constructions L-presentations, Grigorchuk not finitely
  presented).  Finite presentability is not implied by state complexity and
  is not used here.
- For all 518 finite-state automaton records, $\ell = 0$ and $k_3 = 0$ by
  the Grigorchuk–Nekrashevych–Sushchanskii theorem (word problem decidable
  for automaton groups); no atlas note contradicts this.
- For the 87 presentation-only records, the atlas supplies no word-problem
  Turing level, so `k3_level = unknown` and `k3` is null; they are excluded
  from the $k_3$ collapse claim.

## 6. Other warnings found in the notes

- Atlas data are presentation-level in several places: Gibbs barcodes and
  generating-tuple data are presentation-level, not group invariants; site
  classes are empirical not proven isomorphisms.
- `grig001` and `grig002` are equal at computed levels; aliases listed above.
- `alt_A7A6A5` was added after the 604-record build used by the extended DB;
  it has no growth row and no class row.
- Existing information-layer "three axes" ($\alpha, \iota, q$) in
  `THEORY_NOTES.md` are a different framework from the prompt's
  $(k_1, k_2^\theta, k_3)$ axes; no existing tables or notes are overwritten.
