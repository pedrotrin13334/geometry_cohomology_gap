# Computational geometric-information cohomology

This folder contains the package-side computations for the computational paper:
the expanded atlas, the three-axis information theory, the scripts, and the
stored logs.

The paper drafts live in the separate `computational_paper` repository.

## Read first

- `notes/THEORY_NOTES.md`: the three-axis information geometry, the formal
  bounds, the conjectures, the empirical findings, and the status ledger.
- `notes/PLAN.md`: the plan for the computational paper.
- `data/EXPANSION_NOTES.md`: the first atlas expansion, the fine orbital
  cover, the extension and residual-loss results, and the deep hubs.
- `data/CAMPAIGN_REPORT.md`: the 86-family campaign, the alpha-iota
  trade-off, the Pareto frontier, and the fiber tower.
- `data/CRITIQUE_LEDGER.md`: the five-expert critique ledger with priorities,
  statuses, evidence, and completion criteria.
- `data/OPERATOR_BRIDGE.md`: the KMS/Bernoulli comparison, the C*-algebraic
  status of the three axes, and the Miller-Steinberg homology/K-theory.
- `data/SPECTRAL_ATLAS.md`, `data/SPECTRAL_BRIDGE.md`: the KNS level
  measures, the Kesten gaps and the Gibbs/Kesten and Fisher/Kesten
  separations.
- `data/STRUCTURAL_LEDGER.md`, `data/COMPLEXITY.md`: branch and
  just-infinite status, and the explicit complexity bounds.
- `data/STRATIFIED_SAMPLE.md`: the balanced sample with 24 infinite families
  against 13 automata.
- `data/P_LOCAL_WREATH.md`: the first pro-p wreath experiment, comparing
  `UT_3(F_p) wr Q_n` with the symmetric-top and alternating-top variants.
- `data/PRO_P_IWAHORI_WREATH.md`: the pro-p Iwahori model on the projective
  line, which is also class-rich.
- `data/PRO_P_SELF_SIMILAR.md`: the pro-p self-similar unitriangular and
  congruence families.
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
select * from v_campaign_index limit 20;
select * from v_campaign_family;
select * from v_fiber_tower;
select * from v_cocycle_histogram;
select * from kms_comparison;
select * from operator_invariants;
select * from groupoid_homology;
select * from spectral_atlas where name='grigorchuk';
select * from structural_ledger;
select * from a_tower_spectrum;
select * from stratified_sample;
select * from p_local_wreath where variant='UT3_Q';
select * from pro_p_iwahori_wreath;
select * from pro_p_self_similar;
select * from critique_ledger where status != 'satisfied';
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
- `scripts/make_campaign_export.py`, `scripts/campaign_gibbs.py`,
  `scripts/make_campaign_extension.py`, `scripts/build_campaign_atlas.py`:
  the 65-automata and 13-Grigorchuk campaign.
- `scripts/build_fiber_tower_actions.py`, `scripts/fiber_tower_gibbs.py`,
  `scripts/fiber_tower_extension.g`, `scripts/build_fiber_tower_atlas.py`:
  the level-3 fiber tower.
- `scripts/cocycle_histogram.g`, `scripts/build_cocycle_histogram.py`: the
  section-averaged cocycle histogram and entropy.
- `scripts/extension_bound_search.g`, `scripts/build_extension_bound.py`: the
  small-group search for the extension-class bound and its correction.
- `scripts/kms_comparison.py`, `scripts/build_operator_bridge.py`: the
  KMS/Bernoulli comparison, the C*-algebraic status of the axes, and the
  Miller-Steinberg homology/K-theory.
- `scripts/spectral_atlas.py`, `scripts/build_spectral_bridge.py`: the KNS
  level measures, the Kesten gaps and the spectral separations.
- `scripts/build_complexity.py`, `scripts/build_structural_ledger.py`,
  `scripts/build_a_tower_spectra.py`, `scripts/build_stratified_sample.py`:
  the complexity table, the structural ledger, the A4 to A6 level-2 spectra
  and the balanced sample.
- `scripts/p_local_wreath.g`, `scripts/build_p_local_wreath.py`: the first
  pro-p wreath experiment.
- `scripts/pro_p_iwahori_wreath.g`, `scripts/build_pro_p_iwahori_wreath.py`:
  the pro-p Iwahori projective-line experiment.
- `scripts/pro_p_self_similar.g`, `scripts/build_pro_p_self_similar.py`:
  the pro-p self-similar unitriangular and congruence families.
- `scripts/build_all.py`: rebuild every table from the cached logs.

## Status

The exact identities are proved in Papers A and B. The three-axis hierarchy
and the cloud-Gibbs domination are empirical or conjectural, as recorded in
`notes/THEORY_NOTES.md`. The original extension-class bound is false, with
\(D_{10}\) as the smallest counterexample. The corrected orbit-count bound
\(k(E)\ge\lceil |K|/|A|\rceil+k(Q)-1\) is proved and checked on the
small-group atlas to order 64. The operator bridge shows that the finite-level
Gibbs state is not the KMS state, but its diagonal restriction approaches the
Bernoulli KMS state. The cloud axis is C*-algebraic at finite level, while the
extension and Gibbs axes are action-theoretic. The Gibbs coordinate has a
canonical color-layer version, and the generating-set-dependent Laplacian
remains as the fast presentation-level proxy. The critique ledger is complete:
all 18 rows are satisfied.
