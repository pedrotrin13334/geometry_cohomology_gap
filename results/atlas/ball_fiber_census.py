#!/usr/bin/env python3
"""Fiber histogram of the cycle-type map in tower balls.

The entropy-gap theorem needs: the number of ball elements with a
given cycle type is at most e^{gamma R} with gamma < beta, where the
ball has e^{beta R} elements.  This script measures the full
histogram of cycle types, hence the exact maximum fiber, the mean
fiber and the margin.

Modes:
  alt4  growing alternating tower W_4 = A_8 wr A_7 wr A_6 wr A_5
        on 1680 points, compatible generators, R = 8
  bs3   Bishop-Schesler G=1 level 3 on 216 points, R = 8

Usage: python3 ball_fiber_census.py MODE [RMAX] [CAP]
"""

import math
import sys
import time
from itertools import product

import numpy as np

MODE = sys.argv[1] if len(sys.argv) > 1 else "alt4"
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 3000000


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def alt_gens(m):
    a = perm_from_cycles(m, [[0, 1, 2]])
    if m % 2 == 0:
        long_perm = perm_from_cycles(m, [list(range(m))])
        swap = perm_from_cycles(m, [[0, 1]])
        b = [long_perm[swap[i]] for i in range(m)]
    else:
        b = perm_from_cycles(m, [list(range(m))])
    return a, b


def build_alt_gens(D):
    ms = {d: d + 4 for d in range(1, D + 1)}

    def build_points(d):
        if d == 1:
            return [(k,) for k in range(ms[1])]
        sub = build_points(d - 1)
        return [u + (k,) for u in sub for k in range(ms[d])]

    def build(d):
        if d == 1:
            a, b = alt_gens(ms[1])
            return list(a), list(b)
        px, py = build(d - 1)
        sub_pts = build_points(d - 1)
        base = sub_pts[0]
        a, b = alt_gens(ms[d])
        md = ms[d]
        nsub = len(sub_pts)
        X = [0] * (nsub * md)
        Y = [0] * (nsub * md)
        for ui, u in enumerate(sub_pts):
            for k in range(md):
                i = ui * md + k
                X[i] = px[ui] * md + (a[k] if u == base else k)
                Y[i] = py[ui] * md + b[k]
        return X, Y

    return build(D)


def build_bs3_gens():
    D = 3
    N1 = 6
    O, Xl, Yl, Zl, P, Q = range(6)
    gs = alt_gens(6)
    verts = list(product(range(N1), repeat=D))
    index = {v: i for i, v in enumerate(verts)}
    N = N1 ** D

    def act_lifted(level, coords, sigma):
        if level == 0:
            return coords
        c = coords[0]
        if c == Xl:
            return (c,) + act_lifted(level - 1, coords[1:], sigma)
        if c == Zl and level >= 2:
            return (c, sigma[coords[1]]) + coords[2:]
        return coords

    gens = []
    for tau in gs:
        p = np.empty(N, dtype=np.uint16)
        for v in verts:
            p[index[v]] = index[(tau[v[0]],) + v[1:]]
        gens.append(p)
    for sigma in gs:
        p = np.empty(N, dtype=np.uint16)
        for v in verts:
            p[index[v]] = index[act_lifted(D, v, sigma)]
        gens.append(p)
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint16))
    return gens, N


def cycle_type(p):
    n = len(p)
    seen = np.zeros(n, dtype=bool)
    lengths = []
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lengths.append(l)
    lengths.sort()
    return tuple(lengths)


def main():
    t0 = time.time()
    if MODE.startswith("alt"):
        D = int(MODE[3:])
        gx, gy = build_alt_gens(D)
        N = len(gx)
        raw = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    else:
        raw, N = build_bs3_gens()
    gens = raw
    for p in list(gens):
        gens.append(np.argsort(p).astype(p.dtype))

    ident = np.arange(N, dtype=gens[0].dtype)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    hist = {}
    capped = False
    rows = []
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    t = cycle_type(list(y))
                    hist[t] = hist.get(t, 0) + 1
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        counts = list(hist.values())
        maxf = max(counts)
        mean = sum(counts) / len(counts)
        rows.append(dict(R=R, ball=len(ball), types=len(hist),
                         maxfib=maxf, meanfib=mean))
        print("%s R=%d ball=%d types=%d max_fiber=%d mean=%.2f time=%.2f"
              % (MODE, R, len(ball), len(hist), maxf, mean,
                 time.time() - t0), flush=True)
        if capped or not nxt:
            break

    R = rows[-1]["R"]
    beta = math.log(rows[-1]["ball"]) / R
    gamma_max = math.log(rows[-1]["maxfib"]) / R
    gamma_mean = math.log(rows[-1]["meanfib"]) / R
    print("MODE=%s N=%d R=%d beta=%.4f gamma_max=%.4f gamma_mean=%.4f "
          "margin_max=%.4f" % (MODE, N, R, beta, gamma_max, gamma_mean,
                               beta - gamma_max), flush=True)
    import json
    out = dict(mode=MODE, N=N, beta=beta, gamma_max=gamma_max,
               gamma_mean=gamma_mean, rows=rows)
    with open("ball_fiber_%s.json" % MODE, "w") as fh:
        json.dump(out, fh, indent=1)
    with open("ball_fiber_%s.tsv" % MODE, "w") as fh:
        fh.write("R\tball\ttypes\tmax_fiber\tmean_fiber\n")
        for r in rows:
            fh.write("%d\t%d\t%d\t%d\t%.3f\n"
                     % (r["R"], r["ball"], r["types"],
                        r["maxfib"], r["meanfib"]))
    print("wrote ball_fiber_%s.json/.tsv" % MODE, flush=True)


if __name__ == "__main__":
    main()
