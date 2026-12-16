#!/usr/bin/env python3
"""Probe random higher-state Mealy tables with effective level-3 generator
count g3>=5, screening levels 1..3 and ball proxy, to test the g3 threshold."""
import itertools, json, os, sys, time, collections
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import automata_c
import long_candidate_run as lcr
import independent_revalidate_round3 as ir
from post_run_filter import minimize_mealy
OUT = os.path.join(ROOT, 'output')


def g3_count(trans, out, A):
    ident = tuple(range(A ** 3))
    ps = set()
    for s in range(len(trans)):
        p = ir.level_perm(trans, out, s, 3, A)
        if p != ident:
            ps.add(p)
    return len(ps)


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261216)
    tables_by_key = collections.defaultdict(list)
    # random 3-group biased and unrestricted outputs
    for A, S in ((2, 5), (2, 6), (3, 5), (3, 6)):
        perms = list(itertools.permutations(range(A)))
        if A == 3:
            cyc = [(1, 2, 0), (2, 0, 1)]
            output_choices = [[tuple(range(A))] + cyc, perms]
        else:
            output_choices = [perms]
        for mode, choices in enumerate(output_choices):
            for _ in range(1000):
                tr = [[int(rng.integers(0, S)) for _ in range(A)] for _ in range(S)]
                ou = [list(choices[int(rng.integers(0, len(choices)))]) for _ in range(S)]
                tables_by_key[(A, S, mode)].append({'S': S, 'A': A, 'trans': tr, 'out': ou})
    screened = []
    for (A, S, mode), items in tables_by_key.items():
        tabs = [(x['trans'], x['out']) for x in items]
        per = [[] for _ in items]
        for n in (1, 2, 3):
            res = automata_c.evaluate_level_batch(A, S, tabs, n, 12000, 50000, threads=1)
            for j, (order, classes, status) in enumerate(res):
                per[j].append({'n': n, 'order': order, 'classes': classes, 'status': status})
        for j, t in enumerate(items):
            rows = sorted(per[j], key=lambda x: x['n'])
            if rows[-1]['status'] != 0:
                continue
            # g3 and minimal states
            g3 = g3_count(t['trans'], t['out'], A)
            if g3 < 5:
                continue
            _, _, ms = minimize_mealy(t['trans'], t['out'], A)
            if ms.get('nontrivial_states', 0) < 5:
                continue
            f = dict(lcr.features(rows))
            screened.append({'A': A, 'S': S, 'mode': mode, 'trans': t['trans'], 'out': t['out'],
                             'rows': rows, 'features': f, 'minimization': ms, 'g3': g3})
    print('tables generated', sum(len(v) for v in tables_by_key.values()),
          'screened g3>=5,k1>=5', len(screened), 'elapsed', round(time.time() - t0, 1), flush=True)
    # prioritize by stage-like alpha_class / high order? evaluate ball on up to 250
    def key(r):
        f = r['features']
        return f.get('promising_score', 0.0)
    screened.sort(key=key, reverse=True)
    subset = screened[:500]
    ball_res = []
    for idx, r in enumerate(subset):
        A = r['A']; S = r['S']
        m = 4 if A == 3 else 3
        try:
            b = lcr.ball_census_np(r['trans'], r['out'], A, m, 8, 8000)
        except Exception as e:
            b = {'status': 'ERROR', 'note': str(e)}
        b = b or {}
        ok = b.get('status') == 'OK'
        ht = b.get('h_type', 9.0); margin = b.get('margin', 9.0)
        beta = b.get('beta', 0.0); ratio = b.get('ball_last_ratio') or 0.0
        s1 = ok and beta > 0.6 and ratio > 1.5 and not b.get('ball_capped')
        s2 = ok and not b.get('ball_capped') and ht <= 0.35 and margin <= 0.05
        rec = {k: v for k, v in r.items() if k not in ('trans', 'out')}
        rec['ball'] = b
        rec['stage1'] = bool(s1); rec['stage2'] = bool(s2)
        ball_res.append(rec)
        if (idx + 1) % 50 == 0:
            print('ball', idx + 1, '/', len(subset), 'elapsed', round(time.time() - t0, 1), flush=True)
    s1 = [r for r in ball_res if r['stage1']]
    out = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'screened_g3_ge5_k1_ge5': len(screened),
        'ball_evaluated': len(ball_res),
        'stage1_count': len(s1),
        'stage2_count': sum(1 for r in ball_res if r['stage2']),
        'stage1_by_g3': dict(collections.Counter(r['g3'] for r in s1)),
        'stage1_records': s1[:30],
        'records': ball_res,
    }
    json.dump(out, open(os.path.join(OUT, 'g3_high_state_probe.json'), 'w'), indent=1)
    print({k: v for k, v in out.items() if k not in ('stage1_records', 'records')})
    for r in s1[:20]:
        print('S1', r['A'], r['S'], 'g3', r['g3'], 'k1', r['minimization'].get('nontrivial_states'),
              'ball', r['ball'].get('ball'), 'beta', round(r['ball'].get('beta', 0), 3),
              'htype', round(r['ball'].get('h_type', 0), 3), 'ratio', r['ball'].get('ball_last_ratio'))


if __name__ == '__main__':
    main()
