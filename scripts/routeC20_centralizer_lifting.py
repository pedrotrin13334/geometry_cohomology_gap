#!/usr/bin/env python3
"""Route C20: recursive lifting of abelian subgroups in branch derived layers.

Proves/certifies the small-level data needed for:
  1. Basilica: psi(G_n') contains G_{n-1}' x G_{n-1}' (C12-4 all n);
     exact base max-abelian index in G_4' is 4, hence for every abelian
     A <= G_n', [G_n':A] >= 4^{2^{n-4}} = 2^{2^{n-3}}. At critical
     radius R=2^n this is 2^{R/8}. So no abelian A has subexponential
     index at critical depth.
  2. Grigorchuk: psi(K_n) contains K_{n-1}^2 for the finite-index
     branching subgroup K=< (ab)^2>^G; base K_4 max abelian index 4,
     [N_n:K_n]=2 at levels 3,4 (standard [G':K]=2 all n), so same
     lower bound 2^{R/8} for K_n and N_n.
  3. GS3: psi(N_n) contains N_{n-1}^3 (regular branch over G'); base
     N_3 max abelian index 3, hence [N_n:A] >= 3^{3^{n-3}} = 3^{R/27}
     at R=3^n.

All computations are light exact finite-permutation checks (groups of
order <=4096, derived layers <=512).  Writes only
output/routeC20_centralizer_lifting.json.
"""
import itertools
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC8_abelian_layers as C8

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC20_centralizer_lifting.json")


def minimal_gens(H, cap=5000):
    e = C.identity(len(H[0]))
    chosen = []
    cur = {e}
    Hset = set(H)
    for x in H:
        if x in cur:
            continue
        chosen.append(x)
        el, _ = C.group_closure(chosen, cap=cap)
        cur = set(el)
        if len(cur) == len(Hset):
            break
    return chosen


def phi_subgroup(H, gens, cap=5000):
    """For a finite p-group H, closure of squares and commutators of a
    generating set (normal closure included for safety)."""
    e = C.identity(len(H[0]))
    seeds = []
    for g in gens:
        h = C.compose(g, g)
        if h != e:
            seeds.append(h)
    for i in range(len(gens)):
        for j in range(i + 1, len(gens)):
            h = C.commutator(gens[i], gens[j])
            if h != e:
                seeds.append(h)
    if not seeds:
        return {e}
    seen = set(seeds)
    frontier = list(seeds)
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = C.compose(C.compose(g, x), C.inv(g))
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    el, _ = C.group_closure(list(seen), cap=cap)
    return set(el)


def abelian_index2_certificate(H):
    """Test all maximal (index-2) subgroups of a finite 2-group H for
    abelianness via homs H -> C2.  Returns (quotient_order, dim, num_tested,
    abelian_count)."""
    e = C.identity(len(H[0]))
    gens = minimal_gens(H)
    phi = phi_subgroup(H, gens)
    # cosets of phi
    Nset = set(H)

    def coset(x):
        return frozenset(C.compose(x, p) for p in phi)

    c0 = coset(e)
    cosets = [c0]
    seenq = {c0}
    for c in cosets:
        x = next(iter(c))
        for g in gens:
            nc = coset(C.compose(g, x))
            if nc not in seenq:
                seenq.add(nc)
                cosets.append(nc)
    assert len(cosets) * len(phi) == len(Nset)
    qsize = len(cosets)
    dim = qsize.bit_length() - 1
    assert qsize == 1 << dim
    # label cosets by vectors in F2^dim
    def mulcos(a, b):
        x = next(iter(a))
        y = next(iter(b))
        return coset(C.compose(x, y))

    basis = []
    span = {c0}
    for c in cosets:
        if c not in span:
            basis.append(c)
            new = {mulcos(s, c) for s in span}
            span |= new
            if len(span) == qsize:
                break
    vec = {c0: 0}
    for i, c in enumerate(basis):
        for s, v in list(vec.items()):
            vec[mulcos(s, c)] = v | (1 << i)
    elem_vec = {x: vec[coset(x)] for x in H}
    # test kernels of all nonzero linear functionals
    tested = 0
    abelian_hits = 0
    for lam in range(1, qsize):
        M = [x for x in H if bin(lam & elem_vec[x]).count("1") % 2 == 0]
        if len(M) != len(H) // 2:
            continue
        tested += 1
        mg = minimal_gens(M)
        ab = all(C.compose(a, b) == C.compose(b, a)
                 for a in mg for b in mg)
        if ab:
            abelian_hits += 1
    return qsize, dim, tested, abelian_hits


