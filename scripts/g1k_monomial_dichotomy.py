#!/usr/bin/env python3
"""G1k: sharper monomial d=4,5 dichotomy evidence and finite stabilization.

Adds to G1j:
  1. Level-4 group-order check for every low pair-LB bit-constant table
     found in G1j (18 tables d=4, 6 tables d=5): all have |G_4|=|G_3|
     (finite stabilization at level 3/4: orders 64/128 for d=4, 160 for
     d=5).
  2. Exhaustive pair-index-constant family: H sections depend only on
     pair index i (same target on both bits of pair i) with T root-only
     and vice versa.  There are 3^d tables for d=4 (81) and d=5 (243)
     per orientation.  All low pair-LB tables found are recorded with
     ratio/beta.
  3. Random pair-index-constant tables for both states (50 per d).

Output: output/g1k_monomial.json
"""
import itertools, json, math, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import g1h_monomial_wider as mw
from g1e_sparse_families_check import comp, invp


def level_perms(A, trans, outs, depth):
    if depth == 1:
        return [tuple(p) for p in outs]
    prev = level_perms(A, trans, outs, depth - 1)
    n = A ** (depth - 1); res = []
    for s in range(len(outs)):
        p = [0] * (A * n)
        for a in range(A):
            ra = outs[s][a]; sec = trans[s][a]
            base = a * n; rb = ra * n; ps = prev[sec]
            for idx in range(n):
                p[base + idx] = rb + ps[idx]
        res.append(tuple(p))
    return res


def group_order_level(A, trans, outs, depth, cap=300):
    pl = level_perms(A, trans, outs, depth)
    ident = tuple(range(A ** depth)); gens = []
    for p in pl:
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
    # Load bitconstant lows from G1j output
    g1j_path = os.path.join(ROOT, 'output', 'g1j_monomial.json')
    g1j = json.load(open(g1j_path)) if os.path.exists(g1j_path) else None
    low_tables = {}
    for d in (4, 5):
        if g1j is not None:
            low_tables[d] = g1j['bit_constant_exhaustive'][str(d)]['low']
        else:
            A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
            outs = [idp, rot, flip]
            pats = list(itertools.product(range(3), repeat=2))
            low_tables[d] = []
            for pH, pT in itertools.product(pats, repeat=2):
                SH = [pH[a % 2] for a in range(A)]
                ST = [pT[a % 2] for a in range(A)]
                rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                                   threshold=17, max_elems=4000)
                if not rec['ok17']:
                    full = mw.full_ball(A, [[0] * A, SH, ST], outs,
                                        max_elems=4000)
                    low_tables[d].append({'pH': list(pH), 'pT': list(pT),
                                          'LB': full['LB'], 'B8': full['B8'],
                                          'ratio_8_7': full['ratio_8_7'],
                                          'beta': full['beta']})

    # 1. level4 stabilization checks
    level4 = {}
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
        outs = [idp, rot, flip]
        rows = []
        for x in low_tables[d]:
            SH = [x['pH'][a % 2] for a in range(A)]
            ST = [x['pT'][a % 2] for a in range(A)]
            trans = [[0] * A, SH, ST]
            g3 = group_order_level(A, trans, outs, 3, cap=300)
            g4 = group_order_level(A, trans, outs, 4, cap=300)
            rows.append({'pH': x['pH'], 'pT': x['pT'],
                         'G3_order': g3, 'G4_order': g4,
                         'LB': x.get('LB'), 'B8': x.get('B8'),
                         'ratio_8_7': x.get('ratio_8_7'),
                         'beta': x.get('beta')})
        level4[str(d)] = {
            'n_low_tables': len(rows),
            'all_G4_equals_G3_finite': all(
                r['G3_order'] is not None and r['G4_order'] == r['G3_order']
                for r in rows),
            'order_pairs': sorted({(r['G3_order'], r['G4_order']) for r in rows}),
            'rows': rows,
        }

    # 2. exhaustive pair-index-constant, one state root-only
    pairconst = {}
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
        outs = [idp, rot, flip]
        pats = list(itertools.product(range(3), repeat=d))
        rows_ok = 0; lows = []; total = 0
        for orient in ('H_pair_T_root', 'T_pair_H_root'):
            for pat in pats:
                sec = [pat[a // 2] for a in range(A)]
                if orient == 'H_pair_T_root':
                    SH, ST = sec, [0] * A
                else:
                    SH, ST = [0] * A, sec
                total += 1
                rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                                   threshold=17, max_elems=4000)
                if rec['ok17']:
                    rows_ok += 1
                elif not rec['capped']:
                    full = mw.full_ball(A, [[0] * A, SH, ST], outs,
                                        max_elems=4000)
                    lows.append({'orient': orient, 'pat': list(pat),
                                 'LB': full['LB'], 'B8': full['B8'],
                                 'ratio_8_7': full['ratio_8_7'],
                                 'beta': full['beta']})
        pairconst[str(d)] = {
            'total': total, 'ok17': rows_ok, 'low_count': len(lows),
            'low_ratio_max': max((x['ratio_8_7'] for x in lows), default=None),
            'any_low_passes_numerical_stage':
                any(x['beta'] > 0.6 and x['ratio_8_7'] > 1.5 for x in lows),
            'lows': lows[:20],
        }

    # 3. random pair-index-constant both states
    rng = random.Random(303)
    pairrand = {}
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
        outs = [idp, rot, flip]
        ok = 0; lows = []; n = 50
        for _ in range(n):
            pH = [rng.randint(0, 2) for _ in range(d)]
            pT = [rng.randint(0, 2) for _ in range(d)]
            SH = [pH[a // 2] for a in range(A)]
            ST = [pT[a // 2] for a in range(A)]
            rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                               threshold=17, max_elems=4000)
            if rec['ok17']:
                ok += 1
            elif not rec['capped']:
                full = mw.full_ball(A, [[0] * A, SH, ST], outs,
                                    max_elems=4000)
                lows.append({'pH': pH, 'pT': pT, 'LB': full['LB'],
                             'B8': full['B8'],
                             'ratio_8_7': full['ratio_8_7'],
                             'beta': full['beta']})
        pairrand[str(d)] = {'n': n, 'ok17': ok, 'low_count': len(lows),
                            'low_ratio_max': max((x['ratio_8_7'] for x in lows),
                                                 default=None),
                            'lows': lows[:10]}

    data = {
        'level4_stabilization_bitconstant_lows': level4,
        'pair_index_constant_one_rootonly': pairconst,
        'pair_index_constant_both_random': pairrand,
        'conclusion': {
            'all_low_bitconstant_d4_d5_G4_eq_G3': all(
                level4[str(d)]['all_G4_equals_G3_finite'] for d in (4, 5)),
            'no_high_ratio_low_pairLB_in_new_families': all(
                not pairconst[str(d)]['any_low_passes_numerical_stage']
                for d in (4, 5)) and all(
                all(x['ratio_8_7'] < 1.5 for x in pairrand[str(d)]['lows'])
                for d in (4, 5)),
            'uniform_all_table_proof_status': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1k_monomial.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    for d in (4, 5):
        print('d', d, 'level4', {k: level4[str(d)][k] for k in
              ('n_low_tables', 'all_G4_equals_G3_finite', 'order_pairs')},
              '| pairconst', {k: pairconst[str(d)][k] for k in
              ('total', 'ok17', 'low_count', 'low_ratio_max',
               'any_low_passes_numerical_stage')},
              '| pairrand', pairrand[str(d)]['n'], pairrand[str(d)]['ok17'],
              pairrand[str(d)]['low_count'], pairrand[str(d)]['low_ratio_max'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
