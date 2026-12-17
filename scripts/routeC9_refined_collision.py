#!/usr/bin/env python3
"""Route C9: ball-local refinement of the chief-layer class bound.

For small branch/a2t level quotients computes, on V=N/N' with N=G',
the exact number r_V of occupied N'-cosets in the ball layer L_R, the
maximum occupancy m_V of one N'-coset inside L_R, and the refined bounds
  M_Q(R) <= H_V m_V(R),
  c_N(L_R) >= |L_R|/(H_V m_V(R)),
  c_N(L_R) >= #(Q-orbits on V meeting pi(L_R)) >= ceil(r_V/H_V).
Compares with the C8 global chief bound |L_R|/(H_V |N'|) and exact c_N.

Writes only output/routeC9_refined_collision.json.
"""
import json
import math
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC8_abelian_layers as C8

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC9_refined_collision.json")


def analyze(label, gens, Rcrit, cap=6000):
    t0 = time.time()
    deg = len(gens[0])
    e = C.identity(deg)
    G, ok = C.group_closure(gens, cap=cap)
    if not ok:
        return {"label": label, "complete": False}
    N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=cap)
    n_gens = C8.greedy_generators(N, Ns, Ng, cap=cap) if len(N) > 1 else []
    if n_gens:
        N2, N2g, N2s, N2ok = C.derived_subgroup(N, n_gens, cap=cap)
    else:
        N2, N2s = [e], {e}
    C_Q_V = [g for g in G
             if all(C.commutator(g, n) in N2s for n in n_gens)]
    H_V = len(G) / len(C_Q_V)
    # cosets of N2 in N
    coset_id = {}
    reps = []
    cid = 0
    for x in N:
        if x in coset_id:
            continue
        for n2 in N2:
            y = C.compose(x, n2)
            coset_id[y] = cid
        reps.append(x)
        cid += 1
    V_order = cid
    # action of Q on cosets: use orbit under conjugation by gens
    def conj_coset(c, g):
        x = reps[c]
        y = C.compose(C.compose(g, x), C.inv(g))
        return coset_id[y]
    # exact Q-orbits on V
    orbit_of = {}
    orbit_num = 0
    for c0 in range(V_order):
        if c0 in orbit_of:
            continue
        orb = {c0}
        orbit_of[c0] = orbit_num
        q = [c0]
        while q:
            c = q.pop()
            for g in gens:
                d = conj_coset(c, g)
                if d not in orb:
                    orb.add(d)
                    orbit_of[d] = orbit_num
                    q.append(d)
        orbit_num += 1
    # exact class maps for c_N, M_Q
    if n_gens:
        n_ids, _, _ = C8.orbit_map(N, Ns, n_gens, cap=cap)
    else:
        n_ids = {x: i for i, x in enumerate(N)}
    q_ids, _, _ = C8.orbit_map(N, Ns, gens, cap=cap)
    dist, comp = C.ball_distances(gens, 60, cap=cap)
    L = [x for x in N if dist.get(x, 10 ** 9) <= Rcrit]
    nc = Counter(n_ids[x] for x in L)
    qc = Counter(q_ids[x] for x in L)
    c_counts = Counter(coset_id[x] for x in L)
    r_occ = len(c_counts)
    m_V = max(c_counts.values()) if c_counts else 0
    orbits_met = len({orbit_of[c] for c in c_counts})
    exact_c = len(qc)
    exact_MQ = max(qc.values()) if qc else 0
    return {
        "label": label, "R": Rcrit,
        "group_order": len(G), "N_order": len(N),
        "N2_order": len(N2), "V_order": V_order,
        "H_V": H_V, "Q_orbits_on_V": orbit_num,
        "L_size": len(L),
        "occupied_V_cosets": r_occ,
        "max_coset_occupancy_mV": m_V,
        "Q_orbits_on_V_meeting_L": orbits_met,
        "exact_c_N": exact_c,
        "exact_M_Q": exact_MQ,
        "old_global_chief_bound_cN":
            len(L) / (len(N2) * H_V) if H_V else None,
        "refined_chief_bound_cN":
            len(L) / (H_V * m_V) if H_V and m_V else None,
        "refined_MQ_upper_HV_mV":
            H_V * m_V,
        "orbit_lower_cN": orbits_met,
        "ok_MQ_le_refined": exact_MQ <= H_V * m_V,
        "ok_cN_ge_refined": exact_c + 1e-9 >= len(L) / (H_V * m_V),
        "ok_cN_ge_orbits": exact_c >= orbits_met,
        "ok_orbits_ge_ceil_r_over_HV":
            orbits_met >= math.ceil(r_occ / H_V),
        "seconds": round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC9_refined_collision",
    }
    rows = []
    for name, lev in [("basilica", 3), ("basilica", 4),
                      ("grig012", 3), ("grig012", 4),
                      ("gs3", 2), ("gs3", 3)]:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        rows.append(analyze("%s_L%d" % (name, lev), gens,
                            auto.A ** lev, cap=6000))
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    gens = auto.level_gens(2, unique=True)
    rows.append(analyze("a2t_e18bc378b8_L2", gens, 9, cap=4000))
    result["rows"] = rows
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