def greedy_abelian_witness(H, target, trials=300, seed=7):
    """Find a pairwise-commuting subset of size target; then certify its
    closure is abelian of order target."""
    elems = list(H)
    n = len(elems)
    idx = {x: i for i, x in enumerate(elems)}
    e = C.identity(len(elems[0]))
    comm = [0] * n
    for i, x in enumerate(elems):
        m = 0
        for j, y in enumerate(elems):
            if C.compose(x, y) == C.compose(y, x):
                m |= 1 << j
        comm[i] = m
    rng = random.Random(seed)
    best = []
    starts = list(range(n))
    rng.shuffle(starts)
    for start in starts[:trials]:
        sub = [start]
        submask = 1 << start
        cm = comm[start]
        while True:
            cand = cm & ~submask
            if not cand:
                break
            k = (cand & -cand).bit_length() - 1
            sub.append(k)
            submask |= 1 << k
            cm &= comm[k]
        if len(sub) > len(best):
            best = sub
        if len(sub) >= target:
            break
    S = [elems[i] for i in best]
    # find a small generating subset of the commuting set and certify closure
    gsel = []
    cur = {e}
    for x in S:
        if x in cur:
            continue
        gsel.append(x)
        el, _ = C.group_closure(gsel, cap=target + 10)
        cur = set(el)
        if len(cur) == len(S):
            break
    all_commute = all(C.compose(a, b) == C.compose(b, a)
                      for a in gsel for b in gsel)
    return {
        "found_size": len(best),
        "target": target,
        "generator_count": len(gsel),
        "closure_order": len(cur),
        "pairwise_commuting_generators": all_commute,
        "ok": (len(best) == target and len(cur) == target and all_commute),
        "witness_generators": [list(g) for g in gsel],
    }


def sections_at_root(p, d, lev):
    M = d ** (lev - 1)
    secs = []
    root = []
    for a in range(d):
        img0 = p[a * M] // M
        root.append(img0)
        s = []
        for w in range(M):
            v = p[a * M + w]
            if v // M != img0:
                return None, None
            s.append(v % M)
        secs.append(tuple(s))
    return tuple(root), tuple(secs)


def section_tuple_set(H, d, lev):
    out = set()
    all_fix = True
    for g in H:
        root, secs = sections_at_root(g, d, lev)
        if root is None or any(root[a] != a for a in range(d)):
            all_fix = False
            continue
        out.add(secs)
    return out, all_fix


def build_group_and_N(name, lev):
    auto = C.build_named_automaton(name)
    gens = auto.level_gens(lev, unique=True)
    G, ok = C.group_closure(gens, cap=6000)
    N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=6000)
    return auto, gens, G, N


