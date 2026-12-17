#!/usr/bin/env python3
"""Route B8 exact short centralizer balls in W_D and RB39 fiber lower bounds.

For D=2,3,4 and even radii 2t up to available BFS radii, count elements h in
B_{2t}(W_D) commuting with generator X: h X = X h.  Insert into the proved
RB39 centralizer-orbit bound
    max class fiber in B_{1+2t} >= |B_t(W_D)| / |C_{W_D}(X) cap B_{2t}|.

Writes output/routeB8_centralizer.json.  No shared docs edited.
"""
from __future__ import annotations
import json
import math
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB5_tower_metrics import run_depth


def count_centralizer_ball(D, t_values):
    ms = {d: d + 4 for d in range(1, D + 1)}
    build_dims = [ms[d] for d in range(1, D + 1)]
    N = 1
    for m in build_dims:
        N *= m
    # import here to avoid re-running B5 main

    from routeB3_target_radii import build_gens
    gx, gy = build_gens(D, ms)
    dt = np.uint16 if N <= 65535 else np.uint32
    gens = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(dt))
    ident = np.arange(N, dtype=dt)
    X = gens[0]
    maxR = 2 * max(t_values)
    ball = {ident.tobytes()}
    frontier = [ident]
    layers = {0: 1}
    t0 = time.time()
    for R in range(1, maxR + 1):
        nxt = []
        for h in frontier:
            for g in gens:
                q = h[g]
                k = q.tobytes()
                if k not in ball:
                    ball.add(k)
                    nxt.append(q)
        frontier = nxt
        layers[R] = len(ball)
    # second pass by layers to count commuters at even radii without storing all
    # arrays: redo BFS storing frontiers
    ball2 = {ident.tobytes()}
    frontier = [ident]
    front_by_R = {0: [ident]}
    for R in range(1, maxR + 1):
        nxt = []
        for h in frontier:
            for g in gens:
                q = h[g]
                k = q.tobytes()
                if k not in ball2:
                    ball2.add(k)
                    nxt.append(q)
        frontier = nxt
        front_by_R[R] = nxt
    # count cumulative commuters
    comm_by_R = {}
    running = 0
    for R in range(0, maxR + 1):
        for h in front_by_R[R]:
            # h X == X h
            if np.array_equal(h[X], X[h]):
                running += 1
        comm_by_R[R] = running

    rows = []
    for t in t_values:
        R_c = 2 * t
        R_ball = 1 + 2 * t
        ball_t = layers[t]
        cent = comm_by_R[R_c]
        lower = math.ceil(ball_t / cent) if cent else None
        rows.append(dict(
            t=t, radius_centralizer_ball=R_c,
            ball_t=ball_t, centralizer_count=cent,
            radius_image_ball=R_ball,
            RB39_max_fiber_lower_bound=lower,
            ball_at_image_radius=layers.get(R_ball),
        ))
    return dict(
        D=D, N=N, maxR=maxR,
        ball_layers={str(k): v for k, v in layers.items()},
        centralizer_rows=rows,
        seconds=round(time.time() - t0, 2),
    )


def main():
    out = {"source": "routeB8_centralizer", "towers": {}}
    # W2 through 2t=10; W3/W4 through 2t=8 to keep load light.
    specs = {2: [1, 2, 3, 4, 5], 3: [1, 2, 3, 4], 4: [1, 2, 3, 4]}
    for D, tvals in specs.items():
        out["towers"][str(D)] = count_centralizer_ball(D, tvals)
        print("D", D, out["towers"][str(D)]["centralizer_rows"], flush=True)
    p = ROOT / "output/routeB8_centralizer.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)


if __name__ == "__main__":
    main()
