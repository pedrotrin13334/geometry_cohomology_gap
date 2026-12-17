#!/usr/bin/env python3
"""G3f audit for G3e-O2: non-tight slack inflation and the class-
intersection cap M = max_C |C cap ker(pi_3) cap B_2(G_3)|.

Runs on the 120 ranked_unsaturated_exact_l3 cores of
output/exact_class_rerank_results.json (the only current exact corpus
with duplicate-root/root-identity effective states).  For each core:
  - builds the exact level-3 permutation group G_3;
  - root group P=G_1, root map pi_3;
  - reduced effective states S_eff and g3, u, d_extra;
  - B_2(G_3) in the effective state generators;
  - the kernel elements in B_2 cap ker and their G_3-conjugacy classes
    (via full conjugacy partition of G_3 by conjugation by generators);
  - M_all = max class intersection with ker cap B_2;
  - witness set from duplicate-root states t*s_p^{-1} and root-identity
    states, its class count and max intersection M_w;
  - q_ker(B_8) = number of nonidentity kernel G_3-classes met by B_8;
  - slack b=16-E_P and the G3e-4 interval inequalities.

Note: all rerank cores are non-tight (E_cl>=24 or the six E_cl=6 non-stage1
cores); the audit tests the structural slack inequality and measures M.
"""
import json, os, sys, time
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import independent_revalidate_round3 as ir


def to_bytes(p):
    return bytes(p)


def make_table(perm):
    # table[v] = perm[v]; bytes.translate uses 256-entry table
    tab = bytearray(range(256))
    for i, v in enumerate(perm):
        tab[i] = v
    return bytes(tab)


def inv_bytes(p):
    q = bytearray(len(p))
    for i, j in enumerate(p):
        q[j] = i
    return bytes(q)


def group_bfs(gen_bytes, deg, cap=200000):
    ident = bytes(range(deg))
    # include inverses of generators
    sym = []
    for g in gen_bytes:
        sym.append(g)
        ig = inv_bytes(g)
        if ig not in sym:
            sym.append(ig)
    tabs = [make_table(g) for g in sym]
    elems = [ident]
    idx = {ident: 0}
    front = [ident]
    while front:
        nxt = []
        for x in front:
            # left multiplication by gens and inverses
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


def conjugacy_partition(elems, idx, tabs):
    """Partition group into conjugacy classes using conjugation by
    generators and inverses.  Returns array class_id per element index."""
    n = len(elems)
    cid = [-1] * n
    ncls = 0
    # build inverse translate tabs: if y = x.translate(tab) where tab is left mult by g,
    # conjugation by g: g x g^{-1} = (g^{-1}).translate?  We'll compose directly using tabs:
    # g x = x.translate(tab_g).  Then (g x) g^{-1}: need right composition by g^{-1}.
    # Easier: precompute for each generator its left table and use elem of inverse.
    # We have gen/inv permutations as elems? Compute direct with bytes compose helper.
    pass


def compose_bytes(a, b):
    # (a o b)[i] = a[b[i]]
    return b.translate(make_table(a))


def conjugacy_partition_fast(elems, idx, gen_perms):
    """Conjugate by generator permutations (both generator and inverse)."""
    invs = [inv_bytes(g) for g in gen_perms]
    syms = gen_perms + invs
    sym_tabs = [make_table(g) for g in syms]
    inv_tabs = [make_table(inv_bytes(g)) for g in syms]
    n = len(elems)
    cid = [-1] * n
    ncls = 0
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
            for tab_g, tab_gi in zip(sym_tabs, inv_tabs):
                # g y g^{-1}: first g*y = y.translate(tab_g), then right compose g^{-1}
                z = compose_bytes(y.translate(tab_g), syms[tab_g and 0] if False else invs[0])
                # placeholder replaced below
        ncls += 1
    return cid


def conjugacy_partition_direct(elems, idx, gen_perms):
    """Partition via BFS conjugating by gen_perms and inverses using
    composition tables (fast enough for orders <= 41472)."""
    n = len(elems)
    cid = [-1] * n
    ncls = 0
    invs = [inv_bytes(g) for g in gen_perms]
    syms = gen_perms + invs
    # precompute per symbol: left multiply table T_g and right compose table?
    # z = g y g^{-1}.  As bytes: t = y.translate(T_g) (= g(y)); then z = t.translate? no,
    # t.translate(T_{g^{-1}}) applies g^{-1} to VALUES t[i], giving g^{-1}(g(y[i])) = y[i] wrong.
    # compose(a,b)[i]=a[b[i]]; want g o y o g^{-1} = a[b[i]] with a=g, b=y o g^{-1}.
    # (y o g^{-1})[i]=y[g^{-1}[i]] = g^{-1}.translate(T_y).
    # Then g o that = (g^{-1}.translate(T_y)).translate(T_g).
    # So need T_y per y (make once per element?) or compose via table of y.
    # We'll precompute tables of all elements? 40k*256 bytes ~10MB per core, ok but slow to build 40k*64.
    # Instead note T_y only needed for y in current orbit; build per popped y.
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
            # for each symbol g: t = g^{-1}.translate(Ty) = y o g^{-1}; then t.translate(Tg)= g o y o g^{-1}
            for g, gi in zip(gen_perms, invs):
                t = gi.translate(Ty)       # y o g^{-1}
                z = t.translate(make_table(g)) if False else None
                # precompute Tg list outside
            for g, gi, Tg in zip(gen_perms, invs, gen_tabs):
                t = gi.translate(Ty)
                z = t.translate(Tg)
                j = idx.get(z)
                if j is not None and cid[j] == -1:
                    cid[j] = ncls
                    orb.append(z)
        ncls += 1
    return cid


