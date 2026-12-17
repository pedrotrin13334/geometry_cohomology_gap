#!/usr/bin/env python3
"""Route C8: nonabelian layers, outer/inner fusion, max Q-fibres.

Computes:
  (A) exact abelian-layer data for small branch quotients and a2t level 2:
      |G|, |G'|, |G''|, outer action index o_N, action index H_V on
      V=G'/G'', max inner class M_N, max Q-fibre M_Q, exact d_N, c_N,
      F_N, collision sums and all new C8 bounds;
  (B) small exact checks of the abelian p-group automorphism order bound;
  (C) the finite p-group family N=C_p wr C_{p^e}, Q=N x C_p with
      trivial outer fusion o_N=1 but exponential inner class size p^{m-1}.

Writes only output/routeC8_abelian_layers.json.
"""
import itertools
import json
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC8_abelian_layers.json")


def greedy_generators(full_list, full_set, candidates, cap):
    """Greedy small generating subset of candidates whose closure is full_set."""
    if len(full_set) <= 1:
        return []
    chosen = []
    current = {C.identity(len(full_list[0]))}
    for c in candidates:
        if c in current:
            continue
        chosen.append(c)
        el, ok = C.group_closure(chosen, cap=cap)
        current = set(el)
        if len(current) == len(full_set):
            break
    return chosen


def orbit_map(elements, all_set, gens, cap=10000):
    """Conjugation orbit partition by gens; returns (id dict, class count, sizes)."""
    pairs = [(g, C.inv(g)) for g in gens]
    ids = {}
    sizes = []
    oid = 0
    for x0 in elements:
        if x0 in ids:
            continue
        orb = {x0}
        ids[x0] = oid
        q = [x0]
        while q:
            x = q.pop()
            for g, gi in pairs:
                y = C.compose(C.compose(g, x), gi)
                if y in all_set and y not in orb:
                    orb.add(y)
                    ids[y] = oid
                    q.append(y)
        sizes.append(len(orb))
        oid += 1
    return ids, oid, sizes


