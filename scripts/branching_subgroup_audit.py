#!/usr/bin/env python3
"""Search for a branching subgroup K <= P with K^A <= Im(psi_stab)
for the monolithic atlas examples."""
import collections, json, math, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group
from section_recursion_audit import root_and_sections, subgroup_distances
OUT = os.path.join(ROOT, 'output')


def subgroup_elements(elems, idx, gen_perms, ident_i):
    gens = []
    seen = set()
    for g in gen_perms:
        for x in (g, ir.inv_perm(g)):
            if x not in seen:
                seen.add(x); gens.append(x)
    seen_i = {ident_i}
    frontier = [ident_i]
    order_elems = [ident_i]
    while frontier:
        nxt = []
        for xi in frontier:
            x = elems[xi]
            for s in gens:
                yi = idx[ir.compose(s, x)]
                if yi not in seen_i:
                    seen_i.add(yi); nxt.append(yi); order_elems.append(yi)
        frontier = nxt
    return order_elems, gens


def analyze(name, trans, out, A):
    t0 = time.time()
    res3 = build_group(trans, out, A, m=3, order_cap=60000)
    res2 = build_group(trans, out, A, m=2, order_cap=60000)
    if res3 is None or res2 is None:
        return {'status': 'ORDER_BOUND', 'name': name}
    elems3, idx3, gen3_set = res3
    elems2, idx2, gen2_set = res2
    order3, order2 = len(elems3), len(elems2)
    ident2 = tuple(range(A ** 2)); ident2_i = idx2[ident2]
    S = len(trans)
    # sections of level-3 state generators (and inverses)
    gen3_perms = [ir.level_perm(trans, out, s, 3, A) for s in range(S)]
    sec_perms = []
    for g in gen3_perms:
        for x in (g, ir.inv_perm(g)):
            root, secs = root_and_sections(x, A, 3)
            sec_perms.extend(secs)
    P_elems, P_gens_perms = subgroup_elements(elems2, idx2, sec_perms, ident2_i)
    P_set = set(P_elems)
    P_order = len(P_elems)
    # Image of level-3 stabilizer of first-level vertices as tuples in G2
    H_tuples = set()
    for p in elems3:
        root, secs = root_and_sections(p, A, 3)
        if any(root[a] != a for a in range(A)):
            continue
        ids = tuple(idx2.get(sp, -1) for sp in secs)
        if -1 in ids:
            continue
        if all(j in P_set for j in ids):
            H_tuples.add(ids)
    H_order = len(H_tuples)
    P_power_A = P_order ** A
    # reindex P elements to 0..P_order-1
    pid = {gi: i for i, gi in enumerate(P_elems)}
    P_elems_idx = list(range(P_order))
    # minimal generating set of P within P indices
    # start from P_gens mapped into group elements; just greedily collect a small list
    P_gen_perms = []
    seen_p = set()
    for g in P_gens_perms:
        gi = idx2[g]
        if gi in P_set and gi not in seen_p:
            seen_p.add(gi); P_gen_perms.append(g)
    # reduce generating set greedily by subgroup order
    def closure_order(perms):
        # BFS in P using perm composition and mapping back to P element indices via elems2
        start = ident2_i
        seen = {start}
        fr = [start]
        gens = []
        for g in perms:
            for x in (g, ir.inv_perm(g)):
                if x not in gens: gens.append(x)
        while fr:
            nxt = []
            for xi in fr:
                x = elems2[xi]
                for s in gens:
                    yi = idx2[ir.compose(s, x)]
                    if yi in P_set and yi not in seen:
                        seen.add(yi); nxt.append(yi)
            fr = nxt
        return len(seen)
    P_gen_perms = list(dict.fromkeys(P_gen_perms))
    reduced = []
    for g in P_gen_perms:
        if closure_order(reduced) < P_order:
            reduced.append(g)
    # remove redundant
    final_gens = []
    for i in range(len(reduced)):
        trial = reduced[:i] + reduced[i + 1:]
        if closure_order(trial) < P_order:
            final_gens.append(reduced[i])
    if not final_gens:
        final_gens = reduced[:1]
    if closure_order(final_gens) < P_order and P_order > 1:
        final_gens = reduced
    k = len(final_gens)
    # Find homomorphisms chi: P -> C2 by enumerating assignments on generators
    # and checking consistency on P elements/multiplications.
    # Build word parity map by BFS in P.
    def build_chi(assign):
        # returns dict perm-index -> parity or None if inconsistent
        start = ident2_i
        par = {start: 0}
        fr = [start]
        # expanded generator list with parities
        pairs = []
        for g, bit in zip(final_gens, assign):
            pairs.append((g, bit))
            pairs.append((ir.inv_perm(g), bit))
        while fr:
            nxt = []
            for xi in fr:
                x = elems2[xi]; px = par[xi]
                for s, bit in pairs:
                    yi = idx2[ir.compose(s, x)]
                    if yi not in P_set:
                        continue
                    val = px ^ bit
                    if yi in par:
                        if par[yi] != val:
                            return None
                    else:
                        par[yi] = val; nxt.append(yi)
            fr = nxt
        if len(par) != P_order:
            return None
        # full check homomorphism on P
        for a in P_elems:
            for b in P_elems:
                c = idx2[ir.compose(elems2[a], elems2[b])]
                if c not in par:
                    return None
                if par[c] != (par[a] ^ par[b]):
                    return None
        return par
    chiral = []
    if P_order > 1 and k <= 20:
        for mask in range(1 << k):
            assign = [(mask >> i) & 1 for i in range(k)]
            chi = build_chi(assign)
            if chi is not None:
                chiral.append((assign, chi))
    # Among nontrivial chiral, find those such that all H tuples have sum chi=0.
    good = []
    for assign, chi in chiral:
        if all(sum(chi[j] for j in tup) % 2 == 0 for tup in H_tuples):
            K_elems = [a for a, v in chi.items() if v == 0]
            # verify K^A subset H_tuples
            K_order = len(K_elems)
            ok = True
            if K_order ** A <= 200000:
                # iterate product
                import itertools
                for tup in itertools.product(K_elems, repeat=A):
                    if tup not in H_tuples:
                        ok = False; break
            else:
                ok = None
            good.append({'assign': assign, 'K_order': K_order,
                         'K_full_product_contained': ok,
                         'K_index_in_P': P_order // K_order if K_order else None})
    # also check full P^A containment
    full = (H_order == P_power_A)
    return {
        'status': 'OK', 'name': name, 'A': A,
        'order2': order2, 'order3': order3,
        'P_order': P_order, 'P_min_gens': k,
        'H_image_order': H_order, 'P_power_A': P_power_A,
        'independence_ratio': P_power_A / H_order,
        'full_direct_product': full,
        'num_homs_to_C2': len(chiral),
        'good_K_candidates': good,
        'elapsed_seconds': round(time.time() - t0, 2),
    }


def main():
    names = ['longrun_03_d7a1e5a3', 'longrun_04_14d9a2ab',
             'counterex_03_27537034', 'counterex_11_f8945264']
    entries, uniq = collect_tables()
    byname = {u['name']: u for u in uniq}
    recs = []
    for nm in names:
        u = byname.get(nm)
        if not u:
            print('missing', nm); continue
        print('START', nm, flush=True)
        r = analyze(nm, u['trans'], u['out'], u['A'])
        print(r, flush=True)
        recs.append(r)
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'records': recs}
    json.dump(out, open(os.path.join(OUT, 'branching_subgroup_audit.json'), 'w'), indent=1)
    print('wrote branching_subgroup_audit.json')


if __name__ == '__main__':
    main()
