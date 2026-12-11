#!/usr/bin/env bash
# Reproduce the growing-rank composition-factor census.
#
#   ./run_growing_rank_census.sh
#
# Requires GAP with the FR package.  The 144 representatives of the four
# exhaustive small universes are read from automata3_sweep.json,
# automata2t_sweep.json, automata_3_3_enriched.json and
# automata4b_enriched.json.  The exact level groups are built by FR's
# ActivityPerm, their composition factors are read from GAP's
# CompositionSeries at an order cap of 1e16, and the results are written
# to growing_rank_census.json and growing_rank_census.tsv.
#
# The run takes about 82 seconds.  Eight GAP workers are launched with
# nice -n 10 so the machine stays responsive.
set -euo pipefail
cd "$(dirname "$0")"
python3 -u growing_rank_census.py 8 10000000000000000
