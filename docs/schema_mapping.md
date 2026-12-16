# Schema mapping (Step 0)

Primary atlas: `results/atlas/atlas.sqlite`.  Required output columns are those
of `output/profiles_3axis.csv` (18 columns).  Nothing was guessed from a field
name; each mapping was confirmed from `results/atlas/README.md`,
`results/atlas/atlas_db.py`, JSON sources, GAP `FR` constructors, and the
extended-DB notes.

## 1. Required output columns → source / derivation / missing

| required output column | status | atlas source field(s) / derivation |
|---|---|---|
| `group_id` | **DIRECT** | `presentation.id` (integer 1..605; FK used in new tables) |
| `name` | **DIRECT** | `presentation.name` |
| `order_or_growth` | **DIRECT + DERIVED formatting** | `growth.heuristic_label`, `growth.finite`, last `level.order_text`; `alt_A7A6A5` has no `growth` row -> `unknown (no growth row in atlas)`. Format: `finite (atlas finite=1; |G|=...)` or `<heuristic_label> (...; finite=...)` |
| `k1` | **DERIVED** | State complexity $|S|$ extracted from the datum encoding: sweep JSON state count (3/3/2/4 for automata3/3t/2t/4b), champion transducer state count (8/16), `FR.GrigorchukGroups` 4-generator recursion, named FR generator count (2/3/2/2); `AMBIGUOUS`/null for 87 non-automaton presentation-only records (flagged, excluded from cloud) |
| `k1_norm` | **DERIVED** | `k1 / log2(|G|)` for finite records (`growth.finite=1`, last level order) and `k1 / log2(|G_n|)` at `level_n` for infinite records; null when $|G_n|=1$ (normalization 0/0 undefined; 4 trivial records flagged) |
| `k2_theta0` | **DERIVED** | Maximal-subgroup-chain formula at $\theta=0$; level quotient at `level_n`; chain factors computed from exact level order factorization (prime-power theorem / solvable normal-maximal chain; GAP `MaximalSubgroups` verification in `data/gap_maximal_chains.json`); $k_1(Q_i)=$ minimal generator number (user-approved operationalization) = 1 for cyclic prime factors; null/AMBIGUOUS for trivial order 1 |
| `k2_theta05` | **DERIVED** | Same at primary $\theta=1/2$ |
| `k2_theta1` | **DERIVED** | Same at $\theta=1$ |
| `k3_level` | **DERIVED** | `0` for all 518 finite-state automaton records by GNS theorem (no contrary atlas note); `unknown` for 87 flagged non-automaton records (no word-problem level in atlas metadata; not inferred) |
| `k3` | **DERIVED** | $1-2^{-\ell}$: `0.0` for automaton records ($\ell=0$); null for unknown flagged records |
| `branch_depth` | **MISSING** | Branch subgroup $K$ not present in atlas DB/schema/notes as data.  Action: `null` for all records; do not guess |
| `extension_index` | **MISSING** | Same: `K` absent -> `null` for all records |
| `regular_branch` | **DERIVED (partial) / MISSING** | Derived `true` for grigorchuk standard symmetry class (7 records), hanoi3, gs3, fg and `false` for basilica from extended-DB `structural_ledger` + notes; all other records `null` (no statement) |
| `contracting` | **DERIVED (partial) / MISSING** | Derived `true` for Grigorchuk, Hanoi3, Basilica from `FINITE_PRESENTATION_PROBE.md` / `THEORY_NOTES.md` (FR `IsContracting` true; contracting actions include Grigorchuk/Basilica) propagated on their symmetry classes; all others `null` |
| `self_replicating` | **MISSING** | No atlas note or table stores this boolean -> `null` for all records |
| `structural_label` | **MISSING as schema column; DERIVED from evidence-only notes** | `finite-other` if `growth.finite=1`; documented named-group labels from `structural_ledger`/notes propagated over explicit `symmetry` classes; `solvable` if `growth.metabelian=1` plus meta identifications (level-wise caveat); `other` otherwise; `simple` has 0 records. Full provenance string in each row's `notes` and `data/profiles_full.json` |
| `level_n` | **DERIVED** | Largest atlas level $n$ with `order_text != 1` (for finite groups, stabilised last level; for infinite groups largest recorded level quotient, including `ORDERCAP` rows whose exact order is still stored). Null only for flagged non-automaton records |
| `notes` | **DERIVED** | Audit trail: k1 method, level selection, k2 method, full k2 sequence across atlas levels, GNS citation, label provenance, null/missing explanations, flagged non-automaton note |

