#!/usr/bin/env bash
# Reproduce the A7 tower level-3 profile.
#
#   ./run_a7_tower.sh
#
# Step 0 generates the 22,095 class representatives of A7 wr A7 by
#        decoration-orbit enumeration, once; later runs reuse the cache.
# Step 1 evaluates every class with the general sigma-orbit formula,
#        checks the cB=1 normalization (total = 22,095), and writes
#        a7_formula_full.json and a7_formula_full.tsv.
set -euo pipefail
cd "$(dirname "$0")"
python3 -u a7_classgen.py
python3 -u structural_general_formula_a7.py
