#!/usr/bin/env python3
"""Uniform-ball Shannon class-entropy audit on the 120 ranked unsaturated
exact-l3 cores. Tests whether H(class(X)) >= log17 for X uniform on B_8."""
import collections, json, math, multiprocessing as mp, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from random_walk_class_audit import build_group, class_ids
OUT = os.path.join(ROOT, 'output')


def worker(args):
    core_id, A, tr, ou, reduced = args
    t0 = time.time()
    res = build_group(tr, ou, A, m=3, order_cap=60000)
    if res is None:
        return core_id, {'status': 'ORDER_BOUND'}
    elems, idx, gen_set = res
    cid, nclasses = class_ids(elems, idx, gen_set)
    order = len(elems)
    ident = tuple(range(A ** 3)); ii = idx[ident]
    # ball B8 using symmetric state generators
    statep = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
    sym = list(dict.fromkeys(statep + [ir.inv_perm(p) for p in statep]))
    ball = {ii}; fr = [ii]
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems[xi]
            for g in sym:
                yi = idx[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
    counts = collections.Counter(int(cid[ei]) for ei in ball)
    N = len(ball)
    H = -sum((a / N) * math.log(a / N) for a in counts.values())
    E = len(counts)
    return core_id, {
        'status': 'OK', 'order': order, 'classes_total': nclasses,
        'ball': N, 'E_cl': E, 'H_class': H,
        'H_ge_log17': H >= math.log(17),
        'h_exact': math.log(E) / 8, 'h_H_per_R': H / 8,
        'elapsed': round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    d = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
    ru = d['ranked_unsaturated_exact_l3']
    tasks = [(r['core_id'], r['A'], r['core_trans'], r['core_out'], r['reduced_states'])
             for r in ru if r.get('core_trans') is not None]
    out = {}
    with mp.Pool(4) as pool:
        for i, (cid, res) in enumerate(pool.imap_unordered(worker, tasks, chunksize=1)):
            out[cid] = res
            if (i + 1) % 10 == 0:
                print('done', i + 1, '/', len(tasks), 'elapsed', round(time.time() - t0, 1), flush=True)
    ok = [(cid, r) for cid, r in out.items() if r.get('status') == 'OK']
    fails = [(cid, r) for cid, r in ok if not r.get('H_ge_log17')]
    summary = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'n_targets': len(tasks), 'n_ok': len(ok),
        'H_ge_log17_count': sum(1 for cid, r in ok if r.get('H_ge_log17')),
        'H_fail_count': len(fails),
        'min_H_class': min((r['H_class'] for cid, r in ok), default=None),
        'min_h_H_per_R': min((r['h_H_per_R'] for cid, r in ok), default=None),
        'fail_ids': [cid for cid, r in fails],
        'fails': [{'core_id': cid, **r} for cid, r in fails],
        'records': [{'core_id': cid, **r} for cid, r in ok],
    }
    json.dump(summary, open(os.path.join(OUT, 'shannon_class_entropy_rerank_audit.json'), 'w'), indent=1)
    print({k: v for k, v in summary.items() if k not in ('records', 'fails')})
    for cid, r in fails[:20]:
        print('FAIL', cid, r)


if __name__ == '__main__':
    main()
