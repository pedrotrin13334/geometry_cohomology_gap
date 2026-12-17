#!/usr/bin/env python3
"""Route B9 lamplighter Q_n -> Q_{n-2} point-fiber test.

Builds the finite-state lamplighter quotients Q_n Q_n (a=(b,a)sigma,b=(b,a))
and computes exact cumulative point-fiber maxima for the natural projection
forgetting the last two tree levels, at small n/R.  Tests whether these
finite-state quotients provide an exponential counterexample to a
subexponential two-level point-fiber theorem.

Writes output/routeB9_lamplighter_fibers.json.  Very light.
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
from routeC3_nonabelian_scaling import lamplighter_generators


def run(n, Rmax):
    a, b = lamplighter_generators(n)
    N = len(a)
    dt = np.uint8 if N <= 256 else np.uint16
    gens = []
    for p in (a, b):
        arr = np.array(p, dtype=dt)
        gens.append(arr)
        gens.append(np.argsort(arr).astype(dt))
    ident = np.arange(N, dtype=dt)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    qcnt = Counter()
    q0 = (ident.reshape(-1, 4)[:, 0] // 4).astype(np.uint16).tobytes()
    qcnt[q0] = 1
    rows = [dict(R=0, ball=1, N_glob=1, distinct_quotient_points=1)]
    t0 = time.time()
    for R in range(1, Rmax + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                ky = y.tobytes()
                if ky not in ball:
                    ball[ky] = y
                    nxt.append(y)
                    q = (y.reshape(-1, 4)[:, 0] // 4).astype(np.uint16).tobytes()
                    qcnt[q] += 1
        frontier = nxt
        rows.append(dict(
            R=R, ball=len(ball), N_glob=max(qcnt.values()),
            distinct_quotient_points=len(qcnt),
        ))
        if not nxt:
            break
    return dict(n=n, degree=N, Rmax=Rmax, rows=rows,
                seconds=round(time.time() - t0, 3))


def main():
    out = {"source": "routeB9_lamplighter_fibers", "runs": []}
    for n, Rmax in ((4, 12), (6, 10), (8, 12), (10, 12)):
        out["runs"].append(run(n, Rmax))
    p = ROOT / "output/routeB9_lamplighter_fibers.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    for rec in out["runs"]:
        last = rec["rows"][-1]
        print("n", rec["n"], "Rmax", rec["Rmax"], "final", last)


if __name__ == "__main__":
    main()
