#!/usr/bin/env bash
# 4-hour sharded, resumable candidate-aimed seed search + automatic seed ingestion.
# Adds --resume to continue an interrupted run; --fresh to start over.
set -euo pipefail
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p data/long_run
exec python3 -u scripts/long_candidate_run.py 14400 8 20261215 --ingest-at-end "$@"
