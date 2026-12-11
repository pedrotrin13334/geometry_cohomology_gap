#!/usr/bin/env bash
# Reproduce the A6 tower level-3 profile.
#
#   ./run_a6_tower.sh
#
# Step 0 generates the 2,744 class representatives once.
# Step 1 computes every class by the sigma-orbit cycle-index formula in
#        structural_general_formula.py and validates it against any
#        cached GAP shard rows (a6_hybrid/ and a6_parallel/).
#
# The formula is the primary computation.  The GAP scripts
# a6_tower_parallel.py, a6_base_formula.py and a6_hybrid_parallel.py are
# independent cross-checks; their class representatives and shards are
# cached under a6_parallel/ and a6_hybrid/.
set -euo pipefail
cd "$(dirname "$0")"
python3 -u a6_classgen.py
python3 -u structural_general_formula.py