def analyze_gens(label, gens, Rcrit, cap=6000):
    t0 = time.time()
    G, ok = C.group_closure(gens, cap=cap)
    if not ok:
        return {"label": label, "complete": False}
    deg = len(gens[0])
    e = C.identity(deg)
    N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=cap)
    # small generating set of N
    if len(N) > 1:
        n_gens = greedy_generators(N, Ns, Ng, cap=cap)
    else:
        n_gens = []
    # second derived N2 = N'
    if len(N) > 1 and n_gens:
        N2, N2g, N2s, N2ok = C.derived_subgroup(N, n_gens, cap=cap)
    else:
        N2, N2g, N2s, N2ok = [e], [], {e}, True
    if N2ok is False:
        # cap exceeded: try direct normal closure of commutators of small gens
        N2, N2s = None, set()
    # centralizer of N in G and centralizer of V=N/N2 in G
    C_Q_N = [g for g in G
             if all(C.commutator(g, n) == e for n in n_gens)]
    C_Q_V = [g for g in G
             if all(C.commutator(g, n) in N2s for n in n_gens)]
    Z_N = [x for x in N
           if all(C.commutator(x, n) == e for n in n_gens)]
    o_N = (len(G) * len(Z_N)) / (len(N) * len(C_Q_N)) if len(C_Q_N) else None
    H_V = len(G) / len(C_Q_V) if len(C_Q_V) else None
    # orbits in N
    n_ids, k_N, n_sizes = orbit_map(
        N, Ns, n_gens if N2 else [e], cap=cap)
    # NOTE: if N is abelian, N2={e} and n_gens empty; use identity.
    if not n_gens:
        n_ids, k_N, n_sizes = orbit_map(N, Ns, [e], cap=cap)
    q_ids, k_Q_orb, q_sizes = orbit_map(N, Ns, gens, cap=cap)
    dist, comp = C.ball_distances(gens, 60, cap=cap)
    diam = max(dist.values())
    L = [x for x in N if dist.get(x, 10 ** 9) <= Rcrit]
    # ball-local class counts
    from collections import Counter
    nc = Counter(n_ids[x] for x in L)
    qc = Counter(q_ids[x] for x in L)
    d_N = len(nc)
    c_N = len(qc)
    F_N = d_N / c_N if c_N else None
    M_N_ball = max(nc.values()) if nc else 0
    M_Q_ball = max(qc.values()) if qc else 0
    Sigma_Q = sum(v * v for v in qc.values())
    full_M_N = max(n_sizes) if n_sizes else 0
    full_M_Q = max(q_sizes) if q_sizes else 0
    # verify structural bounds
    bound_M_N = len(N2)
    bound_M_Q = len(N2) * (H_V if H_V else 0)
    chief_lb = (len(L) / bound_M_Q) if bound_M_Q else None
    rec = {
        "label": label, "degree": deg,
        "group_order": len(G),
        "layer_order_N": len(N),
        "second_derived_order": len(N2),
        "N_generators": len(n_gens),
        "C_Q_N_size": len(C_Q_N),
        "C_Q_V_size": len(C_Q_V),
        "Z_N_size": len(Z_N),
        "o_N": o_N,
        "H_V": H_V,
        "N_abelian": len(N2) == 1,
        "k_N_full": k_N,
        "k_N_orbits_under_Q_full": k_Q_orb,
        "full_M_N": full_M_N,
        "full_M_Q": full_M_Q,
        "diameter": diam,
        "ball_complete": bool(comp),
        "R": Rcrit,
        "L_R_size": len(L),
        "d_N": d_N,
        "c_N": c_N,
        "F_N": F_N,
        "M_N_ball": M_N_ball,
        "M_Q_ball": M_Q_ball,
        "Sigma_Q": Sigma_Q,
        "cauchy_lower": (len(L) ** 2 / Sigma_Q) if Sigma_Q else None,
        "max_fibre_lower": (len(L) / M_Q_ball) if M_Q_ball else None,
        "chief_lower": chief_lb,
        "closed_form_outer_prod": len(N2) * (H_V if H_V else 0),
        "check_MN_le_N2": full_M_N <= len(N2),
        "check_MQ_le_N2_HV": full_M_Q <= bound_M_Q,
        "check_cN_ge_chief": (c_N + 1e-9 >= chief_lb
                              if chief_lb is not None else None),
        "check_cauchy_chain": (
            c_N + 1e-9 >= (len(L) ** 2 / Sigma_Q)
            if Sigma_Q else None),
        "check_cauchy_ge_maxfibre": (
            (len(L) ** 2 / Sigma_Q) + 1e-9 >= (len(L) / M_Q_ball)
            if Sigma_Q and M_Q_ball else None),
        "seconds": round(time.time() - t0, 2),
    }
    return rec


# --- small check of abelian p-group automorphism order bound ---

def mat_mul(A, B, mod):
    m = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(m)) % mod
             for j in range(m)] for i in range(m)]


def mat_identity(m):
    return [[1 if i == j else 0 for j in range(m)] for i in range(m)]


def mat_order(A, mod, cap_iter=100000):
    m = len(A)
    I = mat_identity(m)
    X = A
    for k in range(1, cap_iter + 1):
        if X == I:
            return k
        X = mat_mul(X, A, mod)
    return None


def random_upper_unitriangular(rng, m, mod):
    A = [[0] * m for _ in range(m)]
    for i in range(m):
        A[i][i] = 1
        for j in range(i + 1, m):
            A[i][j] = rng.randrange(mod)
    return A


def abelian_aut_checks():
    rng = random.Random(20261217)
    rows = []
    for p in (2, 3):
        for e in (1, 2, 3):
            for m in (2, 3):
                mod = p ** e
                s = math.ceil(math.log(m, p))
                pred = p ** (s + e - 1)
                bound = m * (p ** e)
                maxobs = 1
                for _ in range(25):
                    A = random_upper_unitriangular(rng, m, mod)
                    o = mat_order(A, mod)
                    if o is None:
                        maxobs = None
                        break
                    if o > maxobs:
                        maxobs = o
                # also the Jordan block J = I + E_{12} (+...) is upper unitriangular
                J = mat_identity(m)
                for i in range(m - 1):
                    J[i][i + 1] = 1
                oj = mat_order(J, mod)
                if maxobs is not None and oj is not None:
                    maxobs = max(maxobs, oj)
                rows.append({
                    "p": p, "exponent_e": e, "rank_m": m,
                    "ceil_log_p_m": s,
                    "predicted_order_bound_p_pow": pred,
                    "simple_bound_m_times_p_pow_e": bound,
                    "max_order_observed": maxobs,
                    "all_below_pred": (maxobs is not None and maxobs <= pred),
                    "jordan_order": oj,
                })
    return rows