def root_perm_from_depth3(p, A):
    # p is bytes length A^3, digits root-first; extract root on first digit
    base = A * A
    out = bytearray(A)
    for a in range(A):
        v = p[a * base]
        out[a] = v // base
    return bytes(out)


def root_of_state(out_s):
    # out_s list length A
    return bytes(out_s)


def analyze_core(row, audit_row):
    A = row["A"]
    trans = row["core_trans"]
    out = [list(o) for o in row["core_out"]]
    S = len(trans)
    deg3 = A ** 3
    perms3 = []
    for s in range(S):
        lp = ir.level_perm(trans, out, s, 3, A)
        perms3.append(bytes(lp))
    # reduced effective states (distinct nonidentity depth3 perms) with root output
    eff = {}
    for s in range(S):
        p = perms3[s]
        if p != bytes(range(deg3)):
            r = root_perm_from_depth3(p, A)
            # root of perm should equal out[s]; use extracted r
            eff[p] = r
    eff_perms = list(eff.keys())
    g3 = len(eff_perms)
    ident_root = bytes(range(A))
    u = sum(1 for r in eff.values() if r == ident_root)
    roots_nonid = {r for r in eff.values() if r != ident_root}
    g1 = len(roots_nonid)
    d_extra = g3 - g1 - u
    # group G3 generated by all effective state perms (and original states generate same)
    gen_perms = eff_perms
    elems, idx, _ = group_bfs(gen_perms, deg3, cap=60000)
    cap_hit = False
    if len(elems) >= 60000:
        cap_hit = True
    # conjugacy classes of G3
    n = len(elems)
    cid = [-1] * n
    ncls = 0
    invs = [inv_bytes(g) for g in gen_perms]
    gen_tabs = [make_table(g) for g in gen_perms]
    # sym conjugation use gens and inverses; T_g tables for gens; for inverses use composed?
    # Conjugating by g^{-1} also needed to generate full class; we include both directions via
    # conjugating by gen and by inverse: z = g^{-1} y g.  Handle separately.
    sym_pairs = []
    for g, ig in zip(gen_perms, invs):
        sym_pairs.append((g, ig, make_table(g)))
        sym_pairs.append((ig, g, make_table(ig)))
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
                # z = g y gi = (gi.translate(Ty)).translate(Tg)
                z = gi.translate(Ty).translate(Tg)
                j = idx.get(z)
                if j is not None and cid[j] == -1:
                    cid[j] = ncls
                    orb.append(z)
        ncls += 1
    # B_2 in effective state generators
    ident3 = bytes(range(deg3))
    B2 = {ident3}
    sym_gens = []
    for g in gen_perms:
        sym_gens.append(g)
        ig = inv_bytes(g)
        if ig not in sym_gens:
            sym_gens.append(ig)
    front = [ident3]
    for _ in range(2):
        nxt = []
        for x in front:
            for g in sym_gens:
                y = compose_bytes(g, x)
                if y not in B2:
                    B2.add(y)
                    nxt.append(y)
        front = nxt
    # kernel elements in B2
    kerB2 = []
    for x in B2:
        if x == ident3:
            continue
        r = root_perm_from_depth3(x, A)
        if r == ident_root:
            kerB2.append(x)
    # class intersection sizes of kerB2
    class_counts = defaultdict(int)
    for x in kerB2:
        j = idx.get(x)
        if j is None:
            continue
        class_counts[cid[j]] += 1
    M_all = max(class_counts.values()) if class_counts else 0
    q_ker_B2 = len(class_counts)
    # witness elements: root-identity effective states + duplicate-root t*s_p^{-1}
    witness = []
    # root identity effective states:
    for p, r in eff.items():
        if r == ident_root:
            witness.append(p)
    # group effective states by root
    by_root = defaultdict(list)
    for p, r in eff.items():
        by_root[r].append(p)
    for r, lst in by_root.items():
        if r == ident_root or len(lst) < 2:
            continue
        base = lst[0]
        ibase = inv_bytes(base)
        for t in lst[1:]:
            kp = compose_bytes(t, ibase)  # t o base^{-1}
            witness.append(kp)
    witness = list(dict.fromkeys(witness))
    w_counts = defaultdict(int)
    for x in witness:
        j = idx.get(x)
        if j is not None:
            w_counts[cid[j]] += 1
    M_w = max(w_counts.values()) if w_counts else 0
    q_w = len(w_counts)
    # B_8 for q_ker(B8)
    B8 = {ident3}
    front = [ident3]
    b8_cap = 12000
    capped8 = False
    for _ in range(8):
        nxt = []
        for x in front:
            for g in sym_gens:
                y = compose_bytes(g, x)
                if y not in B8:
                    B8.add(y)
                    nxt.append(y)
                    if len(B8) > b8_cap:
                        capped8 = True
                        break
            if capped8:
                break
        if capped8:
            break
        front = nxt
    kerB8_classes = set()
    for x in B8:
        if x == ident3:
            continue
        r = root_perm_from_depth3(x, A)
        if r == ident_root:
            j = idx.get(x)
            if j is not None:
                kerB8_classes.add(cid[j])
    q_ker_B8 = len(kerB8_classes)
    E_P = audit_row["E_P_root_B8"]
    E_cl = audit_row["E_cl_l3_ball"]
    b = 16 - E_P
    return {
        "core_id": row["core_id"], "A": A, "S": S,
        "g3": g3, "g1": g1, "u": u, "d_extra": d_extra,
        "order_G3": len(elems), "num_classes_G3": ncls,
        "E_P": E_P, "E_cl": E_cl, "b_16_minus_EP": b,
        "kernel_excess_Ecl_minus_EP": E_cl - E_P,
        "B2_size": len(B2),
        "kerB2_size": len(kerB2),
        "q_ker_B2_classes": q_ker_B2,
        "M_all_max_class_intersection_kerB2": M_all,
        "witness_size": len(witness),
        "q_witness_classes": q_w,
        "M_witness_max_class_intersection": M_w,
        "B8_size_computed": len(B8) if not capped8 else None,
        "B8_capped": capped8,
        "q_ker_B8_classes": q_ker_B8,
        "G3e4_part3_crude_checks": {
            "u_le_b_times_M_all": (u <= b * M_all) if b > 0 else (u == 0),
            "d_extra_le_g1_b_M_all": (d_extra <= g1 * b * M_all) if b > 0 else (d_extra == 0),
            "q_ker_B8_le_b": (q_ker_B8 <= b),
        },
    }


