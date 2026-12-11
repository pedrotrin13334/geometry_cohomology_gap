#!/usr/bin/env python3
"""A7 tower level 4 by the double-wreath reduction.

The identity, validated on the C2 tower (230 = 230), is

  k(A wr (A wr B)) = sum_{h in Cl(B)} Z(C_B(h); S),
  Z(C; S) = (1/|C|) sum_{tau in C} S^(cycles of tau on cycles of h),
  S = sum_{c in Cl(A)} M_A(c),

where M_A(c) is the local average for the class c of A with the outer
base class count.  Here A = A7, B = G2 = A7 wr A7, so the sum runs over
the 22,095 classes of G2 instead of the 10^27 classes of G3.

The script computes S from the nine A7 local averages, evaluates the
general sigma-orbit formula with the S-based local table over the
cached 22,095 class representatives, and writes a7_level4.json.
"""

import json
import math
import os
from collections import Counter
from datetime import datetime, timezone

import a7_lib as al

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = os.path.join(HERE, "a7_parallel", "a7_classes.tsv")
OUT = os.path.join(HERE, "a7_level4.json")

C_A = 9          # number of A7 classes, the outer base count
DEGREE = 343     # G3 acts on 7^3 points
TOP_ORDER = 2520 ** 57  # |G3|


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


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def main():
    reps = load_classes()
    print("class representatives", len(reps), flush=True)
    if len(reps) != 22095:
        raise SystemExit("unexpected class count %d" % len(reps))

    M9 = [al.internal_avg(al.CREPS[cid], C_A)
          for cid in range(len(al.CREPS))]
    S = sum(M9)
    MS = [al.internal_avg(al.CREPS[cid], S)
          for cid in range(len(al.CREPS))]
    print("local averages at c_A=9:", M9, flush=True)
    print("S =", S, flush=True)
    print("local averages at S:", MS, flush=True)

    total = 0
    cache = {}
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
        s = 0
        tsize = 0
        for perm, weight, pcyc in perms:
            ok = True
            for j in range(m):
                if Pcls[perm[j]] != Pcls[j]:
                    ok = False
                    break
            if not ok:
                continue
            tsize += weight
            prod = 1
            for r in pcyc:
                prod *= MS[Pcls[r]]
            s += weight * prod
        assert tsize > 0
        assert s % tsize == 0
        total += s // tsize
        if count % 5000 == 0:
            print("class", count, "/", len(reps), flush=True)

    order = 2520 ** 400
    alpha = log_int(total) / log_int(order)
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a7_level4",
        method="double-wreath reduction over the classes of G2",
        validation="C2 tower level 4: formula 230 = GAP 230",
        classes_total=len(reps),
        c_A=C_A,
        S=str(S),
        S_based_local_averages=[str(x) for x in MS],
        classes=str(total),
        order=str(order),
        log10_order=round(log_int(order) / math.log(10), 2),
        log10_classes=round(log_int(total) / math.log(10), 2),
        alpha=alpha)
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote", OUT)
    print("k(G4) =", total)
    print("order = 2520^400 = 1e%.2f"
          % (log_int(order) / math.log(10)))
    print("alpha4 =", alpha)


if __name__ == "__main__":
    main()