def normal_closure_group(G, gens, seed, cap=6000):
    seen = {seed}
    q = [seed]
    while q:
        x = q.pop()
        for g in gens:
            y = C.compose(C.compose(g, x), C.inv(g))
            if y not in seen:
                seen.add(y)
                q.append(y)
    return C.group_closure(list(seen), cap=cap)[0]


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC20_centralizer_lifting",
        "containment_checks": [],
        "base_certificates": [],
        "index_lower_bounds": {},
    }

    # ---- 1. Section containments at available small levels ----
    # Basilica: N_n=G_n', check N_{n-1}^2 <= psi(N_n)
    for lev in [3, 4]:
        auto, gens, G, N = build_group_and_N("basilica", lev)
        auto_prev, gens_prev, G_prev, N_prev = build_group_and_N(
            "basilica", lev - 1)
        secset, allfix = section_tuple_set(N, 2, lev)
        sub = all((x, y) in secset for x in N_prev for y in N_prev)
        result["containment_checks"].append({
            "family": "basilica", "level": lev, "d": 2,
            "H_prev_order": len(N_prev), "H_order": len(N),
            "psi_size": len(secset), "all_derived_fix_root": allfix,
            "contains_prev_power": sub,
            "prev_power_order": len(N_prev) ** 2,
            "index_psi_over_prev_power": len(secset) / (len(N_prev) ** 2),
        })

    # Grigorchuk: K=< (ab)^2 >^G, check K_{n-1}^2 <= psi(K_n)
    for lev in [3, 4]:
        auto, gens, G, N = build_group_and_N("grig012", lev)
        a = auto.level_perm(0, lev)
        b = auto.level_perm(1, lev)
        ab2 = C.compose(C.compose(a, b), C.compose(a, b))
        K = normal_closure_group(G, gens, ab2)
        auto_prev, gens_prev, G_prev, N_prev = build_group_and_N(
            "grig012", lev - 1)
        ap = auto.level_perm(0, lev - 1)
        bp = auto.level_perm(1, lev - 1)
        ab2p = C.compose(C.compose(ap, bp), C.compose(ap, bp))
        Kprev = normal_closure_group(G_prev, gens_prev, ab2p)
        secset, allfix = section_tuple_set(K, 2, lev)
        sub = all((x, y) in secset for x in Kprev for y in Kprev)
        # also check whether N_{n-1}^2 is contained (expected false at L4)
        secN, _ = section_tuple_set(N, 2, lev)
        subN = all((x, y) in secN for x in N_prev for y in N_prev)
        result["containment_checks"].append({
            "family": "grig012", "level": lev, "d": 2,
            "H_prev_order": len(Kprev), "H_order": len(K),
            "psi_size": len(secset), "all_K_fix_root": allfix,
            "contains_K_prev_power": sub,
            "prev_power_order": len(Kprev) ** 2,
            "index_psi_over_prev_power": len(secset) / (len(Kprev) ** 2),
            "N_order": len(N), "N_prev_order": len(N_prev),
            "contains_N_prev_power": subN,
            "index_N_over_K": len(N) / len(K),
            "index_Nprev_over_Kprev": len(N_prev) / len(Kprev),
        })

    # GS3: N_n=G_n', check N_{n-1}^3 <= psi(N_n)
    for lev in [2, 3]:
        auto, gens, G, N = build_group_and_N("gs3", lev)
        auto_prev, gens_prev, G_prev, N_prev = build_group_and_N(
            "gs3", lev - 1)
        secset, allfix = section_tuple_set(N, 3, lev)
        sub = all(t in secset for t in itertools.product(N_prev, repeat=3))
        result["containment_checks"].append({
            "family": "gs3", "level": lev, "d": 3,
            "H_prev_order": len(N_prev), "H_order": len(N),
            "psi_size": len(secset), "all_derived_fix_root": allfix,
            "contains_prev_power": sub,
            "prev_power_order": len(N_prev) ** 3,
            "index_psi_over_prev_power": len(secset) / (len(N_prev) ** 3),
        })

    # ---- 2. Exact base max-abelian certificates ----
    # Basilica N_3 (abelian order8, index1), N_4 (order256, maxabel64)
    auto, gens, G, N3 = build_group_and_N("basilica", 3)
    auto, gens, G, N4 = build_group_and_N("basilica", 4)
    # witness size64 in N4
    w_b4 = greedy_abelian_witness(N4, 64)
    q4, dim4, tested4, ab4 = abelian_index2_certificate(N4)
    result["base_certificates"].append({
        "family": "basilica", "layer": "N_n=G_n'", "base_level": 4,
        "N_order": len(N4), "N_abelian": False,
        "witness": w_b4,
        "maximal_subgroup_certificate": {
            "quotient_power": q4, "dim": dim4, "index2_tested": tested4,
            "abelian_index2_count": ab4,
        },
        "max_abelian_order": 64, "max_abelian_index": 4,
        "exact": (w_b4["ok"] and ab4 == 0 and len(N4) == 256),
        "base_N3_order": len(N3), "base_N3_abelian": True,
        "base_index_N3": 1,
    })

    # Grigorchuk K_3 (abelian order8), K_4 (order256, maxabel64)
    # and N_4 (order512, maxabel128)
    auto, gens, G3, N3g = build_group_and_N("grig012", 3)
    a3 = auto.level_perm(0, 3)
    b3 = auto.level_perm(1, 3)
    K3 = normal_closure_group(
        G3, gens, C.compose(C.compose(a3, b3), C.compose(a3, b3)))
    auto, gens, G4, N4g = build_group_and_N("grig012", 4)
    a4 = auto.level_perm(0, 4)
    b4 = auto.level_perm(1, 4)
    K4 = normal_closure_group(
        G4, gens, C.compose(C.compose(a4, b4), C.compose(a4, b4)))
    w_k4 = greedy_abelian_witness(K4, 64)
    qk4, dimk4, testedk4, abk4 = abelian_index2_certificate(K4)
    w_n4 = greedy_abelian_witness(N4g, 128)
    qn4, dimn4, testedn4, abn4 = abelian_index2_certificate(N4g)
    result["base_certificates"].append({
        "family": "grig012", "layer": "K_n", "base_level": 4,
        "K_order": len(K4), "K_abelian": False,
        "witness": w_k4,
        "maximal_subgroup_certificate": {
            "quotient_power": qk4, "dim": dimk4,
            "index2_tested": testedk4, "abelian_index2_count": abk4,
        },
        "max_abelian_order": 64, "max_abelian_index": 4,
        "exact": (w_k4["ok"] and abk4 == 0 and len(K4) == 256),
        "base_K3_order": len(K3), "base_K3_abelian": True,
        "base_index_K3": 1,
    })
    result["base_certificates"].append({
        "family": "grig012", "layer": "N_n=G_n'", "base_level": 4,
        "N_order": len(N4g), "N_abelian": False,
        "witness": w_n4,
        "maximal_subgroup_certificate": {
            "quotient_power": qn4, "dim": dimn4,
            "index2_tested": testedn4, "abelian_index2_count": abn4,
        },
        "max_abelian_order": 128, "max_abelian_index": 4,
        "exact": (w_n4["ok"] and abn4 == 0 and len(N4g) == 512),
        "index_N_over_K": len(N4g) / len(K4),
    })

    # GS3 N_2 (abelian order3), N_3 (order243, maxabel81)
    auto, gens, G2, N2s = build_group_and_N("gs3", 2)
    auto, gens, G3s, N3s = build_group_and_N("gs3", 3)
    w_s3 = greedy_abelian_witness(N3s, 81)
    result["base_certificates"].append({
        "family": "gs3", "layer": "N_n=G_n'", "base_level": 3,
        "N_order": len(N3s), "N_abelian": False,
        "witness": w_s3,
        "maximal_subgroup_certificate": None,
        "max_abelian_order": 81, "max_abelian_index": 3,
        "exact": (w_s3["ok"] and len(N3s) == 243),
        "exact_reason": "N_3 nonabelian of order 3^5; proper subgroups have order <=3^4=81 and an abelian subgroup of order 81 exists",
        "base_N2_order": len(N2s), "base_N2_abelian": True,
        "base_index_N2": 1,
    })

    # ---- 3. recurrences / predicted exponential index lower bounds ----
    rows = []
    for n in range(4, 13):
        R = 2 ** n
        log2_lb = 2 ** (n - 3)  # from I_4=4, I_n >= I_{n-1}^2
        rows.append({
            "n": n, "critical_R": R,
            "log2_index_lower_bound": log2_lb,
            "index_over_R_rate_log2": log2_lb / R,
        })
    gs_rows = []
    for n in range(3, 10):
        R = 3 ** n
        log3_lb = 3 ** (n - 3)
        gs_rows.append({
            "n": n, "critical_R": R,
            "log3_index_lower_bound": log3_lb,
            "index_over_R_rate_log3": log3_lb / R,
        })
    result["index_lower_bounds"] = {
        "basilica": {
            "recurrence": "I_n >= I_{n-1}^2, I_4=4 => I_n >= 2^{2^{n-3}}",
            "critical_radius": "R=2^n",
            "rate": "log2 I_n >= 2^{n-3} = R/8, so I_n >= 2^{R/8} = exp((ln2/8)R)",
            "rows": rows,
        },
        "grig012_K": {
            "recurrence": "I^K_n >= (I^K_{n-1})^2, I^K_4=4 => I^K_n >= 2^{2^{n-3}}; [N_n:K_n]<=2 (standard [G':K]=2 all n, verified level3/4), so I^N_n >= I^K_n",
            "critical_radius": "R=2^n",
            "rate": "log2 I_n >= R/8, so I_n >= 2^{R/8} = exp((ln2/8)R)",
            "rows": rows,
        },
        "gs3": {
            "recurrence": "I_n >= I_{n-1}^3, I_3=3 => I_n >= 3^{3^{n-3}}",
            "critical_radius": "R=3^n",
            "rate": "log3 I_n >= 3^{n-3} = R/27, so I_n >= 3^{R/27} = exp((ln3/27)R)",
            "rows": gs_rows,
        },
    }

    # ---- 4. centralizer-rate criterion statement ----
    result["centralizer_rate_criterion"] = {
        "statement": (
            "If for normal N_j <= G_{n_j} and subgroups A_j <= N_j one has "
            "log|L_{R_j} cap C_{N_j}(A_j)| - log[N_j:A_j] - log o_{N_j} >= c R_j "
            "along geometric R_j, then d_N and c_N are exponential in R_j and SD/T follows via RC2-2. "
            "Subexponential index is sufficient but not necessary."
        ),
        "basilica_obligation": (
            "For the product-lift A_n (iterated preimage of N_3 in N_n), "
            "index lower bound is already exponential (>=2^{R/8}); "
            "centralizer route needs ball mass in A_n (or C_N(A_n)) larger than index*o_N, "
            "e.g. |L_R cap A_n| >= exp((alpha)R) with alpha > ln2/4 + o(1). "
            "At level 4 and R=16, A_4=N_3^2 has size 64, index 4, sits inside B_16, "
            "and gives d_N>=64/4=16 (C19). All-n ball access of lifted A_n is open."
        ),
    }

    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT, "in", result["seconds"], "s")


if __name__ == "__main__":
    main()
