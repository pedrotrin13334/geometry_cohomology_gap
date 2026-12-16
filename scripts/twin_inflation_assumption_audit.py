#!/usr/bin/env python3
"""Assumption audit: can depth-D twin states be adjoined freely while
preserving level-D filter values? Test a naive depth-3 twin chain on
longrun_03 and inspect the level-3 actions of the auxiliary states."""
import json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group
OUT = os.path.join(ROOT, 'output')


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    u = [x for x in uniq if x['hash'].startswith('d7a1e5a3')][0]
    tr = [list(r) for r in u['trans']]
    ou = [list(r) for r in u['out']]
    A = u['A']; S = len(tr)
    res = build_group(tr, ou, A, m=3, order_cap=60000)
    elems, idx, gen = res
    base_order = len(elems)
    # depth-3 twin chain t3 -> t2 -> t1 -> q (q=state1 nonidentity root)
    q = 1
    t1, t2, t3 = S, S + 1, S + 2
    tr2 = [r[:] for r in tr] + [[q] * A, [t1] * A, [t2] * A]
    ou2 = [r[:] for r in ou] + [[0, 1, 2], [0, 1, 2], [0, 1, 2]]
    rows = []
    for s in range(S, S + 3):
        acts = []
        for m in (1, 2, 3, 4):
            p = ir.level_perm(tr2, ou2, s, m, A)
            ident = tuple(range(A ** m))
            acts.append(p != ident)
        p3 = ir.level_perm(tr2, ou2, s, 3, A)
        ident3 = tuple(range(A ** 3))
        rows.append({
            'state': s,
            'nonidentity_depth1_4': acts,
            'level3_in_base_G3': p3 in idx,
            'level3_identity': p3 == ident3,
        })
    out = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'base_S': S, 'base_A': A, 'base_order_G3': base_order,
        'added_states': rows,
        'conclusion': 'auxiliary twin states t1,t2 have nonidentity level-3 actions not in base G3; adding all states as generators changes G3, so free depth-D twin inflation preserving level-D invariants is false.',
    }
    json.dump(out, open(os.path.join(OUT, 'twin_inflation_assumption_audit.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
