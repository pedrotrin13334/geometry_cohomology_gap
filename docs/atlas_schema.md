# Atlas schema (Step 0)

Primary database: `results/atlas/atlas.sqlite`
sha256: `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`

## Tables, columns, types, keys, row counts

### `ball_census` (498 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `source` | TEXT | 0 | 0 |
| `model` | TEXT | 0 | 0 |
| `R` | INTEGER | 0 | 0 |
| `ball` | INTEGER | 0 | 0 |
| `invariant` | TEXT | 0 | 0 |
| `count` | INTEGER | 0 | 0 |
| `note` | TEXT | 0 | 0 |

### `fiber_census` (22 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `mode` | TEXT | 0 | 0 |
| `N` | INTEGER | 0 | 0 |
| `R` | INTEGER | 0 | 0 |
| `ball` | INTEGER | 0 | 0 |
| `types` | INTEGER | 0 | 0 |
| `max_fiber` | INTEGER | 0 | 0 |
| `mean_fiber` | REAL | 0 | 0 |
| `beta` | REAL | 0 | 0 |
| `gamma_max` | REAL | 0 | 0 |
| `gamma_mean` | REAL | 0 | 0 |
| `margin_max` | REAL | 0 | 0 |
| `note` | TEXT | 0 | 0 |

### `growth` (604 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 0 | 1 |
| `n_anchor` | INTEGER | 0 | 0 |
| `n_window` | INTEGER | 0 | 0 |
| `order_rate` | REAL | 0 | 0 |
| `class_rate` | REAL | 0 | 0 |
| `class_rate_prev` | REAL | 0 | 0 |
| `abelian_rate` | REAL | 0 | 0 |
| `alpha` | REAL | 0 | 0 |
| `alpha_trend` | REAL | 0 | 0 |
| `abelian_order` | TEXT | 0 | 0 |
| `derived_order` | TEXT | 0 | 0 |
| `orbit_ratio` | REAL | 0 | 0 |
| `metabelian` | INTEGER | 0 | 0 |
| `finite` | INTEGER | 0 | 0 |
| `excluded` | INTEGER | 0 | 0 |
| `excluded_reason` | TEXT | 0 | 0 |
| `may_be_subexponential` | INTEGER | 0 | 0 |
| `heuristic_label` | TEXT | 0 | 0 |
| `confidence` | REAL | 0 | 0 |
| `alpha_g` | REAL | 0 | 0 |
| `abelian_rank` | INTEGER | 0 | 0 |

### `level` (2593 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 1 | 1 |
| `n` | INTEGER | 1 | 2 |
| `order_text` | TEXT | 1 | 0 |
| `order_bits` | INTEGER | 0 | 0 |
| `prime` | INTEGER | 0 | 0 |
| `exponent` | INTEGER | 0 | 0 |
| `classes` | INTEGER | 0 | 0 |
| `abelian` | TEXT | 0 | 0 |
| `abelian_order` | TEXT | 0 | 0 |
| `derived2` | INTEGER | 0 | 0 |
| `center` | INTEGER | 0 | 0 |
| `spectrum` | TEXT | 0 | 0 |
| `seconds` | REAL | 0 | 0 |
| `status` | TEXT | 0 | 0 |

### `meta` (61 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `key` | TEXT | 0 | 1 |
| `value` | TEXT | 0 | 0 |

### `pair` (182106 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `a` | INTEGER | 1 | 1 |
| `b` | INTEGER | 1 | 2 |
| `level_growth` | INTEGER | 1 | 0 |
| `cloud` | INTEGER | 1 | 0 |
| `extension` | INTEGER | 1 | 0 |
| `orbital` | INTEGER | 1 | 0 |
| `gibbs` | INTEGER | 1 | 0 |
| `nc_level_growth` | INTEGER | 1 | 0 |
| `nc_cloud` | INTEGER | 1 | 0 |
| `nc_extension` | INTEGER | 1 | 0 |
| `nc_orbital` | INTEGER | 1 | 0 |
| `nc_gibbs` | INTEGER | 1 | 0 |

