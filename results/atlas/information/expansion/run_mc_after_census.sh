#!/bin/bash
cd /home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/information/expansion
# wait for the census files to stop changing and at least 6500 groups present
for i in $(seq 1 600); do
  n=$(cat census_*.tsv 2>/dev/null | grep -c '^CENSUS')
  [ "$n" -ge 6500 ] && break
  sleep 30
done
for o in 256 288 320 324 336 360 384 400 432 448 480 486 500 512 540 576 600 625 640 648 672 720 729 750 768 800 810 864 900 960 972 1000; do
  sed -e "s/@ORDER@/$o/" -e "s/@SAMPLE@/20/" mc_axis.g > run_mc_$o.g
done
printf '%s\n' 256 288 320 324 336 360 384 400 432 448 480 486 500 512 540 576 600 625 640 648 672 720 729 750 768 800 810 864 900 960 972 1000 | xargs -P 8 -I{} sh -c 'timeout 7200 gap -q -b run_mc_{}.g > mc_{}.tsv 2> mc_{}.err'
touch /home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/information/overnight/montecarlo.DONE
