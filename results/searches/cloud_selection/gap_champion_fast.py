"""Fast champion profile past level 21.

The level restriction G_n -> G_{n-1} is surjective, so if the order
does not grow then the kernel is trivial and k_n = k_{n-1}.  The script
therefore computes only Size(G) at each level and counts classes only
at growth levels.  The class count is taken in a pc-group image of the
2-group, which avoids running the class algorithm on the degree-2^n
permutation representation.

Validated against the known values: level 20 order 16384 and 160
classes, level 21 order 32768 and 224 classes.
"""

import gzip
import json
import os

import large_search as ls

GAP_FLAGS = os.environ.get("GAP_WORKSPACE_FLAGS", "-o 26g -K 28g")
OUT = "champion_fast3.g"
LEVELS = [26]
PREV_ORDER = 131072
PREV_CLASSES = 608


def gap_tables(params, m=3):
    aut = ls.bitwise_automaton(params, m)
    trans = [[int(y) + 1 for y in row] for row in aut.trans]
    outs = ["(1,2)" if tuple(row) == (1, 0) else "()" for row in aut.out]
    trans_gap = "[" + ",".join("[" + ",".join(str(y) for y in row) + "]"
                               for row in trans) + "]"
    outs_gap = "[" + ",".join(outs) + "]"
    return trans_gap, outs_gap


def main():
    with gzip.open("ground_truth_m3.json.gz") as fh:
        params = json.load(fh)["top"][0]["params"]
    trans_gap, outs_gap = gap_tables(params)
    levels_gap = "[" + ",".join(str(n) for n in LEVELS) + "]"
    script = """LoadPackage("fr");;
trans := {trans};;
outs := {outs};;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
prev_order := {po};;
prev_classes := {pc};;
for n in {levels} do
  t := Runtime();;
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  o := Size(G);;
  Print("level ", n, " order ", o, " size_time ", Runtime() - t, "\\n");
  if o = prev_order then
    Print("level ", n, " classes ", prev_classes,
          " trivial_kernel true\\n");
  else
    t := Runtime();;
    iso := IsomorphismPcGroup(G);;
    P := Image(iso);;
    cl := ConjugacyClasses(P);;
    k := Length(cl);;
    Print("level ", n, " classes ", k, " class_time ",
          Runtime() - t, "\\n");
    prev_classes := k;
  fi;
  prev_order := o;
od;
QUIT;
""".format(trans=trans_gap, outs=outs_gap, levels=levels_gap,
           po=PREV_ORDER, pc=PREV_CLASSES)
    with open(OUT, "w") as fh:
        fh.write(script)
    print("wrote", OUT, "levels", LEVELS)
    print("run: gap %s -q -b %s" % (GAP_FLAGS, OUT))


if __name__ == "__main__":
    main()
