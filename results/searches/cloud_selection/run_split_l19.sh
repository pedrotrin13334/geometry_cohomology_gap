#!/bin/bash
# Count splitting classes over the level 19 -> 20 central extension.
# Validated at levels 10 -> 11: k11 = k10 + 1 + S.
cd "$(dirname "$0")" || exit 1
for s in 0 1 2 3; do
  timeout 7200 gap -q -b "split_l19_s$s.g" > "split_l19_s$s.log" 2>&1 &
done
wait
echo "=== split shard summaries"
grep -H "^count " split_l19_s*.log
echo "=== all shards done"