### `prediction` (604 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 0 | 1 |
| `n_last` | INTEGER | 0 | 0 |
| `n_window` | INTEGER | 0 | 0 |
| `rate_obs` | REAL | 0 | 0 |
| `rate_lin` | REAL | 0 | 0 |
| `rate_quad` | REAL | 0 | 0 |
| `rate_pred` | REAL | 0 | 0 |
| `rate_lo` | REAL | 0 | 0 |
| `rate_hi` | REAL | 0 | 0 |
| `lambda_pred` | REAL | 0 | 0 |
| `doubling_levels` | REAL | 0 | 0 |
| `k_last` | INTEGER | 0 | 0 |
| `k_pred` | REAL | 0 | 0 |
| `trend` | TEXT | 0 | 0 |
| `model` | TEXT | 0 | 0 |
| `r2_lin` | REAL | 0 | 0 |
| `r2_quad` | REAL | 0 | 0 |
| `alpha_hat` | REAL | 0 | 0 |
| `rate_power` | REAL | 0 | 0 |
| `r2_power` | REAL | 0 | 0 |
| `rate_derived` | REAL | 0 | 0 |
| `slack_rate` | REAL | 0 | 0 |
| `rate_floor_meta` | REAL | 0 | 0 |
| `rate_eventual` | REAL | 0 | 0 |
| `floor_binds` | INTEGER | 0 | 0 |
| `confidence` | REAL | 0 | 0 |

### `presentation` (605 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `id` | INTEGER | 0 | 1 |
| `name` | TEXT | 1 | 0 |
| `family` | TEXT | 0 | 0 |
| `params` | TEXT | 0 | 0 |
| `source` | TEXT | 0 | 0 |
| `horizon` | INTEGER | 0 | 0 |
| `n_levels` | INTEGER | 0 | 0 |
| `degree` | INTEGER | 0 | 0 |

### `presentation_class` (1208 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 1 | 1 |
| `kind` | TEXT | 1 | 2 |
| `class_id` | INTEGER | 1 | 0 |
| `class_size` | INTEGER | 1 | 0 |
| `representative_id` | INTEGER | 0 | 0 |

### `relation` (310 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `source_id` | INTEGER | 1 | 1 |
| `target_id` | INTEGER | 1 | 2 |
| `kind` | TEXT | 1 | 3 |
| `scope` | TEXT | 1 | 0 |
| `level` | INTEGER | 1 | 4 |
| `directed` | INTEGER | 1 | 0 |
| `evidence` | TEXT | 0 | 0 |
| `map` | TEXT | 0 | 0 |
| `detail` | TEXT | 0 | 0 |

### `site_level` (12390 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 1 | 1 |
| `n` | INTEGER | 1 | 2 |
| `site` | TEXT | 1 | 3 |
| `value_id` | INTEGER | 1 | 0 |

### `site_necessity` (3020 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 1 | 1 |
| `site` | TEXT | 1 | 2 |
| `witnesses_full` | INTEGER | 1 | 0 |
| `witnesses_provisional` | INTEGER | 1 | 0 |
| `example_a` | INTEGER | 0 | 0 |
| `example_b` | INTEGER | 0 | 0 |

### `site_necessity_independent` (360 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 1 | 1 |
| `site` | TEXT | 1 | 2 |
| `witnesses` | INTEGER | 1 | 0 |
| `example_a` | INTEGER | 0 | 0 |
| `example_b` | INTEGER | 0 | 0 |

### `site_refinement` (14 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `metric` | TEXT | 0 | 1 |
| `value` | INTEGER | 0 | 0 |

### `site_summary` (3020 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `presentation_id` | INTEGER | 1 | 1 |
| `site` | TEXT | 1 | 2 |
| `kind` | TEXT | 1 | 0 |
| `populated` | INTEGER | 1 | 0 |
| `fires` | INTEGER | 0 | 0 |
| `n_levels` | INTEGER | 0 | 0 |
| `signature` | TEXT | 0 | 0 |
| `digest` | TEXT | 0 | 0 |

