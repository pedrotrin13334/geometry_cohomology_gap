#!/usr/bin/env bash
# Reproduce the growing-alternating-base generation tests.
#
#   ./run_growing_alternating_base.sh
#
# Part 1: A6 wr A5 and A7 wr A5 2-generation, plus the order and
#         abelianization of A7 wr (A6 wr A5).
# Part 2: the A5-tower level 3 group A5 wr (A5 wr A5) of order 60^31.
# Part 3: five 2-generation trials for A7 wr (A6 wr A5).
set -euo pipefail
cd "$(dirname "$0")"
/usr/bin/time -v nice -n 10 gap -q -b growing_alternating_base.g \
    > growing_alternating_base.log 2> growing_alternating_base_time.log
/usr/bin/time -v nice -n 10 gap -q -b growing_alternating_base_level3.g \
    > growing_alternating_base_level3.log 2> growing_alternating_base_level3_time.log
/usr/bin/time -v nice -n 10 gap -q -b growing_alternating_base_g3_trials.g \
    > growing_alternating_base_g3_trials.log 2> growing_alternating_base_g3_trials_time.log
echo "wrote the three generation logs"
