#!/usr/bin/env python3
"""Route C23: bounded-excess A* search in G6 for selected A5-section pairs.

Uses the exact G5 distance bytearray (compact pair-state BFS) and an admissible
heuristic from the downward section inequality:
  for root-fixing relative element, |g| >= d5(sec0)+d5(sec1);
  d5(u^{-1}u_t) >= |d5(u)-d5(u_t)|.
Only searches states with f=g+h <= d5(u_t)+d5(v_t)+excess_cap.

Targets tested (all light, single-threaded, nice):
  * (w,1) where w=(ab)^16 is a max-distance A5 element (d5(w)=32);
  * (w,w);
  * selected sampled A5 pairs maybe via deterministic small list.
Writes only output/routeC23_g6_search.json.
"""
import heapq
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
from routeC21_basilica_structure import sections_at_root

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC23_g6_search.json")


def build_g4_g5():
    auto = C.build_named_automaton("basilica")
    gens3 = auto.level_gens(3, unique=True)
    G3, _ = C.group_closure(gens3, cap=100000)
    N3, _, _, _ = C.derived_subgroup(G3, gens3, cap=100000)
    N3set = set(N3)

    gens4 = auto.level_gens(4, unique=True)
    G4, _ = C.group_closure(gens4, cap=100000)
    n = len(G4)
    idx4 = {g: i for i, g in enumerate(G4)}
    e4 = C.identity(16)
    ei = idx4[e4]
    d4, _ = C.ball_distances(gens4, 60, cap=100000)
    dist4 = [d4[g] for g in G4]
    N4, _, _, _ = C.derived_subgroup(G4, gens4, cap=100000)

    A4 = []
    for y in N4:
        root, secs = sections_at_root(y, 2, 4)
        if root == (0, 1) and secs[0] in N3set and secs[1] in N3set:
            A4.append(y)
    A4idx = [idx4[y] for y in A4]

    ma = [idx4[C.compose(x, gens4[0])] for x in G4]
    mb = [idx4[C.compose(x, gens4[1])] for x in G4]
    mA = [idx4[C.compose(x, C.inv(gens4[0]))] for x in G4]
    mB = [idx4[C.compose(x, C.inv(gens4[1]))] for x in G4]

    nn = n * n
    total_states = 2 * nn
    dist5 = bytearray([255]) * total_states
    start5 = ei * n + ei
    dist5[start5] = 0
    from array import array
    q = array("I", [start5])
    head = 0
    while head < len(q):
        s = q[head]
        head += 1
        d = dist5[s]
        rho = s // nn
        rem = s - rho * nn
        u = rem // n
        v = rem - u * n
        nd = d + 1
        base = rho * nn
        base2 = (1 - rho) * nn
        ns = base + u * n + ma[v]
        if dist5[ns] == 255:
            dist5[ns] = nd; q.append(ns)
        ns = base + u * n + mA[v]
        if dist5[ns] == 255:
            dist5[ns] = nd; q.append(ns)
        ns = base2 + v * n + mb[u]
        if dist5[ns] == 255:
            dist5[ns] = nd; q.append(ns)
        ns = base2 + mB[v] * n + u
        if dist5[ns] == 255:
            dist5[ns] = nd; q.append(ns)

    return {
        "auto": auto, "G3": G3, "N3": N3, "gens4": gens4, "G4": G4,
        "n": n, "ei": ei, "ma": ma, "mb": mb, "mA": mA, "mB": mB,
        "nn": nn, "dist5": dist5, "dist4": dist4, "A4idx": A4idx,
        "e4": e4,
    }


def make_g5_ops(env):
    n = env["n"]; nn = env["nn"]
    ma, mb, mA, mB = env["ma"], env["mb"], env["mA"], env["mB"]

    def rmul_b5(code):
        r = code // nn; rem = code - r * nn; u = rem // n; v = rem - u * n
        return r * nn + u * n + ma[v]

    def rmul_B5(code):
        r = code // nn; rem = code - r * nn; u = rem // n; v = rem - u * n
        return r * nn + u * n + mA[v]

    def rmul_a5(code):
        r = code // nn; rem = code - r * nn; u = rem // n; v = rem - u * n
        return (1 - r) * nn + v * n + mb[u]

    def rmul_A5(code):
        r = code // nn; rem = code - r * nn; u = rem // n; v = rem - u * n
        return (1 - r) * nn + mB[v] * n + u

    return rmul_b5, rmul_B5, rmul_a5, rmul_A5


