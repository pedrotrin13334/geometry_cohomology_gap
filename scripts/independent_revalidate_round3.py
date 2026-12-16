#!/usr/bin/env python3
"""Independent pure-Python revalidation of round-3 stage-1/stage-2 candidates.

Does not import any pipeline module (no long_candidate_run / C core / numpy).
Reconstructs the tree action directly from raw (trans, out), enumerates the
finite-level permutation groups, computes conjugacy classes, the level-3
generator word ball B(8), cycle-type fibers, and the exact stage-4 statistic.
"""
import json, math, os, sys, time
from collections import Counter, deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def level_perm(trans, out, s, m, A):
    """Permutation of A^m leaves induced by state s, digits root-first."""
    n = A ** m
    p = []
    for idx in range(n):
        # decode digits high-to-low
        digits = []
        x = idx
        for _ in range(m):
            digits.append(x % A)
            x //= A
        digits.reverse()
        q = s
        img = 0
        for a in digits:
            b = out[q][a]
            img = img * A + b
            q = trans[q][a]
        p.append(img)
    return tuple(p)

def inv_perm(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)

def compose(a, b):
    # (a o b)[i] = a[b[i]]
    return tuple(a[b[i]] for i in range(len(a)))

def cycle_type(p):
    n = len(p); seen = [False] * n; lens = []
    for i in range(n):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]:
                seen[j] = True; j = p[j]; l += 1
            lens.append(l)
    lens.sort()
    return tuple(lens)

def group_and_classes(trans, out, m, A):
    """Return order, number of conjugacy classes, group list."""
    S = len(trans)
    perms = [level_perm(trans, out, s, m, A) for s in range(S)]
    ident = tuple(range(A ** m))
    seen = {ident}
    elems = [ident]
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in perms:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
        frontier = nxt
    order = len(elems)
    # conjugacy classes by BFS under conjugation by generators (and inverses)
    gens_all = perms + [inv_perm(p) for p in perms]
    index = {g: i for i, g in enumerate(elems)}
    # union-find
    parent = list(range(order))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    for gi, g in enumerate(elems):
        for s in gens_all:
            conj = compose(compose(s, g), inv_perm(s))
            union(gi, index[conj])
    roots = {find(i) for i in range(order)}
    return order, len(roots), elems, perms

def ball_census(trans, out, m, R, cap=25000):
    S = len(trans); A = max(max(row) for row in out) + 1
    perms = [level_perm(trans, out, s, m, A) for s in range(S)]
    ident = tuple(range(A ** m))
    gens = perms + [inv_perm(p) for p in perms]
    ball = {ident}
    frontier = [ident]
    sizes = []
    hist = Counter()
    capped = False
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
                    hist[cycle_type(y)] += 1
                    if len(ball) >= cap:
                        capped = True
                        break
            if capped: break
        frontier = nxt
        sizes.append(len(ball))
        if capped or not nxt:
            break
    ball_n = len(ball)
    nonid_types = len(hist)
    types = nonid_types + 1
    max_f = max(hist.values()) if hist else 1
    mean_f = sum(hist.values()) / nonid_types if nonid_types else 1.0
    beta = math.log(ball_n) / R if R > 0 else 0.0
    gamma_max = math.log(max_f) / R if max_f > 1 else 0.0
    h_type = math.log(types) / R if types > 1 else 0.0
    last_ratio = sizes[-1] / sizes[-2] if len(sizes) >= 2 else (ball_n if R >= 1 else None)
    return {
        "ball": ball_n, "types": types, "nonid_cycle_types": nonid_types,
        "max_fiber": max_f, "max_fiber_cycle_type": max(hist, key=hist.get) if hist else None,
        "mean_fiber": mean_f, "beta": beta, "gamma_max": gamma_max,
        "gamma_mean": math.log(mean_f)/R if mean_f > 1 else 0.0,
        "margin": beta - gamma_max, "h_type": h_type,
        "sizes_by_R": sizes, "last_ratio": last_ratio, "capped": capped,
        "cycle_type_histogram": {str(k): v for k, v in hist.most_common()},
        "ball_set": ball, "group_perms": perms,
    }

