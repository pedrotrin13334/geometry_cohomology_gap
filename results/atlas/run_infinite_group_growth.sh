#!/usr/bin/env bash
# Reproduce the infinite orbit growth computation.
#
#   ./run_infinite_group_growth.sh
#
# Computes the orbit of the zero vertex in the inverse limit of the
# growing-alternating-base groups with m_d=d+4, up to word radius 40.
set -euo pipefail
cd "$(dirname "$0")"
/usr/bin/time -v nice -n 10 python3 -u infinite_group_growth.py 50 40 \
    > infinite_group_growth.log 2> infinite_group_growth_time.log
