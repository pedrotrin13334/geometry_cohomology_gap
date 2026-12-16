#!/usr/bin/env python3
"""Abelianization ball audit on the 120 ranked unsaturated exact-l3 cores.

By Lemma 1 (quotient monotonicity) applied to G -> G_ab:
  E_cl^G(B_8) >= |image(B_8) in G/G'|,
because abelian quotient classes are singletons. Count how many cores are
already certified >=17 by the abelianization quotient.
"""
import collections, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from random_walk_class_audit import build_group
OUT = os.path.join(ROOT, 'output')


def subgroup_closure(elems, idx, gen_indices, cap=60000):
    gen_perms = [elems[g] for g in gen_indices]
    gens = []
    seen_g = set()
    for g in gen_perms:
        for x in (g, ir.inv_perm(g)):
            if x not in seen_g:
                seen_g.add(x); gens.append(x)
    if not gens:
        return {0}
    ident = tuple(range(len(elems[0])))
    ii = idx[ident]
    seen = {ii}; fr = [ii]
    while fr:
        nxt = []
        for xi in fr:
            x = elems[xi]
            for s in gens:
                yi = idx[ir.compose(s, x)]
                if yi not in seen:
                    seen.add(yi); nxt.append(yi)
                    if len(seen) > cap:
                        return seen
        fr = nxt
    return seen


def ab_stats(trans, out, A):
    res = build_group(trans, out, A, m=3, order_cap=60000)
    if res is None:
        return {'status': 'ORDER_BOUND'}
    elems, idx, genset = res
    order = len(elems)
    ident = tuple(range(A ** 3)); ident_i = idx[ident]
    state_perms = [ir.level_perm(trans, out, s, 3, A) for s in range(len(trans))]
    sym_gens = []
    seen_g = set()
    for p in state_perms:
        for x in (p, ir.inv_perm(p)):
            if x not in seen_g:
                seen_g.add(x); sym_gens.append(x)
    # commutator seeds of generator pairs
    comm_idx = set()
    for a in state_perms:
        ai = ir.inv_perm(a)
        for b in state_perms:
            bi = ir.inv_perm(b)
            c = ir.compose(ir.compose(ir.compose(a, b), ai), bi)
            comm_idx.add(idx[c])
    # normal closure of commutator seeds
    dyn = set(comm_idx)
    gens_idx = [idx[g] for g in sym_gens]
    inv_gens = [ir.inv_perm(g) for g in sym_gens]
    while True:
        Nset = subgroup_closure(elems, idx, list(dyn), cap=order)
        if len(Nset) >= order:
            break
        new = set()
        for g in gens_idx:
            gp = elems[g]
            gip = elems[idx[ir.inv_perm(gp)]]
            for c in list(dyn):
                cp = elems[c]
                conj = ir.compose(ir.compose(gp, cp), gip)
                cj = idx[conj]
                if cj not in Nset:
                    new.add(cj)
        if not new:
            break
        dyn |= new
        if len(dyn) > 200:
            # safety: fallback direct closure from all known conjugates
            pass
    N_elems = list(Nset)
    # coset partition of full group by N
    coset_of = [-1] * order
    ncos = 0
    for ei in range(order):
        if coset_of[ei] != -1:
            continue
        rep = elems[ei]
        for ni in N_elems:
            y = idx[ir.compose(elems[ni], rep)]
            if coset_of[y] == -1:
                coset_of[y] = ncos
        ncos += 1
    # ball B8
    ball = {ident_i}; fr = [ident_i]
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems[xi]
            for g in sym_gens:
                yi = idx[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
    ab_image = len({coset_of[ei] for ei in ball})
    return {'status': 'OK', 'order': order, 'derived_order': len(Nset),
            'abelianization_order': ncos, 'ball': len(ball),
            'abelian_ball_image': ab_image,
            'certifies_17': ab_image >= 17}


def main():
    t0 = time.time()
    d = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
    ru = d['ranked_unsaturated_exact_l3']
    rows = []
    for i, r in enumerate(ru):
        tr = r.get('core_trans'); ou = r.get('core_out'); A = r['A']
        if tr is None or ou is None:
            res = {'status': 'NO_TABLE'}
        else:
            res = ab_stats(tr, ou, A)
        row = {'core_id': r['core_id'], 'A': A, 'reduced_states': r['reduced_states'],
               'l3_order': r.get('l3_order'), 'l3_ball': r.get('l3_ball'),
               'l3_classes_met_ball': r.get('l3_classes_met_ball'), 'result': res}
        rows.append(row)
        if (i + 1) % 10 == 0:
            print('done', i + 1, '/', len(ru), 'elapsed', round(time.time() - t0, 1), flush=True)
    ok = [r for r in rows if r['result'].get('status') == 'OK']
    summary = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'n_targets': len(ru), 'n_ok': len(ok),
        'certifies_17_count': sum(1 for r in ok if r['result']['certifies_17']),
        'fails_lt17_count': sum(1 for r in ok if not r['result']['certifies_17']),
        'min_ab_image': min((r['result']['abelian_ball_image'] for r in ok), default=None),
        'max_ab_image': max((r['result']['abelian_ball_image'] for r in ok), default=None),
        'records': rows,
    }
    json.dump(summary, open(os.path.join(OUT, 'abelianization_ball_audit.json'), 'w'), indent=1)
    print({k: v for k, v in summary.items() if k != 'records'})
    fails = [r for r in ok if not r['result']['certifies_17']]
    print('FAIL count', len(fails))
    for r in fails[:30]:
        print('FAIL', r['core_id'], 'red', r['reduced_states'], 'order', r['result']['order'], 'ab_ord', r['result']['abelianization_order'], 'ab_img', r['result']['abelian_ball_image'], 'E_cl', r['l3_classes_met_ball'])


if __name__ == '__main__':
    main()
