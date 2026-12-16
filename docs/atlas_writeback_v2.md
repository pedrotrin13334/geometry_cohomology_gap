# Atlas write-back v2 record (additions only)

- Timestamp (UTC): `2026-12-15T16:01:09.076033+00:00`
- Original atlas backup path: `atlas_backup/atlas.sqlite` (unchanged; sha256 `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`)
- Database before v2 write: sha256 `9d566dcca69d0ae34d32c493713370026dc953afa57d1100a33ef5b679cea2ae`
- Database after v2 write: sha256 `156a886260b9d342175a4d850eae9a489ef450a7d15b0deb965107b7ee273fe7`
- Script version: `complexity-profile-framework-v2.0`
- Status: **success** (additions only; no original table/row/column/note modified)

## Safety verification

- Original backup unchanged: `True`.
- All pre-existing tables except `meta` and `framework_notes` re-hashed and identical: **44** tables checked.
- `meta` original keys/values (including v1 key) intact: `True`; v2 note: meta key framework_notes_complexity_profile_v2 already present; left unchanged.
- `framework_notes` existing rows intact: `True`; appended new framework_notes row for v2.

## Tables added in v2

| table | rows |
|---|---:|
| `complexity_profiles_v2` | 605 |
| `profile_fibers_v2` | 49 |
| `region_boxes_v2` | 5 |
| `region_separation_v2` | 10 |
| `projection_residuals_v2` | 514 |
| `generative_parameters_v2` | 22 |
| `projection_sensitivity_v2` | 4 |
| `extrapolation_pilots` | 39 |
| `realization_operator_pilot` | 23 |
| `region_boxes_extended_v2` | 6 |
| `region_separation_extended_v2` | 15 |
| `fibers_extended_v2` | 88 |
| `pilot_generator_verification` | 25 |

## Schema

```sql
CREATE TABLE complexity_profiles_v2 (
          group_id INTEGER PRIMARY KEY,
          k1_v2 INTEGER, k1_norm_v2 REAL,
          k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          k3_level TEXT, k3 REAL,
          branch_depth INTEGER, extension_index INTEGER,
          regular_branch INTEGER, contracting INTEGER, self_replicating INTEGER,
          structural_label TEXT, level_n INTEGER, notes_v2 TEXT,
          computed_at TEXT, script_version TEXT,
          FOREIGN KEY(group_id) REFERENCES presentation(id)
        );
CREATE TABLE profile_fibers_v2 (
          profile_k1 INTEGER, profile_k2 REAL, fiber_size INTEGER,
          group_ids TEXT, mixed_label_flag INTEGER,
          PRIMARY KEY(profile_k1, profile_k2)
        );
CREATE TABLE region_boxes_v2 (
          label TEXT PRIMARY KEY, min_k1 REAL, max_k1 REAL,
          min_k2 REAL, max_k2 REAL, centroid_k1 REAL, centroid_k2 REAL, count INTEGER
        );
CREATE TABLE region_separation_v2 (
          label_a TEXT, label_b TEXT, min_distance REAL, overlap_flag INTEGER,
          PRIMARY KEY(label_a, label_b)
        );
CREATE TABLE projection_residuals_v2 (
          group_id INTEGER PRIMARY KEY, residual REAL,
          nearest_neighbor_id INTEGER, weights_used TEXT
        );
CREATE TABLE generative_parameters_v2 (
          region TEXT, parameter_name TEXT, parameter_range TEXT, profile_changes TEXT
        );
CREATE TABLE projection_sensitivity_v2 (
          variant TEXT PRIMARY KEY, x TEXT, y TEXT, w1 REAL, w2 REAL,
          n INTEGER, median REAL, mean REAL, p95 REAL, max REAL, zero_fraction REAL
        );
CREATE TABLE extrapolation_pilots (
          pilot_id TEXT PRIMARY KEY, name TEXT, family TEXT, construction TEXT,
          degree INTEGER, states_k1_v2 INTEGER, order_text TEXT, group_order_log2 REAL,
          k1_v2 INTEGER, k1_norm_v2 REAL,
          k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          k3_level TEXT, k3 REAL, structural_label TEXT, level_n INTEGER,
          in_seed_set INTEGER, notes TEXT
        );
CREATE TABLE realization_operator_pilot (
          target_k1 INTEGER, target_k2_theta05 REAL, chosen_pilot_id TEXT,
          chosen_group TEXT, datum_construction TEXT, datum_degree INTEGER,
          datum_states INTEGER, actual_k1 INTEGER, actual_k2_theta05 REAL,
          abs_k2_residual REAL, profile_preserved_tol_0_01 INTEGER,
          in_seed_set INTEGER, defined_on_region_grid INTEGER, image_outside_seed INTEGER
        );
CREATE TABLE region_boxes_extended_v2 (
          label TEXT PRIMARY KEY, min_k1 REAL, max_k1 REAL,
          min_k2 REAL, max_k2 REAL, centroid_k1 REAL, centroid_k2 REAL, count INTEGER
        );
CREATE TABLE region_separation_extended_v2 (
          label_a TEXT, label_b TEXT, min_distance REAL, overlap_flag INTEGER,
          PRIMARY KEY(label_a, label_b)
        );
CREATE TABLE fibers_extended_v2 (
          profile_k1 INTEGER, profile_k2 REAL, fiber_size INTEGER,
          group_ids TEXT, mixed_label_flag INTEGER,
          PRIMARY KEY(profile_k1, profile_k2)
        );
CREATE TABLE pilot_generator_verification (
          name TEXT PRIMARY KEY, size_gap TEXT, size_expected TEXT,
          mingen_gap INTEGER, k1_expected INTEGER,
          order_ok INTEGER, mingen_ok INTEGER
        );
```
