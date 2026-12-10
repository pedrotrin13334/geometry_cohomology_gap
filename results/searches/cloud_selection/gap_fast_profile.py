"""Fast order-first profile for an arbitrary bitwise template point.

Usage:
    python3 gap_fast_profile.py --source search_evolve_m4.json --m 4 \
        --levels 16,17,18,19,20 --prev-order 1024 --prev-classes 40 \
        --out candidate_fast.g
"""

import argparse
import json
import os

import large_search as ls

GAP_FLAGS = os.environ.get("GAP_WORKSPACE_FLAGS", "-o 26g -K 28g")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--levels", required=True)
    ap.add_argument("--prev-order", type=int, required=True)
    ap.add_argument("--prev-classes", type=int, required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    with open(args.source) as fh:
        params = json.load(fh)["best"]["best_params"]
    aut = ls.bitwise_automaton(params, args.m)
    trans = [[int(y) + 1 for y in row] for row in aut.trans]
    outs = ["(1,2)" if tuple(row) == (1, 0) else "()" for row in aut.out]
    trans_gap = "[" + ",".join("[" + ",".join(str(y) for y in row) + "]"
                               for row in trans) + "]"
    outs_gap = "[" + ",".join(outs) + "]"
    levels = [int(x) for x in args.levels.split(",")]
    levels_gap = "[" + ",".join(str(n) for n in levels) + "]"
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
           po=args.prev_order, pc=args.prev_classes)
    with open(args.out, "w") as fh:
        fh.write(script)
    print("wrote", args.out, "state", args.m, "levels", levels)
    print("run: gap %s -q -b %s" % (GAP_FLAGS, args.out))


if __name__ == "__main__":
    main()
