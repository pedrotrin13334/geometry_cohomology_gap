#!/usr/bin/env python3
"""Exact M2 absorption U in the W4 R=8->10 shell (alternating tower).

U counts new quotient points in old quotient classes whose unique W4 lift
lies in an old W4 class.  Since projection W4->W3 is injective on B_10,
    r_old = U + sum_{new M2 classes} |C cap B_10|.
This script computes that split exactly, plus the fiber-size distribution of
M2 classes.

Writes output/routeB9_m2_absorption.json.  Single-threaded, nice-friendly.
"""
from __future__ import annotations
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import ExactInvariantEngine, build_gens


def nested_top(inv, steps=1):
    return inv[0] if steps == 1 else None


def main():
    D = 4
    R0, R1 = 8, 10
    ms = {d: d + 4 for d in range(1, D + 1)}
    build_dims = [ms[d] for d in range(1, D + 1)]
    dims = list(reversed(build_dims))
    N = 1
    for m in build_dims:
        N *= m
    gx, gy = build_gens(D, ms)
    dt = np.uint16
    gens = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(dt))
    ident = np.arange(N, dtype=dt)
    m_top = dims[0]
    nsub = N // m_top
    eng = ExactInvariantEngine(dims)

    def top_perm(p):
        return (p.reshape(nsub, m_top)[:, 0] // m_top).astype(np.uint32)

    inv_id = {}
    inv_keys = []
    inv_of = {}
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    byR = {0: [ident.tobytes()]}

    def get_iid(inv):
        v = inv_id.get(inv)
        if v is None:
            v = len(inv_keys)
            inv_id[inv] = v
            inv_keys.append(inv)
        return v

    inv_of[ident.tobytes()] = get_iid(eng.invariant(ident, 0)[0])
    t0 = time.time()
    for R in range(1, R1 + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                ky = y.tobytes()
                if ky not in ball:
                    ball[ky] = y
                    nxt.append(y)
                    inv_of[ky] = get_iid(eng.invariant(y, 0)[0])
        frontier = nxt
        byR[R] = [y.tobytes() for y in nxt]
        print(f"absorb D=4 R={R} ball={len(ball)} inv={len(inv_keys)} "
              f"t={time.time()-t0:.1f}", flush=True)

    prefix0 = set()
    for R in range(0, R0 + 1):
        prefix0.update(byR[R])
    prefix1 = set(prefix0)
    for R in range(R0 + 1, R1 + 1):
        prefix1.update(byR[R])
    old_invs = {inv_of[k] for k in prefix0}
    now_invs = {inv_of[k] for k in prefix1}
    new_iids = now_invs - old_invs
    old_q_invs = {nested_top(inv_keys[i], 1) for i in old_invs}
    old_qpoints = {top_perm(ball[k]).tobytes() for k in prefix0}

    # Classify new classes and count ball element fiber per new iid.
    fiber = Counter(inv_of[k] for k in prefix1)
    old_qpoint_any = set()
    for k in prefix1:
        iid = inv_of[k]
        if iid in new_iids:
            if top_perm(ball[k]).tobytes() in old_qpoints:
                old_qpoint_any.add(iid)
    m1_ids, m2_ids, m3_ids = set(), set(), set()
    for iid in new_iids:
        qi = nested_top(inv_keys[iid], 1)
        if iid in old_qpoint_any:
            m1_ids.add(iid)
        elif qi in old_q_invs:
            m2_ids.add(iid)
        else:
            m3_ids.add(iid)

    # New quotient points in old quotient classes.
    new_qpoint_oldclass = 0
    new_qpoint_newclass = 0
    qinv_for_point = {}
    for k in prefix1:
        qb = top_perm(ball[k]).tobytes()
        if qb not in old_qpoints:
            qinv_for_point[qb] = nested_top(inv_keys[inv_of[k]], 1)
    for qb, qi in qinv_for_point.items():
        if qi in old_q_invs:
            new_qpoint_oldclass += 1
        else:
            new_qpoint_newclass += 1
    r_old = new_qpoint_oldclass

    m2_sizes = [fiber[iid] for iid in m2_ids]
    m3_sizes = [fiber[iid] for iid in m3_ids]
    m2_fiber_sum = sum(m2_sizes)
    m3_fiber_sum = sum(m3_sizes)
    U = r_old - m2_fiber_sum
    # Also count absorbed new elements in old top classes directly: new keys
    # in old invariants whose quotient point is new and in old quotient class.
    absorbed_direct = 0
    for k in prefix1:
        if k in prefix0:
            continue
        iid = inv_of[k]
        if iid in old_invs:
            qb = top_perm(ball[k]).tobytes()
            if qb not in old_qpoints and nested_top(inv_keys[iid], 1) in old_q_invs:
                absorbed_direct += 1

    out = dict(
        source="routeB9_m2_absorption",
        D=4, R0=R0, R1=R1,
        Delta_f=len(new_iids),
        M1=len(m1_ids), M2=len(m2_ids), M3=len(m3_ids),
        r_old_new_quotient_points_in_old_classes=r_old,
        r_new_new_quotient_points_in_new_classes=new_qpoint_newclass,
        sum_M2_fiber_sizes=m2_fiber_sum,
        U_absorbed_into_old_top_classes=U,
        absorbed_direct_count=absorbed_direct,
        identities=dict(
            Delta_equals_M1_M2_M3=(len(new_iids) == len(m1_ids)+len(m2_ids)+len(m3_ids)),
            M1_zero=(len(m1_ids) == 0),
            r_old_partition=(r_old == U + m2_fiber_sum),
            r_new_equals_M3_fiber_sum=(new_qpoint_newclass == m3_fiber_sum),
            U_equals_direct=(U == absorbed_direct),
            r_old_check=(new_qpoint_oldclass + new_qpoint_newclass
                         == len(qinv_for_point)),
        ),
        M2_fiber_histogram={str(k): v for k, v in sorted(Counter(m2_sizes).items())},
        M2_average_fiber=(m2_fiber_sum / len(m2_sizes) if m2_sizes else None),
        M2_max_fiber=max(m2_sizes) if m2_sizes else None,
        wall_s=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB9_m2_absorption.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
