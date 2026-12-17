#!/usr/bin/env python3
"""G1 sparse large-orbit splitting check.

Tests partial-self-section templates over dihedral D_m (and small variants):
states {I,R,S}, R root rotation r(i)=i+1, S root reflection s(i)=-i.
R has section R on a support T subset Z/m and identity elsewhere; S may be
root-only (%T_S empty) or have self-sections S on an invariant support.
Computes the radius-8 ball B_8 in the level-3 action and the lower bound
  #{ (P-conjugacy class of root, depth-3 cycle type) : g in B_8 }.
Also computes exact P-class counts and ball sizes 1..8.
Output: output/g1_sparse_orbit_splitting_check.json
"""
import json, math, os, random, sys, time
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c

def template(m, T_R, T_S=()):
    # states: 0=I, 1=R, 2=S
    A = m
    outs = [
        list(range(A)),
        [ (i + 1) % A for i in range(A) ],
        [ (-i) % A for i in range(A) ],
    ]
    trans = [
        [0] * A,
        [1 if (i % A) in T_R else 0 for i in range(A)],
        [2 if (i % A) in T_S else 0 for i in range(A)],
    ]
    return trans, outs

def root_perm(p, m):
    m2 = m * m
    return tuple(int(p[a * m2]) // m2 for a in range(m))

def pclass(rp, m):
    # rotation: rp[i] = i + j mod m
    j = (rp[0] - 0) % m
    is_rot = all(rp[i] == (i + j) % m for i in range(m))
    if is_rot:
        if j == 0:
            return ("id",)
        jj = min(j, (-j) % m)
        return ("rot", jj)
    # reflection: rp[i] = j - i mod m
    j2 = rp[0] % m
    is_ref = all(rp[i] == (j2 - i) % m for i in range(m))
    if is_ref:
        return ("refl",)
    return ("other", rp) # should not occur for D_m root words

def cyc_type(p):
    n = len(p)
    seen = bytearray(n)
    lens = []
    for i in range(n):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]:
                seen[j] = 1
                j = int(p[j])
                l += 1
            lens.append(l)
    lens.sort()
    return tuple(lens)

def compose_tuple(a, b):
    # (a o b)[i] = a[b[i]]
    return tuple(a[b[i]] for i in range(len(a)))

def inv_perm_tuple(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)

def run_case(m, T_R, T_S=(), cap=30000):
    t0 = time.time()
    trans, outs = template(m, T_R, T_S)
    pl = automata_c.level_perms(m, 3, trans, outs, 3)
    perms = [tuple(int(x) for x in p) for p in pl]
    gens = []
    for idx in (1, 2):
        g = perms[idx]
        if g != tuple(range(len(g))):
            gi = inv_perm_tuple(g)
            gens.append(g); gens.append(gi)
    # deduplicate gens
    gens = list(dict.fromkeys(gens))
    ident = tuple(range(m ** 3))
    ball = {ident}
    elems = [ident]
    frontier = [ident]
    sizes = {"0": 1}
    capped = False
    for r in range(1, 9):
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose_tuple(g, x)
                if y not in ball:
                    ball.add(y); elems.append(y); nxt.append(y)
                    if len(elems) > cap:
                        capped = True; break
            if capped: break
        frontier = nxt
        sizes[str(r)] = len(elems)
        if capped: break
    if capped:
        return {"m": m, "T_R": sorted(T_R), "T_S": sorted(T_S), "capped": True,
                "ball_sizes": sizes, "elapsed": time.time()-t0}
    pc_set = set(); pair_set = set(); cyc_set = set()
    # cache cycle types
    ct_cache = {}
    for p in elems:
        rp = root_perm(p, m)
        pc = pclass(rp, m)
        pc_set.add(pc)
        ct = ct_cache.get(p)
        if ct is None:
            ct = cyc_type(p); ct_cache[p] = ct
        cyc_set.add(ct)
        pair_set.add((pc, ct))
    b8 = len(elems)
    b7 = sizes.get("7", b8)
    return {
        "m": m, "T_R": sorted(T_R), "T_S": sorted(T_S), "capped": False,
        "ball_sizes": sizes, "B8": b8,
        "beta": math.log(b8) / 8.0 if b8 > 0 else 0,
        "last_ratio": b8 / b7 if b7 else 0,
        "P_classes": len(pc_set),
        "distinct_cycle_types": len(cyc_set),
        "cycle_type_Pclass_LB": len(pair_set),
        "elapsed": time.time() - t0,
    }

def support_patterns(m):
    pats = []
    pats.append(("singleton0", {0}))
    pats.append(("pair01", {0, 1}))
    pats.append(("triple012", {0, 1, 2}))
    pats.append(("half_interval", set(range(m // 2))))
    pats.append(("even", {i for i in range(m) if i % 2 == 0}))
    pats.append(("complement_singleton", set(range(1, m))))
    pats.append(("pair_by_2", {0, 2}))
    rng = random.Random(12345 + m)
    for k in (1, 2, 3, m // 2, (3 * m) // 4, m - 2):
        if 1 <= k < m:
            for rep in range(2):
                T = set(rng.sample(range(m), k))
                pats.append((f"rand_k{k}_{rep}", T))
    return pats

def main():
    out = []
    for m in [11, 13, 17, 19, 23, 29]:
        if m >= 23:
            pats = [("singleton0", {0}), ("complement_singleton", set(range(1, m))),
                    ("half_interval", set(range(m // 2)))]
        else:
            pats = support_patterns(m)
        for name, T in pats:
            rec = run_case(m, T)
            rec["pattern"] = name
            out.append(rec)
            print(f"m={m:2d} {name:22s} B8={rec.get('B8')} "
                  f"Pcls={rec.get('P_classes')} cyc={rec.get('distinct_cycle_types')} "
                  f"LB={rec.get('cycle_type_Pclass_LB')} capped={rec.get('capped')} "
                  f"t={rec.get('elapsed',0):.2f}", flush=True)
        # a few S self-section variants with s-invariant support (small m only)
        for name, T in ([("R_single_S_inv", {0}), ("R_single_S_all", {0})] if m <= 19 else []):
            # s-invariant support sets for S: empty or {0} or pairs {i,-i}
            T_R = T
            if name == "R_single_S_inv":
                T_S = {0}
            else:
                T_S = set(range(m))
            rec = run_case(m, T_R, T_S)
            rec["pattern"] = name
            out.append(rec)
            print(f"m={m:2d} {name:22s} B8={rec.get('B8')} "
                  f"Pcls={rec.get('P_classes')} cyc={rec.get('distinct_cycle_types')} "
                  f"LB={rec.get('cycle_type_Pclass_LB')} capped={rec.get('capped')} "
                  f"t={rec.get('elapsed',0):.2f}", flush=True)
    path = os.path.join(ROOT, "output", "g1_sparse_orbit_splitting_check.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", path, "records", len(out))

if __name__ == "__main__":
    main()
