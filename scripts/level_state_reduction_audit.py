#!/usr/bin/env python3
"""Lemma 14 audit: level-m distinct nontrivial generator actions g_m.

For a Mealy automaton, duplicate or identity level-m generator permutations
can be removed without changing G_m, the ball B_R at level m, cycle types,
or conjugacy classes met. Compute g_m for m=1,2,3 on the 26 atlas + 44
census survivors and compare with S / reduced_states.
"""
import collections, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from exhaustive_small_core_census import enumerate_canonical
OUT = os.path.join(ROOT, 'output')


def g_values(trans, out, A):
    S = len(trans)
    rows = {}
    for m in (1, 2, 3):
        ident = tuple(range(A ** m))
        perms = set()
        for s in range(S):
            p = ir.level_perm(trans, out, s, m, A)
            if p != ident:
                perms.add(p)
        rows[m] = len(perms)
    return rows


def main():
    t0 = time.time()
    ba = json.load(open(os.path.join(OUT, 'ball_intersection_audit.json')))
    uns = [r for r in ba['records'] if r['stage1'] and r['saturation'] < 0.5]
    entries, uniq = collect_tables()
    byhash = {u['hash']: u for u in uniq}
    recs = []
    for r in uns:
        u = byhash[r['hash']]
        gv = g_values(u['trans'], u['out'], u['A'])
        recs.append({'kind': 'atlas26', 'name': r['name'], 'A': u['A'], 'S': u['S'],
                     'g1': gv[1], 'g2': gv[2], 'g3': gv[3]})
    cen = json.load(open(os.path.join(OUT, 'exhaustive_small_core_census.json')))
    want = [r for r in cen['records'] if r['stage1'] and r['exact_l3'].get('status') == 'OK'
            and r['exact_l3'].get('saturation_ball_over_order', 1) < 0.5]
    cores, raw = enumerate_canonical()
    bycid = {c['cid']: c for c in cores}
    for r in want:
        c = bycid[r['cid']]
        gv = g_values(c['trans'], c['out'], c['A'])
        recs.append({'kind': 'census44', 'name': r['cid'], 'A': c['A'], 'S': c['S'],
                     'g1': gv[1], 'g2': gv[2], 'g3': gv[3]})
    summary = {}
    for kind in ('atlas26', 'census44'):
        arr = [x for x in recs if x['kind'] == kind]
        summary[kind] = {
            'n': len(arr),
            'g1_dist': dict(collections.Counter(x['g1'] for x in arr)),
            'g2_dist': dict(collections.Counter(x['g2'] for x in arr)),
            'g3_dist': dict(collections.Counter(x['g3'] for x in arr)),
            'max_g3': max(x['g3'] for x in arr),
            'g3_ge5': sum(1 for x in arr if x['g3'] >= 5),
            'g3_less_than_S': sum(1 for x in arr if x['g3'] < x['S']),
        }
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'elapsed_seconds': round(time.time() - t0, 2),
           'summary': summary, 'records': recs}
    json.dump(out, open(os.path.join(OUT, 'level_state_reduction_audit.json'), 'w'), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == '__main__':
    main()
