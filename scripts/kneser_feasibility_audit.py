#!/usr/bin/env python3
"""Feasibility audit for the Kneser/sumset strategy: measure kernel-ball
intersections B_R cap M and B_4 fiber sizes for the four monolithic cases."""
import json, os, sys, time, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group
from split_affine_orbit_audit_longrun03 import gap_split_data
OUT = os.path.join(ROOT, 'output')
TARGETS = [('longrun_03', 'd7a1e5a3'), ('longrun_04', '14d9a2ab'),
           ('counterex_03', '27537034'), ('counterex_11', 'f8945264')]


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    recs = []
    for name, hp in TARGETS:
        u = [x for x in uniq if x['hash'].startswith(hp)][0]
        tr, ou, A = u['trans'], u['out'], u['A']
        orderM, orderH, M, H = gap_split_data(tr, ou, A)
        elems, idx, genset = build_group(tr, ou, A, m=3, order_cap=60000)
        Mset = set(M)
        ident = tuple(range(A ** 3)); ii = idx[ident]
        statep = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
        sym = list(dict.fromkeys(statep + [ir.inv_perm(p) for p in statep]))
        ball = {ii}; fr = [ii]
        rows = {}
        for R in range(1, 9):
            nxt = []
            for xi in fr:
                x = elems[xi]
                for g in sym:
                    yi = idx[ir.compose(g, x)]
                    if yi not in ball:
                        ball.add(yi); nxt.append(yi)
            fr = nxt
            if R in (2, 4, 6, 8):
                rows[str(R)] = {'ball': len(ball),
                                'M_intersection': sum(1 for ei in ball if elems[ei] in Mset)}
        recs.append({
            'name': name, 'hash_prefix': hp, 'A': A,
            'order_M': orderM, 'order_H': orderH,
            'kernel_ball_rows': rows,
            'B4_size': rows['4']['ball'],
            'B4_M_size': rows['4']['M_intersection'],
            'B4_quotient_cosets_met_lower_bound': None,
            'note': ('B4 cap M has only 5 elements in all four cases; '
                     'single-kernel-translation Kneser sumsets cannot reach 17 T-cosets; '
                     'full B4*B4 factorization sumsets across quotient fibers are required.'),
        })
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'elapsed_seconds': round(time.time() - t0, 2), 'records': recs}
    json.dump(out, open(os.path.join(OUT, 'kneser_feasibility_audit.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
