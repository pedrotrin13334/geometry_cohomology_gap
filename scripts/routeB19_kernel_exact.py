#!/usr/bin/env python3
"""Route B19 exact g2,g3 and universal-expression costs of R14 commuters."""
from __future__ import annotations
import heapq
import json
import sys
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

INV = {0: 2, 2: 0, 1: 3, 3: 1}
W = [3, 3, 0, 1, 0, 3, 0, 1, 0, 1]
V = [1, 1, 0, 3, 3, 2, 3, 3, 2, 1, 1]
Z = [1, 1, 0, 0, 3, 3, 2, 3, 3, 0, 1, 1]


def red(w):
    st = []
    for x in w:
        if st and INV[st[-1]] == x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def invw(w):
    return tuple(INV[x] for x in reversed(w))


def make(D):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    dt = np.uint16 if N <= 65535 else np.uint32
    gs = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gs):
        gs.append(np.argsort(g).astype(dt))
    return gs, np.arange(N, dtype=dt)


def main():
    # Exact g2: X^3 nontrivial W2, trivial W1.
    gs1, id1 = make(1)
    gs2, id2 = make(2)
    gs3, id3 = make(3)

    def ev(gs, ident, w):
        p = ident.copy()
        for li in w:
            p = p[gs[li]]
        return p

    x3_w2 = ev(gs2, id2, [0, 0, 0])
    x3_w1 = ev(gs1, id1, [0, 0, 0])
    g2_X3_nontriv_W2 = not np.array_equal(x3_w2, id2)
    g2_X3_triv_W1 = np.array_equal(x3_w1, id1)

    # BFS W2 radius3, extract short relators, evaluate in W3.
    ball = {id2.tobytes(): id2}
    frontier = [id2]
    words = {id2.tobytes(): ()}
    rels = set()
    for R in range(1, 4):
        nxt = []
        for h in frontier:
            w = words[h.tobytes()]
            for li, g in enumerate(gs2):
                y = h[g]
                k = y.tobytes()
                if k not in ball:
                    ball[k] = y
                    nxt.append(y)
                    words[k] = red(w + (li,))
                else:
                    rw = red(w + (li,) + invw(words[k]))
                    if rw:
                        rels.add(rw)
        frontier = nxt
    broken = []
    for w in sorted(rels, key=lambda z: (len(z), z)):
        p = ev(gs3, id3, w)
        if not np.array_equal(p, id3):
            broken.append(w)
    g3_exact = min((len(w) for w in broken), default=None)

    # Universal generator weighted costs of the 119 R14 W2 commuters.
    r13 = json.loads((ROOT / "output/routeB14_search_R13.json").read_text())[
        "commuters_outside_XWVZ"]
    r14 = json.loads((ROOT / "output/routeB15_search_R14.json").read_text())[
        "commuter_words"]
    u0, u2 = r13[0], r13[2]
    universal_gens = []
    for w, c in [(W, 10), (V, 11), (Z, 12), (u0, 13), (u2, 13)]:
        p = ev(gs2, id2, w)
        universal_gens.append((p, c))
        universal_gens.append((np.argsort(p).astype(np.uint16), c))

    Rmax = 40
    dist = {id2.tobytes(): 0}
    perms = {id2.tobytes(): id2}
    heap = [(0, id2.tobytes())]
    while heap:
        d, kb = heapq.heappop(heap)
        if d != dist[kb]:
            continue
        if d >= Rmax:
            continue
        p = perms[kb]
        for g, c in universal_gens:
            nd = d + c
            if nd > Rmax:
                continue
            q = p[g]
            qk = q.tobytes()
            if nd < dist.get(qk, 10 ** 9):
                dist[qk] = nd
                perms[qk] = q
                heapq.heappush(heap, (nd, qk))

    costs = []
    for w in r14:
        p = ev(gs2, id2, w)
        costs.append(dist.get(p.tobytes()))
    hist = Counter(costs)

    out = dict(
        source="routeB19_kernel_exact",
        g2=3 if (g2_X3_nontriv_W2 and g2_X3_triv_W1) else None,
        g2_certificate=dict(
            X3_nontrivial_W2=g2_X3_nontriv_W2,
            X3_trivial_W1=g2_X3_triv_W1,
        ),
        W2_short_relators=[list(w) for w in sorted(rels)],
        W2_relators_broken_in_W3=[list(w) for w in broken],
        g3=g3_exact,
        r14_universal_weighted_cost_hist={
            ("None" if k is None else str(k)): v for k, v in hist.items()
        },
        r14_found_within_cost40=sum(v is not None for v in costs),
        r14_total=len(costs),
    )
    p = ROOT / "output/routeB19_kernel_exact.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
