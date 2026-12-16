# Atlas discovery (Step 0)

- Working directory: `/home/pedro/Documents/code/geometry_cohomology_gap`
- Discovery timestamp (UTC): `2026-12-15T16:00:57.899012+00:00`
- Selected primary atlas database: `results/atlas/atlas.sqlite`
- Format: SQLite 3 database (tables + 27 views).

## Databases and data files found

| path | exists | size (bytes) | sha256 | role |
|---|---:|---:|---|---|
| `results/atlas/atlas.sqlite` | yes | 13332480 | `5699736aabc7ad06cb2bfbe9c38e623d6e10b24ad1271cef579a1b22bd9d1d86` | main group atlas (schema 2): presentations, levels, growth, five-site layer |
| `results/atlas/information/data/atlas_extended.sqlite` | yes | 26673152 | `752b0be23fe2fe316eaa7ee98d8c5be7e9aa84cb3145cc88dee7d1e6990fe45a` | information-layer derivative atlas (604 presentations + auxiliary tables) |
| `results/atlas/information/data/atlas_info.sqlite` | yes | 16310272 | `65114684776bfafc96ec6de5152b1f70dbbb57207dae6ba391987093819d9424` | earlier information-layer build (604 presentations; subset of extended) |
| `results/atlas/information/data/atlas_extended.sqlite.bak_20261212` | yes | 26533888 | `9661aaad694eddccd98aef9aacd096d2ef61f57ab0272ebf77b9c716be8b0cba` | old backup (not used) |
| `results/atlas/information/data/atlas_extended.sqlite.bak_overnight_20261212` | yes | 26652672 | `27da9f8b2c75aa818fa56742dd767f969b48cb309893c3e9b55282246f9dc03e` | old backup (not used) |
| `results/atlas/information/data/sweep.sqlite` | yes | 6094848 | `9b557ff08e9267a2dc217d150749e228c0c3013d68c8b295fc0e5db8eaff4ba8` | sweep working DB (not the group atlas) |
| `results/atlas/information/data/q_pass.sqlite` | yes | 126976 | `04eb18ade75b57285a90af0508011d2db6f9e0a1d016ffbcb064d8cb22c33690` | q-pass working DB (not the group atlas) |

## Why `results/atlas/atlas.sqlite` is the primary atlas

- It is the atlas built by `results/atlas/atlas_db.py` from the curated presentation JSON sources (`atlas_v0.json`, `family_sweep.json`, `automata3_sweep.json`, `classpoor_towers.json`, `automata2t_sweep.json`, `automata4b_enriched.json`, `automata_3_3_enriched.json`, plus the later `alt_A7A6A5` row).
- It carries 605 `presentation` rows (the largest and most recent build; extended/info DBs carry 604 of the same rows), 2,593 `level` rows and 604 `growth` rows.
- `results/atlas/information/data/atlas_extended.sqlite` is a derivative information-layer DB with the same 604 presentation rows plus analytic tables; it is used as supplemental notes/metadata only, not modified.

## JSON / source data inspected for datum extraction

- `results/atlas/automata3_sweep.json` (42 representatives, explicit `trans`/`outs`)
- `results/atlas/automata4b_enriched.json` (25 representatives, explicit `trans`/`outs`)
- `results/atlas/automata_3_3_enriched.json` (43 representatives, explicit `trans`/`outs`)
- `results/atlas/automata2t_sweep.json` (34 representatives, explicit `trans`/`outs`)
- `results/searches/cloud_selection/champion_m3.json` and `champion_m4.json` (explicit 8-state and 16-state Mealy transducers)
- `results/atlas/atlas_run.py` (named FR constructors and champion setup) and `results/atlas/family_sweep.py` (generalized Grigorchuk word naming)
- `results/atlas/classpoor_towers.py` (iterated wreath-product tower recipe for `tw_*`)
- `results/atlas/alt_growing_exact_classes.py` (alternating tower W_3 record)

## Notes / documentation files read

- `README.md`, `results/atlas/README.md` (1,793 lines; full atlas protocol and schema),
- `results/atlas/information/README.md` and `notes/*.md` (THEORY_NOTES, PLAN, AXIS_AUDIT_2026-12-12, THEORY_MAP_DRAFT, PROPERTY_MAP, SOLVER_CHECK, INFINITE_GROUP_MAP, ORDER32_PROFILE_SCAN),
- `results/atlas/information/data/*.md` (99 notes, notably STRUCTURAL_LEDGER, COMPLEXITY, STRATIFIED_SAMPLE, FAMILY_LANDSCAPE, CAMPAIGN_REPORT, INFINITE_CONSTRUCTIONS, FINITE_PRESENTATION_PROBE, EXPANSION_NOTES, CACHE),
- `results/atlas/ATLAS_SYNTHESIS.md`, `GENERAL_PATH.md`, `GENERAL_PLAN.md`,
- `results/literature_survey.md`, `results/logbook.md`, `results/README.md`,
- SQLite `meta` table (61 key/value notes in the main atlas) and the extended DB metadata/structural tables.

## Outputs added for this task (additions only)

- `data/`, `scripts/`, `output/`, `docs/` created at the working-directory root.
- Original database backed up to `atlas_backup/atlas.sqlite` before any write; new tables and notes are recorded in `docs/atlas_writeback.md`.
