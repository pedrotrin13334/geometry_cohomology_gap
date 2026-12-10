"""Emit a GAP script profiling the m=3 ten-level champion past level 15.

The C core stops at degree 65536 (uint16).  FR's ActivityPerm handles
higher degrees, so levels 16, 18 and 20 settle whether the champion's
order stays at 2048 (a finite or flat group) or resumes growth.
"""

import gzip
import json

import large_search as ls

OUT = "seed_m3_activity2.g"
LEVELS = [17, 19, 21]


def gap_tables(params, m):
    aut = ls.bitwise_automaton(params, m)
    trans = [[int(y) + 1 for y in row] for row in aut.trans]
    outs = ["(1,2)" if tuple(row) == (1, 0) else "()" for row in aut.out]
    trans_gap = "[" + ",".join("[" + ",".join(str(y) for y in row) + "]"
                               for row in trans) + "]"
    outs_gap = "[" + ",".join(outs) + "]"
    return trans_gap, outs_gap


def main():
    with gzip.open("ground_truth_m3.json.gz") as fh:
        seed = json.load(fh)["top"][0]["params"]
    trans_gap, outs_gap = gap_tables(seed, 3)
    levels_gap = "[" + ",".join(str(n) for n in LEVELS) + "]"
    script = """LoadPackage("fr");;
trans := {trans};;
outs := {outs};;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
for n in {levels} do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  o := Size(G);;
  Print("level ", n, " order ", o, "\\n");
  if o <= 100000 then
    t := Runtime();;
    cl := ConjugacyClasses(G);;
    Print("level ", n, " classes ", Length(cl),
          " time ", Runtime() - t, "\\n");
  fi;
od;
QUIT;
""".format(trans=trans_gap, outs=outs_gap, levels=levels_gap)
    with open(OUT, "w") as fh:
        fh.write(script)
    print("wrote", OUT, "levels", LEVELS)


if __name__ == "__main__":
    main()