def revalidate_record(rec):
    trans, out, A = rec["trans"], rec["out"], rec["A"]
    t0 = time.time()
    # raw table validity
    S = len(trans)
    assert len(out) == S and all(len(r) == A for r in trans) and all(len(r) == A for r in out)
    assert all(sorted(r) == list(range(A)) for r in out)
    assert all(0 <= v < S for row in trans for v in row)
    # level groups
    lvl = {}
    for m in (1, 2, 3):
        order, ncl, elems, perms = group_and_classes(trans, out, m, A)
        lvl[m] = {"order": order, "classes": ncl}
    # level-3 ball
    bal = ball_census(trans, out, 3, 8, cap=25000)
    ball_set = bal.pop("ball_set")
    gperms = bal.pop("group_perms")
    # exact stage-4: group level 3 + conjugacy classes met by ball B(8)
    # recompute conjugacy class id per element with union-find on the group
    order3, elems, perms = lvl[3]["order"], None, gperms
    ident = tuple(range(A ** 3))
    # group elements were not returned for 3 in lvl; rebuild from gperms
    seen = {ident}; elems = [ident]; frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in perms:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
        frontier = nxt
    idx = {g: i for i, g in enumerate(elems)}
    N = len(elems)
    parent = list(range(N))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[rb] = ra
    gens_all = perms + [inv_perm(p) for p in perms]
    for gi, g in enumerate(elems):
        for s in gens_all:
            conj = compose(compose(s, g), inv_perm(s))
            union(gi, idx[conj])
    roots = {find(i) for i in range(N)}
    ball_classes = {find(idx[g]) for g in ball_set if g in idx}
    # note: ball_set is level-3 ball from all states; ensure subset of group elems
    h_exact = math.log(len(ball_classes)) / 8.0
    # feature checks independently
    ns = [1, 2, 3]
    orders = [lvl[m]["order"] for m in (1, 2, 3)]
    kls = [lvl[m]["classes"] for m in (1, 2, 3)]
    slope = lambda xs, ys: sum((x - sum(xs)/len(xs)) * (y - sum(ys)/len(ys)) for x, y in zip(xs, ys)) / sum((x - sum(xs)/len(xs))**2 for x in xs)
    lk = [math.log(x) for x in kls]; lo = [math.log(x) for x in orders]
    class_rate = slope(ns, lk); order_rate = slope(ns, lo)
    alpha_class = class_rate / order_rate
    alpha_g = lk[-1] / lo[-1]
    alpha_trend = alpha_g - lk[0] / lo[0]
    def omega(n):
        c = 0; d = 2
        while d * d <= n:
            while n % d == 0:
                n //= d; c += 1
            d += 1
        if n > 1: c += 1
        return c
    comp = [omega(o) for o in orders]
    comp_rate = slope(ns, [math.log2(c) for c in comp])
    record = {
        "hash": rec.get("hash"), "S": S, "A": A,
        "raw_trans": trans, "raw_out": out,
        "levels": lvl,
        "level_signature": [(m, lvl[m]["order"], lvl[m]["classes"]) for m in (1, 2, 3)],
        "ball": {k: bal[k] for k in ("ball", "types", "nonid_cycle_types", "max_fiber",
                                      "max_fiber_cycle_type", "mean_fiber", "beta",
                                      "gamma_max", "gamma_mean", "margin", "h_type",
                                      "sizes_by_R", "last_ratio", "capped")},
        "ball_cycle_type_histogram": bal["cycle_type_histogram"],
        "stage4_exact": {"R": 8, "ball": len(ball_set), "exact_classes_met": len(ball_classes),
                         "h_exact": h_exact, "group_order": N,
                         "group_classes_total": len(roots)},
        "features_independent": {
            "orders": orders, "classes": kls, "class_rate": class_rate,
            "order_rate": order_rate, "alpha_class": alpha_class, "alpha_g": alpha_g,
            "alpha_trend": alpha_trend, "comp_lengths": comp, "comp_rate": comp_rate,
            "finite": orders[-1] == orders[-2] and kls[-1] == kls[-2],
        },
        "flags_independent": {
            "stage1": (not (orders[-1] == orders[-2] and kls[-1] == kls[-2]))
                      and bal["beta"] > 0.6 and (bal["last_ratio"] or 0) > 1.5 and not bal["capped"],
            "stage2": (not bal["capped"]) and bal["h_type"] <= 0.35 and bal["margin"] <= 0.05,
            "stage3": alpha_class <= 0.4 or alpha_trend <= -0.2 or class_rate <= 0.8,
        },
        "elapsed_sec": round(time.time() - t0, 2),
    }
    return record

