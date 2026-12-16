#!/usr/bin/env python3
"""Probe FR BranchingSubgroup availability for the named atlas constructions."""
import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "branch_subgroup_probe.json")
SCRIPT = os.path.join(ROOT, "data", "generated_branch_probe.g")

GAP = r'''
LoadPackage("fr");;
out := OutputTextFile("%s", false);;
pairs := [
  ["GrigorchukGroups([1,2,3])", GrigorchukGroups([1,2,3])],
  ["BasilicaGroup", BasilicaGroup],
  ["HanoiGroup(3)", HanoiGroup(3)],
  ["GuptaSidkiGroups(3)", GuptaSidkiGroups(3)],
  ["FabrykowskiGuptaGroups(3)", FabrykowskiGuptaGroups(3)],
  ["GrigorchukGroup(global standard)", GrigorchukGroup]
];;
for pair in pairs do
  if IsBound(pair[2]!.BranchingSubgroup) then
    WriteAll(out, Concatenation(pair[1], "\tavailable\t", String(Index(pair[2], pair[2]!.BranchingSubgroup)), "\t", String(Length(GeneratorsOfGroup(pair[2]!.BranchingSubgroup))), "\n"));
  else
    WriteAll(out, Concatenation(pair[1], "\tabsent\t\t\n"));
  fi;
od;
CloseStream(out);
QUIT;
''' % os.path.join(ROOT, "data", "branch_probe_raw.tsv")


def main():
    with open(SCRIPT, "w") as fh:
        fh.write(GAP)
    try:
        proc = subprocess.run(["gap", "-q", "-b", SCRIPT], capture_output=True, text=True, timeout=120)
        exit_code = proc.returncode
    except Exception as e:
        exit_code = "error:%s" % e
    rows = []
    rawp = os.path.join(ROOT, "data", "branch_probe_raw.tsv")
    if os.path.exists(rawp):
        with open(rawp) as fh:
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 2:
                    rows.append({
                        "construction": parts[0],
                        "branching_subgroup_in_FR": parts[1],
                        "index_in_group": int(parts[2]) if len(parts) > 2 and parts[2].strip().isdigit() else None,
                        "generator_count": int(parts[3]) if len(parts) > 3 and parts[3].strip().isdigit() else None,
                    })
    with open(OUT, "w") as fh:
        json.dump({
            "note": "FR BranchingSubgroup availability probe; atlas schema still stores no K, so branch_depth/extension_index remain null (not guessed)",
            "gap_exit": exit_code,
            "rows": rows,
        }, fh, indent=1)
    print("branch_probe: %d rows; available=%d" % (
        len(rows), sum(1 for r in rows if r["branching_subgroup_in_FR"] == "available")))


if __name__ == "__main__":
    main()