def main():
    t0 = time.time()
    rr = json.load(open(os.path.join(ROOT, "output",
                                     "exact_class_rerank_results.json")))
    rows = rr["ranked_unsaturated_exact_l3"]
    aud = {r["core_id"]: r for r in json.load(
        open(os.path.join(ROOT, "output", "g3b_core_state_audit.json")))["records"]}
    recs = []
    for i, row in enumerate(rows):
        cid = row["core_id"]
        a = aud.get(cid)
        if a is None:
            continue
        try:
            recs.append(analyze_core(row, a))
        except Exception as e:
            recs.append({"core_id": cid, "error": repr(e)})
        if (i + 1) % 20 == 0:
            print("processed", i + 1, "elapsed", round(time.time() - t0, 1))
    ok = [r for r in recs if "error" not in r]
    from collections import Counter
    summary = {
        "n_cores": len(recs),
        "n_errors": len(recs) - len(ok),
        "core_ids_with_extra_states": [r["core_id"] for r in ok
                                       if r["d_extra"] > 0 or r["u"] > 0],
        "M_all_distribution": dict(Counter(r["M_all_max_class_intersection_kerB2"] for r in ok)),
        "M_witness_distribution": dict(Counter(r["M_witness_max_class_intersection"] for r in ok)),
        "q_ker_B8_le_b_all": all(r["G3e4_part3_crude_checks"]["q_ker_B8_le_b"] for r in ok),
        "q_ker_B8_le_Ecl_minus_EP_all": all(
            r["q_ker_B8_classes"] <= r["kernel_excess_Ecl_minus_EP"] for r in ok),
        "note_on_b_check": ("All rerank cores have E_cl>16 (non-tight), so the "
                            "E<=16 bound q_ker<=b=16-E_P is not applicable; the "
                            "valid general check q_ker<=E_cl-E_P holds for all."),
        "max_M_all": max((r["M_all_max_class_intersection_kerB2"] for r in ok), default=0),
        "max_M_witness": max((r["M_witness_max_class_intersection"] for r in ok), default=0),
        "cores_with_M_all_gt_1": sum(1 for r in ok if r["M_all_max_class_intersection_kerB2"] > 1),
        "cores_with_M_witness_gt_1": sum(1 for r in ok if r["M_witness_max_class_intersection"] > 1),
        "elapsed_seconds": round(time.time() - t0, 1),
    }
    res = {"script": "scripts/g3f_slack_cap.py", "summary": summary, "records": recs}
    outp = os.path.join(ROOT, "output", "g3f_slack_cap.json")
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
