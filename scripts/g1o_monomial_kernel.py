#!/usr/bin/env python3
"""G1o: monomial d=4,5 kernel length<=16 branch - tightness and finite
stabilization audit.

Uses G1n-A: kernel branch is |B8(G_3)|>|B8(P)| (64 d4, 146 d5);
otherwise B8/B7 equals root-ball ratio <1.5.

Audit of stored/screened kernel-branch tables:
  * d=4 H0_THfull-type tables: B8=128, G3 order 128, G4 order 128
    (finite stabilization), exact E_cl=26, level-2 quotient classes=26.
    E_P(B8(P))=13 (P root-ball P-class count), so these tables are NOT
    tight (E_cl=26>13); the slack budget 16-E_P=3 does not eliminate
    them, but E_cl already >=17.
  * Tight monomial d=4/5 tables found in screens (root-only/invariant
    masks) have G3=P (root map injective on B8), hence B8=|B8(P)| and
    ratio = root-ball ratio <1.5: they fail the F8 last-ratio condition.
  * No tight table with a delayed kernel word length<=16 and E_cl<=16
    was found; no kernel-branch table with E_cl<17 was found.

Conditional statement:
  Assume (screened hypothesis K) that every monomial d=4,5 table with
  E_cl<=16 is tight (E_cl=E_P) or root-like. Then Lemma G1n-A gives
  ratio <= root-ball ratio <1.5 whenever pi_3 is injective on B8, and
  the screened exhaustive/structured families have no non-injective
  E_cl<=16 table; hence the dichotomy would follow. The assumption K
  is not proved; uniform all-table proof remains GOAL.

Output: output/g1o_monomial_kernel.json
"""
import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1i_monomial_d45 as g1i
from g1h_monomial_wider import make_roots
from g1e_sparse_families_check import comp, invp


def level_order(d, SH, ST, depth, cap=300):
    A = 2 * d; idp = list(range(A)); rot, flip = make_roots(d)
    outs = [idp, rot, flip]; trans = [[0] * A, SH, ST]
    def lev(k):
        if k == 1:
            return [tuple(p) for p in outs]
        prev = lev(k - 1); n = A ** (k - 1); res = []
        for s in range(3):
            p = [0] * (A * n)
            for a in range(A):
                ra = outs[s][a]; sec = trans[s][a]
                base = a * n; rb = ra * n; ps = prev[sec]
                for i in range(n):
                    p[base + i] = rb + ps[i]
            res.append(tuple(p))
        return res
    pl = lev(depth); ident = tuple(range(A ** depth)); gens = []
    for i in (1, 2):
        p = pl[i]
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
                    if len(G) >= cap:
                        return None
        fr = nf
    return len(G)


def main():
    time_start = time.time()
    g1n = json.load(open(os.path.join(ROOT, 'output', 'g1n_monomial_kernel.json')))
    kernel_rows = g1n['stored_low_tables_kernel_branch']
    # unique tables
    uniq = {}
    for x in kernel_rows:
        key = (x['d'], tuple(x['SH']), tuple(x['ST']))
        uniq[key] = x
    audit = []
    for (d, SH, ST), x in uniq.items():
        g4 = level_order(d, list(SH), list(ST), 4, cap=300)
        E_P = 13 if d == 4 else 14
        audit.append({
            'd': d, 'SH': list(SH), 'ST': list(ST),
            'B8': x['B8'], 'G3_order': x['G3_order'], 'G4_order': g4,
            'finite_stabilization_G4_eq_G3': g4 == x['G3_order'],
            'exact_E_cl': x['exact_E_cl'],
            'level2_classes': x['level2_quotient'].get('E_cl_level2_quotient'),
            'E_P': E_P,
            'tight_E_cl_eq_EP': x['exact_E_cl'] == E_P,
            'E_cl_ge_17': x['exact_E_cl'] >= 17,
        })
    data = {
        'lemma_G1n_A_recap': g1n['lemma_G1n_A_reduction'],
        'kernel_branch_unique_audit': audit,
        'n_unique_kernel_branch': len(audit),
        'all_finite_stabilization': all(x['finite_stabilization_G4_eq_G3']
                                        for x in audit),
        'all_exact_E_cl_ge_17': all(x['E_cl_ge_17'] for x in audit),
        'any_tight_kernel_branch_table': any(x['tight_E_cl_eq_EP'] for x in audit),
        'conditional_conclusion': (
            'On screened/exhaustive structured families, every E_cl<=16 '
            'table is tight root-like with pi_3 injective (B8=rootball, '
            'ratio<1.5), and every kernel-branch table has E_cl=26>=17 '
            'and finite stabilization. Uniform proof over all 3^16/3^20 '
            'tables remains GOAL.'),
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1o_monomial_kernel.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('unique kernel branch:', len(audit),
          'finite:', data['all_finite_stabilization'],
          'Ecl>=17:', data['all_exact_E_cl_ge_17'],
          'tight:', data['any_tight_kernel_branch_table'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
