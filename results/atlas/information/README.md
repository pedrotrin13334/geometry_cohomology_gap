# Computational geometric-information cohomology

This folder contains the package-side computations for the computational paper:
the expanded atlas, the three-axis information theory, the scripts, and the
stored logs.

The paper drafts live in the separate `computational_paper` repository.

## Read first

- `THEORY_NOTES.md`: the three-axis information geometry, the formal bounds,
  the conjectures, the empirical findings, and the status ledger.
- `PLAN.md`: the plan for the computational paper.
- `data/EXPANSION_NOTES.md`: the first atlas expansion, the fine orbital
  cover, the extension and residual-loss results, and the deep hubs.
- `data/CACHE.md`: what is cached, how to rebuild, and how to add a layer.

## Rebuild the atlas

```bash
python3 scripts/build_all.py
```

This rebuilds `data/atlas_info.sqlite` and `data/atlas_extended.sqlite` from
the stored logs in a few seconds. It does not rerun GAP.

## Main queries

```sql
select * from v_tree_axis;
select * from v_growing_rank_axis;
select * from v_fisher_path;
select * from v_fisher_path_points;
select * from v_fisher_metric;
select * from v_computation_log;
```

## Layout

- `scripts/`: the GAP and Python scripts.
- `data/`: the raw logs, TSV and JSON tables, and the rebuilt SQLite atlases.
- `notes/`: the theory notes and the paper plan.

## Scripts

- `scripts/information_layer.py`: class entropy, expected defect, and the
  information layer.
- `scripts/site_information.py`: the five-site information decomposition.
- `scripts/build_information_atlas.py`: the fine orbital fingerprint and
  the pair patterns.
- `scripts/extension_actions_families.g`,
  `scripts/extension_actions_small.g`,
  `scripts/extension_actions_mealy.g`: extension action defects.
- `scripts/residual_loss_profile.g`,
  `scripts/residual_loss_families.g`: transport loss profiles.
- `scripts/export_level_actions.g`,
  `scripts/export_hard_families.g`: level actions for the Gibbs
  computations.
- `scripts/gibbs_entropy.py`: Gibbs entropy, heat capacity, Kubo-Mori,
  and spectral eigenvalues.
- `scripts/growing_rank_fixed.py`: the fixed-generator growing-rank
  three-axis family.
- `scripts/fisher_path.py`: the Gaussian Fisher metric and the level-curve
  lengths.
- `scripts/build_all.py`: rebuild every table from the cached logs.

## Status

The exact identities are proved in Papers A and B. The three-axis hierarchy,
the extension-class bound, the cloud-Gibbs domination, and the information
conservation statements are empirical or conjectural, as recorded in
`THEORY_NOTES.md`. The Gibbs coordinate is presentation-level until the
canonical orbital complex replaces the generating-set-dependent Laplacian.
