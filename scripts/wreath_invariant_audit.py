#!/usr/bin/env python3
"""Wreath cycle-product conjugacy invariant audit.

For g in G_3 acting on A^3 leaves, root perm sigma on A and sections g_a in
the section subgroup P <= G_2.  A necessary condition for G_3-conjugacy is
the multiset of (cycle length, P-conjugacy class of cycle product of
sections).  Count distinct invariant values met by B_8; this is a rigorous
lower bound on E_cl(B_8). Audit the 120 ranked unsaturated exact-l3 cores.
"""
import collections, json, multiprocessing as mp, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from random_walk_class_audit import build_group
from section_recursion_audit import root_and_sections, subgroup_distances
OUT = os.path.join(ROOT, 'output')


def p_conj_classes(elems2, idx2, P_elems, P_gens):
    Pset = set(P_elems)
    par = {x: x for x in P_elems}
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: par[rb] = ra
    # conjugation x -> s x s^{-1}
    for s in P_gens:
        si = ir.inv_perm(s)
        for x in P_elems:
            c = ir.compose(ir.compose(s, elems2[x]), si)
            ci = idx2.get(c)
            if ci in par:
                union(x, ci)
    mp = {}; cid = {}
    for x in P_elems:
        r = find(x)
        if r not in mp: mp[r] = len(mp)
        cid[x] = mp[r]
    return cid, len(mp)


def worker(args):
    cid, A, tr, ou = args
    t0 = time.time()
    res3 = build_group(tr, ou, A, m=3, order_cap=60000)
    res2 = build_group(tr, ou, A, m=2, order_cap=60000)
    if res3 is None or res2 is None:
        return cid, {'status': 'ORDER_BOUND'}
    elems3, idx3, gen3 = res3
    elems2, idx2, gen2 = res2
    ident2 = tuple(range(A ** 2)); ident2_i = idx2[ident2]
    ident3 = tuple(range(A ** 3)); ident3_i = idx3[ident3]
    # section subgroup P at level2 and its generators
    state3 = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
    sec_perms = []
    for g in state3:
        for x in (g, ir.inv_perm(g)):
            root, secs = root_and_sections(x, A, 3)
            sec_perms.extend(secs)
    P_dist, P_gens_all = subgroup_distances(elems2, idx2, sec_perms, ident2_i)
    P_elems = list(P_dist.keys())
    Pset = set(P_elems)
    # use generator list returned (includes inverses) for conjugacy
    P_gens = []
    seen = set()
    for g in P_gens_all:
        if g not in seen:
            seen.add(g); P_gens.append(g)
    Pclass, nPcls = p_conj_classes(elems2, idx2, P_elems, P_gens)
    # ball B8
    sym = list(dict.fromkeys(state3 + [ir.inv_perm(p) for p in state3]))
    ball = {ident3_i}; fr = [ident3_i]
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems3[xi]
            for g in sym:
                yi = idx3[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
    invs = set()
    missing_sections = 0
    for ei in ball:
        p = elems3[ei]
        root, secs = root_and_sections(p, A, 3)
        # cycles of root permutation
        seen_a = set()
        inv_components = []
        for a0 in range(A):
            if a0 in seen_a:
                continue
            cyc = []
            a = a0
            while a not in seen_a:
                seen_a.add(a); cyc.append(a); a = root[a]
            # cycle product sections: secs[a0] then secs[a1] etc under compose order
            # g^l section at a0 = secs[a_{l-1}] o ... o secs[a0]
            prod = secs[cyc[0]]
            for a in cyc[1:]:
                prod = ir.compose(secs[a], prod)
            j = idx2.get(prod)
            if j is None or j not in Pset:
                missing_sections += 1
                continue
            inv_components.append((len(cyc), Pclass[j]))
        if missing_sections:
            continue
        invs.add(tuple(sorted(inv_components)))
    return cid, {
        'status': 'OK', 'order3': len(elems3), 'order2': len(elems2),
        'P_order': len(P_elems), 'P_classes': nPcls,
        'ball': len(ball), 'invariant_count': len(invs),
        'invariant_ge17': len(invs) >= 17,
        'missing_sections': missing_sections,
        'elapsed': round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    d = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
    ru = d['ranked_unsaturated_exact_l3']
    tasks = [(r['core_id'], r['A'], r['core_trans'], r['core_out'])
             for r in ru if r.get('core_trans') is not None]
    out = {}
    with mp.Pool(4) as pool:
        for i, (cid, res) in enumerate(pool.imap_unordered(worker, tasks, chunksize=1)):
            out[cid] = res
            if (i + 1) % 10 == 0:
                print('done', i + 1, '/', len(tasks), 'elapsed', round(time.time() - t0, 1), flush=True)
    # combine with stage1 flag/actual class count from source
    src = {r['core_id']: r for r in ru}
    rows = []
    for cid, r in out.items():
        s = src[cid]
        row = {'core_id': cid, 'A': s['A'], 'reduced_states': s['reduced_states'],
               'proxy_stage1': s.get('proxy_stage1'),
               'l3_classes_met_ball': s.get('l3_classes_met_ball'),
               'result': r}
        rows.append(row)
    ok = [x for x in rows if x['result'].get('status') == 'OK']
    fails17 = [x for x in ok if not x['result'].get('invariant_ge17')]
    s1 = [x for x in ok if x.get('proxy_stage1')]
    summary = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'n_targets': len(tasks), 'n_ok': len(ok),
        'invariant_ge17_all': sum(1 for x in ok if x['result'].get('invariant_ge17')),
        'invariant_ge17_stage1': sum(1 for x in s1 if x['result'].get('invariant_ge17')),
        'stage1_n': len(s1), 'fail_count': len(fails17),
        'min_invariant_count': min((x['result']['invariant_count'] for x in ok), default=None),
        'min_invariant_stage1': min((x['result']['invariant_count'] for x in s1), default=None),
        'fail_examples': fails17[:20],
        'records': rows,
    }
    json.dump(summary, open(os.path.join(OUT, 'wreath_invariant_audit.json'), 'w'), indent=1)
    print({k: v for k, v in summary.items() if k not in ('records', 'fail_examples')})
    for x in fails17[:15]:
        print('FAIL', x['core_id'], 'stage1', x['proxy_stage1'], x['result'])


if __name__ == '__main__':
    main()
