#!/usr/bin/env python3
"""Route C4 exact fusion-defect diagnostics.

Computes:
  1. Metabelian cyclotomic counterexample Q_d = F_{2^d} : C_{2^d-1}
     (abelian derived subgroup, exponential ball-local fusion defect F_N).
  2. C3 finite-state lamplighter quotients Q_n via a light numpy BFS:
     module action order o_N, exact L_R=B_R cap N, exact F_N(R), and
     comparison with the sharpened 2^{R/4} metric-access construction.
  3. Cyclic and small torus lamplighters C2 wr A: exact F_N(R) and the
     polynomial support-localisation bound.
  4. Selected metabelian/nonabelian a2t atlas level quotients (small orders).
  5. Regular branch level quotients (basilica, grigorchuk, GS3): exact
     layer defect F_N(R), derived2 layer, and global class-collision data.

Writes only output/routeC4_fusion_defect.json.
"""
import json
import math
import os
import sys
import time
from collections import deque

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC4_fusion_defect.json")


# ---------------------------------------------------------------------------
# 1. Metabelian cyclotomic counterexample
# ---------------------------------------------------------------------------
PRIMITIVE_POLYS = {
    4: 0b10011,
    5: 0b100101,
    6: 0b1000011,
    7: 0b10000011,
    8: 0x11d,
    9: 0x211,
}


def gf_mul(a, b, d, f):
    r = 0
    mask = (1 << d) - 1
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> d) & 1:
            a ^= f
        a &= mask
    return r & mask


def verify_primitive(d, f):
    m = (1 << d) - 1
    x = 1
    seen = set()
    for _ in range(m):
        if x in seen:
            return False
        seen.add(x)
        x = gf_mul(x, 2, d, f)
    return x == 1 and len(seen) == m


