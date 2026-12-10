"""Module structure of the derived subgroup under the abelianization.

At each level the script computes the conjugation action of the level
group on its abelian derived subgroup.  The derived subgroup acts
trivially on itself, so the action factors through G/G'.  The orbit
count and orbit sizes are the orbit structure that the class number
follows.  The fixed subgroup A intersect Z(G) is printed as well.
"""

import gzip
import json

import large_search as ls

OUT = "champion_module.g"
LEVELS = [18, 20, 22, 24]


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
  A := DerivedSubgroup(P);;
  Q := FactorGroup(P, A);;
  els := Elements(A);;
  t := Runtime();;
  orbs := Orbits(P, els, function(a, g) return a^g; end);;
  sizes := Collected(List(orbs, Length));;
  fixed := Intersection(A, Center(P));;
  Print("level ", n, " |A| ", Size(A), " |Q| ", Size(Q),
        " orbits ", Length(orbs), " sizes ", sizes,
        " fixed ", Size(fixed), " time ", Runtime() - t, "\\n");
od;
QUIT;
""".format(trans=trans_gap, outs=outs_gap, levels=levels_gap)
    with open(OUT, "w") as fh:
        fh.write(script)
    print("wrote", OUT, "levels", LEVELS)


if __name__ == "__main__":
    main()
