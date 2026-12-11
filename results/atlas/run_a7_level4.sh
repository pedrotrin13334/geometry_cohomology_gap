#!/usr/bin/env bash
# Reproduce the A7 tower level-4 class number.
#
#   ./run_a7_level4.sh
#
# Step 0 guarantees the 22,095 class representatives of A7 wr A7 are
#        cached (a7_classgen reuses the file when complete).
# Step 1 applies the double-wreath reduction
#            k(A wr (A wr B)) = sum_{h in Cl(B)} Z(C_B(h); S),
#            S = sum_c M_A(c) = k(A wr A),
#        with B = G2 = A7 wr A7, and writes a7_level4.json.
set -euo pipefail
cd "$(dirname "$0")"
python3 -u a7_classgen.py
python3 -u a7_level4.py
