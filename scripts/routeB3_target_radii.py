#!/usr/bin/env python3
"""Route B3 exact target-radius diagnostics for the growing alternating tower.

Computes, for W_D = A_{D+4} wr ... wr A_5 with the compatible two-generator
recursion, the exact recursive wreath conjugacy invariant up to a requested
radius, including the target radii 2m -> 2m+2:
  * ball size, exact invariant count, cycle-type count;
  * shell counts of new invariants;
  * exact ball-fiber statistics (max / sum squares / inverse-fiber expectation);
  * ball-local lifting data for W_D -> W_{D-1}: b_D histogram grouped by
    projected W_{D-1} conjugacy class, t_D counts of W_D classes over it,
    max b_D and max t_D (RB11/RB12 diagnostics).

Reads no atlas writes. Writes output/routeB3_target_radii_D<d>.json.

Usage: python3 scripts/routeB3_target_radii.py D RMAX [CAP]
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTDIR = ROOT / "output"


def alt_gens(m):
    a = list(range(m))
    a[0], a[1], a[2] = 1, 2, 0
    b = list(range(m))
    if m % 2 == 0:
        # long cycle times (0 1): b[i] = long[swap[i]]
        swap0, swap1 = 1, 0
        # long cycle maps i -> i+1 mod m
        # b[i] = swap[i] + 1 mod m
        for i in range(m):
            si = swap0 if i == 0 else (swap1 if i == 1 else i)
            b[i] = (si + 1) % m
    else:
        for i in range(m):
            b[i] = (i + 1) % m
    return a, b


def build_points(d, ms):
    if d == 1:
        return [(k,) for k in range(ms[1])]
    sub = build_points(d - 1, ms)
    return [u + (k,) for u in sub for k in range(ms[d])]


def build_gens(d, ms):
    if d == 1:
        a, b = alt_gens(ms[1])
        return list(a), list(b)
    px, py = build_gens(d - 1, ms)
    sub_pts = build_points(d - 1, ms)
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


def cycles_of_list(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            cyc = []
            j = i
            while not seen[j]:
                seen[j] = True
                cyc.append(j)
                j = p[j]
            out.append(cyc)
    return out


def cycle_type_list(p):
    return tuple(sorted(len(c) for c in cycles_of_list(p)))


def parity_list(p):
    par = 0
    for c in cycles_of_list(p):
        if len(c) % 2 == 0:
            par ^= 1
    return par


_local_class_cache = {}


def local_class(perm_tuple):
    """Class id for a permutation of m points viewed as an element of A_m.

    The local data records the S_m cycle type together with the A_m split
    sign for split types (all parts odd and distinct).  A tuple is hashable.
    """
    key = perm_tuple
    hit = _local_class_cache.get(key)
    if hit is not None:
        return hit
    m = len(key)
    ct = cycle_type_list(key)
    if all(l % 2 == 1 for l in ct) and len(set(ct)) == len(ct):
        # parity of conjugator to canonical layout by descending length
        by_len = {}
        for c in cycles_of_list(key):
            by_len.setdefault(len(c), []).append(c)
        h = [None] * m
        pos = 0
        for lam in sorted(ct, reverse=True):
            for c in by_len[lam]:
                start = min(c)
                j = start
                while True:
                    h[j] = pos
                    pos += 1
                    j = key[j]
                    if j == start:
                        break
        val = (ct, parity_list(h))
    else:
        val = (ct, 0)
    _local_class_cache[key] = val
    return val


class ExactInvariantEngine:
    """Recursive wreath exact invariant with projection caches.

    dims = [m_D, m_{D-1}, ..., m_1] where m_D is the base layer size of the
    current level (number of points in each block).
    """

    def __init__(self, dims):
        self.dims = list(dims)
        # cache exact invariant (hashable tuple) keyed by permutation bytes,
        # per remaining-dimension suffix
        self.caches = [dict() for _ in range(len(dims))]
        self.identity_by_level = {}

    def _identity_inv(self, level):
        if level not in self.identity_by_level:
            dims = self.dims[level:]
            if not dims:
                val = None
            else:
                # identity permutation invariant
                pass
        return None

    def invariant(self, p, level=0):
        """p is a numpy uint32 array over N_level points.

        Returns (inv, top_inv) where inv is the exact invariant for the
        remaining tower starting at dims[level], and top_inv is the invariant
        of the block projection (level+1).
        """
        dims = self.dims
        if level >= len(dims):
            return ((),)
        # key on raw permutation bytes
        key = p.tobytes()
        cache = self.caches[level]
        hit = cache.get(key)
        if hit is not None:
            return hit
        m = dims[level]
        nsub = p.size // m
        if nsub == 0:
            raise ValueError("bad permutation size")
        # permutation acts on points indexed u*m + k (u block, k base point)
        pmat = p.reshape(nsub, m)
        top = (pmat[:, 0] // m).astype(np.int64)
        # block projection invariant (level+1)
        top_inv = self.invariant(top, level + 1) if level + 1 < len(dims) else ((),)
        # base sections: s_u(k) = p(u,k) - top[u]*m
        sec = (pmat.astype(np.int64) - (top * m)[:, None]).astype(np.int64)
        # cycles of top on nsub blocks, compose sections along cycles
        seen = [False] * nsub
        data = []
        for i in range(nsub):
            if not seen[i]:
                cyc = []
                j = i
                while not seen[j]:
                    seen[j] = True
                    cyc.append(j)
                    j = int(top[j])
                # product sections along cycle in the atlas order:
                # prod = compose(sec[u], prod)
                prod = tuple(range(m))
                for u in cyc:
                    row = sec[u]
                    prod = tuple(int(row[prod[k]]) for k in range(m))
                data.append((len(cyc), local_class(prod)))
        data.sort()
        inv = (top_inv, tuple(data))
        res = (inv, top_inv)
        cache[key] = res
        return res


def main():
    if len(sys.argv) < 3:
        print("usage: routeB3_target_radii.py D RMAX [CAP]", file=sys.stderr)
        sys.exit(2)
    D = int(sys.argv[1])
    RMAX = int(sys.argv[2])
    CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    ms = {d: d + 4 for d in range(1, D + 1)}
    build_dims = [ms[d] for d in range(1, D + 1)]
    dims = list(reversed(build_dims))
    N = 1
    for m in build_dims:
        N *= m
    print(f"D={D} dims={build_dims} N={N} RMAX={RMAX}", flush=True)

    gx, gy = build_gens(D, ms)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(np.uint32))
    ident = np.arange(N, dtype=np.uint32)

    engine = ExactInvariantEngine(dims)
    t0 = time.time()
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    inv0, _ = engine.invariant(ident, 0)
    inv_counts = Counter({inv0: 1})
    type_counts = Counter({cycle_type_list(list(ident)): 1})
    proj_counts = Counter()
    over_counts = Counter()
    # for identity, projection invariant is same as top_inv
    top_inv0 = engine.invariant(ident, 0)[1]
    proj_counts[top_inv0] += 1
    over_counts[(top_inv0, inv0)] += 1

    rows = []
    row0 = dict(
        R=0, ball=1, exact_invariants=1, cycle_types=1, new_exact=1,
        new_cycle=1, max_ball_fiber=1, mean_ball_fiber=1.0,
        sum_fiber_sq=1, inv_expectation=1.0,
        max_proj_b=1, max_over_t=1, distinct_proj_invs=1,
    )
    rows.append(row0)
    print("R=0 ball=1 exact=1 types=1 time=%.2f" % (time.time() - t0), flush=True)

    capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        new_inv = 0
        new_type = 0
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    inv_y, top_inv_y = engine.invariant(y, 0)
                    old = inv_counts.get(inv_y, 0)
                    if old == 0:
                        new_inv += 1
                    inv_counts[inv_y] = old + 1
                    ct = cycle_type_list(list(y))
                    old_t = type_counts.get(ct, 0)
                    if old_t == 0:
                        new_type += 1
                    type_counts[ct] = old_t + 1
                    # projected class counts over W_{D-1}
                    if D >= 2:
                        proj_counts[top_inv_y] += 1
                        over_counts[(top_inv_y, inv_y)] += 1
                    else:
                        proj_counts[((),)] += 1
                        over_counts[((), inv_y)] += 1
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        B = len(ball)
        invs = len(inv_counts)
        types = len(type_counts)
        fibers = list(inv_counts.values())
        max_fib = max(fibers)
        sum_sq = sum(v * v for v in fibers)
        # E[1/F] over ball elements: sum_y F(y)*(1/F(y))/|B| = #invs/|B|
        inv_exp = invs / B
        # projected-class b_D = |B_D cap pi^-1(D)|; already proj_counts
        max_proj_b = max(proj_counts.values()) if proj_counts else 0
        # t_D per projected class
        t_by_proj = Counter()
        for (pid, _inv), cnt in over_counts.items():
            # count distinct inv over pid, not elements
            pass
        # compute t per pid by scanning over_counts keys
        pids_by_inv = {}
        for (pid, inv), cnt in over_counts.items():
            pids_by_inv.setdefault(pid, set()).add(inv)
        max_over_t = max((len(s) for s in pids_by_inv.values()), default=0)
        row = dict(
            R=R, ball=B, exact_invariants=invs, cycle_types=types,
            new_exact=new_inv, new_cycle=new_type,
            max_ball_fiber=max_fib,
            mean_ball_fiber=B / invs if invs else None,
            sum_fiber_sq=sum_sq,
            inv_expectation=inv_exp,
            max_proj_b=max_proj_b,
            max_over_t=max_over_t,
            distinct_proj_invs=len(proj_counts),
        )
        rows.append(row)
        print(
            "R=%d ball=%d exact=%d types=%d new_exact=%d new_types=%d "
            "max_fib=%d max_proj_b=%d max_t=%d time=%.2f"
            % (R, B, invs, types, new_inv, new_type, max_fib,
               max_proj_b, max_over_t, time.time() - t0),
            flush=True,
        )
        if capped or not nxt:
            break

    # Summarize target pair ratios and lifting bounds
    byR = {r["R"]: r for r in rows}
    target = {}
    for m in range(1, D + 1):
        r0, r1 = 2 * m, 2 * m + 2
        if r0 in byR and r1 in byR:
            target[f"{r0}->{r1}"] = {
                "f_ratio": byR[r1]["exact_invariants"] / byR[r0]["exact_invariants"],
                "type_ratio": byR[r1]["cycle_types"] / byR[r0]["cycle_types"],
                "ball_ratio": byR[r1]["ball"] / byR[r0]["ball"],
                "f_r0": byR[r0]["exact_invariants"],
                "f_r1": byR[r1]["exact_invariants"],
                "L_at_r0": byR[r0]["max_proj_b"],
                "quotient_ok_if_ratio_gt_L": (
                    byR[r1]["exact_invariants"] / byR[r0]["exact_invariants"]
                ),
            }
    out = dict(
        source="routeB3_target_radii",
        depth=D,
        dims=build_dims,
        N=N,
        rmax=RMAX,
        capped=capped,
        wall_s=time.time() - t0,
        rows=rows,
        target_pairs=target,
        notes=(
            "Exact recursive wreath invariant with A_m split classes. "
            "max_proj_b = max_D |B_R(W_D) cap pi^-1(D)| over W_{D-1} classes D "
            "(RB11 b_D with injective projection on ball). "
            "max_over_t = max_D number of distinct W_D invariants over a "
            "projected W_{D-1} invariant (RB11 t_D)."
        ),
    )
    OUTDIR.mkdir(exist_ok=True)
    path = OUTDIR / f"routeB3_target_radii_D{D}.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print("wrote", path, flush=True)


if __name__ == "__main__":
    main()