## 2. Counts for the Step 0 summary

- Required output columns: **18**.
- Directly available from atlas fields: **3** (`group_id`, `name`,
  `order_or_growth`; text of `order_or_growth` reformatted).
- Derived: **12** (`k1`, `k1_norm`, `k2_theta0`, `k2_theta05`, `k2_theta1`,
  `k3_level`, `k3`, `regular_branch`, `contracting`, `structural_label`,
  `level_n`, `notes`).
- Missing / partial: **5** (`branch_depth`, `extension_index`,
  `self_replicating`, `regular_branch`, `contracting`; the last two are
  derived only for documented named groups and null otherwise; `structural_label`
  is missing as a schema column but derived from evidence-only atlas notes;
  `simple` structural region absent).  Missing fields are `null`/`AMBIGUOUS`
  with the record id and explanation, never fabricated.
- Record count: **605** `presentation` rows.
- Field count in `presentation` table: **8** columns; total main-atlas tables
  **17** and views **27**.

## 3. Datum-encoding adaptation

- The atlas stores recipes (`family`, `params`), not an explicit `(S, Phi)`
  column.  Extraction reconstructs the finite-state datum from:
  - JSON `representatives` (`trans`, `outs`) for 144 sweep records;
  - champion transducer JSON for 2 records;
  - `FR.GrigorchukGroups(word)` for 368 generalized Grigorchuk records;
  - named FR constructors for 4 records;
  - tower recipes for 87 records, which are flagged as **not**
    finite-state automaton data (`output/non_automaton_records.csv`).
- The generalized Grigorchuk raw FR MixerMachine has redundant auxiliary
  states; k1 uses the 4-generator recursion (documented in notes and
  `data/extracted_datum.json`), not the internal auxiliary machine size.
- The atlas's `meta`/extended tables contain no branch subgroup $K$; the
  branch-recursion layer is output with `null`s except explicit documented
  booleans.  The branch subgroup was not invented.

## 4. Deliberate ambiguities and how they are recorded

- Trivial level quotient (order 1): `log2|G_n| = 0`, so `k1_norm` and all
  `k2_theta*` are undefined (0/0); records with only order-1 levels
  (4 automaton records) are marked `AMBIGUOUS` in `notes`, have blank
  numeric fields, are listed in `data/cloud_summary.json` under
  `excluded_automaton_rows`, and are not silently dropped from
  `profiles_3axis.csv`.
- Arbitrary maximal subgroup chains can contain non-normal steps; there
  $M_i/M_{i+1}$ is not a group.  Numeric k2 uses normal-maximal chains
  (quotients defined); GAP `MaximalSubgroups` verification and alternative
  chain factor data are recorded in `data/gap_maximal_chains.json`.
- The k1 of a quotient factor is not metric-specified in the prompt.  Per
  user decision, $k_1(Q_i) = d(Q_i)$ = minimal number of generators
  (`MinimalGeneratingSet` in GAP; cyclic prime factors have value 1).
  Because all 518 automaton records have solvable level quotients (degree-2
  binary tree 2-groups and degree-3 tree $\{2,3\}$-groups), all normal
  maximal chains have cyclic prime factors, so
  $k_2^\theta = \Omega(|G_n|)/\log_2|G_n|$ is **independent of $\theta$**
  for every automaton record; this degeneracy is reported in
  `docs/results.md`, not hidden.
