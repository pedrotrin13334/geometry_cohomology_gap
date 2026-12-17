#!/usr/bin/env python3
"""Route B9 centralizer structure checks.

Checks the length-10 word
    W = Yi Yi X Y Xi Yi X Y X Y  = [3,3,0,1,0,3,0,1,0,1]
in W_D for D=1..6:
  * W commutes with X;
  * W is not a power of X for D>=2;
  * W is identity in W_1.
Also enumerates centralizer balls in W_2 and W_3 through R=10 and compares
them with products X^a W^b of concatenation length <= R.

Writes output/routeB9_centralizer_structure.json.  Light.
"""
from __future__ import annotations
import json
import sys
import time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

W = [3, 3, 0, 1, 0, 3, 0, 1, 0, 1]
INV = {0: 2, 2: 0, 1: 3, 3: 1}


def make_gens(D):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    dt = np.uint16 if N <= 65535 else np.uint32
    gens = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(dt))
    return gens, N, dt


def eval_word(gens, N, dt, w):
    p = np.arange(N, dtype=dt)
    for li in w:
        p = p[gens[li]]
    return p


def commutes_with_X(P, X):
    return bool(np.array_equal(P[X], X[P]))


def main():
    t0 = time.time()
    out = {"source": "routeB9_centralizer_structure", "W_word": W, "depths": {}}

    for D in range(1, 7):
        gens, N, dt = make_gens(D)
        ident = np.arange(N, dtype=dt)
        X = gens[0]
        Wp = eval_word(gens, N, dt, W)
        comm = commutes_with_X(Wp, X)
        is_identity = bool(np.array_equal(Wp, ident))
        # Compute exact order of X and check all powers X^k for W.
        pow_exp = None
        q = ident.copy()
        x_order = None
        for k in range(0, 100000):
            if np.array_equal(Wp, q) and pow_exp is None:
                pow_exp = k
            q = q[X]
            if np.array_equal(q, ident):
                x_order = k + 1
                break
        # If W occurred only after order? impossible; all powers checked.
        if pow_exp is not None and pow_exp >= x_order:
            pow_exp = None
        # Check W commutes with Y too? (diagnostic)
        Y = gens[1]
        commY = bool(np.array_equal(Wp[Y], Y[Wp]))
        out["depths"][str(D)] = dict(
            N=N, commutes_with_X=comm, commutes_with_Y=commY,
            is_identity=is_identity, X_order=x_order,
            W_equals_X_power=pow_exp,
        )
        print("D", D, out["depths"][str(D)], flush=True)

    # Enumerate exact centralizer ball and truncated products X^a W^b
    # for W2 and W3 through R=10.
    for D in (2, 3):
        gens, N, dt = make_gens(D)
        ident = np.arange(N, dtype=dt)
        X = gens[0]
        Wp = eval_word(gens, N, dt, W)
        # BFS ball to R=10 collecting commuters
        ball = {ident.tobytes(): ident}
        frontier = [ident]
        comm_by_R = {}
        comm_set = set()
        running = 0
        for R in range(0, 11):
            for h in frontier:
                if commutes_with_X(h, X):
                    running += 1
                    comm_set.add(h.tobytes())
            comm_by_R[R] = running
            if R == 10:
                break
            nxt = []
            for h in frontier:
                for g in gens:
                    q = h[g]
                    k = q.tobytes()
                    if k not in ball:
                        ball[k] = q
                        nxt.append(q)
            frontier = nxt
        # Generate X^a W^b with |a|+10|b|<=10 (b=-1,0,1; for b=+-1,
        # remaining length0 only if |a|+10<=10 -> a=0).  Also include
        # arbitrary word products X^a W^b only if concatenated reduced length
        # <=10; we conservatively generate |a|+10|b|<=10.
        Xpow = {}
        for a in range(-10, 11):
            if a >= 0:
                q = ident.copy()
                for _ in range(a):
                    q = q[X]
            else:
                Xi = gens[2]
                q = ident.copy()
                for _ in range(-a):
                    q = q[Xi]
            Xpow[a] = q
        Wpow = {
            0: ident,
            1: Wp,
            -1: eval_word(gens, N, dt, [INV[x] for x in reversed(W)]),
        }
        truncated = {}
        for b in (-1, 0, 1):
            for a in range(-10, 11):
                if abs(a) + 10 * abs(b) <= 10:
                    q = Xpow[a][Wpow[b]]
                    truncated[q.tobytes()] = (a, b)
        trunc_set = set(truncated)
        out["depths"][str(D)]["centralizer_ball_counts_to10"] = comm_by_R
        out["depths"][str(D)]["centralizer_set_count_ball10"] = len(comm_set)
        out["depths"][str(D)]["truncated_XaWb_count"] = len(trunc_set)
        out["depths"][str(D)]["commuter_set_equals_truncated"] = (
            comm_set == trunc_set)
        out["depths"][str(D)]["truncated_elements_missing_from_commuters"] = (
            len(trunc_set - comm_set))

    out["wall_s"] = round(time.time() - t0, 2)
    p = ROOT / "output/routeB9_centralizer_structure.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print("wall", out["wall_s"])


if __name__ == "__main__":
    main()
