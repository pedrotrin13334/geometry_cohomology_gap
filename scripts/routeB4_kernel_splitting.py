#!/usr/bin/env python3
"""Route B4 short-relation lift test W_5 -> W_4 on the alternating tower.

BFS W_4 to radius 10, extracts a generating list of short relators between
reduced words of length <=10, and evaluates each relator in W_5.  If every
relator is trivial in W_5 then the projection W_5 -> W_4 is injective on the
radius-10 ball (equivalently no nontrivial kernel element of length <=20 is
detected by a pair of radius-10 ball words).

Writes output/routeB4_kernel_splitting.json.
"""
from __future__ import annotations
import json, sys, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

INV = {0: 2, 2: 0, 1: 3, 3: 1}

def free_reduce(seq):
    st = []
    for x in seq:
        if st and INV[st[-1]] == x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)

def inv_word(w):
    return tuple(INV[x] for x in reversed(w))

def make_gens(D):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    dt = np.uint16 if N <= 65535 else np.uint32
    gs = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gs):
        gs.append(np.argsort(g).astype(dt))
    return gs, N

def main():
    RMAX = 10
    t0 = time.time()
    gs4, N4 = make_gens(4)
    ident4 = np.arange(N4, dtype=np.uint16)
    ident_key = ident4.tobytes()
    # BFS W4, storing parent tree for paths and current frontier arrays only
    id_of = {ident_key: 0}
    parent = [-1]; letter = [-1]; depth = [0]
    frontier = [(0, ident4)]
    rels = set()
    layer_counts = {0: 1}

    def get_path(i):
        out = []
        while parent[i] != -1:
            out.append(letter[i]); i = parent[i]
        out.reverse(); return tuple(out)

    for d in range(1, RMAX + 1):
        nxt = []
        newc = 0
        for pid, x in frontier:
            for li in range(4):
                y = x[gs4[li]]
                ky = y.tobytes()
                oid = id_of.get(ky)
                if oid is None:
                    oid = len(parent)
                    id_of[ky] = oid
                    parent.append(pid); letter.append(li); depth.append(d)
                    nxt.append((oid, y)); newc += 1
                else:
                    # extract relator path(pid)+li * inverse(path(oid))
                    pw = get_path(pid) + (li,)
                    ow = get_path(oid)
                    rw = free_reduce(pw + inv_word(ow))
                    if rw:
                        rels.add(rw)
        frontier = nxt
        layer_counts[d] = newc
        print(f"W4 R={d} ball={len(parent)} rels={len(rels)} t={time.time()-t0:.1f}", flush=True)

    # evaluate all relators in W4 (sanity) and W5
    gs5, N5 = make_gens(5)
    ident5 = np.arange(N5, dtype=np.uint16)
    gs6, N6 = make_gens(6)
    ident6 = np.arange(N6, dtype=np.uint32)

    def count_broken(gs, ident, max_rels=None):
        broken = []
        for w in sorted(rels, key=lambda z: (len(z), z)):
            if max_rels and len(broken) >= max_rels: break
            q = ident.copy()
            for li in w:
                q = q[gs[li]]
            if not np.array_equal(q, ident):
                broken.append(w)
        return broken

    t1 = time.time()
    broken4 = count_broken(gs4, ident4, 5)
    broken5 = count_broken(gs5, ident5)
    t2 = time.time()
    broken6 = count_broken(gs6, ident6)
    print("evaluation seconds", time.time()-t1, "broken4", len(broken4), "broken5", len(broken5), "broken6", len(broken6), "W6_s", time.time()-t2, flush=True)

    def reduce_cyclic(w):
        # canonical rotation up to cyclic shifts for reporting only
        if not w: return w
        return min(w[i:]+w[:i] for i in range(len(w)))

    canon = sorted(set(reduce_cyclic(w) for w in rels))
    broken5_set = set(broken5)
    out = dict(
        source="routeB4_kernel_splitting",
        W4_ball_radius10=layer_counts,
        relator_count=len(rels),
        relator_count_cyclic=len(canon),
        relator_length_hist={str(k): sum(1 for w in canon if len(w)==k) for k in sorted(set(map(len,canon)))},
        W4_broken_sample=len(broken4),
        W5_broken_count=len(broken5),
        W5_broken_sample=[list(w) for w in sorted(broken5, key=lambda z:(len(z),z))[:20]],
        W5_injective_on_radius10_ball=(len(broken5)==0),
        W6_broken_count=len(broken6),
        W6_broken_sample=[list(w) for w in sorted(broken6, key=lambda z:(len(z),z))[:20]],
        W6_injective_on_radius10_ball=(len(broken6)==0),
        wall_s=time.time()-t0,
    )
    p = ROOT/"output/routeB4_kernel_splitting.json"
    p.write_text(json.dumps(out, indent=1)+"\n")
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