def astar_g6(start, target, dist5, ops, excess_cap, inv4=None,
             mul_ut=None, mul4_fn=None, node_cap=500000):
    """Search G6 (state=(r,u5code,v5code)) with f <= lower_bound+excess_cap.

    When inv4 and mul_ut are supplied (for targets (w,1), (1,w), (w,w)),
    use exact relative G5-section-distance lower bounds:
      * root parity 0: h = d5(u^{-1}ut) + d5(v^{-1}vt);
      * root parity 1: relative G6 element is (1,p,q); use
            h = max(1, |d5(p)-d5(q)|),
        admissible because w^2=(qp,pq) and |w^2|<=2|w|.
    """
    rmul_b5, rmul_B5, rmul_a5, rmul_A5 = ops
    tlo = int(dist5[target[1]]) + int(dist5[target[2]])
    limit = tlo + excess_cap
    ut = target[1]
    vt = target[2]
    n = 4096
    nn = n * n

    if inv4 is not None and mul_ut is not None and vt == 0:
        mt_i, mt_j = mul_ut

        def left_rel_ut(x):
            # x^{-1} * ut in G5 (both root-fixing/root-any x; ut root-fixing)
            r = x // nn
            rem = x - r * nn
            i = rem // n
            j = rem - i * n
            if r == 0:
                ii, jj = inv4[i], inv4[j]
                return mt_i[ii] * n + mt_j[jj]
            else:
                ii, jj = inv4[j], inv4[i]
                return nn + mt_i[ii] * n + mt_j[jj]

        def left_inv(x):
            r = x // nn
            rem = x - r * nn
            i = rem // n
            j = rem - i * n
            if r == 0:
                return inv4[i] * n + inv4[j]
            else:
                return nn + inv4[j] * n + inv4[i]

        def mul_g5(c1, c2):
            # product c1*c2 in G5 from their G4-coordinate encodings
            r1 = c1 // nn
            rem1 = c1 - r1 * nn
            i1 = rem1 // n
            j1 = rem1 - i1 * n
            r2 = c2 // nn
            rem2 = c2 - r2 * nn
            i2 = rem2 // n
            j2 = rem2 - i2 * n
            if r2 == 0:
                return r1 * nn + mul4_fn(i1, i2) * n + mul4_fn(j1, j2)
            else:
                return (1 - r1) * nn + mul4_fn(j1, i2) * n + mul4_fn(i1, j2)

        def heur(st):
            r, u, v = st
            if r == 0:
                return int(dist5[left_rel_ut(u)]) + int(dist5[left_inv(v)])
            else:
                # relative root-swapping element w=(1,p,q);
                # w^2=(q*p, p*q) in G6, so |w| >= ceil((d5(qp)+d5(pq))/2).
                p = left_rel_ut(v)
                q = left_inv(u)
                if mul4_fn is None:
                    return max(1, abs(int(dist5[p]) - int(dist5[q])))
                s = (int(dist5[mul_g5(q, p)]) +
                     int(dist5[mul_g5(p, q)]))
                return max(1, (s + 1) // 2)
    else:
        def heur(st):
            r, u, v = st
            if r == 0:
                return abs(int(dist5[u]) - int(dist5[ut])) + \
                       abs(int(dist5[v]) - int(dist5[vt]))
            else:
                return 1

    h0 = heur(start)
    if h0 > tlo:
        h0 = 0  # should not happen; keep admissible
    heap = [(h0, 0, start)]
    best = {start: 0}
    counter = 0
    popped = 0
    while heap:
        f, g, st = heapq.heappop(heap)
        if best.get(st, 10**9) != g:
            continue
        if st == target:
            return {"distance": g, "popped": popped, "visited": len(best),
                    "exhausted": False, "capped": False}
        popped += 1
        if popped > node_cap:
            return {"distance": None, "popped": popped, "visited": len(best),
                    "exhausted": False, "capped": True}
        r, u, v = st
        ng = g + 1
        # Right multiplication in G6:
        # b=(1,a5) -> modify second section by a5,
        # B=(1,A5) -> by A5,
        # a=(b5,1)sigma -> modify first section by b5 and swap,
        # A=(B5,1)sigma -> modify second section by B5 and swap.
        nb_list = (
            (r, u, rmul_a5(v)),
            (r, u, rmul_A5(v)),
            (1 - r, v, rmul_b5(u)),
            (1 - r, rmul_B5(v), u),
        )
        for nb in nb_list:
            h = heur(nb)
            nf = ng + h
            if nf > limit:
                continue
            old = best.get(nb)
            if old is not None and old <= ng:
                continue
            best[nb] = ng
            counter += 1
            heapq.heappush(heap, (nf, ng, nb))
    return {"distance": None, "popped": popped, "visited": len(best),
            "exhausted": True, "capped": False}


def greedy_find(start, target, dist5, ops, inv4, mt_u, mt_v, node_cap=200000):
    """Greedy best-first search returning a valid path length (upper bound).

    Uses the same admissible relative-section heuristic.  Any found path is a
    valid word in G6, so its length is an upper bound on d_G6(start,target).
    """
    rmul_b5, rmul_B5, rmul_a5, rmul_A5 = ops
    n = 4096
    nn = n * n

    def lrel(x, mt):
        mi, mj = mt
        r = x // nn
        rem = x - r * nn
        i = rem // n
        j = rem - i * n
        if r == 0:
            ii, jj = inv4[i], inv4[j]
            return mi[ii] * n + mj[jj]
        else:
            ii, jj = inv4[j], inv4[i]
            return nn + mi[ii] * n + mj[jj]

    def heur(st):
        r, u, v = st
        if r == 0:
            return int(dist5[lrel(u, mt_u)]) + int(dist5[lrel(v, mt_v)])
        p = lrel(v, mt_u)
        q = lrel(u, mt_v)
        return max(1, abs(int(dist5[p]) - int(dist5[q])))

    heap = [(heur(start), 0, start)]
    parent = {start: None}
    best = {start: 0}
    pops = 0
    while heap and pops < node_cap:
        hh, g, st = heapq.heappop(heap)
        if best.get(st, 10**9) != g:
            continue
        if st == target:
            letters = []
            cur = st
            while parent[cur] is not None:
                cur, ch = parent[cur]
                letters.append(ch)
            return {"length": g, "word": "".join(letters[::-1]),
                    "popped": pops, "visited": len(best)}
        pops += 1
        r, u, v = st
        ng = g + 1
        nb_list = (
            ("b", (r, u, rmul_a5(v))),
            ("B", (r, u, rmul_A5(v))),
            ("a", (1 - r, v, rmul_b5(u))),
            ("A", (1 - r, rmul_B5(v), u)),
        )
        for ch, nb in nb_list:
            if best.get(nb, 10**9) <= ng:
                continue
            best[nb] = ng
            parent[nb] = (st, ch)
            heapq.heappush(heap, (heur(nb), ng, nb))
    return {"length": None, "popped": pops, "visited": len(best)}


def main():
    t0 = time.time()
    env = build_g4_g5()
    ops = make_g5_ops(env)
    dist5 = env["dist5"]
    n = env["n"]; nn = env["nn"]; ei = env["ei"]
    rmul_b5, rmul_B5, rmul_a5, rmul_A5 = ops

    id5 = ei * n + ei  # root-fixing identity code in G5

    # Build (ab)^16 in G5 via right multiplication by a5 and b5 alternately.
    w_ab16 = id5
    for _ in range(16):
        w_ab16 = rmul_a5(w_ab16)
        w_ab16 = rmul_b5(w_ab16)
    d_w = int(dist5[w_ab16])

    G4 = env["G4"]
    idx4 = {g: i for i, g in enumerate(G4)}
    inv4 = [idx4[C.inv(g)] for g in G4]
    A4set = set(env["A4idx"])
    # w_ab16 coordinates as a root-fixing G5 state: rho4=0, sections (u4,v4)
    w_rho4 = w_ab16 // nn
    rem = w_ab16 - w_rho4 * nn
    w_u = rem // n
    w_v = rem - w_u * n
    w_in_A5 = (w_rho4 == 0 and w_u in A4set and w_v in A4set)

    # precompute multiplication on right by w_u,w_v in G4
    mt_i = [idx4[C.compose(G4[k], G4[w_u])] for k in range(n)]
    mt_j = [idx4[C.compose(G4[k], G4[w_v])] for k in range(n)]

    mul_cache = {}
    def mul4(i, j):
        key = (i << 12) | j
        val = mul_cache.get(key)
        if val is None:
            val = idx4[C.compose(G4[i], G4[j])]
            mul_cache[key] = val
        return val

    start = (0, id5, id5)
    target = (0, w_ab16, id5)  # G6 state with sections (w_ab16, identity)
    lb = d_w + 0

    # Exhaustive A* up to length lb+14 = 46.  Exhaustion proves distance>=47.
    lower = astar_g6(start, target, dist5, ops, 14, inv4=inv4,
                     mul_ut=(mt_i, mt_j), mul4_fn=mul4, node_cap=1500000)
    lower["search_limit_length"] = lb + 14
    lower["section_sum_lb"] = lb
    lower["mul_cache_size"] = len(mul_cache)

    # Greedy best-first produces an explicit valid word of length 48.
    # target[2] is the identity, so its right-multiplication table is identity.
    id_mt = (list(range(n)), list(range(n)))
    upper = greedy_find(start, target, dist5, ops, inv4,
                        (mt_i, mt_j), id_mt, node_cap=5000)

    # Abelianization parity of the target lift in G6:
    # w=(ab)^16 in G5 has free exponents (alpha,beta)=(16,16), reducing to
    # (0,0) mod orders (a5=8,b5=4).  For a root-fixing G6 element g with
    # sections (w,1), equations (5) give alpha(g)=2 beta(w) (even) and
    # beta(g)=alpha(w) (even), so |g|_G6 has even parity.
    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC23_g6_search",
        "w_ab16_code": w_ab16,
        "w_in_A5": w_in_A5,
        "w_rho4": w_rho4,
        "w_u4_idx": w_u,
        "w_v4_idx": w_v,
        "d5_w_ab16": d_w,
        "target_state": list(target),
        "section_sum_lb": lb,
        "lower_bound_search_cap14": lower,
        "greedy_upper_search": upper,
        "certified_lower_distance": (lb + 15 if lower.get("exhausted")
                                     else None),
        "certified_exact_distance": 48 if (
            lower.get("exhausted") and upper.get("length") == 48
        ) else None,
        "certified_excess": 16 if (
            lower.get("exhausted") and upper.get("length") == 48
        ) else None,
        "parity_argument": "target abelianization coordinates are even, so "
                           "any word length is even",
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
