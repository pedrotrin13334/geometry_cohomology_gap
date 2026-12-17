#!/usr/bin/env python3
"""Route B17 weighted product growth of universal commuters in W2.

Generators (ambient word lengths):
  W(10), V(11), Z(12), u0(13), u2(13) and their inverses.
Every product commutes with X in every W_D because each generator does.
Weighted Dijkstra in W2 counts distinct permutations with product cost <=R,
giving a rigorous lower bound on |C_{W2}(X) cap B_R| (and on ambient commuter
ball words before relations).

Writes output/routeB17_commuter_growth.json. Single-threaded, light.
"""
from __future__ import annotations
import heapq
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
Z = [1, 1, 0, 0, 3, 3, 2, 3, 3, 0, 1, 1]
INV = (2, 3, 0, 1)


def main():
    search = json.loads((ROOT / "output/routeB14_search_R13.json").read_text())
    r13 = search["commuters_outside_XWVZ"]
    # u0 and u2 are non-inverse representatives of the two R13 inverse pairs.
    u0 = r13[0]
    u2 = r13[2]
    raw = [(W, 10), (V, 11), (Z, 12), (u0, 13), (u2, 13)]

    D = 2
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    gens = [np.array(gx, dtype=np.uint16), np.array(gy, dtype=np.uint16)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)

    def ev(w):
        p = ident.copy()
        for li in w:
            p = p[gens[li]]
        return p

    weighted = []  # (perm, cost, name)
    for wi, (w, cost) in enumerate(raw):
        p = ev(w)
        invp = np.argsort(p).astype(np.uint16)
        weighted.append((p, cost, f"g{wi}"))
        weighted.append((invp, cost, f"g{wi}^-1"))

    Rmax = 50
    dist = {ident.tobytes(): 0}
    perms = {ident.tobytes(): ident}
    heap = [(0, ident.tobytes())]
    counts_cost = {}
    max_states = 300000
    capped = False
    t0 = time.time()
    while heap:
        d, kb = heapq.heappop(heap)
        if d != dist.get(kb):
            continue
        counts_cost[d] = counts_cost.get(d, 0) + 1
        if len(dist) >= max_states:
            capped = True
            # stop expanding; still record settled count
            break
        p = perms[kb]
        for g, cost, _ in weighted:
            nd = d + cost
            if nd > Rmax:
                continue
            q = p[g]
            qk = q.tobytes()
            if nd < dist.get(qk, 10**9):
                dist[qk] = nd
                perms[qk] = q
                heapq.heappush(heap, (nd, qk))

    # cumulative counts by ambient cost R
    cum = {}
    running = 0
    for R in range(0, Rmax + 1):
        running += counts_cost.get(R, 0)
        cum[R] = running
    selected_R = [0, 10, 11, 12, 13, 20, 23, 24, 25, 26, 30, 33, 36, 39, 40, 46, 50]
    out = dict(
        source="routeB17_commuter_growth",
        D=2,
        generator_costs=dict(W=10, V=11, Z=12, u0=13, u2=13),
        Rmax=Rmax,
        max_states=max_states,
        capped=capped,
        total_distinct_within_Rmax=len(dist),
        cumulative_counts={str(R): cum[R] for R in selected_R if R <= Rmax},
        pair_increment_counts={
            str(R): counts_cost.get(R, 0) for R in sorted(counts_cost)
        },
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB17_commuter_growth.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items()
                      if k != "pair_increment_counts"}, indent=1))


if __name__ == "__main__":
    main()
