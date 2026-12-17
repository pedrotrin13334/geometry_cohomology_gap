#!/usr/bin/env python3
"""Route B7 actual-tower shell mechanism decomposition.

For each target shell W_D(R0)->W_D(R1), R1=R0+2, across the projection
W_D -> W_{D-1}, partition new top invariant classes into:
  M1: contains an element whose quotient point was already in B_{R0}(Q)
      (new lift over an old quotient point; possible only if point fiber >1);
  M2: quotient point is new at R1, but its quotient conjugacy class was
      already met at R0 (quotient-class enlargement);
  M3: quotient conjugacy class is new (A_new).
Then M1+M2=A_split, M3=A_new, and M1+M2+M3=Delta_f.

Also counts new quotient point elements whose quotient class is old/new.

Writes output/routeB7_shell_mechanisms.json.  No shared docs edited.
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


def nested_top(inv, steps):
    if steps == 0:
        return inv
    cur = inv[0]
    for _ in range(steps - 1):
        cur = cur[1]
    return cur


def run_depth(D, RMAX):
    ms = {d: d + 4 for d in range(1, D + 1)}
    build_dims = [ms[d] for d in range(1, D + 1)]
    dims = list(reversed(build_dims))
    N = 1
    for m in build_dims:
        N *= m
    gx, gy = build_gens(D, ms)
    dt = np.uint16 if N <= 65535 else np.uint32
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
    for R in range(1, RMAX + 1):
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
        print(f"shellmech D={D} R={R} ball={len(ball)} t={time.time()-t0:.1f}",
              flush=True)

    # Prefix key sets and quotient point keys per radius.
    prefix = set()
    old_qpoints_by_R = {}
    inv_by_R = {}
    for R in range(0, RMAX + 1):
        if R not in byR:
            break
        prefix.update(byR[R])
        old_qpoints_by_R[R] = {top_perm(ball[k]).tobytes() for k in prefix}
        inv_by_R[R] = {inv_of[k] for k in prefix}

    shells = []
    for R0 in range(0, RMAX - 1):
        R1 = R0 + 2
        if R1 not in byR:
            continue
        old_invs = inv_by_R[R0]
        now_invs = inv_by_R[R1]
        new_iids = now_invs - old_invs
        old_q_invs = {nested_top(inv_keys[i], 1) for i in old_invs}
        old_qpoints = old_qpoints_by_R[R0]
        new_qpoints = old_qpoints_by_R[R1] - old_qpoints
        new_qpoint_oldclass = 0
        for qk in new_qpoints:
            qperm = np.frombuffer(qk, dtype=np.uint32)
            # quotient point class means invariant of quotient element;
            # top_perm(p) is already a permutation in W_{D-1}.  We must map
            # each ball element, so this block count is done below by keys.
        # Build iid -> any quotient point is old / quotient class old.
        iid_has_old_qpoint = {}
        iid_qinv = {}
        for k in prefix | set(byR.get(R1, [])):
            pass
        # Scan keys in B_{R1} only; new iids do not occur in B_{R0}.
        prefix_R1 = set()
        for R in range(0, R1 + 1):
            prefix_R1.update(byR[R])
        for k in prefix_R1:
            iid = inv_of[k]
            if iid not in new_iids:
                continue
            qp = top_perm(ball[k])
            qb = qp.tobytes()
            if qb in old_qpoints:
                iid_has_old_qpoint[iid] = True
            if iid not in iid_qinv:
                # quotient conjugacy class: exact invariant of quotient perm
                qi = nested_top(inv_keys[iid], 1)
                iid_qinv[iid] = qi
        m1 = m2 = m3 = 0
        for iid in new_iids:
            qi = nested_top(inv_keys[iid], 1)
            if iid_has_old_qpoint.get(iid, False):
                m1 += 1
            elif qi in old_q_invs:
                m2 += 1
            else:
                m3 += 1
        # Quotient point shell classes old/new: map each q point in new shell
        # to quotient invariant by finding any ball element above it.
        qinv_for_point = {}
        for k in prefix_R1:
            qp = top_perm(ball[k])
            qb = qp.tobytes()
            if qb not in old_qpoints:
                qinv_for_point[qb] = nested_top(inv_keys[inv_of[k]], 1)
        q_old_cls = sum(1 for qk, qi in qinv_for_point.items()
                        if qi in old_q_invs)
        q_new_cls = len(qinv_for_point) - q_old_cls
        shells.append(dict(
            R0=R0, R1=R1, old_f=len(old_invs), new_f=len(new_iids),
            Delta_f=len(new_iids),
            M1_new_lift_over_old_quotient_point=m1,
            M2_quotient_class_enlargement=m2,
            M3_new_quotient_class=m3,
            identity_checks=dict(
                M1_plus_M2_plus_M3_eq_Delta_f=(m1 + m2 + m3 == len(new_iids)),
                M1_plus_M2_eq_A_split=(
                    (m1 + m2) == sum(1 for i in new_iids
                                     if nested_top(inv_keys[i], 1) in old_q_invs)),
            ),
            new_quotient_points=len(new_qpoints),
            new_quotient_points_old_class=q_old_cls,
            new_quotient_points_new_class=q_new_cls,
        ))
    return dict(D=D, Rmax=RMAX, wall_s=round(time.time() - t0, 2),
                shells=shells)


def main():
    out = {"source": "routeB7_shell_mechanisms", "depths": {}}
    for D, RMAX in ((2, 6), (3, 8), (4, 10)):
        out["depths"][str(D)] = run_depth(D, RMAX)
    p = ROOT / "output/routeB7_shell_mechanisms.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    for D in (2, 3, 4):
        rec = out["depths"][str(D)]
        tgt = rec["shells"][-1]
        print("D", D, "target", tgt)


if __name__ == "__main__":
    main()