def minimized_core(trans, out, A):
    """Independent partition refinement for Mealy minimization."""
    S = len(trans)
    part = [tuple(out[s]) for s in range(S)]
    # initial partition by output vector; then refine by (output, transition classes)
    while True:
        sigs = []
        for s in range(S):
            sigs.append(tuple(out[s]) + tuple(part[trans[s][a]] for a in range(A)))
        uniq = {}
        newpart = []
        for sig in sigs:
            if sig not in uniq:
                uniq[sig] = len(uniq)
            newpart.append(uniq[sig])
        # compare number of classes; also compare partition equality
        if len(set(newpart)) == len(set(part)):
            # verify same equivalence relation
            old = {}
            same = True
            for i in range(S):
                for j in range(i + 1, S):
                    if (part[i] == part[j]) != (newpart[i] == newpart[j]):
                        same = False
            if same:
                break
        part = newpart
    # build quotient table
    reps = {}
    for s, c in enumerate(part):
        reps.setdefault(c, s)
    classes = sorted(reps, key=lambda c: reps[c])
    remap = {c: i for i, c in enumerate(classes)}
    t2 = [[remap[part[trans[reps[c]][a]]] for a in range(A)] for c in classes]
    o2 = [list(out[reps[c]]) for c in classes]
    return t2, o2, len(classes)

def main():
    live = json.load(open(os.path.join(ROOT, "data", "osin_extrapolation_round3_live.json")))
    recs = live["records"]
    # select distinct canonical/structural representatives among live s1&2
    reps = []
    targets = ["1e8b0b7a45", "1fce051fa3", "445a5b0f93"]
    for prefix in targets:
        for r in recs:
            if r["hash"].startswith(prefix) and all(r["hash"] != x["hash"] for x in reps):
                reps.append(r); break
    # Explicit 2-state cores observed among the passing records (reverse and forward 3-cycle)
    reps.append({"hash": "reverse_core_2state", "S": 2, "A": 3,
                 "trans": [[0, 1, 0], [1, 0, 0]], "out": [[0, 1, 2], [2, 0, 1]]})
    reps.append({"hash": "forward_core_2state", "S": 2, "A": 3,
                 "trans": [[0, 1, 0], [1, 0, 0]], "out": [[0, 1, 2], [1, 2, 0]]})
    out_all = []
    for r in reps:
        t2, o2, ncl = minimized_core(r["trans"], r["out"], r["A"])
        rr = revalidate_record(r)
        if "core" not in r["hash"]:
            rr["minimized_core"] = {"trans": t2, "out": o2, "states": ncl}
            # revalidate minimized core too
            core_rec = {"hash": r["hash"] + "_core", "trans": t2, "out": o2, "S": ncl, "A": r["A"]}
            cr = revalidate_record(core_rec)
            cr["from_core_of"] = r["hash"]
            out_all.append(rr)
            out_all.append(cr)
        else:
            out_all.append(rr)
    result = {
        "source": "data/osin_extrapolation_round3_live.json",
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "method": "independent pure-Python; no pipeline or numpy imports",
        "records": out_all,
    }
    os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
    p = os.path.join(ROOT, "output", "independent_revalidate_round3.json")
    json.dump(result, open(p, "w"), indent=1)
    print("wrote", p)
    for rr in out_all:
        print("---", rr["hash"][:24], "S", rr["S"], "A", rr["A"])
        print(" levels", rr["level_signature"])
        print(" ball", {k: rr["ball"][k] for k in ("ball", "types", "max_fiber", "mean_fiber",
                                                   "beta", "gamma_max", "margin", "h_type",
                                                   "sizes_by_R", "last_ratio", "capped")})
        print(" stage4", rr["stage4_exact"])
        print(" features", rr["features_independent"])
        print(" flags", rr["flags_independent"], "elapsed", rr["elapsed_sec"])
        if "minimized_core" in rr:
            print(" minimized_core", rr["minimized_core"])

if __name__ == "__main__":
    main()
