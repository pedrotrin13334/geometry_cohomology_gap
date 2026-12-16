#!/usr/bin/env python3
"""Exhaustive census extension: A=4, S=2 canonical Mealy cores."""
import argparse, collections, itertools, json, multiprocessing as mp, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import post_run_filter as prf
import exhaustive_small_core_census as esc
from smart_large_sa_search import worker_init, atomic_json
OUT = os.path.join(ROOT, 'output')
DATA = os.path.join(ROOT, 'data')


def enumerate_A4S2():
    A, S = 4, 2
    outs = list(itertools.permutations(range(A)))
    trans_rows = list(itertools.product(range(S), repeat=A))
    cores = {}
    raw = 0
    for out_rows in itertools.product(outs, repeat=S):
        ou = [list(r) for r in out_rows]
        for tr_rows in itertools.product(trans_rows, repeat=S):
            tr = [list(r) for r in tr_rows]
            raw += 1
            key, rs, nk = prf.canonical_mealy(tr, ou, A)
            if key not in cores:
                cores[key] = {'A': A, 'S': len(tr), 'trans': tr, 'out': ou, 'raw_count': 0}
            cores[key]['raw_count'] += 1
    recs = []
    for i, (key, r) in enumerate(sorted(cores.items(), key=lambda kv: str(kv[0]))):
        r['cid'] = 'A4S2_%04d' % i
        recs.append(r)
    return recs, raw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--out', default='exhaustive_A4S2_census.json')
    args = ap.parse_args()
    t0 = time.time()
    cores, raw = enumerate_A4S2()
    print('raw', raw, 'cores', len(cores), 'enum_elapsed', round(time.time() - t0, 1), flush=True)
    tasks = [(c['cid'], c['A'], c['S'], c['trans'], c['out']) for c in cores]
    if args.limit:
        tasks = tasks[:args.limit]
    recs = []
    ctx = mp.get_context('spawn')
    with ctx.Pool(args.workers, initializer=worker_init) as pool:
        for i, res in enumerate(pool.imap_unordered(esc.analyze_task, tasks, chunksize=1)):
            recs.append(res)
            if (i + 1) % 100 == 0:
                print('analyzed', i + 1, '/', len(tasks), 'elapsed', round(time.time() - t0, 1), flush=True)
    recs.sort(key=lambda r: r['cid'])
    summary = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'script': 'scripts/exhaustive_A4S2_census.py',
        'elapsed_seconds': round(time.time() - t0, 2),
        'raw_tables': raw,
        'canonical_cores_total': len(cores),
        'analyzed': len(recs),
        'counts': {
            'stage1_pass': sum(1 for r in recs if r['stage1']),
            'stage2_pass': sum(1 for r in recs if r['stage2']),
            'stage1_2_pass': sum(1 for r in recs if r['stage1'] and r['stage2']),
            'stage3_pass': sum(1 for r in recs if r['stage3']),
            'exact_l3_OK': sum(1 for r in recs if r['exact_l3'].get('status') == 'OK'),
            'exact_l3_ORDER_BOUND': sum(1 for r in recs if r['exact_l3'].get('status') == 'ORDER_BOUND'),
            'exact_gate_pass': sum(1 for r in recs if r['exact_gate_pass']),
            'full_sieve_pass': sum(1 for r in recs if r['full_sieve_pass']),
        },
        'stage1_records': [{k: v for k, v in r.items() if k not in ('trans', 'out')}
                           for r in recs if r['stage1']][:30],
        'records': [{k: v for k, v in r.items() if k not in ('trans', 'out')} for r in recs],
    }
    atomic_json(os.path.join(OUT, args.out), summary)
    print({k: v for k, v in summary.items() if k not in ('records', 'stage1_records')})


if __name__ == '__main__':
    main()
