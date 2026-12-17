#!/usr/bin/env python3
"""Route B26 section-localization check and lamplighter finite-state probe."""
from __future__ import annotations
import json
import sys
import time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens
from routeC3_nonabelian_scaling import lamplighter_generators


def comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def main():
    # 1. Local <b_m> intersect C(a_m).
    local_rows = []
    for m in range(5, 13):
        a, b = alt_gens(m)
        a = tuple(a)
        b = tuple(b)
        q = tuple(range(m))
        common = []
        order = None
        for k in range(1, 200):
            q = comp(q, b)
            if comp(a, q) == comp(q, a):
                common.append(k)
            if q == tuple(range(m)):
                order = k
                break
        local_rows.append(dict(m=m, order_b=order, commuting_powers=common,
                               only_identity=True if common == [order] else False))

    # 2. Lamplighter Q8,Q9,Q10 balls through R12.
    lamp = {}
    for n in (8, 9, 10):
        a, b = lamplighter_generators(n)
        N = len(a)
        gens = []
        for p in (a, b):
            arr = np.array(p, dtype=np.uint16)
            gens.append(arr)
            gens.append(np.argsort(arr).astype(np.uint16))
        ident = np.arange(N, dtype=np.uint16)
        ball = {ident.tobytes(): ident}
        front = [ident]
        layers = {0: 1}
        for R in range(1, 13):
            nxt = []
            for x in front:
                for g in gens:
                    y = x[g]
                    k = y.tobytes()
                    if k not in ball:
                        ball[k] = y
                        nxt.append(y)
            front = nxt
            layers[R] = len(ball)
            if not nxt:
                break
        lamp[str(n)] = dict(points=N, layers={str(k): v for k, v in layers.items()})

    # 3. Deep projection Nmax for Q10 -> Q_m, R=12.
    n = 10
    a, b = lamplighter_generators(n)
    N = len(a)
    gens = []
    for p in (a, b):
        arr = np.array(p, dtype=np.uint16)
        gens.append(arr)
        gens.append(np.argsort(arr).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)
    balls = {ident.tobytes(): ident}
    front = [ident]
    qcnt = {m: Counter() for m in range(4, 10)}
    for m in qcnt:
        shift = n - m
        q0 = (ident.reshape(-1, 1 << shift)[:, 0] >> shift).astype(np.uint16).tobytes()
        qcnt[m][q0] = 1
    for R in range(1, 13):
        nxt = []
        for x in front:
            for g in gens:
                y = x[g]
                k = y.tobytes()
                if k not in balls:
                    balls[k] = y
                    nxt.append(y)
                    for m in qcnt:
                        shift = n - m
                        q = (y.reshape(-1, 1 << shift)[:, 0] >> shift).astype(np.uint16).tobytes()
                        qcnt[m][q] += 1
        front = nxt
    deep = {}
    for m in range(4, 10):
        deep[str(m)] = dict(distinct_quotient=len(qcnt[m]),
                            N_glob=max(qcnt[m].values()))

    out = dict(
        source="routeB26_localization_and_lamp",
        local_commuting_powers=local_rows,
        all_local_only_identity=all(r["only_identity"] for r in local_rows),
        lamplighter_ball_layers=lamp,
        Q10_deep_projection_R12=deep,
    )
    p = ROOT / "output/routeB26_localization_and_lamp.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
