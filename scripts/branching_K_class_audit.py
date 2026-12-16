#!/usr/bin/env python3
"""Compute K-conjugacy classes, ball realization and Fink-style multiset
counts for the branching subgroup K found in the monolithic four."""
import collections, itertools, json, math, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group, class_ids
from section_recursion_audit import root_and_sections, subgroup_distances
OUT = os.path.join(ROOT, 'output')


def bfs_distances(elems, idx, gen_perms, ident_i):
    gens = []
    seen = set()
    for g in gen_perms:
        for x in (g, ir.inv_perm(g)):
            if x not in seen:
                seen.add(x); gens.append(x)
    dist = {ident_i: 0}
    fr = [ident_i]; d = 0
    while fr:
        d += 1; nxt = []
        for xi in fr:
            x = elems[xi]
            for s in gens:
                yi = idx[ir.compose(s, x)]
                if yi not in dist:
                    dist[yi] = d; nxt.append(yi)
        fr = nxt
    return dist


def conj_partition(elements, set_idx, elems, idx):
    par = {x: x for x in elements}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: par[rb] = ra
    invs = {g: ir.inv_perm(elems[g]) for g in elements}
    for g in elements:
        eg = elems[g]
        for x in elements:
            c = ir.compose(ir.compose(eg, elems[x]), invs[g])
            # conjugate of element of subgroup by in-subgroup element stays in set
            ci = idx[c]
            if ci in par:
                union(x, ci)
    roots = {}
    out = {}
    for x in elements:
        r = find(x)
        if r not in roots: roots[r] = len(roots)
        out[x] = roots[r]
    return out, len(roots)


