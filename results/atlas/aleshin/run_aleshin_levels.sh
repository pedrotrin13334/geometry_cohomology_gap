#!/usr/bin/env bash
# Reproduce the Aleshin level-group test.
#
#   ./run_aleshin_levels.sh
#
# Requires GAP with the FR package.  Builds the level groups of the
# 3-state binary Aleshin automaton (free group F3) at levels 1 to 8,
# checks solvability, and writes aleshin_levels.json and
# aleshin_levels.tsv.  The run takes about 1.5 seconds.
set -euo pipefail
cd "$(dirname "$0")"
/usr/bin/time -v nice -n 10 gap -q -b aleshin_levels.g \
    > aleshin_raw.log 2> aleshin_time.log
python3 -u aleshin_analyze.py
