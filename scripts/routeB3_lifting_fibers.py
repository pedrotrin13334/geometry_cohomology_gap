#!/usr/bin/env python3
"""Route B3 lifting, shell, and fiber diagnostics for the alternating tower.

Re-runs the exact-invariant ball BFS for W_D (D=2,3,4) and records:
  * exact fiber distributions at each radius (mass fractions, moments,
    RB10.3 lower bounds);
  * RB11/RB12 ball-local lifting data b_D and t_D for W_D -> W_{D-1};
  * shell decomposition R -> R+2 of new W_D classes into classes over new
    quotient classes vs over old quotient classes (class splitting);
  * tower products of L_i and of the sharper class-lift multiplicity Lambda_i.

Writes output/routeB3_lifting_fibers.json.
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from routeB3_target_radii import (  # noqa: E402
    ExactInvariantEngine,
    build_gens,
    cycle_type_list,
)


def run_level(D, RMAX, CAP=200000):
    ms = {d: d + 4 for d in range(1, D + 1)}
    build_dims = [ms[d] for d in range(1, D + 1)]
    dims = list(reversed(build_dims))
    N = 1
    for m in build_dims:
        N *= m
    gx, gy = build_gens(D, ms)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(np.uint32))
    ident = np.arange(N, dtype=np.uint32)
    engine = ExactInvariantEngine(dims)

    inv_id = {}
    proj_id = {}
    inv_to_proj = []
    inv_counts = []
    # snapshot sets at each radius
    snap_inv = []
    snap_proj = []

    def get_id(table, obj):
        v = table.get(obj)
        if v is None:
            v = len(table)
            table[obj] = v
        return v

    inv0, top0 = engine.invariant(ident, 0)
    iid0 = get_id(inv_id, inv0)
    pid0 = get_id(proj_id, top0)
    inv_to_proj.append(pid0)
    inv_counts.append(1)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    rows = []
    t0 = time.time()

    def snapshot():
        invs = set(i for i, c in enumerate(inv_counts) if c > 0)
        projs = set(inv_to_proj[i] for i in invs)
        return invs, projs

    def record(R, new_inv_count=0):
        B = len(ball)
        invs, projs = snapshot()
        fibers = [c for c in inv_counts if c > 0]
        max_fib = max(fibers)
        # threshold masses
        thresholds = sorted(set([1, 2, 4, 8, 16, 32, 64, 128, R, 2 * R, 4 * R, 8 * R]))
        thresholds = [T for T in thresholds if T > 0]
        mass = {}
        for T in thresholds:
            s = sum(c for c in fibers if c <= T)
            mass[str(T)] = s / B
        # project-class b_D and t_D
        b_by_p = Counter()
        t_by_p = Counter()
        for i in invs:
            p = inv_to_proj[i]
            b_by_p[p] += inv_counts[i]
            t_by_p[p] += 1
        max_b = max(b_by_p.values()) if b_by_p else 0
        max_t = max(t_by_p.values()) if t_by_p else 0
        row = dict(
            R=R, ball=B, exact_invariants=len(invs), cycle_invariants=None,
            new_exact=new_inv_count,
            max_ball_fiber=max_fib,
            mean_ball_fiber=B / len(invs),
            inv_expectation=len(invs) / B,
            sum_fiber_sq=sum(c * c for c in fibers),
            second_moment_fiber=sum(c * c for c in fibers) / B,
            max_proj_b=max_b, max_over_t=max_t,
            distinct_proj_invs=len(projs),
            fiber_histogram_top=sorted(fibers, reverse=True)[:10],
            mass_fraction_le=mass,
        )
        rows.append(row)
        snap_inv.append((R, invs))
        snap_proj.append((R, projs))
        return row

    record(0, 1)
    print(f"D={D} start N={N}", flush=True)
    capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        new_inv = 0
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    inv_y, top_inv_y = engine.invariant(y, 0)
                    iid = get_id(inv_id, inv_y)
                    pid = get_id(proj_id, top_inv_y)
                    if iid == len(inv_counts):
                        inv_to_proj.append(pid)
                        inv_counts.append(1)
                        new_inv += 1
                    else:
                        inv_counts[iid] += 1
                        # invariant -> projection must be consistent
                        assert inv_to_proj[iid] == pid
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        row = record(R, new_inv)
        print(
            "D=%d R=%d B=%d inv=%d maxF=%d maxb=%d maxt=%d new=%d t=%.2f"
            % (D, R, row["ball"], row["exact_invariants"],
               row["max_ball_fiber"], row["max_proj_b"], row["max_over_t"],
               new_inv, time.time() - t0),
            flush=True,
        )
        if capped or not nxt:
            break

    # shell decomposition for pairs (R, R+2)
    shells = []
    snap_inv_d = dict(snap_inv)
    snap_proj_d = dict(snap_proj)
    for R in range(0, RMAX - 1):
        if R + 2 not in snap_inv_d:
            continue
        inv0s, proj0s = snap_inv_d[R], snap_proj_d[R]
        inv1s, proj1s = snap_inv_d[R + 2], snap_proj_d[R + 2]
        new_projs = proj1s - proj0s
        new_invs = inv1s - inv0s
        over_new_proj = 0
        over_old_proj = 0
        old_proj_gaining = set()
        for i in new_invs:
            p = inv_to_proj[i]
            if p in new_projs:
                over_new_proj += 1
            else:
                over_old_proj += 1
                old_proj_gaining.add(p)
        shells.append(dict(
            R0=R, R1=R + 2,
            new_quotient_classes=len(new_projs),
            new_top_classes=len(new_invs),
            new_top_over_new_quotient=over_new_proj,
            new_top_over_old_quotient=over_old_proj,
            old_quotient_classes_gaining=len(old_proj_gaining),
            quotient_growth_ratio=(
                len(proj1s) / len(proj0s) if proj0s else None
            ),
            top_growth_ratio=(
                len(inv1s) / len(inv0s) if inv0s else None
            ),
        ))
    return dict(
        depth=D, dims=build_dims, N=N, rmax=RMAX, capped=capped,
        wall_s=time.time() - t0, rows=rows, target_shells=[
            s for s in shells if s["R0"] % 2 == 0
        ], shells=shells,
    )


def main():
    data = {}
    for D in (2, 3, 4):
        data[str(D)] = run_level(D, 10)
    # tower products at common radii
    tower = []
    for R in range(0, 11):
        rec = {"R": R}
        ok = True
        for D in (2, 3, 4):
            rows = {r["R"]: r for r in data[str(D)]["rows"]}
            if R not in rows:
                ok = False
                break
            row = rows[R]
            rec[f"D{D}"] = {
                "f": row["exact_invariants"],
                "q": row["distinct_proj_invs"],
                "L_b": row["max_proj_b"],
                "Lambda_t": row["max_over_t"],
            }
        if not ok:
            continue
        # products from W4 down to W2, W3, and W1
        rec["prod_L_D4_to_D2"] = rec["D4"]["L_b"] * rec["D3"]["L_b"]
        rec["prod_L_D4_to_D1"] = (
            rec["D4"]["L_b"] * rec["D3"]["L_b"] * rec["D2"]["L_b"]
        )
        rec["prod_Lambda_D4_to_D2"] = rec["D4"]["Lambda_t"] * rec["D3"]["Lambda_t"]
        rec["prod_Lambda_D4_to_D1"] = (
            rec["D4"]["Lambda_t"] * rec["D3"]["Lambda_t"] * rec["D2"]["Lambda_t"]
        )
        rec["fD4_over_fD2"] = rec["D4"]["f"] / rec["D2"]["f"]
        rec["fD4_over_fD1"] = rec["D4"]["f"] / rec["D2"]["q"]
        # RB16 radius-growth lower bounds at target radii R=2m for m=2,3,4
        if R in (4, 6, 8):
            m = R // 2
            top = rec[f"D{m}"]
            # quotient is D=m-1 (for m=2 quotient W1; for m=3 quotient W2; m=4 quotient W3)
            pass
        tower.append(rec)

    # RB16 target tests using exact same-radius quotient ratios:
    # m=3: quotient W2 R6->8; m=4: quotient W3 R8->10; m=2: quotient W1 R4->6
    byD = {D: {r["R"]: r for r in data[str(D)]["rows"]} for D in (2, 3, 4)}
    rb16 = {}
    for m in (2, 3, 4):
        R = 2 * m
        qname = f"D{m-1}" if m - 1 >= 2 else "D2_proj_W1"
        if m == 2:
            # quotient W1 class counts are distinct_proj_invs of D2 rows
            q0 = byD[2][R]["distinct_proj_invs"]
            q1 = byD[2][R + 2]["distinct_proj_invs"]
            Lb = byD[2][R]["max_proj_b"]
            Lt = byD[2][R]["max_over_t"]
        else:
            q0 = byD[m - 1][R]["exact_invariants"]
            q1 = byD[m - 1][R + 2]["exact_invariants"]
            Lb = byD[m][R]["max_proj_b"]
            Lt = byD[m][R]["max_over_t"]
        f0 = byD[m][R]["exact_invariants"]
        f1 = byD[m][R + 2]["exact_invariants"]
        qratio = q1 / q0
        rb16[f"m={m}_R={R}->{R+2}"] = {
            "f_top": [f0, f1],
            "actual_f_ratio": f1 / f0,
            "q_quotient_classes": [q0, q1],
            "quotient_ratio": qratio,
            "L_b_RB11": Lb,
            "Lambda_t_opt": Lt,
            "naive_RB11_ratio_bound_q_over_Lb": qratio / Lb,
            "RB16_shell_increment_lower_bound": 1 + (qratio - 1) / Lt if Lt else None,
            "RB16_if_using_Lb_instead_of_Lt": 1 + (qratio - 1) / Lb if Lb else None,
        }

    out = dict(
        source="routeB3_lifting_fibers",
        per_depth=data,
        tower_products=tower,
        RB16_target_tests=rb16,
    )
    OUT = ROOT / "output/routeB3_lifting_fibers.json"
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", OUT)
    print(json.dumps(rb16, indent=1))
    print("tower sample:")
    for rec in tower:
        if rec["R"] in (4, 6, 8, 10):
            print(rec)


if __name__ == "__main__":
    main()
