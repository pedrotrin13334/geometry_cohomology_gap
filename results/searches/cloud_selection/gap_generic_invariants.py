"""Level-group invariants for an arbitrary template point.

Usage:
    python3 gap_generic_invariants.py --source seed_constrained_m4.json \
        --m 4 --levels 10,12,14,16,18,20 --out champ_m4_inv.g
The source may hold best.best_params (search output) or top[0].params
(ground truth, possibly gzip).
"""

import argparse
import gzip
import json

import large_search as ls


def load_params(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path) as fh:
        d = json.load(fh)
    if "best" in d and isinstance(d["best"], dict):
        return d["best"]["best_params"]
    if "top" in d:
        return d["top"][0]["params"]
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--levels", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    params = load_params(args.source)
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
for n in {levels} do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  o := Size(G);;
  iso := IsomorphismPcGroup(G);;
  P := Image(iso);;
  der := DerivedSubgroup(P);;
  Print("level ", n, " order ", o,
        " abinv ", AbelianInvariants(P),
        " derived ", Size(der),
        " metabelian ", IsAbelian(der),
        " center ", Size(Center(P)));
  if o <= 512 then
    Print(" id ", IdGroup(P));
  fi;
  Print("\\n");
  if n <= 14 then
    Print("  nilpotency ", NilpotencyClassOfGroup(P), "\\n");
  fi;
od;
QUIT;
""".format(trans=trans_gap, outs=outs_gap, levels=levels_gap)
    with open(args.out, "w") as fh:
        fh.write(script)
    print("wrote", args.out, "state", args.m, "levels", levels)
    print("run: gap -o 26g -K 28g -q -b %s" % args.out)


if __name__ == "__main__":
    main()
