#!/bin/bash
cd /home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/information/expansion
for i in $(seq 1 360); do
  ok=1
  for f in l3_named_actions.txt l3_vH_2.txt l3_vH_3.txt l3_vH_4.txt l3_vH_5.txt l3_vH_6.txt l3_vH_7.txt l3_vH_8.txt l3_vH_9.txt; do
    [ -s "$f" ] || ok=0
  done
  [ "$ok" = "1" ] && break
  sleep 10
done
python3 -I split_l3.py > split_l3.log 2>&1
printf '%s\n' 1 2 3 4 5 6 7 8 | xargs -P 8 -I{} sh -c 'timeout 18000 python3 -I run_l3_gibbs_{}.py > l3_gibbs_{}.log 2>&1'
python3 -I merge_l3.py > merge_l3.log 2>&1
python3 -I build_l3_update.py > build_l3_update.log 2>&1
touch /home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/information/overnight/stage1.DONE
