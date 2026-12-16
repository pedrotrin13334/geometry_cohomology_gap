# Atlas write-back: extrapolation direction pilot (additions only)

- Timestamp (UTC): `2026-12-15T16:01:13.821213+00:00`
- Backup path (unchanged): `atlas_backup/atlas.sqlite`, sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`
- Database before write: sha256 `156a886260b9d342175a4d850eae9a489ef450a7d15b0deb965107b7ee273fe7`
- Database after write: sha256 `26e11622681c734aab6cd8ece75b1349c03ab5b7b10fee4e9584457f2a660f01`
- Script version: `complexity-profile-framework-v2.1-extrapolation`
- Status: **success**; no existing table/row/column/note modified.

## Safety verification

- Original backup unchanged: True.
- Pre-existing non-new tables re-hashed identical: 42 verified (excluding meta/framework_notes, whose original rows/keys remained intact: meta=True, framework_notes=True).
- framework_notes: appended new framework_notes row; meta: meta key framework_notes_extrapolation_direction_v1 already present; left unchanged.

## Tables added

| table | rows |
|---|---:|
| `extrapolation_directions` | 2 |
| `extrapolation_direction_groups` | 2 |

## Schema

```sql
CREATE TABLE extrapolation_directions (
          experiment_id TEXT PRIMARY KEY,
          chart TEXT, p1_name TEXT, p1_k1 REAL, p1_k2 REAL,
          p2_name TEXT, p2_k1 REAL, p2_k2 REAL,
          direction_dk1 REAL, direction_dk2 REAL,
          target_k1 REAL, target_k2 REAL,
          datum_chart_family TEXT, datum_params TEXT,
          realized_name TEXT, realized_degree INTEGER, realized_states INTEGER,
          realized_order_text TEXT, realized_k1 REAL,
          realized_k2_theta0 REAL, realized_k2_theta05 REAL, realized_k2_theta1 REAL,
          k2_residual REAL, profile_preserved_tol_0_01 INTEGER,
          in_atlas_seed_set INTEGER, in_pilot_set INTEGER,
          image_outside_seed_and_pilots INTEGER, defined_on_chart_region INTEGER,
          gap_order_verified INTEGER, gap_mingen_verified INTEGER, notes TEXT
        );
CREATE TABLE extrapolation_direction_groups (
          experiment_id TEXT, name TEXT PRIMARY KEY, family TEXT, params_json TEXT,
          degree INTEGER, states INTEGER, k1_v2 INTEGER, order_text TEXT,
          group_order_log2 REAL, k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          structural_label TEXT, root_permutations_json TEXT, sections TEXT,
          target_k1 REAL, target_k2 REAL, residual REAL,
          in_atlas_seed_set INTEGER, in_pilot_set INTEGER, notes TEXT
        );
```
