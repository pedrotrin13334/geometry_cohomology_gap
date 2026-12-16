# Atlas write-back: seed registry and cross-study tables (additions only)

- Timestamp (UTC): `2026-12-16T01:20:01.674346+00:00`
- Backup: `atlas_backup/atlas.sqlite`, sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555` (unchanged)
- Database before write: sha256 `6bf4ac3e59ff3153c97b5db4609b38bc66ec644d8d4f4d9b098924bc09115045`
- Database after write: sha256 `bc6d6c20d8685072a1902732b7f9bc9a31d5a37b23b6249f1f445ea314cd9b22`
- Script version: `seed-ingestion-v3.0-four-axis`
- Status: **success** (no existing table/row/column/note modified)

## Safety verification

- Existing non-new tables re-hashed identical: 40; meta original keys intact: True; framework_notes existing rows intact: True.
- framework_notes: row already present; left unchanged; meta: meta key framework_notes_four_axis_v3 already present; left unchanged.

## Tables added

| table | rows |
|---|---:|
| `seed_registry` | 46 |
| `seed_cloud` | 601 |
| `cross_study_profiles` | 564 |
| `class_regime_profile_stats` | 11 |
| `prior_candidates_profiles` | 14 |
| `candidate_aim_ranking` | 112 |
| `candidate_direction_proposal` | 1 |

## Safety note for user seeds

Ingested seeds are new explicit constructions recorded in seed_registry; they are
not renamed or injected into the original presentation, level or growth tables.
Existing atlas records are never modified.
