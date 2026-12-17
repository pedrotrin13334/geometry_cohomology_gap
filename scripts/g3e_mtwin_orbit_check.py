#!/usr/bin/env python3
"""G3e checks: level-m twin compression and P-independent orbit counting.

(A) Exhaustive level-2 m-twin compression test.
    Alphabet A=4, P=C2=<tau>, tau=(0 1)(2 3), orbits O={0,1}, O'={2,3},
    phi:0->2, 1->3.  States 0 (identity root), 1 and 2 both with root tau.
    A table (trans[1], trans[2], entries in {0,1,2}) satisfies the level-2
    m-twin column condition iff root_out(trans[s][0])=root_out(trans[s][2])
    and root_out(trans[s][1])=root_out(trans[s][3]) for s=1,2.
    For each of the 25*25=625 such tables, compute the exact order of G_2
    on A^2 both before and after deleting O' (alphabet A'={0,1}); verify
    every pair of orders matches.  Count tables that are m-twin but not
    raw-twin (raw columns differ), demonstrating genuinely new level-m
    deletions.
(B) Orbit-count sanity: for small groups P (S3, V4, C2^3), enumerate
    transitive actions of degree s up to P-equivariant isomorphism via
    homomorphisms P->S_s up to S_s-conjugacy, verify tau_s(P) <= (s!)^g
    for generator number g, and record the G3e-5 capacity
    Lambda_s(g) = (s!)^g * ((g+1)^g)^s.
"""
import itertools, json, math, os, sys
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


def perm_cycle(cycles, n):
    p = list(range(n))
    for cyc in cycles:
        for i in range(len(cyc)):
            p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def group_order(gens, n, cap=50000):
    if not gens:
        return 1
    ident = tuple(range(n))
    gens = list(dict.fromkeys(gens))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
                    if len(seen) > cap:
                        return None
        frontier = nxt
    return len(seen)


def root_out_class(perm):
    # only distinguish identity vs nonidentity for the C2 test
    return tuple(perm) != tuple(range(len(perm)))


def part_A():
    A = 4
    id4 = (0, 1, 2, 3)
    tau4 = (1, 0, 3, 2)
    out_full = [id4, tau4, tau4]
    # states 0..2; transitions per state; state 0 identity-only
    trans0 = [0, 0, 0, 0]

    # Build all pairs of section vectors for states 1,2 satisfying
    # root equality on paired letters (0,2) and (1,3).
    # Values 0 (id root), 1/2 (tau root).
    root_is_id = [True, False, False]

    def allowed_pairs():
        # for one state: choose (x0,x2) with same root class, (x1,x3) same
        pairs = []
        choices_02 = [(a, b) for a in range(3) for b in range(3)
                      if root_is_id[a] == root_is_id[b]]
        choices_13 = [(a, b) for a in range(3) for b in range(3)
                      if root_is_id[a] == root_is_id[b]]
        for (x0, x2) in choices_02:
            for (x1, x3) in choices_13:
                pairs.append([x0, x1, x2, x3])
        return pairs

    state_patterns = allowed_pairs()  # 25
    n_tables = 0
    matched = 0
    raw_twin_count = 0
    mtwin_not_raw = 0
    order_hist_full = defaultdict(int)
    mismatch_examples = []
    nonraw_example = None
    for p1 in state_patterns:
        for p2 in state_patterns:
            n_tables += 1
            trans = [trans0, p1, p2]
            # full G_2 on A=4
            perms_full = [ir.level_perm(trans, [list(o) for o in out_full],
                                        s, 2, A) for s in range(3)]
            ord_full = group_order(perms_full, A * A, cap=50000)
            # deleted alphabet A'={0,1}: restrict root perms and transitions
            out_del = [(0, 1), (1, 0), (1, 0)]
            trans_del = [[t[0], t[1]] for t in trans]
            perms_del = [ir.level_perm(trans_del,
                                       [list(o) for o in out_del],
                                       s, 2, 2) for s in range(3)]
            ord_del = group_order(perms_del, 2 * 2, cap=50000)
            if ord_full == ord_del:
                matched += 1
            else:
                if len(mismatch_examples) < 5:
                    mismatch_examples.append({
                        "trans": trans, "full": ord_full, "del": ord_del})
            order_hist_full[str(ord_full)] += 1
            # raw twin condition: literal columns equal on (0,2),(1,3)
            raw_twin = all(trans[s][0] == trans[s][2] and
                           trans[s][1] == trans[s][3] for s in range(3))
            if raw_twin:
                raw_twin_count += 1
            else:
                mtwin_not_raw += 1
                if nonraw_example is None:
                    nonraw_example = {
                        "trans": trans, "full_order": ord_full,
                        "deleted_order": ord_del,
                        "raw_twin": False,
                        "level2_twin": True,
                        "note": "Rows 1 and 2 have same root tau; columns at 0 vs 2 (and 1 vs 3) have equal root classes but use different raw state names 1 vs 2."
                    }
    return {
        "alphabet": 4,
        "P": "C2",
        "state_roots": "id, tau, tau",
        "n_tables": n_tables,
        "n_level2_twin": n_tables,
        "n_matched_orders": matched,
        "all_orders_match": matched == n_tables,
        "n_raw_twin": raw_twin_count,
        "n_level2_twin_not_raw_twin": mtwin_not_raw,
        "order_histogram_full_G2": dict(order_hist_full),
        "mismatch_examples": mismatch_examples,
        "nonraw_level2_twin_example": nonraw_example,
    }


