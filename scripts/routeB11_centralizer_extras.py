#!/usr/bin/env python3
"""Route B11 short centralizer extras in W2 and universal length-11 word V.

Computes W2 commuters with X through R=12, compares with subgroups generated
by (X,W) and (X,W,V), checks V commutes with X in W3..W6, and checks
[W,V] != 1 in W2.

Writes output/routeB11_centralizer_extras.json.  Single-threaded, ~5s.
"""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

W = [3, 3, 0, 1, 0, 3, 0, 1, 0, 1]
V = [1, 1, 0, 3, 3, 2, 3, 3, 2, 1, 1]
INV = {0: 2, 2: 0, 1: 3, 3: 1}


def red(w):
    st = []
    for x in w:
        if st and INV[st[-1]] == x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def make(D):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    dt = np.uint16 if N <= 65535 else np.uint32
    gs = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gs):
        gs.append(np.argsort(g).astype(dt))
    return gs, np.arange(N, dtype=dt)


def ev(gs, ident, w):
    p = ident.copy()
    for li in w:
        p = p[gs[li]]
    return p


def subgroup_closure(gens, ident):
    invs = [np.argsort(g).astype(g.dtype) for g in gens]
    allg = list(gens) + invs
    seen = {ident.tobytes()}
    q = [ident]
    while q:
        y = q.pop()
        for h in allg:
            z = y[h]
            k = z.tobytes()
            if k not in seen:
                seen.add(k)
                q.append(z)
    return seen


def main():
    t0 = time.time()
    gs2, id2 = make(2)
    X = gs2[0]
    P = ev(gs2, id2, W)
    Q = ev(gs2, id2, V)
    sub_XW = subgroup_closure([X, P], id2)
    sub_XWV = subgroup_closure([X, P, Q], id2)
    WV_commute_W2 = bool(np.array_equal(P[Q], Q[P]))

    # BFS W2 through R12, collecting commuters and outside-XW words.
    ball = {id2.tobytes()}
    frontier = [id2]
    words = {id2.tobytes(): ()}
    counts_by_R = {}
    outside_XW = []
    outside_XWV = []
    for R in range(0, 13):
        running = 0
        for h in frontier:
            if np.array_equal(h[X], X[h]):
                running += 1
                w = words[h.tobytes()]
                if h.tobytes() not in sub_XW:
                    outside_XW.append(dict(R=R, word=list(w)))
                if h.tobytes() not in sub_XWV:
                    outside_XWV.append(dict(R=R, word=list(w)))
        # cumulative count needs all commuters; store set once
        if R == 0:
            comm_set = set()
        for h in frontier:
            if np.array_equal(h[X], X[h]):
                comm_set.add(h.tobytes())
        counts_by_R[R] = len(comm_set)
        if R == 12:
            break
        nxt = []
        for h in frontier:
            for li, g in enumerate(gs2):
                z = h[g]
                k = z.tobytes()
                if k not in ball:
                    ball.add(k)
                    nxt.append(z)
                    words[k] = red(words[h.tobytes()] + (li,))
        frontier = nxt
        print(f"W2 R={R+1} ball={len(ball)} comm={len(comm_set)} "
              f"t={time.time()-t0:.1f}", flush=True)

    # Check V commutes with X across D=3..6.
    V_commutes_by_D = {}
    W_commutes_by_D = {}
    for D in range(3, 7):
        gs, ident = make(D)
        XD = gs[0]
        QD = ev(gs, ident, V)
        PD = ev(gs, ident, W)
        V_commutes_by_D[str(D)] = bool(np.array_equal(QD[XD], XD[QD]))
        W_commutes_by_D[str(D)] = bool(np.array_equal(PD[XD], XD[PD]))

    outside_XWV_commute = {}
    for D in range(3, 7):
        gs, ident = make(D)
        XD = gs[0]
        flags = []
        for rec in outside_XWV:
            p = ev(gs, ident, rec["word"])
            flags.append(bool(np.array_equal(p[XD], XD[p])))
        outside_XWV_commute[str(D)] = flags

    out = dict(
        source="routeB11_centralizer_extras",
        W=W, V=V,
        W2_ball_radius12=len(ball),
        W2_commuter_counts_by_R={str(k): v for k, v in counts_by_R.items()},
        subgroup_size_X_W=len(sub_XW),
        subgroup_size_X_W_V=len(sub_XWV),
        W2_commuters_R12=len(comm_set),
        W2_commuters_R12_in_X_W=sum(1 for k in comm_set if k in sub_XW),
        W2_commuters_R12_in_X_W_V=sum(1 for k in comm_set if k in sub_XWV),
        outside_X_W_R12=outside_XW,
        outside_X_W_V_R12=outside_XWV,
        outside_X_W_V_commute_X_by_D=outside_XWV_commute,
        W_and_V_commute_in_W2=WV_commute_W2,
        V_commutes_X_by_D=V_commutes_by_D,
        W_commutes_X_by_D=W_commutes_by_D,
        wall_s=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB11_centralizer_extras.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print({k: out[k] for k in
           ("W2_commuter_counts_by_R", "subgroup_size_X_W",
            "subgroup_size_X_W_V", "W2_commuters_R12",
            "W2_commuters_R12_in_X_W", "W2_commuters_R12_in_X_W_V",
            "W_and_V_commute_in_W2", "V_commutes_X_by_D")})


if __name__ == "__main__":
    main()
