#!/usr/bin/env python3
"""Route B4 bounded-degree (true finite-state recursion) tower diagnostics.

Uses the same 2-generator recurrence as the alternating tower but fixed local
degree d (so the resulting self-similar recursion has a fixed finite state set
and fixed alphabet). Computes exact recursive invariant counts, ball point
projection multiplicities N_i, per-step class-lift Lambda_i, global lifts,
fiber inverse expectation and density diagnostics.

Writes output/routeB4_fixed_degree_tower.json.
"""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import ExactInvariantEngine, build_gens

def run(dval, D, RMAX):
    ms = {d: dval for d in range(1, D + 1)}
    build_dims = [dval] * D
    dims = list(reversed(build_dims))
    N = dval ** D
    gx, gy = build_gens(D, ms)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(np.uint32))
    ident = np.arange(N, dtype=np.uint32)
    m_top = dval; nsub = N // m_top
    eng = ExactInvariantEngine(dims)

    inv_id = {}; inv_keys = []; inv_of = {}
    ball = {ident.tobytes(): ident}; frontier = [ident]
    byR = {0: [ident.tobytes()]}
    def get_iid(inv):
        v = inv_id.get(inv)
        if v is None:
            v = len(inv_keys); inv_id[inv] = v; inv_keys.append(inv)
        return v
    def add(p):
        inv, top = eng.invariant(p, 0)
        return get_iid(inv), top
    k0 = ident.tobytes(); inv_of[k0], _ = add(ident)
    t0 = time.time(); capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]; ky = y.tobytes()
                if ky not in ball:
                    ball[ky] = y; nxt.append(ky); inv_of[ky], _ = add(y)
        frontier = [ball[k] for k in nxt]
        byR[R] = nxt
        print(f"fixed d={dval} D={D} R={R} ball={len(ball)} inv={len(inv_keys)} t={time.time()-t0:.1f}", flush=True)
        if len(ball) > 300000:
            capped = True; break
        if not nxt:
            break

    ever = {}; prefix = set()
    for R in sorted(byR):
        prefix = set(ever.keys()) # dummy
        # use incremental key set
        break
    prefix_keys = set(); ever = {}
    prev = set()
    for R in sorted(byR):
        prefix_keys.update(byR[R])
        prev = prev | set(inv_of[k] for k in byR[R])
        ever[R] = set(prev)

    def topq(p):
        if D == 1: return p
        return (p.reshape(nsub, m_top)[:, 0] // m_top).astype(np.uint32)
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
        fcnt = Counter(inv_of[k] for k in prefix_keys if False)
        # prefix by radius recompute from ever sets fiber counts need counts not just ever
        # recompute key set <=R
        pass
    # redo cleanly prefixes list
    prefix_keys = set(); rows = []
    for R in sorted(byR):
        prefix_keys.update(byR[R])
        B = len(prefix_keys)
        fcnt = Counter(inv_of[k] for k in prefix_keys)
        fvals = list(fcnt.values()); maxfib = max(fvals)
        if D > 1:
            qcnt = Counter(topq(ball[k]).tobytes() for k in prefix_keys)
            qvals = list(qcnt.values()); maxN = max(qvals)
            Nhist = dict(sorted(Counter(qvals).items()))
        else:
            maxN = 1; Nhist = {1: B}
        top_counts = Counter(nested_top(inv_keys[i], 1) if D > 1 else inv_keys[i] for i in ever[R])
        tvals = list(top_counts.values()); Lambda = max(tvals)
        w1cnt = Counter(nested_top(inv_keys[i], D - 1) for i in ever[R])
        globalM = max(w1cnt.values()) if w1cnt else 0
        thresholds = sorted(set([1,2,4,8,16,32,64,128,max(1,R),max(1,2*R),max(1,4*R),max(1,8*R)]))
        mass = {str(P): sum(c for c in fvals if c <= P)/B for P in thresholds}
        rows.append(dict(
            R=R, ball=B, invariant_count=len(ever[R]), distinct_proj_points=(len(qcnt) if D>1 else B),
            max_point_fiber_N=maxN, point_fiber_hist=dict(list(Nhist.items())[:20]),
            max_top_lift_t=Lambda, global_M_to_W1=globalM, distinct_W1_classes=len(w1cnt),
            avg_top_classes_per_W1=(len(ever[R])/len(w1cnt) if w1cnt else None),
            max_ball_fiber=maxfib, ball_over_maxfiber=B/maxfib,
            expectation_inv=len(ever[R])/B, mass_le=mass,
        ))
    return dict(d=dval, depth=D, N=N, rmax=RMAX, capped=capped, wall_s=time.time()-t0, rows=rows)

def main():
    out = {"source": "routeB4_fixed_degree_tower", "d": 5, "depths": {}}
    for D in (2, 3, 4):
        out["depths"][str(D)] = run(5, D, 10)
    # combine tower chain D4->W1
    comb = []
    for R in range(0, 11):
        rec = {"R": R}; ok = True
        for D in (2,3,4):
            rows = {r["R"]: r for r in out["depths"][str(D)]["rows"]}
            if R not in rows: ok=False; break
            rr = rows[R]
            rec[f"D{D}"] = dict(f=rr["invariant_count"], Lambda=rr["max_top_lift_t"],
                N=rr["max_point_fiber_N"], globalM=rr["global_M_to_W1"],
                W1classes=rr["distinct_W1_classes"],
                mass4R=rr["mass_le"].get(str(max(1,4*R))),
                E=rr["expectation_inv"])
        if not ok: continue
        rec["prod_Lambda_D4_W1"] = rec["D2"]["Lambda"]*rec["D3"]["Lambda"]*rec["D4"]["Lambda"]
        rec["globalM_D4_W1"] = rec["D4"]["globalM"]
        rec["fD4_over_fW1"] = rec["D4"]["f"] / rec["D4"]["W1classes"] if rec["D4"]["W1classes"] else None
        comb.append(rec)
    out["tower_combination"] = comb
    p = ROOT/"output/routeB4_fixed_degree_tower.json"
    p.write_text(json.dumps(out, indent=1)+"\n")
    print("wrote",p)

if __name__ == "__main__":
    main()