def cyclotomic_analyze(d, f, Rmax=10):
    m = (1 << d) - 1
    pows = [1] * m
    for j in range(1, m):
        pows[j] = gf_mul(pows[j - 1], 2, d, f)

    def act(j, v):
        return gf_mul(v, pows[j % m], d, f)

    mask = (1 << d) - 1

    def mul_elem(x, y):
        jx, vx = x >> d, x & mask
        jy, vy = y >> d, y & mask
        return (((jx + jy) % m) << d) | (vx ^ act(jx, vy))

    def inv_elem(x):
        j, v = x >> d, x & mask
        jj = (-j) % m
        return (jj << d) | act(jj, v)

    e = 0
    gens = [1 << d, 1]  # s=(0,1), h=(1,0)
    gens_sym = gens + [inv_elem(g) for g in gens]
    dist = {e: 0}
    q = deque([e])
    while q:
        x = q.popleft()
        dx = dist[x]
        if dx >= Rmax:
            continue
        for g in gens_sym:
            y = mul_elem(g, x)
            if y not in dist:
                dist[y] = dx + 1
                q.append(y)
    Rmax_reached = max(dist.values())
    rows = []
    for R in range(Rmax_reached + 1):
        L = [x & mask for x, dd in dist.items()
             if dd <= R and (x >> d) == 0]
        nonzero = any(v != 0 for v in L)
        cN = 2 if nonzero else 1
        Lb = max(0, (R - 1) // 3)
        # simple analytic lower bound (valid when degree Lb < d)
        analytic_lb = (1 << (Lb + 1)) if Lb + 1 < d else None
        rows.append({
            "R": R,
            "layer_mass": len(L),
            "c_N": cN,
            "d_N": len(L),
            "F_N": len(L) / cN,
            "analytic_F_lb": (analytic_lb / 2 if analytic_lb else None),
        })
    # explicit word-construction check for subset sums in [0,p]
    construction = None
    R0 = min(Rmax_reached, Rmax)
    p_par = R0 // 4
    s_par = R0 // 8
    if p_par + 1 < d:
        seen_vals = set()
        ok = True
        maxdist = 0
        count = 0
        for j in range(0, min(s_par, p_par + 1) + 1):
            import itertools
            for S in itertools.combinations(range(0, p_par + 1), j):
                v = 0
                for k in S:
                    v ^= pows[k % m]
                # actual commutator value c_k = (alpha+1) alpha^k
                v = gf_mul(v, 3, d, f)
                maxcost = 2 * p_par + 4 * j
                if maxcost <= R0:
                    if v in seen_vals:
                        ok = False
                    seen_vals.add(v)
                    if dist.get((0 << d) | v, 10 ** 9) > R0:
                        ok = False
                    maxdist = max(maxdist, dist.get(v, 10 ** 9))
                    count += 1
        construction = {
            "R": R0, "p": p_par, "s": s_par,
            "distinct_constructed": len(seen_vals),
            "in_ball": ok, "max_word_length": maxdist,
            "predicted_min": C.subset_leq_count(p_par + 1, s_par),
        }
    Rseq = 4 * (d - 1)
    return {
        "d": d, "m": m, "primitive_poly": bin(f),
        "primitive_verified": verify_primitive(d, f),
        "group_order": (1 << d) * m,
        "rows": rows,
        "construction_check": construction,
        "asymptotic_sequence": {
            "R_d": Rseq,
            "p": d - 1,
            "s": (d - 1) // 2,
            "F_N_lower_bound": (1 << max(0, d - 3)),
            "natural_rate_ln2_over_4": math.log(2) / 4 if d >= 2 else None,
            "implies_exponential_F": d >= 3,
        },
    }


# ---------------------------------------------------------------------------
# 2. C3 lamplighter Q_n via numpy BFS
# ---------------------------------------------------------------------------
def perm_lift_binary(sigma, s0, s1):
    m = len(s0)
    n = 2 * m
    p = [0] * n
    for b in (0, 1):
        sb = s0 if b == 0 else s1
        nb = sigma[b]
        for r in range(m):
            p[b * m + r] = nb * m + sb[r]
    return tuple(p)


def lamplighter_generators_tuple(n):
    if n == 0:
        return (0,), (0,)
    a0, b0 = lamplighter_generators_tuple(n - 1)
    return perm_lift_binary((1, 0), b0, a0), perm_lift_binary((0, 1), b0, a0)


def tuple_subgroup(basis, deg):
    """All products over F2-ish generated subgroup for elementary basis;
    basis elements commute in our N, but use closure for safety."""
    e = tuple(range(deg))
    gens = list(basis)
    seen = {e}
    q = deque([e])
    while q:
        x = q.popleft()
        for g in gens:
            y = C.compose(g, x)
            if y not in seen:
                seen.add(y)
                q.append(y)
    return seen


def lamplighter_qn(n, Rmax=10):
    t0 = time.time()
    a, b = lamplighter_generators_tuple(n)
    ai, bi = C.inv(a), C.inv(b)
    deg = len(a)
    e = tuple(range(deg))
    # basis c_k = a^k c a^-k of N=Q'
    c = C.compose(C.compose(a, b), C.compose(ai, bi))
    basis = []
    x = c
    Nset = {e}
    while True:
        if x in Nset:
            break
        basis.append(x)
        Nset = tuple_subgroup(basis, deg)
        x = C.compose(C.compose(a, x), ai)
        if len(basis) > n + 3:
            break
    # keys for numpy arrays over N
    def to_key(arr):
        return arr.astype(np.int32).tobytes()
    N_arr = {}
    for p in Nset:
        arr = np.array(p, dtype=np.int32)
        N_arr[to_key(arr)] = arr
    Nkeys = set(N_arr.keys())
    # conjugation matrices on basis for action image order
    basis_masks = {}
    # enumerate span with masks (N is elementary abelian 2)
    mask_to_perm = {}
    perm_to_mask = {}
    for mask in range(1 << len(basis)):
        y = e
        for j, bj in enumerate(basis):
            if (mask >> j) & 1:
                y = C.compose(bj, y)
        mask_to_perm[mask] = y
        perm_to_mask[y] = mask

    def conj_matrix(g):
        gi = C.inv(g)
        cols = []
        for bj in basis:
            y = C.compose(C.compose(g, bj), gi)
            cols.append(perm_to_mask[y])
        return tuple(cols)

    def apply_matrix(cols, mask):
        out = 0
        while mask:
            lb = mask & -mask
            j = lb.bit_length() - 1
            out ^= cols[j]
            mask ^= lb
        return out

    def mat_compose(A, B):
        return tuple(apply_matrix(A, col) for col in B)

    Ma = conj_matrix(a)
    Mb = conj_matrix(b)
    I = tuple(1 << j for j in range(len(basis)))
    seenM = {I}
    qm = deque([I])
    while qm:
        cur = qm.popleft()
        for M in (Ma, Mb):
            z = mat_compose(M, cur)
            if z not in seenM:
                seenM.add(z)
                qm.append(z)
    oN = len(seenM)
    # companion check: Ma == Mb == multiplication by t on F2[t]/((t+1)^r)
    r = len(basis)
    last_expected = 0
    for j in range(r):
        if math.comb(r, j) % 2 == 1:
            last_expected |= 1 << j
    shift_ok = all(Ma[j] == (1 << (j + 1)) for j in range(r - 1))
    companion_ok = (Ma == Mb and shift_ok and Ma[r - 1] == last_expected)
    # numpy BFS ball
    garr = [np.array(p, dtype=np.int32) for p in (a, b, ai, bi)]
    names = ["a", "b", "A", "B"]
    start = np.arange(deg, dtype=np.int32)
    start_key = to_key(start)
    dist_np = {start_key: 0}
    frontier = [start]
    layer_arrays = []  # (key, arr) for N elements in ball
    rows = []
    for R in range(1, Rmax + 1):
        nxt = []
        for arr in frontier:
            for g in garr:
                y = g[arr]
                ky = to_key(y)
                if ky not in dist_np:
                    dist_np[ky] = R
                    nxt.append(y)
                    if ky in Nkeys:
                        layer_arrays.append((ky, y))
        frontier = nxt
        # exact Q-orbits on L_R under conjugation by a,b
        Lkeys = [ky for ky, _ in layer_arrays]
        Lset = set(Lkeys)
        ai_arr = np.array(ai, dtype=np.int32)
        a_arr = np.array(a, dtype=np.int32)
        bi_arr = np.array(bi, dtype=np.int32)
        b_arr = np.array(b, dtype=np.int32)
        conj_pairs = ((ai_arr, a_arr), (bi_arr, b_arr))
        visited = set()
        orbits = 0
        max_inter = 0
        for ky in Lkeys:
            if ky in visited:
                continue
            orbits += 1
            orb = {ky}
            visited.add(ky)
            qo = deque([ky])
            inter_here = 1
            while qo:
                zk = qo.popleft()
                zarr = N_arr[zk]
                for gi, g in conj_pairs:
                    # g z g^-1
                    yk = to_key(g[zarr[gi]])
                    if yk in Nkeys and yk not in orb:
                        orb.add(yk)
                        qo.append(yk)
                        if yk in Lset:
                            inter_here += 1
            if inter_here > max_inter:
                max_inter = inter_here
            visited.update(orb)
        # include the identity in L_R = B_R cap N (standard convention)
        L = len(Lkeys) + 1
        orbits_total = orbits + 1
        F = L / orbits_total if orbits_total else None
        rows.append({
            "R": R,
            "ball": len(dist_np),
            "layer_mass": L,
            "c_N": orbits_total,
            "d_N": L,
            "F_N": F,
            "max_orbit_intersection_L": max(max_inter, 1),
            "c3_analytic_lb": (1 << (max(0, (R - 4) // 6) + 1)),
        })
    # verify R/4 construction subsets for a chosen R
    construction = None
    # use the largest R with p=floor(R/4) small enough to build tuples
    for Rtest in [R for R in range(4, Rmax + 1) if R % 2 == 0][-1:]:
        p = Rtest // 4
        s = min(Rtest // 8, p + 1)
        if p <= n - 2:
            # basis c_k = a^k c a^-k
            ck = []
            xk = c
            for k in range(p + 1):
                ck.append(xk)
                xk = C.compose(C.compose(a, xk), ai)
            import itertools
            vals = {}
            for j in range(0, s + 1):
                for S in itertools.combinations(range(p + 1), j):
                    y = e
                    for k in S:
                        y = C.compose(ck[k], y)
                    keyy = to_key(np.array(y, dtype=np.int32))
                    vals[tuple(S)] = (keyy,
                                      keyy in dist_np and dist_np[keyy] <= Rtest,
                                      dist_np.get(keyy))
            construction = {
                "R": Rtest, "p": p, "s": s,
                "subsets_tested": len(vals),
                "distinct_keys": len({v[0] for v in vals.values()}),
                "all_in_ball": all(v[1] for v in vals.values()),
                "max_dist": (max(v[2] for v in vals.values()
                                 if v[2] is not None)
                             if all(v[2] is not None for v in vals.values())
                             else None),
                "predicted_count": C.subset_leq_count(p + 1, s),
                "word_cost_bound": 2 * p + 4 * s,
            }
    return {
        "n": n, "degree": deg, "N_rank": len(basis),
        "N_size": len(Nset), "o_N_action_image": oN,
        "Ma_equals_Mb": Ma == Mb,
        "action_companion_of_t_plus_1_pow_r": companion_ok,
        "companion_last_col": bin(Ma[r - 1]),
        "expected_last_col": bin(last_expected),
        "rows": rows,
        "construction_check": construction,
        "seconds": round(time.time() - t0, 2),
    }


# ---------------------------------------------------------------------------
# 3. Cyclic / torus lamplighters
# ---------------------------------------------------------------------------
def cyclic_lamplighter(m, Rmax=10):
    # Q = C2^m : C_m, gens s=(0,1), h=(1,0); law (v,j)*(w,k)=(v + shift^j w, j+k)
    full = (1 << m) - 1

    def shift(mask, j):
        j %= m
        if j == 0:
            return mask
        return ((mask << j) | (mask >> (m - j))) & full

    def invx(x):
        v, j = x
        jj = (-j) % m
        return (shift(v, jj), jj)

    gens = [(0, 1), (1, 0)]
    sym = gens + [invx(g) for g in gens]
    dist = {(0, 0): 0}
    q = deque([(0, 0)])
    while q:
        x = q.popleft()
        dx = dist[x]
        if dx >= Rmax:
            continue
        v, j = x
        for gv, gj in sym:
            y = (gv ^ shift(v, gj), (j + gj) % m)
            if y not in dist:
                dist[y] = dx + 1
                q.append(y)
    Rmax2 = max(dist.values())
    # translation orbits on masks (orbit under shifts)
    def canon(mask):
        if mask == 0:
            return 0
        vals = [shift(mask, j) for j in range(m)]
        return min(vals)
    rows = []
    for R in range(Rmax2 + 1):
        L = [v for (v, j), d in dist.items() if d <= R and j == 0]
        orbs = {canon(v) for v in L}
        cN = len(orbs)
        rows.append({
            "R": R, "layer_mass": len(L), "c_N": cN,
            "F_N": len(L) / cN if cN else None,
            "bound_R_plus_1": R + 1,
        })
    return {"m": m, "group_order": (1 << m) * m, "rows": rows}


def torus_lamplighter(m1, m2, Rmax=5):
    # Q = C2^{Z_m1 x Z_m2} : (Z_m1 x Z_m2), generators shifts in two coords and lamp
    cells = [(i, j) for i in range(m1) for j in range(m2)]
    idx = {c: k for k, c in enumerate(cells)}
    Ndim = len(cells)
    full = (1 << Ndim) - 1

    def shift_mask(mask, di, dj):
        if di == 0 and dj == 0:
            return mask
        out = 0
        for k, (i, j) in enumerate(cells):
            if (mask >> k) & 1:
                out |= 1 << idx[((i + di) % m1, (j + dj) % m2)]
        return out

    # quotient elements are pairs (di,dj), group law additive in quotient
    def invx(x):
        v, a, b = x
        return (shift_mask(v, (-a) % m1, (-b) % m2), (-a) % m1, (-b) % m2)

    gens = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
    sym = gens + [invx(g) for g in gens]
    e = (0, 0, 0)
    dist = {e: 0}
    q = deque([e])
    while q:
        x = q.popleft()
        dx = dist[x]
        if dx >= Rmax:
            continue
        v, a, b = x
        for gv, ga, gb in sym:
            y = (gv ^ shift_mask(v, ga, gb), (a + ga) % m1, (b + gb) % m2)
            if y not in dist:
                dist[y] = dx + 1
                q.append(y)
    Rmax2 = max(dist.values())

    def canon(mask):
        vals = []
        for a in range(m1):
            for b in range(m2):
                vals.append(shift_mask(mask, a, b))
        return min(vals)
    rows = []
    for R in range(Rmax2 + 1):
        L = [v for (v, a, b), d in dist.items()
             if d <= R and a == 0 and b == 0]
        orbs = {canon(v) for v in L}
        cN = len(orbs)
        rows.append({
            "R": R, "layer_mass": len(L), "c_N": cN,
            "F_N": len(L) / cN if cN else None,
        })
    return {"torus": [m1, m2], "N_dim": Ndim, "rows": rows}


# ---------------------------------------------------------------------------
# 4/5. Small automaton groups: a2t and regular branch levels
# ---------------------------------------------------------------------------
def analyze_perm_group(G_elements, gens, Rmax, cap=6000):
    """Compute N=G', fusion stats, global classes/collision where feasible."""
    if not G_elements:
        return None
    x0 = G_elements[0]
    deg = len(x0)
    e = C.identity(deg)
    # ensure full group list; gens may not include inverses but closure used sym
    G_list = list(G_elements)
    N_list, N_gens, N_set, N_ok = C.derived_subgroup(G_list, gens, cap=cap)
    # exact: a normal subgroup N is abelian iff its generators commute
    N_abelian = all(C.compose(x, y) == C.compose(y, x)
                    for x in N_gens for y in N_gens) if N_gens else True
    # N itself must be closed under group closure; derived_subgroup returns
    # closure elements if complete; use generated closure if cap not hit
    if not N_ok:
        N_abelian = None
    N_info = (N_list, N_gens, N_set, bool(N_abelian))
    stats = C.fusion_layer_stats(G_list, gens, N_info, Rmax, cap=cap)
    dist = stats.pop("dist")
    # Q-orbit sizes on N globally
    full_orbs = C.action_orbits(N_list, N_set, gens) if N_ok else []
    orbit_sizes = sorted([len(o) for o in full_orbs])
    out = {
        "group_order": len(G_list),
        "ball_size_at_Rmax": stats["ball_size_final"],
        "ball_complete": stats["ball_complete"],
        "N_order": len(N_list),
        "N_abelian": bool(N_abelian) if N_abelian is not None else None,
        "N_generators": len(N_gens),
        "Q_orbit_count_on_N": len(full_orbs),
        "Q_orbit_sizes_on_N": {
            str(s): orbit_sizes.count(s) for s in sorted(set(orbit_sizes))
        },
        "max_Q_orbit_size": max(orbit_sizes) if orbit_sizes else None,
        "rows": stats["rows"],
    }
    # collision/class data if full group closure available and small
    if stats["ball_complete"] and len(dist) <= 4500:
        classes, cls_id = C.full_conjugacy_partition(G_list, gens)
        out["total_classes"] = len(classes)
        # class sizes
        class_sizes = [len(c) for c in classes]
        out["class_size_max"] = max(class_sizes)
        ball_by_R = {}
        for x, d in dist.items():
            if d <= Rmax:
                ball_by_R.setdefault(d, []).append(x)
        cur = []
        crow = []
        for R in range(Rmax + 1):
            cur += ball_by_R.get(R, [])
            if not cur:
                continue
            counts = {}
            for x in cur:
                cid = cls_id[x]
                counts[cid] = counts.get(cid, 0) + 1
            collision_sum = sum(v * v for v in counts.values())
            crow.append({
                "R": R, "ball": len(cur),
                "exact_classes_met": len(counts),
                "collision_sum": collision_sum,
                "collision_over_ball": collision_sum / len(cur),
                "max_class_fiber": max(counts.values()),
            })
        out["collision_rows"] = crow
    return out


def scan_a2t(Rmax=6, max_order=1500):
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    reps = d["representatives"]
    pres = d.get("presentations", {})
    results = []
    for name in sorted(reps):
        rep = reps[name]
        auto = C.MealyAutomaton.from_a2t_rep(rep)
        # choose levels with known order <= max_order (from sweep)
        levels = []
        for row in pres.get(name, []):
            if row.get("status") == "OK" and row.get("order") and row["order"] <= max_order:
                levels.append((int(row["n"]), int(row["order"])))
        # include level 2/3 even if presentation missing
        if not levels:
            levels = [(2, None)]
        for lev, known_order in levels:
            gens = auto.level_gens(lev, unique=True)
            # remove identity? keep nonempty
            G, ok = C.group_closure(gens, cap=max_order + 500)
            if not ok:
                continue
            # groups of order1 trivial skip
            if len(G) == 1:
                continue
            Rm = min(Rmax, max(2, int(round(math.log2(max(2, len(G)))) + 1)))
            res = analyze_perm_group(G, gens, Rm, cap=max_order + 500)
            if res is None:
                continue
            results.append({
                "name": name, "level": lev, "degree": len(gens[0]),
                "orders_from_sweep": known_order,
                **res,
            })
    return results


def scan_regular_branch():
    specs = [
        ("basilica", [3, 4], 8),
        ("grig012", [3, 4], 8),
        ("gs3", [2, 3], 8),
    ]
    out = []
    for name, levels, Rmax in specs:
        auto = C.build_named_automaton(name)
        for lev in levels:
            gens = auto.level_gens(lev, unique=True)
            G, ok = C.group_closure(gens, cap=6000)
            if not ok:
                out.append({"name": name, "level": lev, "status": "cap"})
                continue
            res = analyze_perm_group(G, gens, Rmax, cap=6000)
            entry = {
                "name": name, "level": lev, "degree": len(gens[0]),
                "orders_from_atlas": None,
                **res,
            }
            # derived2 layer if nontrivial and abelian
            N_list, N_gens, N_set, N_ok = C.derived_subgroup(G, gens, cap=6000)
            if N_ok and len(N_list) > 1:
                D2, D2_gens, D2_set, D2_ok = C.derived_subgroup(
                    N_list, N_gens if N_gens else [C.identity(len(G[0]))],
                    cap=6000)
                if D2_ok and len(D2) > 1:
                    ab = all(C.compose(x, y) == C.compose(y, x)
                             for x in D2_gens for y in D2_gens) if D2_gens else True
                    if ab:
                        info2 = (D2, D2_gens, D2_set, True)
                        st2 = C.fusion_layer_stats(G, gens, info2, Rmax, cap=6000)
                        st2.pop("dist", None)
                        entry["derived2_abelian_layer"] = {
                            "size": len(D2), "rows": st2["rows"]
                        }
            out.append(entry)
    return out


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC4_fusion_defect",
    }
    print("[1] cyclotomic metabelian counterexample ...", flush=True)
    cyclo = []
    for d, f in PRIMITIVE_POLYS.items():
        Rm = 10 if d <= 8 else 8
        cyclo.append(cyclotomic_analyze(d, f, Rmax=Rm))
    result["metabelian_cyclotomic_counterexample"] = cyclo

    print("[2] C3 lamplighter Q_n ...", flush=True)
    lamps = []
    for n, Rm in [(8, 10), (10, 10)]:
        lamps.append(lamplighter_qn(n, Rmax=Rm))
    result["lamplighter_Qn"] = lamps

    print("[3] cyclic and torus lamplighters ...", flush=True)
    result["cyclic_lamplighters"] = [
        cyclic_lamplighter(m, Rmax=10) for m in (8, 12, 16)
    ]
    result["torus_lamplighters"] = [
        torus_lamplighter(2, 2, Rmax=5),
        torus_lamplighter(3, 3, Rmax=5),
    ]

    print("[4] a2t small levels ...", flush=True)
    a2t = scan_a2t(Rmax=6, max_order=1500)
    # compact summary
    top_F = sorted(
        [(max(r["F_N"] for r in e["rows"] if r["F_N"] is not None), e)
         for e in a2t if any(r["F_N"] is not None for r in e["rows"])],
        key=lambda z: -z[0])[:10]
    result["a2t_scan"] = {
        "cases": a2t,
        "n_cases": len(a2t),
        "max_F_overall": top_F[0][0] if top_F else None,
        "top_F_cases": [
            {"name": e["name"], "level": e["level"],
             "group_order": e["group_order"],
             "N_order": e["N_order"], "N_abelian": e["N_abelian"],
             "max_F": f} for f, e in top_F
        ],
    }

    print("[5] regular branch levels ...", flush=True)
    result["regular_branch_levels"] = scan_regular_branch()

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
