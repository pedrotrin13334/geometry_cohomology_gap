#!/usr/bin/env python3
"""G2f goal (2): extend q=11 extra-root linear/module analysis.

G2e scanned all 386 remaining admissible extra roots using short relators
(all length<=8 root relators on three state roots {H,M,S}) and tested only
four long relators: H^11, S^11, (S H^{-e})^2, S w^{-1}.  It found:
  - 72 roots with kappa(H^11)=0 identically on the short solution space E;
  - 38 roots with a P_11-module failure of some tested target relative to
    the P_11-module span of kappa(H^11).
Neither scan included the standard long P_11 relators on H,M:
  [M,M^{H^k}] (k=1..10) and the module product prod_i H^i M H^{-i}.

This script recomputes the exact short constraint space E for exactly those
110 roots (72 + 38) and:
  1. tests all standard long relators plus the four S-relators for:
       - root identity,
       - identical vanishing on E,
       - containment in the functional rowspace of kappa(H^11)|E;
  2. on two deterministic random solutions in E computes P_11-module
     dimensions of:
       - H11 alone,
       - standard long relators (H11 + comms + modprod),
       - all long relators (standard + S11 + offset_sq + min_word_rel),
     and checks which S-targets require directions beyond the standard
     long-relator module, and whether comms/modprod add directions beyond
     H11 alone.

Output: output/g2f_q11_long_relators.json
"""
import json
import os
import random
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import g2e_q11_extra_roots as g  # noqa: E402

Q = 11
A = 22


def tokens_comm(k):
    return ([(1, 1)] + [(0, 1)] * k + [(1, 1)] + [(0, -1)] * k +
            [(1, -1)] + [(0, 1)] * k + [(1, -1)] + [(0, -1)] * k)


def tokens_modprod():
    toks = []
    for i in range(Q):
        toks += [(0, 1)] * i + [(1, 1)] + [(0, -1)] * i
    return toks


def module_span_multi(vecs, r, m, ri, mi):
    basis = []
    pivs = []

    def add(v):
        w = [x % Q for x in v]
        for i, pc in enumerate(pivs):
            if w[pc] % Q:
                fac = w[pc]
                row = basis[i]
                w = [(w[j] - fac * row[j]) % Q for j in range(A)]
        for j in range(A):
            if w[j] % Q:
                ip = pow(w[j], -1, Q)
                w = [(x * ip) % Q for x in w]
                basis.append(w)
                pivs.append(j)
                return True
        return False

    queue = []
    for v in vecs:
        if add(v):
            queue.append([x % Q for x in v])
    while queue:
        v = queue.pop()
        for _g, gi in [(r, ri), (m, mi), (ri, r), (mi, m)]:
            w = [v[gi[a]] for a in range(A)]
            if add(w):
                queue.append(w)
    return basis, pivs


