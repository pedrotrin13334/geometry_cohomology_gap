# Atlas write-back record

- Timestamp (UTC): `2026-12-15T16:00:58.257947+00:00`
- Original atlas database: `results/atlas/atlas.sqlite`
- Backup path: `atlas_backup/atlas.sqlite` (backup created this run: False)
- SHA-256 of original database (backup copy): `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`
- SHA-256 of database before write (current file at start): `5699736aabc7ad06cb2bfbe9c38e623d6e10b24ad1271cef579a1b22bd9d1d86`
- SHA-256 of modified database (`results/atlas/atlas.sqlite`): `9d566dcca69d0ae34d32c493713370026dc953afa57d1100a33ef5b679cea2ae`
- Write-back status: **success**
- Script version: `complexity-profile-framework-1.0`

## Safety verification

No existing table, row, column, view or note was modified or deleted. Every table present in the original backup was re-hashed row-by-row after write-back, and all digests matched (`17` original tables verified: ball_census, fiber_census, growth, level, meta, pair, prediction, presentation, presentation_class, relation, site_level, site_necessity, site_necessity_independent, site_refinement, site_summary, site_value, sweep_fiber).

Existing atlas metadata table `meta`: meta key framework_notes_complexity_profile_v1 already present; left unchanged (additions-only). Existing `meta` rows were not overwritten.

The original backup was created before any write (`atlas_backup/atlas.sqlite`). If this script is rerun, only the seven framework tables are refreshed; the backup is never overwritten.

## Tables added

| table | rows | purpose |
|---|---:|---|
| `complexity_profiles` | 605 | one profile row per atlas presentation (605 rows; additions-only table) |
| `profile_fibers` | 41 | enumerable fibers at 6-decimal profile rounding |
| `region_boxes` | 5 | structural-label bounding boxes and centroids |
| `region_separation` | 10 | pairwise box distances and overlap flags |
| `projection_residuals` | 514 | leave-one-out weighted nearest-point residuals |
| `generative_parameters` | 22 | per-region generative-parameter seed table (no groups generated) |
| `framework_notes` | 1 | timestamped free-text framework summary (including construction-datum discussion) |

## Schema

```sql
CREATE TABLE complexity_profiles (
          group_id INTEGER PRIMARY KEY,
          k1 INTEGER,
          k1_norm REAL,
          k2_theta0 REAL,
          k2_theta05 REAL,
          k2_theta1 REAL,
          k3_level TEXT,
          k3 REAL,
          branch_depth INTEGER,
          extension_index INTEGER,
          regular_branch INTEGER,
          contracting INTEGER,
          self_replicating INTEGER,
          structural_label TEXT,
          level_n INTEGER,
          notes TEXT,
          computed_at TEXT,
          script_version TEXT,
          FOREIGN KEY(group_id) REFERENCES presentation(id)
        );
CREATE TABLE profile_fibers (
          profile_k1 INTEGER,
          profile_k2 REAL,
          fiber_size INTEGER,
          group_ids TEXT,
          mixed_label_flag INTEGER,
          PRIMARY KEY(profile_k1, profile_k2)
        );
CREATE TABLE region_boxes (
          label TEXT PRIMARY KEY,
          min_k1 REAL, max_k1 REAL, min_k2 REAL, max_k2 REAL,
          centroid_k1 REAL, centroid_k2 REAL, count INTEGER
        );
CREATE TABLE region_separation (
          label_a TEXT,
          label_b TEXT,
          min_distance REAL,
          overlap_flag INTEGER,
          PRIMARY KEY(label_a, label_b)
        );
CREATE TABLE projection_residuals (
          group_id INTEGER PRIMARY KEY,
          residual REAL,
          nearest_neighbor_id INTEGER,
          weights_used TEXT
        );
CREATE TABLE generative_parameters (
          region TEXT,
          parameter_name TEXT,
          parameter_range TEXT,
          profile_changes TEXT
        );
CREATE TABLE framework_notes (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          created_at TEXT,
          note TEXT,
          script_version TEXT
        );
```