# --- wreath product counterexample family ---

def wreath_elements(p, m):
    """Elements (v,k) of C_p wr C_m = C_p^m semidirect C_m."""
    elems = []
    for v in itertools.product(range(p), repeat=m):
        for k in range(m):
            elems.append((v, k))
    return elems


def w_compose(x, y, p, m):
    v, k = x
    w, l = y
    # (v,k)(w,l) = (v + shift^k w, k+l), (shift^k w)_i = w_{i-k mod m}
    vw = tuple((v[i] + w[(i - k) % m]) % p for i in range(m))
    return (vw, (k + l) % m)


def w_inv(x, p, m):
    v, k = x
    # inverse of (v,k): (-shift^{-k} v, -k)
    nk = (-k) % m
    vv = tuple((-v[(i + k) % m]) % p for i in range(m))
    return (vv, nk)


def w_conj_by(x, g, p, m):
    return w_compose(w_compose(g, x, p, m), w_inv(g, p, m), p, m)


def wreath_counterexample(p, m):
    elems = wreath_elements(p, m)
    elem_set = set(elems)
    e = (tuple([0] * m), 0)
    shift = (tuple([0] * m), 1)
    lamp = (tuple([1] + [0] * (m - 1)), 0)
    gens = [shift, lamp]
    # verify generation
    seen = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                for y in (w_compose(g, x, p, m), w_compose(w_inv(g, p, m), x, p, m)):
                    if y not in seen:
                        seen.add(y)
                        nxt.append(y)
        frontier = nxt
    # conjugacy classes under generators (equal full conjugation orbits)
    ids = {}
    sizes = []
    oid = 0
    for x0 in elems:
        if x0 in ids:
            continue
        orb = {x0}
        ids[x0] = oid
        q = [x0]
        while q:
            x = q.pop()
            for g in gens:
                y = w_conj_by(x, g, p, m)
                if y not in orb:
                    orb.add(y)
                    ids[y] = oid
                    q.append(y)
        sizes.append(len(orb))
        oid += 1
    order = p ** m * m
    derived_order = p ** (m - 1)  # augmentation base
    k_N = len(sizes)
    M_N = max(sizes)
    Sigma = sum(s * s for s in sizes)
    col_lb = (order ** 2 / Sigma) if Sigma else None
    max_lb = order / M_N
    chief_lb = order / derived_order  # H_V=1, |N'|=p^{m-1}
    log_p = 0
    mm = m
    while mm > 1:
        mm //= p
        log_p += 1
    return {
        "p": p, "m": m, "is_power_of_p": p ** log_p == m,
        "wreath_order": order,
        "generated_by_2_states": len(seen) == order,
        "derived_order_formula": derived_order,
        "k_N_exact": k_N,
        "max_N_class_exact": M_N,
        "max_class_over_p_pow_m_minus_1": M_N == p ** (m - 1),
        "Sigma_classes_sq": Sigma,
        "cauchy_lower_full": col_lb,
        "max_fibre_lower_full": max_lb,
        "chief_lower_full": chief_lb,
        "Q_outer_index_o_N": 1,
        "F_N_all_R": 1,
        "log_p_order": m + log_p,
        "comment": (
            "Q=N x C_p (3-generated fixed p-group); N normal nonabelian, "
            "Q/N abelian, action on N inner so o_N=1 and F_N=1 for all R, "
            "but max inner/Q class is p^{m-1} exponential in log_p|N|~m."),
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC8_abelian_layers",
    }
    branch = []
    for name, lev in [("basilica", 3), ("basilica", 4),
                      ("grig012", 3), ("grig012", 4),
                      ("gs3", 2), ("gs3", 3)]:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        Rcrit = auto.A ** lev
        branch.append(analyze_gens("%s_L%d" % (name, lev), gens, Rcrit,
                                   cap=6000))
    result["branch_layers"] = branch
    # a2t level 2
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    gens = auto.level_gens(2, unique=True)
    result["a2t_e18bc378b8_L2"] = analyze_gens(
        "a2t_e18bc378b8_L2", gens, 9, cap=4000)
    result["abelian_aut_checks"] = abelian_aut_checks()
    wreath = []
    for p, m in [(2, 2), (2, 4), (2, 8), (3, 3)]:
        wreath.append(wreath_counterexample(p, m))
    result["wreath_counterexample"] = wreath
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
