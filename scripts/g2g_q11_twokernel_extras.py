#!/usr/bin/env python3
"""G2g gate (2): q=11 delayed 2-kernel, multiple extra states, exact class
implications.

Builds on G2f outputs:
  - 72 single-extra-root candidates with all tested long relators zero on
    their short solution space E; hence J_2 <= ker(kappa) elementary
    abelian 2-group in the triple subgroup.
  - 38 module-failure roots with H^11 module equal to standard module.

New light computations:
  1. Four two-extra-root probes among the 72 vanishing roots: exact short
     constraints for all reduced words length<=4 on 4 states {H,M,S,T}
     (88 rotation variables), checking dimension and whether H^11,
     comm1..comm10, modprod, S-rel and T-rel vanish identically on E.
  2. Exact-class implications under tightness E_cl(B8)=16 (q11):
       - Lemma 27 fiber conjugacy: any two B8 elements with P11-conjugate
         roots are G2-conjugate;
       - every effective extra state S with root p is conjugate to any
         standard word lift w of p in B8 (distinct root injection);
       - minlen(p)<=7 forces S=w (word-redundant); minlen(p)>=8 only
         forces conjugacy/same order/cycle type.
  3. 2-kernel visibility reduction: if a nontrivial 2-kernel element is a
     power H^11 or S^11 of a rotation-root state and is visible in an
     abelian quotient chi, then ord(chi(H)) or ord(chi(S)) is 22>=17 and
     the 17-power tariff clears E_cl>=17. Thus only derived-invisible
     2-kernel elements remain possible in the tight window.

Output: output/g2g_q11_twokernel_extras.json
"""
import json
import os
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import g2e_q11_extra_roots as g  # noqa: E402

Q = 11


def tokens_comm(k):
    return ([(1, 1)] + [(0, 1)] * k + [(1, 1)] + [(0, -1)] * k +
            [(1, -1)] + [(0, 1)] * k + [(1, -1)] + [(0, -1)] * k)


def tokens_modprod():
    toks = []
    for i in range(Q):
        toks += [(0, 1)] * i + [(1, 1)] + [(0, -1)] * i
    return toks


def pair_probe(data, rec1, rec2, seed_block=2):
    p1 = tuple(rec1['p'])
    p2 = tuple(rec2['p'])
    roots = [data['r'], data['m'], p1, p2]
    ops, rows, nwords, nrels = g.short_constraints(roots, max_len=4)
    ncols = 4 * g.A
    basis, pivs = g.rref_basis(rows, ncols)
    ns, _free = g.nullspace_basis(basis, pivs, ncols)
    dimE = len(ns)
    tests = {
        'H11': [(0, 1)] * 11,
        'modprod': tokens_modprod(),
    }
    for k in range(1, Q):
        tests[f'comm{k}'] = tokens_comm(k)
    mp = {0: (0, 1), 1: (0, -1), 2: (1, 1), 3: (1, -1)}
    invmap = {(0, 1): (0, -1), (0, -1): (0, 1),
              (1, 1): (1, -1), (1, -1): (1, 1)}
    for rec, blk, nm in ((rec1, 2, 'S_rel'), (rec2, 3, 'T_rel')):
        p = tuple(rec['p'])
        w = data['words'](p)
        toksw = [mp[t] for t in w]
        invw = [invmap[t] for t in reversed(toksw)]
        tests[nm] = [(blk, 1)] + invw
    zero_on_E = {}
    root_ok = {}
    for nm, toks in tests.items():
        M, rt = ops.word_mat(toks)
        root_ok[nm] = (rt == data['ident'])
        if not root_ok[nm]:
            zero_on_E[nm] = False
            continue
        R = g.restrict_rows(M, ns)
        zero_on_E[nm] = all(not any(row) for row in R)
    return {
        'p1_d': rec1.get('d'),
        'p2_d': rec2.get('d'),
        'minlen1': rec1.get('minlen'),
        'minlen2': rec2.get('minlen'),
        'n_words_len4': nwords,
        'n_ref_relations': nrels,
        'constraint_rank': len(basis),
        'dim_solution_E': dimE,
        'all_roots_identity': all(root_ok.values()),
        'all_tested_relators_zero_on_E': all(zero_on_E.values()),
        'nonzero_on_E_names': [k for k, v in zero_on_E.items() if not v],
    }