def perm_list(n):
    return list(itertools.permutations(range(n)))


def gen_subgroup(gens, n):
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
    gs = list(dict.fromkeys(gens))
    while frontier:
        nxt = []
        for g in frontier:
            for s in gs:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    return seen


def is_transitive(gens, n):
    if n == 0:
        return False
    orb = {0}
    changed = True
    while changed:
        changed = False
        for x in list(orb):
            for g in gens:
                y = g[x]
                if y not in orb:
                    orb.add(y)
                    changed = True
    return len(orb) == n


def sane_relations(name, hlist, s):
    if name == "S3":
        # a^2=1, b^3=1, (ab)^2=1
        a, b = hlist
        if a != a:
            return False
        if compose(a, a) != tuple(range(s)):
            return False
        if compose(compose(b, b), b) != tuple(range(s)):
            return False
        ab = compose(a, b)
        if compose(ab, ab) != tuple(range(s)):
            return False
        return True
    if name == "V4":
        a, b = hlist
        idp = tuple(range(s))
        if compose(a, a) != idp or compose(b, b) != idp:
            return False
        ab = compose(a, b)
        return compose(ab, ab) == idp
    if name == "C2^3":
        idp = tuple(range(s))
        for h in hlist:
            if compose(h, h) != idp:
                return False
        for i in range(len(hlist)):
            for j in range(i + 1, len(hlist)):
                if compose(hlist[i], hlist[j]) != compose(hlist[j], hlist[i]):
                    return False
        return True
    return True


def canonical_tuple_under_conj(hlist, n):
    all_perms = perm_list(n)
    invs = {q: inv_perm(q) for q in all_perms}
    best = None
    for q in all_perms:
        qinv = invs[q]
        conj = tuple(compose(compose(q, h), qinv) for h in hlist)
        if best is None or conj < best:
            best = conj
    return best


def count_transitive_actions(name, s, g):
    perms = perm_list(s)
    keys = set()
    n_hom = 0
    for hlist in itertools.product(perms, repeat=g):
        if not sane_relations(name, hlist, s):
            continue
        n_hom += 1
        if not is_transitive(hlist, s):
            continue
        keys.add(canonical_tuple_under_conj(hlist, s))
    return {"n_homomorphisms": n_hom, "n_transitive_types": len(keys)}


