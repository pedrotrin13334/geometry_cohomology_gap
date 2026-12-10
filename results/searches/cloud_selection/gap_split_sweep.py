"""Emit a GAP script that counts splitting classes over a level lift.

For a central level extension 1 -> C_p -> E -> Q -> 1, the two lifts
qhat and qhat*z of a class of Q are conjugate exactly when some
element of the centralizer supplies the cocycle:

    exists c in C_Q(q) with Comm(qhat, chat) = z,

where z is the nonidentity kernel element and hats are chosen lifts.
So a class SPLITS (its fiber has p classes) exactly when no such
witness exists.  The class number obeys

    k(E) = k(Q) + (p - 1) * (1 + S),

with the one from the identity fiber and S the number of nonidentity
classes without a witness.  This was validated at levels 10 to 11:
k10 = 92, 7 classes without a witness, k11 = 92 + 1 + 7 = 100.

The template tables are built from large_search.bitwise_automaton.
State indices are converted from 0-based (C core) to 1-based (FR), and
an output swap becomes the GAP permutation (1,2).

Usage:
    python3 gap_split_sweep.py --nq 10 --ne 11 --lo 2 --hi 92 \
        --out split_val_10_11.g
"""

import argparse
import json

import large_search as ls

SOURCE = "large_search_m10_cloud.json"


def gap_tables(m, source=SOURCE):
    with open(source) as fh:
        params = json.load(fh)["best"]["best_params"]
    aut = ls.bitwise_automaton(params, m)
    trans = [[int(y) + 1 for y in row] for row in aut.trans]
    outs = []
    for row in aut.out:
        outs.append("(1,2)" if tuple(row) == (1, 0) else "()")
    trans_gap = "[" + ",".join("[" + ",".join(str(y) for y in row) + "]"
                               for row in trans) + "]"
    outs_gap = "[" + ",".join(outs) + "]"
    return trans_gap, outs_gap


def gap_script(nq, ne, lo, hi, trans_gap, outs_gap):
    return """LoadPackage("fr");;
trans := {trans};;
outs := {outs};;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
pq1 := ActivityPerm(g1, {nq});;
pq2 := ActivityPerm(g2, {nq});;
pe1 := ActivityPerm(g1, {ne});;
pe2 := ActivityPerm(g2, {ne});;
Qgrp := Group(pq1, pq2);;
Egrp := Group(pe1, pe2);;
proj := GroupHomomorphismByImagesNC(Egrp, Qgrp, [pe1, pe2], [pq1, pq2]);;
Krn := Kernel(proj);;
Print("kernel ", Size(Krn), "\\n");
zk := First(Elements(Krn), x -> x <> ());;
Print("z central on generators ",
      ForAll([pq1, pq2], g -> Comm(zk, g) = ()), "\\n");
t := Runtime();;
classes := ConjugacyClasses(Qgrp);;
Print("classes ", Length(classes), " time ", Runtime() - t, "\\n");
ident := First([1 .. Length(classes)],
               i -> Representative(classes[i]) = ());;
Print("identity class index ", ident, "\\n");
splits := 0;;
tested := 0;;
t := Runtime();;
for i in [{lo} .. Minimum({hi}, Length(classes))] do
  if i <> ident then
    q := Representative(classes[i]);;
    qhat := PreImagesRepresentative(proj, q);;
    Cq := Centralizer(Qgrp, q);;
    witness := false;;
    for c in GeneratorsOfGroup(Cq) do
      chat := PreImagesRepresentative(proj, c);;
      if Comm(qhat, chat) = zk then
        witness := true;
        break;
      fi;
    od;
    tested := tested + 1;;
    if not witness then
      splits := splits + 1;
    fi;
    Print("class ", i, " centralizer ", Size(Cq),
          " witness ", witness, " split ", not witness, "\\n");
  fi;
od;
Print("count tested ", tested, " witness ", tested - splits,
      " splits ", splits, " total classes ", Length(classes), "\\n");
Print("time ", Runtime() - t, "\\n");
QUIT;
""".format(trans=trans_gap, outs=outs_gap, nq=nq, ne=ne, lo=lo, hi=hi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nq", type=int, required=True)
    ap.add_argument("--ne", type=int, required=True)
    ap.add_argument("--lo", type=int, default=2)
    ap.add_argument("--hi", type=int, default=10 ** 9)
    ap.add_argument("--m", type=int, default=10)
    ap.add_argument("--source", default=SOURCE)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    trans_gap, outs_gap = gap_tables(args.m, args.source)
    with open(args.out, "w") as fh:
        fh.write(gap_script(args.nq, args.ne, args.lo, args.hi,
                            trans_gap, outs_gap))
    print("wrote", args.out, "levels", args.nq, "->", args.ne,
          "classes", args.lo, "..", args.hi)


if __name__ == "__main__":
    main()