def analyze(data, rec, rng_seed):
    p = tuple(rec['p'])
    d = rec['d']
    off_t = None
    for pp, dd, oo in data['remaining']:
        if pp == p:
            off_t = (pp, dd, oo)
            break
    assert off_t is not None
    _, d, off = off_t
    r, m, ri, mi = data['r'], data['m'], data['ri'], data['mi']
    roots = [r, m, p]
    ops, rows, nwords, nrels = g.short_constraints(roots, max_len=4)
    ncols = 3 * A
    basis, pivs = g.rref_basis(rows, ncols)
    ns_list, _free = g.nullspace_basis(basis, pivs, ncols)
    dimE = len(ns_list)
    # test words
    tests = dict(g.build_test_words(data, p, d, off))
    for k in range(1, Q):
        tests['comm%d' % k] = tokens_comm(k)
    tests['modprod'] = tokens_modprod()
    std_names = ['H11'] + ['comm%d' % k for k in range(1, Q)] + ['modprod']
    s_names = [nm for nm in ('S11', 'offset_sq', 'min_word_rel')
               if nm in tests]
    mats = {}
    for nm, toks in tests.items():
        M, rt = ops.word_mat(toks)
        assert rt == data['ident'], (nm, rt == data['ident'])
        mats[nm] = M
    # restricted rows on E = nullspace columns
    restricted = {nm: g.restrict_rows(M, ns_list) for nm, M in mats.items()}
    zero_on_E = {nm: all(not any(row) for row in rrow)
                 for nm, rrow in restricted.items()}
    Rb = restricted['H11']
    bb, pb = g.rref_basis(Rb, dimE) if dimE else ([], [])
    rkH = len(bb)
    in_H11_rowspace = {
        nm: all(g.in_rowspace_basis(bb, pb, row)
                for row in restricted[nm])
        for nm in tests}
    # module trials
    rng = random.Random(rng_seed)
    trials = []
    for _ in range(2):
        coeffs = [rng.randrange(Q) for _ in range(dimE)]
        evec = [sum(coeffs[t] * ns_list[t][j] for t in range(dimE)) % Q
                for j in range(ncols)]

        def vec_for(nm):
            return [sum(mats[nm][a][j] * evec[j] for j in range(ncols)) % Q
                    for a in range(A)]

        vecs = {nm: vec_for(nm) for nm in tests}
        bH, _ = module_span_multi([vecs['H11']], r, m, ri, mi)
        std_list = [vecs[nm] for nm in std_names]
        bStd, pStd = module_span_multi(std_list, r, m, ri, mi)
        all_list = std_list + [vecs[nm] for nm in s_names]
        bAll, pAll = module_span_multi(all_list, r, m, ri, mi)
        extra_in_std = {
            nm: g.in_rowspace_basis(bStd, pStd, vecs[nm]) for nm in s_names}
        bH, pH = module_span_multi([vecs['H11']], r, m, ri, mi)
        std_in_H11 = {
            nm: g.in_rowspace_basis(bH, pH, vecs[nm]) for nm in std_names}
        trials.append({
            'dim_H11_module': len(bH),
            'dim_standard_module': len(bStd),
            'dim_all_module': len(bAll),
            'std_relators_in_H11_module': std_in_H11,
            'S_targets_in_standard_module': extra_in_std,
        })
    # summaries over trials
    all_zero_names = [nm for nm in tests if zero_on_E[nm]]
    any_std_extra_dim = any(
        t['dim_standard_module'] > t['dim_H11_module'] for t in trials)
    any_S_extra_dim = any(
        t['dim_all_module'] > t['dim_standard_module'] for t in trials)
    res = {
        'p': list(p),
        'd': d,
        'minlen': rec['minlen'],
        'offset_minlen': rec['offset_minlen'],
        'is_translation': rec.get('p_is_translation', d == 0),
        'constraint_rank': len(basis),
        'dim_solution_E': dimE,
        'H11_rank_on_E': rkH,
        'zero_on_E_names': all_zero_names,
        'all_tested_relators_zero_on_E':
            all(zero_on_E.values()),
        'new_standard_relators_nonzero_on_E':
            [nm for nm in std_names if not zero_on_E[nm]],
        'standard_relators_not_in_H11_rowspace':
            [nm for nm in std_names
             if not in_H11_rowspace[nm]],
        'module_trials': trials,
        'standard_module_strictly_larger_than_H11': any_std_extra_dim,
        'S_targets_add_module_directions': any_S_extra_dim,
        'any_S_target_outside_standard_module': any(
            not all(t['S_targets_in_standard_module'].values())
            for t in trials),
    }
    return res


def main():
    t0 = time.time()
    data = g.build_root_data()
    old = json.load(open(os.path.join(ROOT, 'output',
                                      'g2e_q11_extra_roots.json')))
    recs = old['linear_module_scan']['records']
    zero = [r for r in recs if r['H11_rank_on_E'] == 0]
    fail = [r for r in recs
            if any(v > 0 for v in r['module_fail_counts'].values())]
    zero_keys = {tuple(r['p']) for r in zero}
    fail_keys = {tuple(r['p']) for r in fail}
    assert len(zero_keys) == 72 and len(fail_keys) == 38
    target_recs = []
    for r in recs:
        key = tuple(r['p'])
        if key in zero_keys or key in fail_keys:
            target_recs.append(r)
    assert len(target_recs) == 110
    out = {'meta': {
        'script': 'scripts/g2f_q11_long_relators.py',
        'date': '2026-12-17',
        'scope': 'q=11 72 vanishing + 38 module-failure roots extended scan',
        'no_shared_docs_modified': True,
    }}
    results = []
    for i, rec in enumerate(target_recs):
        res = analyze(data, rec, 300 + i)
        res['group'] = ('vanishing' if tuple(rec['p']) in zero_keys
                        else 'module_failure')
        results.append(res)
        if (i + 1) % 20 == 0:
            print('scanned', i + 1, '/', len(target_recs),
                  'elapsed', round(time.time() - t0, 1), flush=True)
    out['records'] = results
    for grp in ('vanishing', 'module_failure'):
        sub = [r for r in results if r['group'] == grp]
        out['summary_' + grp] = {
            'count': len(sub),
            'all_tested_relators_zero_on_E': sum(
                1 for r in sub if r['all_tested_relators_zero_on_E']),
            'some_standard_relator_nonzero_on_E': sum(
                1 for r in sub if r['new_standard_relators_nonzero_on_E']),
            'standard_relator_not_in_H11_rowspace_count': sum(
                1 for r in sub if r['standard_relators_not_in_H11_rowspace']),
            'standard_module_larger_than_H11_count': sum(
                1 for r in sub
                if r['standard_module_strictly_larger_than_H11']),
            'S_targets_add_directions_count': sum(
                1 for r in sub if r['S_targets_add_module_directions']),
            'S_target_outside_standard_module_count': sum(
                1 for r in sub
                if r['any_S_target_outside_standard_module']),
            'zero_on_E_names_counter': dict(Counter(
                nm for r in sub for nm in r['zero_on_E_names'])),
        }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2f_q11_long_relators.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))
    for grp in ('vanishing', 'module_failure'):
        print(grp, out['summary_' + grp])


if __name__ == '__main__':
    main()