### `site_value` (1618 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `id` | INTEGER | 0 | 1 |
| `site` | TEXT | 1 | 0 |
| `sig` | TEXT | 1 | 0 |
| `payload` | TEXT | 0 | 0 |
| `digest` | TEXT | 1 | 0 |

### `sweep_fiber` (116 rows)

| column | type | notnull | pk |
|---|---|---:|---:|
| `family` | TEXT | 0 | 0 |
| `name` | TEXT | 0 | 0 |
| `states` | INTEGER | 0 | 0 |
| `alph` | INTEGER | 0 | 0 |
| `idx` | INTEGER | 0 | 0 |
| `level` | INTEGER | 0 | 0 |
| `R` | INTEGER | 0 | 0 |
| `ball` | INTEGER | 0 | 0 |
| `types` | INTEGER | 0 | 0 |
| `max_fiber` | INTEGER | 0 | 0 |
| `mean_fiber` | REAL | 0 | 0 |
| `beta` | REAL | 0 | 0 |
| `gamma_max` | REAL | 0 | 0 |
| `margin` | REAL | 0 | 0 |
| `last_ratio` | REAL | 0 | 0 |
| `capped` | INTEGER | 0 | 0 |
| `faithful` | INTEGER | 0 | 0 |

## Views (27)

`v_all_group_sites_necessary`, `v_all_independent_sites_necessary`, `v_all_sites_firing`, `v_all_sites_necessary`, `v_all_sites_populated`, `v_all_sites_provisionally_necessary`, `v_candidates`, `v_candidates_rates`, `v_class_members`, `v_excluded`, `v_group_classes`, `v_group_five_site`, `v_group_relation_counts`, `v_group_relations`, `v_group_sites`, `v_growth`, `v_growth_full`, `v_independent_site_coverage`, `v_independent_site_witness`, `v_pair_summary`, `v_predictions`, `v_relations`, `v_site_levels`, `v_site_refinement`, `v_site_separation`, `v_site_summary`, `v_site_witness`

## Row-count summary

| table | rows |
|---|---:|
| `ball_census` | 498 |
| `fiber_census` | 22 |
| `growth` | 604 |
| `level` | 2593 |
| `meta` | 61 |
| `pair` | 182106 |
| `prediction` | 604 |
| `presentation` | 605 |
| `presentation_class` | 1208 |
| `relation` | 310 |
| `site_level` | 12390 |
| `site_necessity` | 3020 |
| `site_necessity_independent` | 360 |
| `site_refinement` | 14 |
| `site_summary` | 3020 |
| `site_value` | 1618 |
| `sweep_fiber` | 116 |

## Notes on the schema

- `presentation` is the record table: 605 rows; `family`, `params`, `source`, `horizon`, `n_levels`, `degree` are the recipe metadata. There is no explicit `state_set`, `recursion`, `structural_type`, `branch_subgroup`, or `word_problem_level` column.
- `level` has 2,593 rows for 605 presentations (levels 1..6; 1 row for `alt_A7A6A5` at n=3 with status `BALLONLY`). `order_text` stores the order as decimal text; `prime`/`exponent` are populated when the order is a prime power (2,306 rows) and NULL otherwise (287 rows).
- `growth` has 604 rows (one presentation, `alt_A7A6A5`, id 605, has no growth row). `finite`, `metabelian`, `heuristic_label`, `excluded_reason` are atlas-derived fields.
- `presentation_class` stores `site` (242 classes) and `symmetry` (294 classes) partitions of the 604 presentations that have class rows (the 605th `alt_A7A6A5` has no class row).
- `relation` has 5 `alias` and 305 `letter_symmetry` construction relations.
- `meta` has 61 key/value free-text notes; `info` notes and markdown files provide the structural/branch statements used for evidence-only labels.
