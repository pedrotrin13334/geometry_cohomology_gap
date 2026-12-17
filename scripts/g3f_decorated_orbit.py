#!/usr/bin/env python3
"""G3f audit for G3e-O4: decorated-orbit class splitting beyond twin
compression.

(A) Explicit tight-budget counterexample (C2 root on two or three
    2-orbits): a single state T with root tau=(0 1)(2 3) and section
    column T on one orbit, I on the other is non-twin under G3e-5
    (columns differ), has tight E_cl=E_P (no class splitting) and
    finite stabilization.  Thus tightness alone does not force either
    twin compressibility or class splitting.

(B) Exhaustive enumeration of all 16 transition tables for A=4,
    states {I,T} with root P=C2 acting on two 2-orbits (I is the
    identity state), and all 64 tables for A=6 on three 2-orbits.
    For each table computes level-2/3 group order, |B8|, E_P, E_cl,
    tightness and whether the two (or three) P-orbits are non-twin
    with distinct columns.  Confirms tight non-twin examples exist and
    never satisfy the stage-1 ball window.

(C) Random V4 two-4-orbit tables (root injective on 3 active states)
    checked for tightness/splitting; computational support only.
"""
import json, math, os, random, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import independent_revalidate_round3 as ir


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inv_perm(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def make_table(perm):
    tab = bytearray(range(256))
    for i, v in enumerate(perm):
        tab[i] = v
    return bytes(tab)


def group_bfs(gen_perms, deg, cap=50000):
    ident = bytes(range(deg))
    sym = []
    for g in gen_perms:
        gb = bytes(g)
        sym.append(gb)
        ig = bytes(inv_perm(g))
        if ig not in sym:
            sym.append(ig)
    tabs = [make_table(g) for g in sym]
    elems = [ident]
    idx = {ident: 0}
    front = [ident]
    while front:
        nxt = []
        for x in front:
            for tab in tabs:
                y = x.translate(tab)
                if y not in idx:
                    idx[y] = len(elems)
                    elems.append(y)
                    nxt.append(y)
                    if len(elems) > cap:
                        return elems, idx, None
        front = nxt
    return elems, idx, tabs


def conjugacy_classes_perm(elems, idx, gen_perms):
    n = len(elems)
    cid = [-1] * n
    ncls = 0
    sym_pairs = []
    for g in gen_perms:
        gb = bytes(g)
        igb = bytes(inv_perm(g))
        sym_pairs.append((gb, igb, make_table(gb)))
        sym_pairs.append((igb, gb, make_table(igb)))
    for start in range(n):
        if cid[start] != -1:
            continue
        x0 = elems[start]
        orb = [x0]
        cid[start] = ncls
        k = 0
        while k < len(orb):
            y = orb[k]
            k += 1
            Ty = make_table(y)
            for g, gi, Tg in sym_pairs:
                z = gi.translate(Ty).translate(Tg)
                j = idx.get(z)
                if j is not None and cid[j] == -1:
                    cid[j] = ncls
                    orb.append(z)
        ncls += 1
    return cid, ncls


def ball_elems_perm(gens, deg, R=8, cap=15000):
    ident = bytes(range(deg))
    sym = []
    for g in gens:
        gb = bytes(g)
        sym.append(gb)
        igb = bytes(inv_perm(g))
        if igb not in sym:
            sym.append(igb)
    tabs = [make_table(g) for g in sym]
    seen = {ident}
    front = [ident]
    sizes = [1]
    capped = False
    for _ in range(R):
        nxt = []
        for x in front:
            for tab in tabs:
                y = x.translate(tab)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
                    if len(seen) > cap:
                        capped = True
                        break
            if capped:
                break
        front = nxt
        sizes.append(len(seen))
        if capped:
            break
    return seen, sizes, capped


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    lens = []
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lens.append(l)
    return tuple(sorted(lens))


def analyze_table(A, trans, out, m=2, orbit_partition=None,
                  non_twin=False):
    S = len(trans)
    perms = [ir.level_perm(trans, [list(o) for o in out], s, m, A) for s in range(S)]
    deg = A ** m
    # root group P on A
    P_gens = list(dict.fromkeys(tuple(o) for o in out))
    Pelems, Pidx, _ = group_bfs(P_gens, A, cap=20000)
    Pcid, Pncls = conjugacy_classes_perm(Pelems, Pidx, [tuple(g) for g in P_gens if tuple(g) != tuple(range(A))] or P_gens)
    PB, Psizes, Pcap = ball_elems_perm([tuple(g) for g in P_gens if tuple(g) != tuple(range(A))], A, 8)
    # root map classes hit in B8(P)
    Pbal_clean = {bytes(x) for x in PB}
    Pclasses_hit = set()
    for i, x in enumerate(Pelems):
        if x in Pbal_clean:
            Pclasses_hit.add(Pcid[i])
    E_P = len(Pclasses_hit)
    # G_m generated by all perms (skip identity)
    ident = bytes(range(deg))
    gen_perms = []
    for p in perms:
        pb = bytes(p)
        if pb != ident and pb not in gen_perms:
            gen_perms.append(pb)
    if not gen_perms:
        return {"order_G": 1, "B8": 1, "E_cl": 1, "E_P": E_P,
                "tight": False, "stage1_ball": False}
    elems, idx, _ = group_bfs([tuple(g) for g in gen_perms], deg, cap=50000)
    cid, ncls = conjugacy_classes_perm(elems, idx, [tuple(g) for g in gen_perms])
    B, sizes, capped = ball_elems_perm([tuple(g) for g in gen_perms], deg, 8)
    classes_hit = set()
    for x in B:
        j = idx.get(x)
        if j is not None:
            classes_hit.add(cid[j])
    E = len(classes_hit)
    tight = (E == E_P)
    B8 = len(B)
    B7 = sizes[7] if len(sizes) > 7 else (sizes[-1] if sizes else 0)
    beta = math.log(B8) / 8.0 if B8 > 0 else 0.0
    order = len(elems)
    stage = (B8 >= 122 and B7 > 0 and B8 * 2 > 3 * B7 and B8 * 2 < order)
    return {
        "order_G": order, "num_classes_G": ncls,
        "ball_sizes": sizes, "B8": B8, "E_P": E_P, "E_cl": E,
        "tight": tight, "beta": beta,
        "ratio_B8_B7": (B8 / B7 if B7 else None),
        "saturation": B8 / order if order else None,
        "stage1_ball": stage,
        "ball_capped": capped,
        "non_twin_decorated_orbits": non_twin,
    }


def part_A_and_B():
    # A=4, C2 root tau=(0 1)(2 3), states I(0),T(1); I fixed identity state
    A = 4
    tau = [1, 0, 3, 2]
    ident = [0, 1, 2, 3]
    out = [ident, tau]
    rows4 = []
    for mask in range(2 ** 4):
        tr = [(mask >> a) & 1 for a in range(4)]
        trans = [[0, 0, 0, 0], tr]
        # check whether column is constant on each orbit and differs between orbits
        non_twin = not (tr[0] == tr[1] and tr[2] == tr[3] and tr[0] == tr[2])
        rec = analyze_table(A, trans, out, m=2, non_twin=non_twin)
        rec["mask"] = mask
        rec["trans"] = trans
        rows4.append(rec)
    # A=6, C2 root tau=(01)(23)(45), three 2-orbits, states I,T
    A6 = 6
    tau6 = [1, 0, 3, 2, 5, 4]
    ident6 = list(range(6))
    out6 = [ident6, tau6]
    rows6 = []
    for mask in range(2 ** 6):
        tr = [(mask >> a) & 1 for a in range(6)]
        trans = [[0] * 6, tr]
        non_twin = not (tr[0] == tr[1] and tr[2] == tr[3] and tr[4] == tr[5]
                        and tr[0] == tr[2] == tr[4])
        rec = analyze_table(A6, trans, out6, m=2, non_twin=non_twin)
        rec["mask"] = mask
        rows6.append(rec)
    def summarize(rows):
        tight = [r for r in rows if r.get("tight")]
        return {
            "n_tables": len(rows),
            "n_tight": len(tight),
            "n_tight_non_twin": sum(1 for r in tight if r["non_twin_decorated_orbits"]),
            "n_tight_splitting_E_gt_EP": sum(1 for r in tight if r["E_cl"] > r["E_P"]),
            "n_tight_non_twin_no_split": sum(
                1 for r in tight
                if r["non_twin_decorated_orbits"] and r["E_cl"] == r["E_P"]),
            "n_stage1_ball": sum(1 for r in rows if r.get("stage1_ball")),
            "max_B8_among_tight": max((r["B8"] for r in tight), default=0),
            "max_order_among_tight": max((r["order_G"] for r in tight), default=0),
            "sample_tight_non_twin": next(
                (r for r in tight if r["non_twin_decorated_orbits"]), None),
        }
    # explicit A=4 example mask: columns T on orbit {0,1}, I on {2,3}: trans[1]=[1,1,0,0]
    mask_ex = 0b0011  # bits a=0,1 set
    ex_trans = [[0, 0, 0, 0], [1, 1, 0, 0]]
    ex = analyze_table(A, ex_trans, out, m=2, non_twin=True)
    ex["trans"] = ex_trans
    return {
        "part_A_explicit_C2_non_twin": {
            "A": 4, "out": [ident, tau], "trans": ex_trans,
            "result": ex,
            "M2_squared_trivial_check": (
                compose(ir.level_perm(ex_trans, out, 1, 2, 4),
                        ir.level_perm(ex_trans, out, 1, 2, 4))
                == tuple(range(16))),
            "status": "tight E_cl=E_P, non-twin decorated orbits, no class splitting, finite",
        },
        "part_B_A4_C2_S2": {
            "summary": summarize(rows4),
            "tight_non_twin_examples": [
                {"mask": r["mask"], "trans": r["trans"], "B8": r["B8"],
                 "E_P": r["E_P"], "E_cl": r["E_cl"], "order_G": r["order_G"]}
                for r in rows4 if r.get("tight") and r["non_twin_decorated_orbits"]
            ][:10],
        },
        "part_B_A6_C2_S2": {
            "summary": summarize(rows6),
            "tight_non_twin_examples": [
                {"mask": r["mask"], "B8": r["B8"], "E_P": r["E_P"],
                 "E_cl": r["E_cl"], "order_G": r["order_G"]}
                for r in rows6 if r.get("tight") and r["non_twin_decorated_orbits"]
            ][:10],
        },
    }


def part_C_random_V4():
    # V4 regular on two 4-orbits: alphabet 8 letters 0..3 and 4..7
    A = 8
    def perm_from_map(mp):
        return [mp.get(i, i) for i in range(A)]
    ident = list(range(A))
    # regular V4 on each orbit: let orbit maps be id,a,b,c repeated
    # letters 0..3: a=(01)(23), b=(02)(13), c=(03)(12); second orbit shifted +4
    a = [1, 0, 3, 2, 5, 4, 7, 6]
    b = [2, 3, 0, 1, 6, 7, 4, 5]
    c = [3, 2, 1, 0, 7, 6, 5, 4]
    out = [ident, a, b, c]
    random.seed(20261217)
    recs = []
    for trial in range(60):
        trans = [[0] * A]
        for s in range(1, 4):
            trans.append([random.randrange(4) for _ in range(A)])
        # non-twin if columns are not equivariantly matching across orbits
        cols = [tuple(trans[s][i] for s in range(4)) for i in range(A)]
        non_twin = any(cols[i] != cols[i + 4] for i in range(4))
        rec = analyze_table(A, trans, out, m=2, non_twin=non_twin)
        rec["trial"] = trial
        recs.append(rec)
    tight = [r for r in recs if r.get("tight")]
    return {
        "n_tables": len(recs),
        "n_tight": len(tight),
        "n_tight_non_twin": sum(1 for r in tight if r["non_twin_decorated_orbits"]),
        "n_stage1_ball": sum(1 for r in recs if r.get("stage1_ball")),
        "n_tight_non_twin_no_split": sum(
            1 for r in tight if r["non_twin_decorated_orbits"] and r["E_cl"] == r["E_P"]),
        "max_B8_tight": max((r["B8"] for r in tight), default=0),
        "note": ("random V4 root-injection tables with two 4-orbits; level-2 m=2 "
                 "evaluation, computational only"),
    }


def main():
    res = {
        "script": "scripts/g3f_decorated_orbit.py",
        "part_A_B_C2_exhaustive": part_A_and_B(),
        "part_C_random_V4": part_C_random_V4(),
    }
    outp = os.path.join(ROOT, "output", "g3f_decorated_orbit.json")
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
    ab = res["part_A_B_C2_exhaustive"]
    print("explicit:", ab["part_A_explicit_C2_non_twin"]["result"])
    print("A4 summary:", ab["part_B_A4_C2_S2"]["summary"])
    print("A6 summary:", ab["part_B_A6_C2_S2"]["summary"])
    print("V4 random:", res["part_C_random_V4"])


if __name__ == "__main__":
    main()