def analyze(name, trans, out, A):
    t0 = time.time()
    res3 = build_group(trans, out, A, m=3, order_cap=60000)
    res2 = build_group(trans, out, A, m=2, order_cap=60000)
    elems3, idx3, gen3_set = res3
    elems2, idx2, gen2_set = res2
    order3, order2 = len(elems3), len(elems2)
    ident2 = tuple(range(A ** 2)); ident2_i = idx2[ident2]
    ident3 = tuple(range(A ** 3)); ident3_i = idx3[ident3]
    S = len(trans)
    state3 = [ir.level_perm(trans, out, s, 3, A) for s in range(S)]
    state2 = [ir.level_perm(trans, out, s, 2, A) for s in range(S)]
    # Section subgroup P at level2
    sec_perms = []
    for g in state3:
        for x in (g, ir.inv_perm(g)):
            root, secs = root_and_sections(x, A, 3)
            sec_perms.extend(secs)
    P_elems, P_gens_perms = subgroup_distances(elems2, idx2, sec_perms, ident2_i)
    P_elems = list(P_elems.keys())
    P_set = set(P_elems)
    P_order = len(P_elems)
    # Stabilizer image tuples
    H_tuples = set()
    for p in elems3:
        root, secs = root_and_sections(p, A, 3)
        if any(root[a] != a for a in range(A)):
            continue
        ids = tuple(idx2.get(sp, -1) for sp in secs)
        if -1 in ids or not all(j in P_set for j in ids):
            continue
        H_tuples.add(ids)
    # Find hom chi:P->C2 with all H tuples sum0. P is small; enumerate via
    # generator assignment as in branching_subgroup_audit by brute force over
    # pairs? Simpler: construct all index-2 homs by testing all maps from
    # P to 0/1 that are homs on P elements (2^P_order impossible if 24 -> 16M;
    # use generator assignment).
    # get minimal generators P by BFS closure order helper
    P_gen_perms = []
    seen_g = set()
    for g in P_gens_perms:
        gi = idx2[g]
        if gi in P_set and gi not in seen_g:
            seen_g.add(gi); P_gen_perms.append(g)
    def closure_order(perms):
        seen = {ident2_i}; fr = [ident2_i]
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
    reduced = []
    for g in P_gen_perms:
        if closure_order(reduced) < P_order:
            reduced.append(g)
    final_gens = list(reduced)
    changed = True
    while changed and len(final_gens) > 1:
        changed = False
        for i in range(len(final_gens)):
            trial = final_gens[:i] + final_gens[i + 1:]
            if trial and closure_order(trial) == P_order:
                final_gens = trial
                changed = True
                break
    if not final_gens:
        final_gens = reduced[:1]
    k = len(final_gens)

    def build_chi(assign):
        par = {ident2_i: 0}; fr = [ident2_i]
        pairs = []
        for g, bit in zip(final_gens, assign):
            pairs.append((g, bit)); pairs.append((ir.inv_perm(g), bit))
        while fr:
            nxt = []
            for xi in fr:
                x = elems2[xi]; px = par[xi]
                for s, bit in pairs:
                    yi = idx2[ir.compose(s, x)]
                    if yi not in P_set: continue
                    val = px ^ bit
                    if yi in par:
                        if par[yi] != val: return None
                    else:
                        par[yi] = val; nxt.append(yi)
            fr = nxt
        if len(par) != P_order: return None
        for a in P_elems:
            for b in P_elems:
                c = idx2[ir.compose(elems2[a], elems2[b])]
                if c not in par or par[c] != (par[a] ^ par[b]):
                    return None
        return par
    chi = None
    for mask in range(1 << k):
        assign = [(mask >> i) & 1 for i in range(k)]
        c = build_chi(assign)
        if c is not None and all(sum(c[j] for j in tup) % 2 == 0 for tup in H_tuples):
            # nontrivial if some parity1
            if any(v == 1 for v in c.values()):
                chi = c; break
    if chi is None:
        return {'status': 'NO_K', 'name': name}
    K_elems = sorted([a for a, v in chi.items() if v == 0])
    K_set = set(K_elems)
    K_order = len(K_elems)
    # verify K^A subset H
    K_power_ok = all(t in H_tuples for t in itertools.product(K_elems, repeat=A))
    # conjugacy classes in K, P, G2
    kclass, nk = conj_partition(K_elems, K_set, elems2, idx2)
    pclass, np = conj_partition(P_elems, P_set, elems2, idx2)
    gclass, ng = class_ids(elems2, idx2, gen2_set)
    # distance in G2 and ball class counts by radius
    dist2 = bfs_distances(elems2, idx2, state2, ident2_i)
    # Ball in G2
    ball2 = {ident2_i}; fr = [ident2_i]; crows = []
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems2[xi]
            for g in gen2_set:
                yi = idx2[ir.compose(g, x)]
                if yi not in ball2:
                    ball2.add(yi); nxt.append(yi)
        fr = nxt
        Kin = [x for x in K_elems if x in ball2]
        crows.append({
            'R': R, 'ball_size': len(ball2),
            'K_elements_in_ball': len(Kin),
            'K_conj_classes_met': len({kclass.get(x) for x in Kin if x in kclass}),
            'P_conj_classes_met': len({pclass.get(x) for x in Kin if x in pclass}),
            'G2_classes_met': len({int(gclass[x]) for x in Kin}),
        })
    # distance in G3
    dist3 = bfs_distances(elems3, idx3, state3, ident3_i)
    g3class, ng3 = class_ids(elems3, idx3, gen3_set)
    # For every element in level3 stabilizer with sections in K, record tuple distance.
    tuple_dist = {}
    tuple_elem = {}
    for p in elems3:
        root, secs = root_and_sections(p, A, 3)
        if any(root[a] != a for a in range(A)):
            continue
        ids = tuple(idx2.get(sp, -1) for sp in secs)
        if -1 in ids or not all(j in K_set for j in ids):
            continue
        pi = idx3[p]
        d = dist3.get(pi)
        if d is not None:
            tuple_dist[ids] = d
            tuple_elem[ids] = pi
    # ensure all K^A tuples covered
    kmissing = len([t for t in itertools.product(K_elems, repeat=A) if t not in tuple_dist])
    ds = list(tuple_dist.values())
    dist_hist = collections.Counter(ds)
    inB8 = [t for t, d in tuple_dist.items() if d <= 8]
    # class multisets for tuples realized in B8 under K/P/G2 conjugacy
    def ms(tup, cmap):
        return tuple(sorted(cmap[x] for x in tup))
    kms = {ms(t, kclass) for t in inB8}
    pms = {ms(t, pclass) for t in inB8}
    gms = {ms(t, gclass) for t in inB8}
    # also all K^A tuples class-multiset counts
    all_kms = {ms(t, kclass) for t in tuple_dist}
    # Actual G-classes of K-section elements realized inside B_8
    gclasses_B8 = {int(g3class[tuple_elem[t]]) for t in inB8}
    gclasses_all_K = {int(g3class[tuple_elem[t]]) for t in tuple_dist}
    # possible upper number of multisets from nk classes
    poss_k = math.comb(nk + A - 1, A)
    return {
        'actual_G3_classes_of_K_tuples_in_B8': len(gclasses_B8),
        'actual_G3_classes_of_all_K_tuples': len(gclasses_all_K),
        'num_G3_classes_total': int(ng3),
        'status': 'OK', 'name': name, 'A': A,
        'order2': order2, 'order3': order3,
        'P_order': P_order, 'K_order': K_order,
        'K_min_gens_P': k,
        'K_power_A_contained': K_power_ok,
        'num_K_conj_classes': nk,
        'num_P_conj_classes_total': np,
        'num_G2_classes_total': int(ng),
        'K_class_sizes': dict(collections.Counter(kclass.values())),
        'K_element_distances_G2': dict(collections.Counter(dist2.get(x) for x in K_elems)),
        'level2_ball_rows': crows,
        'K_tuple_distance_hist_G3': dict(sorted(dist_hist.items())),
        'max_K_tuple_distance_G3': max(ds) if ds else None,
        'K_tuples_in_B8_count': len(inB8),
        'K_tuples_total': K_order ** A,
        'K_tuples_missing_distance': kmissing,
        'distinct_K_class_multisets_in_B8': len(kms),
        'distinct_P_class_multisets_in_B8': len(pms),
        'distinct_G2_class_multisets_in_B8': len(gms),
        'distinct_K_class_multisets_all_K_tuples': len(all_kms),
        'possible_K_multisets_from_nk': poss_k,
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
        print(nm, {k: v for k, v in r.items() if k not in ('level2_ball_rows',)}, flush=True)
        recs.append(r)
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'records': recs}
    json.dump(out, open(os.path.join(OUT, 'branching_K_class_audit.json'), 'w'), indent=1)
    print('wrote branching_K_class_audit.json')


if __name__ == '__main__':
    main()
