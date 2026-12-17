#!/usr/bin/env python3
"""Route C23: exact level-4/5 lift-excess structure, special-pair audit, and
weighted-excess diagnostics.

Reuses the compact exact G5 pair-state BFS of Route C22 and adds:
  * exact E4 distribution over N3^2 (base lift);
  * exact E5 over A4^2, stratified by one-coordinate / diagonal / off-diagonal;
  * all extremal level-5 pairs and their A4 section coordinates in N3^2;
  * exact distances of special lifts (u,1), (1,u), (u,u) for u in A4;
  * audit of the Route C21 root-parity omission in free pair_ops;
  * corrected free-section lift lengths for small certificate pairs.

Writes only output/routeC23_lift_excess.json.
"""
import collections
import json
import os
import sys
import time
from array import array
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
from routeC21_basilica_structure import sections_at_root
from routeC21_lift_lengths import free_red

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC23_lift_excess.json")


def corrected_free_ops(st):
    """True root-parity-aware right-multiplication transitions on free sections."""
    r, u, v = st
    return [
        (r, u, free_red(v + "a")),
        (r, u, free_red(v + "A")),
        (1 - r, v, free_red(u + "b")),
        (1 - r, free_red(v + "B"), u),
    ]


def corrected_free_bidir(target, half, cap=1200000):
    """Exact bidirectional BFS on root-parity free section pairs.

    The four transitions are pairwise inverses (b<->B, a<->A), so the same
    neighbor operation is valid from both ends.
    """
    start = (0, "", "")
    goal = (0, target[0], target[1])
    if goal == start:
        return {"min_length": 0, "forward_states": 1, "backward_states": 1,
                "capped": False}
    df = {start: 0}
    q = deque([start])
    capped = False
    while q:
        st = q.popleft()
        d = df[st]
        if d >= half:
            continue
        for nb in corrected_free_ops(st):
            if nb not in df:
                df[nb] = d + 1
                q.append(nb)
                if len(df) > cap:
                    capped = True
                    break
        if capped:
            break
    db = {goal: 0}
    q = deque([goal])
    best = None
    capped2 = False
    while q:
        st = q.popleft()
        d = db[st]
        if st in df:
            val = d + df[st]
            if best is None or val < best:
                best = val
        if d >= half:
            continue
        if best is not None and d + 1 >= best:
            continue
        for nb in corrected_free_ops(st):
            if nb not in db:
                db[nb] = d + 1
                q.append(nb)
                if len(db) > cap:
                    capped2 = True
                    break
        if capped2:
            break
    return {
        "min_length": best,
        "forward_states": len(df),
        "backward_states": len(db),
        "capped": capped or capped2,
        "max_half_depth": half,
    }


