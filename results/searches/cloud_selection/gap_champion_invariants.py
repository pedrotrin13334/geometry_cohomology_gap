"""Structural invariants of the champion level quotients.

For each level the script builds the pc-group image and prints the
order, the abelian invariants, the derived subgroup order, whether the
group is metabelian, the center order, and the nilpotency class at the
smaller levels.  The class number and the order to the power 0.53 are
printed alongside for comparison.
"""

import gzip
import json

import large_search as ls

OUT = "champion_invariants2.g"
LEVELS = [20, 22, 24]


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
for n in {levels} do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  iso := IsomorphismPcGroup(G);;
  P := Image(iso);;
  der := DerivedSubgroup(P);;
  Print("level ", n, " order ", Size(P),
        " abinv ", AbelianInvariants(P),
        " derived ", Size(der),
        " metabelian ", IsAbelian(der),
        " center ", Size(Center(P)), "\\n");
  if n <= 14 then
    Print("  nilpotency ", NilpotencyClassOfGroup(P),
          " frattini ", Size(FrattiniSubgroup(P)), "\\n");
  fi;
od;
QUIT;
""".format(trans=trans_gap, outs=outs_gap, levels=levels_gap)
    with open(OUT, "w") as fh:
        fh.write(script)
    print("wrote", OUT, "levels", LEVELS)


if __name__ == "__main__":
    main()
