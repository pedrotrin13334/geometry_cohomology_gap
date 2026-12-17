#!/usr/bin/env python3
"""Route B4 tower structure: point-projection multiplicities, refinement density,
exact global class-lift multiplicity, and direct suffix diagnostics.

Exact recursive invariant (atlas convention; lower bound on actual W_D classes
if full class separation were not assumed).  Reads nothing from atlas DB and
writes output/routeB4_tower_structure.json.
"""
from __future__ import annotations
import json, sys, time, itertools
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import ExactInvariantEngine, build_gens, cycle_type_list

LETTERS = ("X", "Y", "Xi", "Yi")


def run_depth(D, RMAX):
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
    m_top = dims[0]
    nsub = N // m_top
    eng = ExactInvariantEngine(dims)

    ball = {ident.tobytes(): ident}
    frontier = [ident]
    inv_id = {}
    inv_keys = []
    inv_of = {}
    topq_key_id = {}
    topq_counts = Counter()
    topq_counts_at = []
    seen_ball = 0

    def get_iid(inv):
        v = inv_id.get(inv)
        if v is None:
            v = len(inv_keys); inv_id[inv] = v; inv_keys.append(inv)
        return v

    def top_perm(p):
        if D == 1:
            return p
        return (p.reshape(nsub, m_top)[:, 0] // m_top).astype(np.uint32)

    def add_key(ky, p):
        inv, top_inv = eng.invariant(p, 0)
        ii = get_iid(inv)
        inv_of[ky] = ii
        if D > 1:
            q = top_perm(p)
            qk = q.tobytes()
            qid = topq_key_id.get(qk)
            if qid is None:
                qid = len(topq_key_id); topq_key_id[qk] = qid
            topq_counts[qid] += 1

    add_key(ident.tobytes(), ident)
    byR_keys = {0: [ident.tobytes()]}
    t0 = time.time()
    capped = False
    Rcap = 200000

    for R in range(1, RMAX + 1):
        nxt = []
        new_count = 0
        for x in frontier:
            for g in gens:
                y = x[g]
                ky = y.tobytes()
                if ky not in ball:
                    ball[ky] = y
                    nxt.append(y)
                    add_key(ky, y)
                    new_count += 1
                    if len(ball) >= Rcap:
                        capped = True; break
            if capped:
                break
        frontier = nxt
        byR_keys[R] = [y.tobytes() for y in nxt]
        print(f"D={D} R={R} ball={len(ball)} inv={len(inv_keys)} new={new_count} t={time.time()-t0:.1f}", flush=True)
        if capped or not nxt:
            break

    # ever-reached invariant IDs at each radius
    ever = {}
    prev = set()
    for R in range(0, RMAX + 1):
        if R not in byR_keys:
            break
        s = prev | set(inv_of[k] for k in byR_keys[R])
        ever[R] = s
        prev = s

    def nested_top(inv, steps):
        # Full invariant I_i = (P_{i+1}, local_data), where P_j=(I_j, P_{j+1})
        # is the pair returned as the second component of engine.invariant.
        # Stepping down one quotient level from I_i gives P_{i+1}; further
        # steps go through P's second component.
        if steps == 0:
            return inv
        cur = inv[0]
        for _ in range(steps - 1):
            cur = cur[1]
        return cur

    rows = []
    for R in sorted(ever):
        invs = ever[R]
        fibers = Counter(inv_of[k] for k in ball if False)  # placeholder
        # ball at radius R = union byR_keys[0..R]; maintain recompute incrementally?
        # compute fiber counts from invariant reachable; easier scan keys depth<=R
        # build list once per snapshot expensive O(R*B); use prefix sets of keys
        pass

    # Build prefix key sets incrementally and row metrics
    prefix_keys = set()
    for R in sorted(ever):
        prefix_keys.update(byR_keys[R])
        fcnt = Counter(inv_of[k] for k in prefix_keys)
        fiber_vals = list(fcnt.values())
        B = len(prefix_keys)
        maxfib = max(fiber_vals)
        # projection point-fiber histogram over q in projected ball
        # Count top-permutation multiplicity within prefix_keys
        qcnt = Counter()
        for k in prefix_keys:
            if D > 1:
                p = ball[k]
                q = top_perm(p)
                qcnt[q.tobytes()] += 1
        if D > 1:
            qvals = list(qcnt.values())
            maxN = max(qvals)
            N_hist = dict(sorted(Counter(qvals).items()))
            distinct_proj_points = len(qcnt)
        else:
            maxN = 1; N_hist = {1: B}; distinct_proj_points = B
        # class-level lift t over top quotient invariant
        top_counts = Counter()
        qclass_cnt = Counter()
        for iid in ever[R]:
            inv = inv_keys[iid]
            ti = nested_top(inv, 1) if D > 1 else inv
            top_counts[ti] += 1
        # quotient class met = distinct ti among ever[R], count from fiber counts over projections?
        # t_D = number of top invariants over ti (each reaches ball)
        tvals = list(top_counts.values())
        Lambda = max(tvals)
        # W1 projection class: iterate D-1 times
        w1cnt = Counter()
        for iid in ever[R]:
            inv = inv_keys[iid]
            b = nested_top(inv, D - 1)
            w1cnt[b] += 1
        global_M_W1 = max(w1cnt.values()) if w1cnt else 0
        avg_over_W1 = len(ever[R]) / len(w1cnt) if w1cnt else None
        # density thresholds
        thresholds = sorted(set([1,2,4,8,16,32,64,128,max(1,R),max(1,2*R),max(1,4*R),max(1,8*R)]))
        mass = {str(P): sum(c for c in fiber_vals if c <= P)/B for P in thresholds}
        row = dict(
            R=R, ball=B, invariant_count=len(ever[R]),
            distinct_proj_points=distinct_proj_points,
            max_point_fiber_N=maxN,
            point_fiber_hist=dict(list(N_hist.items())[:20]),
            point_fiber_hist_len=len(N_hist),
            max_top_lift_t=Lambda,
            top_lift_t_hist=dict(sorted(Counter(tvals).items())[:20]),
            global_M_to_W1=global_M_W1,
            distinct_W1_classes=len(w1cnt),
            avg_top_classes_per_W1=avg_over_W1,
            max_ball_fiber=maxfib,
            ball_over_maxfiber=B/maxfib,
            expectation_inv=len(ever[R])/B,
            mass_le=mass,
        )
        rows.append(row)

    # target shells (D-1 target diagonal -> D target)
    shells = []
    for R in range(0, RMAX - 1):
        if R + 2 not in ever:
            continue
        old, new = ever[R], ever[R+2] - ever[R]
        old_top = set(nested_top(inv_keys[i], 1) if D > 1 else inv_keys[i] for i in old)
        new_by_top = Counter(nested_top(inv_keys[i], 1) if D > 1 else inv_keys[i] for i in new)
        over_old = sum(c for t,c in new_by_top.items() if t in old_top)
        # suffix maps from canonical reps of old invariants
        reps = {}
        for k in ball:
            ii = inv_of[k]
            if ii in old and ii not in reps:
                reps[ii] = k
        suffix_stats = {}
        if D > 1:
            for suf in [(0,), (1,), (0,1), (0,3), (1,0), (1,2), (0,0), (1,1)]:
                imgs = []
                for ii, k in reps.items():
                    q = ball[k]
                    for li in suf:
                        q = q[gens[li]]
                    inv, _ = eng.invariant(q, 0)
                    imgs.append(get_iid(inv))
                suffix_stats["".join(LETTERS[i] for i in suf)] = dict(
                    distinct=len(set(imgs)), new_beyond_old=len(set(imgs) - old),
                    ratio_to_old=len(set(imgs)) / len(old) if old else None,
                )
        shells.append(dict(
            R0=R, R1=R+2, old_inv=len(old), new_inv=len(new),
            new_over_old_top=over_old, new_over_new_top=len(new)-over_old,
            old_top_classes=len(old_top), touched_top=len(new_by_top),
            t_dist_over_old={str(k):v for k,v in sorted(Counter(c for t,c in new_by_top.items() if t in old_top).items())},
            suffix_maps=suffix_stats,
        ))

    return dict(
        depth=D, dims=build_dims, N=N, rmax=RMAX, capped=capped,
        wall_s=time.time()-t0, rows=rows,
        target_shells=[s for s in shells if s["R0"] % 2 == 0],
    )


def main():
    out = {"source": "routeB4_tower_structure", "depths": {}}
    for D in (2, 3, 4):
        out["depths"][str(D)] = run_depth(D, 10)
    # combine tower chain products at common radii
    combin = []
    for R in range(0, 11):
        rec = {"R": R}
        ok = True
        for D in (2,3,4):
            rows = {r["R"]: r for r in out["depths"][str(D)]["rows"]}
            if R not in rows:
                ok = False; break
            rr = rows[R]
            rec[f"D{D}"] = {
                "f": rr["invariant_count"],
                "Lambda_step": rr["max_top_lift_t"],
                "N_point": rr["max_point_fiber_N"],
                "global_M_to_W1": rr["global_M_to_W1"],
                "distinct_W1_classes": rr["distinct_W1_classes"],
                "avg_per_W1": rr["avg_top_classes_per_W1"],
                "mass_le_4R": rr["mass_le"].get(str(max(1,4*R))),
            }
        if not ok:
            continue
        rec["prod_Lambda_D4_to_W1"] = rec["D2"]["Lambda_step"] * rec["D3"]["Lambda_step"] * rec["D4"]["Lambda_step"]
        rec["fD4_over_fW1classes"] = rec["D4"]["f"] / rec["D4"]["distinct_W1_classes"] if rec["D4"]["distinct_W1_classes"] else None
        rec["global_M_D4_to_W1"] = rec["D4"]["global_M_to_W1"]
        rec["overcount_product_vs_global"] = (
            rec["prod_Lambda_D4_to_W1"] / rec["global_M_D4_to_W1"] if rec["global_M_D4_to_W1"] else None
        )
        combin.append(rec)
    out["tower_combination"] = combin
    p = ROOT / "output/routeB4_tower_structure.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print(json.dumps(combin[-4:], indent=1))

if __name__ == "__main__":
    main()
