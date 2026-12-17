#!/usr/bin/env python3
"""Route B22 exact K3^alpha ball counts through R10."""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def main():
    D = 3
    Rmax = 10
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    gs = [np.array(gx, dtype=np.uint16), np.array(gy, dtype=np.uint16)]
    for g in list(gs):
        gs.append(np.argsort(g).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)
    X = gs[0]
    id30 = np.arange(30, dtype=np.uint16)

    def proj(p):
        return (p.reshape(N // 7, 7)[:, 0] // 7).astype(np.uint16)

    ball = {ident.tobytes(): ident}
    frontier = [ident]
    cum = 0
    counts = {}
    t0 = time.time()
    for R in range(0, Rmax + 1):
        for h in frontier:
            if np.array_equal(proj(h), id30) and np.array_equal(h[X], X[h]):
                cum += 1
        counts[str(R)] = cum
        if R == Rmax:
            break
        nxt = []
        for h in frontier:
            for g in gs:
                q = h[g]
                k = q.tobytes()
                if k not in ball:
                    ball[k] = q
                    nxt.append(q)
        frontier = nxt
    out = dict(
        source="routeB22_K3_ball",
        D=3, Rmax=Rmax,
        K3alpha_ball_counts=counts,
        ball_radius10=len(ball),
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB22_K3_ball.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