def main():
    t0 = time.time()
    data = g.build_root_data()
    g2f = json.load(open(os.path.join(ROOT, 'output',
                                      'g2f_q11_long_relators.json')))
    old = json.load(open(os.path.join(ROOT, 'output',
                                      'g2e_q11_extra_roots.json')))
    recs = old['linear_module_scan']['records']
    zero = [r for r in recs if r['H11_rank_on_E'] == 0]
    fail = [r for r in recs
            if any(v > 0 for v in r['module_fail_counts'].values())]
    assert len(zero) == 72 and len(fail) == 38
    out = {'meta': {
        'script': 'scripts/g2g_q11_twokernel_extras.py',
        'date': '2026-12-17',
        'scope': 'q11 delayed 2-kernel, multiple extra states, exact class implications',
        'no_shared_docs_modified': True,
    }}
    # 1. Two-extra-root probes
    pairs = [(zero[0], zero[1]), (zero[2], zero[3]),
             (zero[4], zero[5]), (zero[6], zero[7]),
             (zero[0], fail[0])]
    probes = []
    for i, (r1, r2) in enumerate(pairs):
        pr = pair_probe(data, r1, r2)
        pr['probe_index'] = i
        pr['group_pair'] = ('zero-zero' if r1 in zero and r2 in zero
                            else 'zero-fail')
        probes.append(pr)
        print('probe', i, 'dimE', pr['dim_solution_E'],
              'allzero', pr['all_tested_relators_zero_on_E'],
              'elapsed', round(time.time() - t0, 1), flush=True)
    out['two_extra_root_probes'] = probes

    # 2. Exact-class implications and remaining-root distribution
    zero_keys = {tuple(r['p']) for r in zero}
    fail_keys = {tuple(r['p']) for r in fail}
    rem = data['remaining']
    out['exact_class_implications'] = {
        'remaining_candidates': len(rem),
        'remaining_minlen_distribution': dict(sorted(Counter(
            data['dist'][p] for p, d, o in rem).items())),
        'zero_roots': len(zero_keys),
        'module_failure_roots': len(fail_keys),
        'tight_E16_consequences': [
            'Lemma G2d-2: E_cl=16 is forced; all root relators length<=8 '
            'trivialize in G_2; ker(rho) cap B_8 = {1}.',
            'Lemma G2e-3: state roots inject into U (16 P11 classes); '
            'admissible extra roots 615, 229 minlen<=7 word-redundant, '
            '386 remaining minlen>=8.',
            'Lemma G2f-2/scan: for 72 roots all standard and S long '
            'relators have kappa=0 on triple E; hence the q-primary '
            'kernel of that triple is trivial and only elementary '
            'abelian 2-kernel directions can remain.',
            'Tight fiber conjugacy (Lemma 27): any x,y in B_8 with '
            'P11-conjugate roots are G2-conjugate. In particular each '
            'effective extra state S is G2-conjugate to a standard word '
            'lift w of its root p in B_8, hence has the same order and '
            'level-2 cycle type; minlen(p)<=7 forces S=w exactly, while '
            'minlen(p)>=8 allows only conjugacy, not equality.',
        ],
        'g2f_72_summary': g2f['summary_vanishing'],
        'g2f_38_summary': g2f['summary_module_failure'],
    }

    # 3. 2-kernel visibility reduction (structural)
    out['two_kernel_visibility_reduction'] = {
        'ker_kappa_structure': 'elementary abelian 2-group (G2b-3(c))',
        'visible_case_proof': (
            'If H^11 is nontrivial 2-kernel and visible in an abelian '
            'quotient chi, then chi(H)^11=chi(H^11) has order 2 and '
            'chi(H) maps onto the rotation P11^ab of order 11, so '
            'ord(chi(H))=22>=17; the 17 powers H^e (-8<=e<=8) clear '
            'E_cl(B>=17 by G2b-2. The same holds for S^11 for any '
            'rotation-root extra state S.'),
        'derived_invisible_case': (
            'Remains the only residual 2-kernel case; needs a class-budget '
            'argument for nontrivial elements of ker(kappa) <= V_11^A '
            'outside B_8 (length>=9).'),
        'multiple_extra_state_scope': (
            'Individual triples {H,M,S_i} satisfy the G2f constraints, '
            'but relators involving two extra states are new. Five exact '
            'two-extra-root probes are recorded above.'),
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2g_q11_twokernel_extras.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