def part_B():
    tests = [
        ("S3", 2), ("V4", 2), ("C2^3", 3),
    ]
    rows = []
    for name, g in tests:
        for s in [2, 3]:
            if name == "C2^3" and s == 3:
                # 6^3=216 tuples still fine
                pass
            res = count_transitive_actions(name, s, g)
            bound = math.factorial(s) ** g
            cols = (g + 1) ** g
            lam = bound * (cols ** s)
            rows.append({
                "group": name, "generator_number_g": g, "degree_s": s,
                "n_homomorphisms": res["n_homomorphisms"],
                "tau_s_types": res["n_transitive_types"],
                "bound_s_fact_pow_g": bound,
                "bound_holds": res["n_transitive_types"] <= bound,
                "column_capacity_g_plus_1_pow_g": cols,
                "Lambda_s_g": lam,
            })
    # C2^d degree-2 actions formula sanity
    c2d = []
    for d in range(1, 6):
        c2d.append({
            "d": d, "g": d, "tau_2_expected_2^d_minus_1": 2 ** d - 1,
            "bound_2_fact_pow_d": 2 ** d,
            "bound_holds": 2 ** d - 1 <= 2 ** d,
        })
    return {"transitive_action_counts": rows,
            "C2_d_degree2_family": c2d}


def part_C():
    """Audit G3c-1 short-word-redundancy when the conjugator uses the state."""
    # S3 on 3 letters: s=(0 1), t=(1 2)
    idp = (0, 1, 2)
    s = (1, 0, 2)
    t = (0, 2, 1)

    def conj(w, x):
        return compose(compose(w, x), inv_perm(w))

    # words of length <=3 over {s,t} (and inverses, same order 2 here)
    alphabet = [("s", s), ("t", t)]
    found = []
    for L in [1, 2, 3]:
        for word in itertools.product(alphabet, repeat=L):
            w = idp
            for _, g in word:
                w = compose(w, g)
            for target_name, target in [("s", s), ("t", t)]:
                other = t if target_name == "s" else s
                if conj(w, target) == other:
                    found.append({
                        "word": "".join(x[0] for x in word),
                        "length": L,
                        "contains_other_state": any(x[0] != target_name for x in word),
                        "conjugates": f"{target_name} -> {'t' if target_name == 's' else 's'}",
                    })
    # conjugator avoiding the target t: only powers of s are available
    avoiding_ts = []
    for w in [idp, s]:
        if conj(w, s) == t:
            avoiding_ts.append(w)
    # similarly, conjugator avoiding s for t -> s: only powers of t
    avoiding_st = []
    for w in [idp, t]:
        if conj(w, t) == s:
            avoiding_st.append(w)
    # check t not in <s>
    t_in_s_subgroup = t in {idp, s}
    # relation corresponding to w = s t s: w s w^{-1} = t
    w_sts = compose(compose(s, t), s)
    relation_holds = conj(w_sts, s) == t
    return {
        "group": "S3",
        "generators_s_t": {"s": list(s), "t": list(t)},
        "words_len_le_3_conjugating_s_t": found[:8],
        "n_found": len(found),
        "avoiding_target_t_conjugator_s_to_t_exists": len(avoiding_ts) > 0,
        "avoiding_target_s_conjugator_t_to_s_exists": len(avoiding_st) > 0,
        "t_in_subgroup_generated_by_s": t_in_s_subgroup,
        "w_s_t_s": list(w_sts),
        "relation_w_s_w_inv_eq_t_holds": relation_holds,
        "audit_conclusion": (
            "t = (s t s) s (s t s)^{-1}: a length-3 conjugator containing t itself "
            "shows G3c-1's 'short word-redundancy' conclusion is not valid without an "
            "avoiding-conjugator (or minimal-generating-set) hypothesis; t is not in "
            "<s>, and no conjugator avoiding t exists. G3d-5's avoiding formulation is the valid one."
        ),
    }


def main():
    out = {
        "A_level2_mtwin_compression": part_A(),
        "B_orbit_count_bound": part_B(),
        "C_self_conjugator_audit_S3": part_C(),
    }
    path = os.path.join(ROOT, "output", "g3e_mtwin_orbit_check.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    a = out["A_level2_mtwin_compression"]
    print(json.dumps({
        "A": {k: a[k] for k in ["n_tables", "n_matched_orders",
                                "all_orders_match", "n_raw_twin",
                                "n_level2_twin_not_raw_twin",
                                "order_histogram_full_G2",
                                "nonraw_level2_twin_example"]},
        "B_rows": out["B_orbit_count_bound"]["transitive_action_counts"],
    }, indent=1))


if __name__ == "__main__":
    main()
