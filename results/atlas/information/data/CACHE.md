# Atlas cache

The expensive GAP computations are stored. The Python build reads the stored
logs and tables. It does not rerun GAP.

## Rebuild

```bash
python3 scripts/build_all.py
```

This rebuilds `data/atlas_info.sqlite` and `data/atlas_extended.sqlite` from
the cached logs in a few seconds. The order is:

1. `build_information_atlas.py`: class entropy, expected defect, site
   information, fine orbital, pair patterns.
2. `build_extended_atlas.py`: extension actions, level extension table,
   family residual loss, section profile prefix.
3. `build_deep_hubs.py`: deep-level and champion profiles.
4. `build_gibbs_atlas.py`: Gibbs entropy, heat capacity, Kubo-Mori and
   spectral eigenvalues.
5. `build_tree_axis.py` and `build_growing_rank_atlas.py`: the three-axis
   profile and the fixed-generator growing-rank family.
6. `fisher_path.py`: the Gaussian Fisher metric and the level-curve lengths.
7. `build_atlas_registry.py`: canonical orbital complex and the computation
   registry.

## What is cached

| layer | raw log | table |
|---|---|---|
| information level | `data/information_level.tsv` | `information_level` |
| site information | `data/site_information.json` | `site_information` |
| fine orbital | `data/atlas_info.sqlite` | `orbital_fine`, `pair_fine`, `pattern_fine` |
| tower residual loss | `data/residual_loss_raw.log` | `residual_loss`, `residual_loss_dist` |
| family residual loss | `data/residual_loss_families_raw.log` | `residual_loss_families` |
| extension action | `data/extension_action_raw.log` | `extension_action` |
| extension cocycle | `data/extension_site_raw.log`, `data/basilica_twist_raw.log` | `extension_level` |
| section prefix | `data/section_profile_raw.log` | `section_profile_prefix` |
| deep hubs | `data/deep_hubs_raw.log`, `data/deep2_raw.log` | `deep_hubs` |
| champion deep | `data/champ_deep_raw.log` | `deep_hubs` |
| orbital complex | `data/orbital_rare2_raw.log` | `orbital_complex` |
| Gibbs entropy | `data/gibbs_entropy.tsv`, `data/gibbs_entropy.json` | `gibbs_entropy`, `spectral_eigenvalues` |
| Fisher path | `data/fisher_path.tsv`, `data/fisher_path.json` | `fisher_path`, `fisher_path_points`, `fisher_metric` |

## Add a new computation

1. Run the GAP script and write a raw log in `data/`.
2. Add a parser function in the relevant build script.
3. Create the table and a view.
4. Add a row to `computation_log` with the script, raw log, table and status.
5. Run `python3 scripts/build_all.py`.

The `computation_log` table is the registry. Query it with:

```sql
select * from v_computation_log;
```

## What is not cached

The canonical atlas `results/atlas/atlas.sqlite` is the upstream data. The
expanded atlas copies it. If the canonical atlas is rebuilt, rerun
`build_all.py`.

The `prefix` and `partial` rows are stored as such. Do not treat a prefix
minimum as a global certificate, and do not treat a partial residual loss
table as complete.
