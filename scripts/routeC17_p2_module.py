#!/usr/bin/env python3
"""Route C17: enumerate cyclic F2[V4] modules for the o_{Q'}=4 case.

In R=F2[u,v]/(u^2,v^2) (dim 4), enumerate all ideals I and test the
cocycle-implied conditions
    u*1 in v*M  and  v*1 in u*M,   M=R/I.
Shows which dimensions survive: the algebraic reduction predicts only
dim M=2 with u*1=v*1 !=0 and uv*1=0.

Writes only output/routeC17_p2_module.json.
"""
import itertools
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC17_p2_module.json")


def rmul(a, b):
    # basis 1,u,v,uv over F2; u^2=v^2=0, u,v commute
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    c0 = a0 * b0 & 1
    c1 = (a0 * b1 ^ a1 * b0) & 1
    c2 = (a0 * b2 ^ a2 * b0) & 1
    c3 = (a0 * b3 ^ a1 * b2 ^ a2 * b1 ^ a3 * b0) & 1
    # terms a1*b1 u^2 etc vanish; a1*b3 u^2 v vanish; a3*b3 vanish
    return (c0, c1, c2, c3)


def add(a, b):
    return tuple((a[i] ^ b[i]) for i in range(4))


def span(vectors):
    basis = []
    for v in vectors:
        x = list(v)
        for b in basis:
            # pick pivot of b
            piv = next(i for i in range(4) if b[i])
            if x[piv]:
                x = [(x[i] ^ b[i]) for i in range(4)]
        if any(x):
            basis.append(tuple(x))
    # canonical reduction
    basis.sort(key=lambda z: next(i for i in range(4) if z[i]))
    S = {(0, 0, 0, 0)}
    for b in basis:
        S |= {add(s, b) for s in list(S)}
    return frozenset(S), len(basis)


def all_subspaces():
    vecs = [(a, b, c, d) for a in (0, 1) for b in (0, 1)
            for c in (0, 1) for d in (0, 1) if (a, b, c, d) != (0, 0, 0, 0)]
    subs = {}
    for r in range(0, 5):
        for combo in itertools.combinations(vecs, r):
            S, dim = span(combo)
            if dim == r:
                subs[S] = dim
    return subs


def main():
    t0 = time.time()
    one = (1, 0, 0, 0)
    u = (0, 1, 0, 0)
    v = (0, 0, 1, 0)
    uv = (0, 0, 0, 1)
    subs = all_subspaces()
    ideals = []
    for S, dim in subs.items():
        if all(rmul(a, s) in S for a in (u, v) for s in S):
            ideals.append((S, dim))
    survive = []
    all_desc = []
    for S, dimI in ideals:
        # quotient representative cosets: map elements to canonical via S
        elems = list(S)
        # since S subspace, coset of x = x+S; use tuple min
        def canon(x):
            return min(add(x, s) for s in elems)
        reps = sorted({canon(x) for x in
                       itertools.product((0, 1), repeat=4)})
        dimM = 4 - dimI
        if dimM == 0:
            continue
        cz = canon(one)
        cuz = canon(u)
        cvz = canon(v)
        # images v*M and u*M as coset sets
        vM = {canon(rmul(v, r)) for r in reps}
        uM = {canon(rmul(u, r)) for r in reps}
        cond = (cuz in vM) and (cvz in uM)
        rec = {
            "ideal_dim": dimI,
            "module_dim": dimM,
            "ideal_basis": sorted(list(S)),
            "u1_in_vM": cuz in vM,
            "v1_in_uM": cvz in uM,
            "u1_equals_v1": cuz == cvz,
            "uv1_zero": canon(uv) == canon((0, 0, 0, 0)),
        }
        all_desc.append(rec)
        if cond:
            survive.append(rec)
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC17_p2_module",
        "num_ideals": len(ideals),
        "surviving_modules_with_cocycle_conditions": survive,
        "surviving_dimensions":
            sorted({r["module_dim"] for r in survive}),
        "all_nonzero_module_summary": [
            {"module_dim": r["module_dim"],
             "ideal_dim": r["ideal_dim"],
             "u1_in_vM": r["u1_in_vM"],
             "v1_in_uM": r["v1_in_uM"],
             "u1_equals_v1": r["u1_equals_v1"],
             "uv1_zero": r["uv1_zero"]}
            for r in all_desc],
        "seconds": round(time.time() - t0, 3),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