def main():
    t0 = time.time()
    auto = C.build_named_automaton("basilica")

    # G3, N3
    gens3 = auto.level_gens(3, unique=True)
    G3, _ = C.group_closure(gens3, cap=100000)
    N3, _, _, _ = C.derived_subgroup(G3, gens3, cap=100000)
    d3, _ = C.ball_distances(gens3, 60, cap=100000)

    # G4, N4, A4
    gens4 = auto.level_gens(4, unique=True)
    G4, _ = C.group_closure(gens4, cap=100000)
    n = len(G4)
    idx4 = {g: i for i, g in enumerate(G4)}
    e4 = C.identity(16)
    ei = idx4[e4]
    d4, _ = C.ball_distances(gens4, 60, cap=100000)
    dist4 = [d4[g] for g in G4]
    N4, _, _, _ = C.derived_subgroup(G4, gens4, cap=100000)

    sections = {}
    for g in G4:
        root, secs = sections_at_root(g, 2, 4)
        sections[g] = (root, secs[0], secs[1])

    N3set = set(N3)
    A4 = [y for y in N4
          if sections[y][0] == (0, 1)
          and sections[y][1] in N3set and sections[y][2] in N3set]
    A4idx = [idx4[y] for y in A4]

    # Encode A4 element by ordered pair of N3 elements (use section pair).
    # Map N3 elements to compact bit indices for reporting.
    N3list = sorted(N3, key=lambda x: (d3[x], x))
    N3id = {x: k for k, x in enumerate(N3list)}
    A4_coord = {}
    for y in A4:
        _, u, v = sections[y]
        A4_coord[idx4[y]] = (N3id[u], N3id[v])

    # Exact E4 over N3^2 at level 4
    e4_hist = collections.Counter()
    e4_pairs = {}
    # Build inverse lookup (u,v)->g from A4 sections
    lift_of = {}
    for y in A4:
        _, u, v = sections[y]
        lift_of[(u, v)] = y
    for u in N3:
        for v in N3:
            g = lift_of[(u, v)]
            ex = d4[g] - d3[u] - d3[v]
            e4_hist[ex] += 1
            e4_pairs[(u, v)] = ex

    # Exact G5 BFS
    gens5 = auto.level_gens(5, unique=True)
    # Generator multiplication tables on G4 indices
    ma = [idx4[C.compose(x, gens4[0])] for x in G4]
    mb = [idx4[C.compose(x, gens4[1])] for x in G4]
    mA = [idx4[C.compose(x, C.inv(gens4[0]))] for x in G4]
    mB = [idx4[C.compose(x, C.inv(gens4[1]))] for x in G4]

    nn = n * n
    total_states = 2 * nn
    dist = bytearray([255]) * total_states
    start = ei * n + ei
    dist[start] = 0
    q = array("I", [start])
    head = 0
    while head < len(q):
        s = q[head]
        head += 1
        d = dist[s]
        rho = s // nn
        rem = s - rho * nn
        u = rem // n
        v = rem - u * n
        nd = d + 1
        base = rho * nn
        ns = base + u * n + ma[v]
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)
        ns = base + u * n + mA[v]
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)
        base2 = (1 - rho) * nn
        ns = base2 + v * n + mb[u]
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)
        ns = base2 + mB[v] * n + u
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)

    visited = len(q)

    # Exact A5 excess, stratified
    e5_hist = collections.Counter()
    strat = {
        "u_eq_1_v_eq_1": collections.Counter(),
        "u_eq_1_v_non1": collections.Counter(),
        "u_non1_v_eq_1": collections.Counter(),
        "u_eq_v_non1": collections.Counter(),
        "both_non1_distinct": collections.Counter(),
    }
    max_ex = -10**9
    max_pairs = []
    per_u_max = {}
    per_u_mean_sum = collections.Counter()
    ex_sum = 0
    ex_sq = 0
    total_pairs = 0
    # Special pair distances
    special = {"u_1": [], "1_u": [], "u_u": []}
    for i in A4idx:
        di = dist4[i]
        best_for_u = -10**9
        for j in A4idx:
            dj = dist4[j]
            dd = dist[(0 * nn) + i * n + j]
            if dd == 255:
                continue
            ex = dd - (di + dj)
            e5_hist[ex] += 1
            ex_sum += ex
            ex_sq += ex * ex
            total_pairs += 1
            if i == ei and j == ei:
                key = "u_eq_1_v_eq_1"
            elif i == ei:
                key = "u_eq_1_v_non1"
            elif j == ei:
                key = "u_non1_v_eq_1"
            elif i == j:
                key = "u_eq_v_non1"
            else:
                key = "both_non1_distinct"
            strat[key][ex] += 1
            if ex > best_for_u:
                best_for_u = ex
            if ex > max_ex:
                max_ex = ex
                max_pairs = [(i, j, dd, di, dj)]
            elif ex == max_ex:
                max_pairs.append((i, j, dd, di, dj))
        per_u_max[i] = best_for_u
    mean_ex = ex_sum / total_pairs if total_pairs else None
    var_ex = (ex_sq / total_pairs - mean_ex * mean_ex) if total_pairs else None

    # Distances of special lifts (u,1),(1,u),(u,u)
    for i in A4idx:
        di = dist4[i]
        d_u1 = dist[i * n + ei]
        d_1u = dist[ei * n + i]
        d_uu = dist[i * n + i]
        special["u_1"].append(d_u1 - di if d_u1 != 255 else None)
        special["1_u"].append(d_1u - di if d_1u != 255 else None)
        special["u_u"].append(d_uu - 2 * di if d_uu != 255 else None)
    special_summary = {}
    for k, vals in special.items():
        good = [x for x in vals if x is not None]
        special_summary[k] = {
            "count": len(good),
            "min": min(good) if good else None,
            "max": max(good) if good else None,
            "mean": sum(good) / len(good) if good else None,
            "hist": {str(x): c for x, c in sorted(collections.Counter(good).items())},
        }

    # Describe extremal pairs
    max_pair_report = []
    for i, j, dd, di, dj in max_pairs[:80]:
        max_pair_report.append({
            "u_idx": i, "v_idx": j,
            "u_coord_N3": A4_coord[i], "v_coord_N3": A4_coord[j],
            "d4_u": di, "d4_v": dj, "d5_lift": dd, "excess": dd - di - dj,
            "u_eq_v": i == j,
            "u_is_1": i == ei, "v_is_1": j == ei,
        })

    # Per-u max excess summary
    pmax_hist = collections.Counter(per_u_max.values())
    # Correlate excess with d4(u)+d4(v)
    by_sum = collections.defaultdict(list)
    for i in A4idx:
        for j in A4idx:
            dd = dist[i * n + j]
            by_sum[dist4[i] + dist4[j]].append(dd - dist4[i] - dist4[j])
    by_sum_summary = {
        str(s): {
            "count": len(vals),
            "mean_excess": sum(vals) / len(vals),
            "max_excess": max(vals),
            "min_excess": min(vals),
        }
        for s, vals in sorted(by_sum.items())
    }

    # Corrected free-lift certificates (audit C21 pair_ops omission of rho)
    free_certs = []
    for pair, half in [
        (("a", ""), 3),
        (("Bab", "baB"), 6),
        (("Baba", "baBa"), 7),
    ]:
        r = corrected_free_bidir(pair, half)
        r.update({
            "pair": list(pair),
            "sum_ambient_lengths": len(pair[0]) + len(pair[1]),
            "excess": (None if r["min_length"] is None
                       else r["min_length"] - len(pair[0]) - len(pair[1])),
        })
        free_certs.append(r)

    # Demonstrate C21 pair_ops bug on target (a,empty): path found was 'Aba'
    # whose true free_sections are not (a,empty).
    from routeC21_lift_lengths import pair_ops, free_sections
    bug_demo = {
        "routeC21_pair_ops_path_to_a_empty": "Aba",
        "true_free_sections_of_Aba": list(free_sections("Aba")),
        "correct_template_abA_sections": list(free_sections("abA")),
        "expected_target": ["a", ""],
    }

    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC23_lift_excess",
        "G3_order": len(G3),
        "N3_order": len(N3),
        "G4_order": len(G4),
        "A4_order": len(A4),
        "G5_order_visited": visited,
        "E4_N3_pair_excess_hist": {str(k): v for k, v in sorted(e4_hist.items())},
        "E4_max": max(e4_hist),
        "E4_mean": sum(k * v for k, v in e4_hist.items()) / sum(e4_hist.values()),
        "E5_A4_pair_excess_hist": {str(k): v for k, v in sorted(e5_hist.items())},
        "E5_max": max(e5_hist),
        "E5_mean": mean_ex,
        "E5_variance": var_ex,
        "E5_stratified_hist": {
            k: {str(x): c for x, c in sorted(v.items())} for k, v in strat.items()
        },
        "E5_max_pairs_count": len(max_pairs),
        "E5_max_pairs_sample": max_pair_report,
        "E5_per_u_max_hist": {str(k): v for k, v in sorted(pmax_hist.items())},
        "E5_by_sum_section_distance": by_sum_summary,
        "special_excess_summary": special_summary,
        "corrected_free_lift_certificates": free_certs,
        "routeC21_pair_ops_bug_demo": bug_demo,
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
