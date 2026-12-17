#!/usr/bin/env python3
"""G2h gate (1)/(4): q=11 2-kernel structure and exact-class implications.

Light exact linear algebra on the q=11 extra-root short solution spaces:
  - Sample 12 of the 72 kappa(H^11)=0 roots (two per rotation value d).
    For each compute E (all reduced words length<=4 on 3 states) and its
    projection to the (e_H,e_M) block (44 variables).
  - Verify all sampled zero roots share the same 21-dimensional HM
    projection B_HM; the projection E -> B_HM is an isomorphism
    (dimE=21, projdim=21, kernel0), so e_S is uniquely determined as a
    linear function of (e_H,e_M). This explains why adding a second
    zero root did not enlarge dimE in G2g two-extra-root probes.
  - Sample fail roots: dimE 24/25, rank_HM 23, so e_S contributes 1-2
    independent directions.
  - Record conditional visibility reduction for 2-kernel elements and
    tight Lemma 27 exact-class implications (minlen distribution).

Output: output/g2h_q11_structure.json
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import g2e_q11_extra_roots as g  # noqa: E402


def subspace_eq(b1, p1, b2, p2):
    return (all(g.in_rowspace_basis(b2, p2, row) for row in b1) and
            all(g.in_rowspace_basis(b1, p1, row) for row in b2))


def analyze_root(data, rec):
    p = tuple(rec['p'])
    roots = [data['r'], data['m'], p]
    ops, rows, nw, nrels = g.short_constraints(roots, max_len=4)
    ncols = 3 * g.A
    basis, pivs = g.rref_basis(rows, ncols)
    ns, _free = g.nullspace_basis(basis, pivs, ncols)
    dimE = len(ns)
    Hrows = [[v[j] for j in range(2 * g.A)] for v in ns]
    hb, hp = g.rref_basis(Hrows, 2 * g.A)
    # projection kernel: nullspace vectors with zero HM block
    kerHM = [v for v in ns if all(v[j] % g.Q == 0 for j in range(2 * g.A))]
    return {
        'd': rec['d'],
        'minlen': rec['minlen'],
        'dimE': dimE,
        'HM_projection_dim': len(hb),
        'projection_kernel_dim': len(kerHM),
        'eS_determined_by_HM': len(hb) == dimE,
        '_basis': (hb, hp),
    }


def main():
    t0 = time.time()
    data = g.build_root_data()
    old = json.load(open(os.path.join(ROOT, 'output',
                                      'g2e_q11_extra_roots.json')))
    recs = old['linear_module_scan']['records']
    zero = [r for r in recs if r['H11_rank_on_E'] == 0]
    fail = [r for r in recs
            if any(v > 0 for v in r['module_fail_counts'].values())]
    assert len(zero) == 72 and len(fail) == 38
    out = {'meta': {
        'script': 'scripts/g2h_q11_structure.py',
        'date': '2026-12-17',
        'scope': 'q11 2-kernel, shared HM solution space, exact-class implications',
        'no_shared_docs_modified': True,
    }}
    # choose two zero roots per rotation d
    by_d = {}
    for r in zero:
        by_d.setdefault(r['d'], []).append(r)
    sample = []
    for d in sorted(by_d):
        sample.extend(by_d[d][:2])
    zero_records = []
    ref = None
    all_same = True
    for rec in sample:
        res = analyze_root(data, rec)
        b = res.pop('_basis')
        if ref is None:
            ref = b
        same = subspace_eq(b[0], b[1], ref[0], ref[1])
        res['same_HM_subspace_as_reference'] = same
        if not same:
            all_same = False
        zero_records.append(res)
    out['zero_root_HM_projection'] = {
        'roots_sampled': len(zero_records),
        'rotation_d_values_covered': sorted(by_d.keys()),
        'all_same_21dim_HM_subspace': all_same,
        'all_eS_determined_by_HM': all(
            r['eS_determined_by_HM'] for r in zero_records),
        'dimE_set': sorted({r['dimE'] for r in zero_records}),
        'HM_projection_dim_set': sorted(
            {r['HM_projection_dim'] for r in zero_records}),
        'records': zero_records,
        'interpretation': (
            'All sampled zero roots project isomorphically onto the same '
            '21-dim subspace B_HM of the 44-dim (e_H,e_M) space; e_S is '
            'uniquely determined by (e_H,e_M). This explains why a second '
            'zero root did not increase dimE in G2g probes. Whether the '
            'same B_HM holds for all 72 roots is COMPUTATIONAL here and '
            'remains GOAL for a symbolic proof.'),
    }
    fail_records = []
    for rec in fail[:4]:
        res = analyze_root(data, rec)
        res.pop('_basis')
        fail_records.append(res)
    out['fail_root_structure'] = {
        'roots_sampled': len(fail_records),
        'records': fail_records,
        'interpretation': (
            'Fail roots have dimE 24/25 and HM projection rank23, so the '
            'extra-state block e_S contributes 1-2 independent rotation '
            'directions beyond the 21-dim zero-root HM subspace.'),
    }
    # exact class counts from G2e
    rem = data['remaining']
    from collections import Counter
    minlen_dist = dict(sorted(Counter(data['dist'][p]
                                      for p, d, o in rem).items()))
    out['two_kernel_and_exact_class_status'] = {
        'remaining_386_minlen_distribution': minlen_dist,
        'conditional_2kernel_visibility_reduction': (
            'If a nontrivial 2-kernel element H^11 or S^11 of a '
            'rotation-root state is visible in an abelian quotient chi, '
            'then ord(chi(H)) or ord(chi(S)) is 22>=17 and the 17-power '
            'tariff clears E_cl(B8)>=17. Only derived-invisible 2-kernel '
            'elements remain.'),
        'conditional_exact_class_implications': [
            'Under tight E_cl=16, Lemma 27: any two B8 elements with '
            'P11-conjugate roots are G2-conjugate, hence same order and '
            'level-2 cycle type.',
            'Each effective extra state S is G2-conjugate to a standard '
            'word lift w of its root p in B8; minlen(p)<=7 forces S=w, '
            'minlen(p)>=8 forces only conjugacy (same order/cycle type).',
            'H^11 split H^6 H^{-5}: in the pure-rotation section model '
            'the rotation cycle sums are 6*E_b and -5*E_b = 6*E_b mod11, '
            'so the Corollary 27.1 cycle-type test is automatically '
            'satisfied there; V-components are not controlled by this '
            'calculation.',
        ],
        'five_two_extra_root_probes_g2g': {
            'count': 5, 'all_dimE': 21,
            'all_tested_long_relators_zero_on_E': True,
            'source': 'output/g2g_q11_twokernel_extras.json',
        },
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2h_q11_structure.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))
    print('zero sampled', len(zero_records), 'same HM', all_same,
          'all eS det', out['zero_root_HM_projection'][
              'all_eS_determined_by_HM'])


if __name__ == '__main__':
    main()
