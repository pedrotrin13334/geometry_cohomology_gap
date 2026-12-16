#!/usr/bin/env bash
# Reproducible entry point for the complexity-profile framework task.
# Regenerates all v1 outputs/docs/plots and additions-only atlas write-back,
# then runs the v2 revision (minimal k1, prime-dependent factor length,
# extrapolation pilots, seed validation, projection sensitivity, pilot R).
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p docs data scripts output atlas_backup

# ---- v1 baseline pipeline ----
python3 scripts/extract_datum.py
python3 scripts/compute_profiles.py
python3 scripts/gap_verify_chains.py
python3 scripts/build_cloud.py
python3 scripts/plot.py
python3 scripts/step0_docs.py
python3 scripts/framework_doc.py
python3 scripts/writeback.py
python3 scripts/report.py

# ---- v2 revision + pilots pipeline ----
python3 scripts/minimal_states.py
python3 scripts/compute_profiles_v2.py
python3 scripts/build_cloud_v2.py
python3 scripts/build_pilots.py
python3 scripts/branch_probe.py
python3 scripts/plot_v2.py
python3 scripts/writeback_v2.py
python3 scripts/report_v2.py

# ---- direction extrapolation pilot + write-back ----
python3 scripts/extrapolate_directions.py
python3 scripts/plot_extrapolation.py
python3 scripts/writeback_extrapolation.py
python3 scripts/report_extrapolation.py

# ---- seed ingestion, cross-study analysis, seed write-back ----
python3 scripts/seed_ingest.py
python3 scripts/candidate_study.py
python3 scripts/writeback_seeds.py
python3 scripts/report_seeds.py
