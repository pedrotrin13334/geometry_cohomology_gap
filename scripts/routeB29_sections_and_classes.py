#!/usr/bin/env python3
"""Route B29: short K_j^alpha support localization and lamplighter class counts."""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens, cycles_of_list
from routeC3_nonabelian_scaling import lamplighter_generators


def ctype(q):
    return tuple(sorted(len(c) for c in cycles_of_list(q)))


def alpha_ball_support(D, Rmax):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    m = ms[D]
    nlow = N // m
    gs = [np.array(gx, dtype=np.uint16), np.array(gy, dtype=np.uint16)]
    gs += [np.argsort(g).astype(np.uint16) for g in list(gs)]
    ident = np.arange(N, dtype=np.uint16)
    X = gs[0]
    idlow = np.arange(nlow, dtype=np.uint16)

    pX = np.array([gx[u * m] // m for u in range(nlow)], dtype=np.uint16)
    cycs = cycles_of_list(pX)
    cycle_of = {u: i for i, c in enumerate(cycs) for u in c}
    base_ci = cycle_of[0]
    cycle_len_hist = {}
    for c in cycs:
        cycle_len_hist[str(len(c))] = cycle_len_hist.get(str(len(c)), 0) + 1

    def proj(p):
        return (p.reshape(nlow, m)[:, 0] // m).astype(np.uint16)

    def info(h):
        bps = [tuple(int(h[u * m + k] - u * m) for k in range(m))
               for u in range(nlow)]
        nz = [u for u, bp in enumerate(bps) if bp != tuple(range(m))]
        byc = {}
        for u in nz:
            byc.setdefault(cycle_of[u], []).append(u)
        support_cycles = []
        for ci, us in sorted(byc.items()):
            support_cycles.append(dict(
                cycle_length=len(cycs[ci]),
                is_base_cycle=(ci == base_ci),
                block_count=len(us),
                local_cycle_types=[list(ctype(bps[u])) for u in sorted(us)],
            ))
        return dict(
            support_size=len(nz),
            support_cycles=support_cycles,
        )

    seen = {ident.tobytes()}
    front = [ident]
    counts = {}
    hits_by_radius = {}
    t0 = time.time()
    for R in range(0, Rmax + 1):
        hits = []
        for h in front:
            if (np.array_equal(proj(h), idlow)
                    and np.array_equal(h[X], X[h])):
                hits.append(h)
        hits_by_radius[str(R)] = len(hits)
        if R > 0:
            for h in hits:
                if not np.array_equal(h, ident):
                    d = info(h)
                    d.update(D=D, radius=R)
                    counts.setdefault(str(R), []).append(d)
        if R == Rmax:
            break
        nxt = []
        for h in front:
            for g in gs:
                q = h[g]
                k = q.tobytes()
                if k not in seen:
                    seen.add(k)
                    nxt.append(q)
        front = nxt
    # cumulative alpha ball counts
    cum = {}
    running = 0
    for R in range(0, Rmax + 1):
        running += hits_by_radius[str(R)]
        cum[str(R)] = running
    # flatten exact-radius nonzero classifications
    nonzero = []
    for R in range(1, Rmax + 1):
        nonzero.extend(counts.get(str(R), []))
    return dict(
        D=D, Rmax=Rmax, m=m, lower_degree=nlow,
        Xlower_cycle_histogram=cycle_len_hist,
        alpha_ball_cumulative=cum,
        alpha_new_by_radius=hits_by_radius,
        nonzero_alpha_by_exact_radius=counts,
        nonzero_count=len(nonzero),
        ball_size=len(seen),
        seconds=round(time.time() - t0, 2),
    )


def lamplighter_full(n):
    a, b = lamplighter_generators(n)
    N = len(a)
    gs = []
    for p in (a, b):
        arr = np.array(p, dtype=np.uint16)
        gs.append(arr)
        gs.append(np.argsort(arr).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)
    elems = [ident]
    idx = {ident.tobytes(): 0}
    dist = [0]
    front = [ident]
    R = 0
    while front:
        nxt = []
        for x in front:
            for g in gs:
                y = x[g]
                k = y.tobytes()
                if k not in idx:
                    idx[k] = len(elems)
                    elems.append(y)
                    dist.append(R + 1)
                    nxt.append(y)
        front = nxt
        R += 1

    parent = list(range(len(elems)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx

    # Conjugation by a and b generates the full conjugation action.
    for i, x in enumerate(elems):
        for gi in (0, 2):
            s = gs[gi]
            si = gs[gi + 1]
            y = s[x[si]]          # s o x o s^{-1}
            union(i, idx[y.tobytes()])
    roots = [find(i) for i in range(len(elems))]
    byd = {}
    for i, d in enumerate(dist):
        byd.setdefault(d, []).append(i)
    seen_roots = set()
    fR = {}
    for r in range(max(dist) + 1):
        for i in byd.get(r, []):
            seen_roots.add(roots[i])
        fR[str(r)] = len(seen_roots)
    for r in range(max(dist) + 1, 17):
        fR[str(r)] = len(seen_roots)
    return dict(
        n=n, degree=N, dmax=max(dist), order=len(elems),
        f_ball_r=fR,
    )


def main():
    t0 = time.time()
    k2 = alpha_ball_support(2, 12)
    k3 = alpha_ball_support(3, 12)
    lamps = {}
    for n in range(5, 11):
        lamps[str(n)] = lamplighter_full(n)

    # class stabilization depths inside the computed Q_5..Q_10 window
    depth = {}
    for R in range(0, 17):
        vals = [lamps[str(n)]["f_ball_r"].get(str(R), 0)
                for n in range(5, 11)]
        last_change = None
        for i in range(1, len(vals)):
            if vals[i] != vals[i - 1]:
                last_change = i + 5
        depth[str(R)] = dict(values_n5_to_n10=vals,
                             last_increase_level=last_change,
                             window_stable=(last_change is None
                                            or last_change < 10))

    out = dict(
        source="routeB29_sections_and_classes",
        K2_alpha=k2,
        K3_alpha=k3,
        lamplighter_full=lamps,
        lamplighter_class_depth_window=depth,
        seconds_total=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB29_sections_and_classes.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "K2_alpha_counts": k2["alpha_ball_cumulative"],
        "K2_nonzero": k2["nonzero_count"],
        "K3_alpha_counts": k3["alpha_ball_cumulative"],
        "K3_nonzero": k3["nonzero_count"],
        "lamplighter_orders": {n: lamps[n]["order"]
                               for n in lamps},
        "lamplighter_depth": depth,
        "seconds_total": out["seconds_total"],
    }, indent=1))


if __name__ == "__main__":
    main()
