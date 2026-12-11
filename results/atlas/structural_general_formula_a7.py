#!/usr/bin/env python3
"""A7 tower level 3 by the general sigma-orbit formula.

Reads the 22,095 class representatives written by a7_classgen.py and
evaluates

  N(g) = (1/|T|) sum_{tau in T}
            prod_{cycles of tau on sigma-cycles} M(P_C),
  M(P) = (1/|C(P)|) sum_{q in C(P)} c_B^(cycles of q on cycles of P),

for every class and every base.  The nine local averages M are cached
by A7 conjugacy class.  The class representatives and the per-class
profile are saved for reuse.

Usage: python3 -u structural_general_formula_a7.py
"""

import json
import math
import os
from collections import Counter
from datetime import datetime, timezone

import a7_lib as al

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = os.path.join(HERE, "a7_parallel", "a7_classes.tsv")
OUT_JSON = os.path.join(HERE, "a7_formula_full.json")
OUT_TSV = os.path.join(HERE, "a7_formula_full.tsv")

BASES = [
    ("A4", 12, 4),
    ("A5", 60, 5),
    ("PSL27", 168, 6),
    ("A6", 360, 7),
    ("A7", 2520, 9),
    ("A8", 20160, 14),
    ("M11", 7920, 10),
    ("M12", 95040, 15),
]


def load_classes():
    reps = []
    for line in open(CLASSES):
        parts = line.rstrip("\n").split("\t")
        if parts[0] == "class":
            continue
        sigma = tuple(int(x) for x in parts[1].split(","))
        flat = [int(x) for x in parts[2].split(",")]
        blocks = [tuple(flat[al.N * i:al.N * (i + 1)])
                  for i in range(al.N)]
        reps.append((sigma, blocks))
    return reps


def sigma_data(sigma, cache):
    if sigma in cache:
        return cache[sigma]
    cyc = al.cycles(sigma)
    C = al.centralizer(sigma)
    cnt = Counter(al.induced_perm(tau, cyc) for tau in C)
    perms = []
    for perm, weight in cnt.items():
        reps = [c[0] for c in al.cycles(perm)]
        perms.append((perm, weight, reps))
    data = (cyc, perms, sum(cnt.values()))
    cache[sigma] = data
    return data


def main():
    reps = load_classes()
    print("class representatives", len(reps), flush=True)
    if len(reps) != 22095:
        raise SystemExit("unexpected class count %d" % len(reps))

    # local averages by A7 conjugacy class and base
    M = {}
    for name, _, cA in BASES:
        M[cA] = [al.internal_avg(al.CREPS[cid], cA)
                 for cid in range(len(al.CREPS))]
    M[1] = [1] * len(al.CREPS)
    print("local averages cached", flush=True)

    base_cAs = [cA for _, _, cA in BASES]
    cAs = base_cAs + [1]
    totals = {cA: 0 for cA in cAs}
    cache = {}
    rows = []
    for count, (sigma, blocks) in enumerate(reps, start=1):
        cyc, perms, csize = sigma_data(sigma, cache)
        m = len(cyc)
        P = []
        for c in cyc:
            p = blocks[c[0]]
            for x in c[1:]:
                p = al.comp(blocks[x], p)
            P.append(p)
        Pcls = [al.CLS[p] for p in P]
        S = {cA: 0 for cA in cAs}
        Tsize = 0
        for perm, weight, pcyc in perms:
            ok = True
            for j in range(m):
                if Pcls[perm[j]] != Pcls[j]:
                    ok = False
                    break
            if not ok:
                continue
            Tsize += weight
            for cA in cAs:
                prod = 1
                Mc = M[cA]
                for r in pcyc:
                    prod *= Mc[Pcls[r]]
                S[cA] += weight * prod
        assert Tsize > 0
        vals = {}
        for cA in cAs:
            assert S[cA] % Tsize == 0
            v = S[cA] // Tsize
            vals[cA] = v
            totals[cA] += v
        rows.append(vals)
        if count % 1000 == 0:
            print("class", count, "/", len(reps), flush=True)

    with open(OUT_TSV, "w") as fh:
        fh.write("class\t" + "\t".join(name for name, _, _ in BASES)
                 + "\n")
        for i, vals in enumerate(rows, start=1):
            fh.write("%d\t%s\n" % (i, "\t".join(str(vals[cA])
                                               for cA in base_cAs)))
    if totals[1] != len(reps):
        raise SystemExit("cB=1 normalization failed: %d" % totals[1])
    print("cB=1 normalization ok", totals[1], flush=True)
    results = []
    for name, border, cA in BASES:
        k = totals[cA]
        order = border ** 49 * 2520 ** 8
        results.append(dict(
            base=name, colors=cA, order=str(order), classes=str(k),
            log10_order=round(math.log10(order), 2),
            log10_classes=round(math.log10(k), 2),
            alpha=math.log(k) / math.log(order)))
    tower = [
        dict(level=1, order="2520", classes="9",
             alpha=math.log(9) / math.log(2520)),
        dict(level=2, order=str(2520 ** 8), classes="22095",
             alpha=math.log(22095) / math.log(2520 ** 8)),
        dict(level=3, order=next(r["order"] for r in results
                                 if r["base"] == "A7"),
             classes=next(r["classes"] for r in results
                          if r["base"] == "A7"),
             alpha=next(r["alpha"] for r in results
                        if r["base"] == "A7")),
    ]
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a7_formula_full",
        method="general sigma-orbit cycle-index formula",
        classes_total=len(reps),
        tower=tower,
        results=results,
        per_class_file=OUT_TSV)
    with open(OUT_JSON, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote", OUT_JSON)
    print("A7 tower:")
    for r in tower:
        print("  level %d order 1e%.2f classes 1e%.2f alpha=%.4f"
              % (r["level"], math.log10(int(r["order"])),
                 math.log10(int(r["classes"])), r["alpha"]))
    for r in results:
        print("  %-5s order 1e%.2f classes 1e%.2f alpha=%.4f"
              % (r["base"], r["log10_order"], r["log10_classes"],
                 r["alpha"]))


if __name__ == "__main__":
    main()
