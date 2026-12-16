# Environment and reproducibility

- Working directory: `/home/pedro/Documents/code/geometry_cohomology_gap`
- OS: Linux 6.8.0-149-generic x86_64
- Python: 3.13.9 (Anaconda environment)
- NumPy: 2.3.5
- Matplotlib: 3.10.6
- SQLite CLI/library: 3.51.0 (2025-11-04)
- GAP: 4.16.0 (built 2026-06-08)
  - GAP package `FR` version 2.4.13 (at `/home/pedro/Documents/programas/gap/gap-4.16.0/pkg/fr`, also exposed in `~/.gap/pkg/FR`)
  - GAP package `geometry_cohomology_gap` version 0.2.0 (this repository)
- Primary atlas database: `results/atlas/atlas.sqlite`
  - Original sha256 (before write-back, also backup hash):
    `192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555`
  - Modified database sha256 and backup verification:
    see `docs/atlas_writeback.md`.
- Supplemental (unmodified) databases:
  - `results/atlas/information/data/atlas_extended.sqlite`
    sha256 `752b0be23fe2fe316eaa7ee98d8c5be7e9aa84cb3145cc88dee7d1e6990fe45a`
  - `results/atlas/information/data/atlas_info.sqlite`
    sha256 `65114684776bfafc96ec6de5152b1f70dbbb57207dae6ba391987093819d9424`
- Script version tag embedded in outputs and DB tables:
  `complexity-profile-framework-1.0`

## Entry point

```bash
bash scripts/run_all.sh
```

This regenerates, from the stored atlas database and the stored atlas JSON
sources:

1. Step 0 discovery/schema docs and summary (`scripts/step0_docs.py`,
   `scripts/extract_datum.py`).
2. `output/profiles_3axis.{csv,json}`, `output/profiles_2axis.{csv,json}`,
   `output/non_automaton_records.{csv,json}`, and `data/profiles_full.json`
   (`scripts/compute_profiles.py`).
3. Bounded GAP maximal-chain verification
   (`scripts/gap_verify_chains.py` -> `data/gap_maximal_chains.json`;
   order bound 5000, GAP timeout 240 s; all tasks within the bound
   complete in a few seconds).
4. Cloud outputs `region_boxes`, `region_separation`, `fibers`,
   `projection_residuals`, `generative_parameters` as CSV + JSON
   (`scripts/build_cloud.py`).
5. Plots `output/plot_2axis.png`, `output/plot_3axis.png` (`scripts/plot.py`).
6. Atlas backup (if missing) and additions-only write-back
   (`scripts/writeback.py` -> `docs/atlas_writeback.md`).
7. Results report and stdout summary block (`scripts/report.py`).

Determinism notes: profile values use exact order factorization and explicit
formulas; plots use deterministic jitter; timestamps appear only in
`data/profiles_full.json` computed_at fields, DB `computed_at`/`created_at`,
and `docs/atlas_writeback.md` / `docs/results.md` generation times.
