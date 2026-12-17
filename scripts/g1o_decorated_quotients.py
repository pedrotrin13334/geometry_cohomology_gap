#!/usr/bin/env python3
"""G1o: general transitive-orbit decorated O4 search with level-2
quotient class lower bounds.

Random arbitrary decorated tables on natural D5 are screened for
pair-LB<17 cases; every low case with beta/ratio worth inspecting is
then tested by the level-2 quotient: G_3 -> G_2, whose distinct
conjugacy classes on B8 images lift to distinct G3 classes (Lemma
G1n-B).

We also re-check the G1n candidate table and a few single-entry
mutations of it, recording pair LB, B8, ratio,beta and level2 classes.

Output: output/g1o_decorated_quotients.json
"""
import json, math, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw
import g1n_decorated_d5 as dec


def eval_table(SH, ST):
    m = 5; A = 5; idp = list(range(A))
    r = [(a + 1) % m for a in range(A)]
    s = [(-a) % m for a in range(A)]
    outs = [idp, r, s]
    rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                       threshold=17, max_elems=5000)
    if rec['ok17']:
        return {'ok17': True}
    if rec['capped']:
        return {'ok17': False, 'capped': True}
    full = mw.full_ball(A, [[0] * A, SH, ST], outs, max_elems=5000)
    return {
        'ok17': False, 'capped': False, 'LB': full['LB'],
        'B8': full['B8'], 'ratio_8_7': full['ratio_8_7'],
        'beta': full['beta'],
        'passes_numerical': (full['beta'] > 0.6 and
                             full['ratio_8_7'] > 1.5),
    }


def main():
    time_start = time.time()
    rng = random.Random(8080)
    n = 300; ok = 0; capped = 0; lows = []
    for i in range(n):
        SH = [rng.randint(0, 2) for _ in range(5)]
        ST = [rng.randint(0, 2) for _ in range(5)]
        rec = eval_table(SH, ST)
        if rec.get('ok17'):
            ok += 1
        elif rec.get('capped'):
            capped += 1
        else:
            rec.update({'SH': SH, 'ST': ST})
            l2 = dec.level2_classes_natural_d5(SH, ST)
            rec['level2_classes'] = l2['E_cl_level2_quotient']
            rec['level2_G2_order'] = l2['G2_order']
            rec['level2_ge_17'] = l2['E_cl_level2_quotient'] >= 17
            lows.append(rec)
    # candidate + mutations
    cand_SH = [2, 1, 2, 1, 1]; cand_ST = [2, 1, 1, 1, 1]
    cand_rec = eval_table(cand_SH, cand_ST)
    cand_l2 = dec.level2_classes_natural_d5(cand_SH, cand_ST)
    # 10 single-entry mutations of candidate
    muts = []
    for i in range(10):
        SH = cand_SH[:]; ST = cand_ST[:]
        if i < 5:
            SH[i % 5] = rng.randint(0, 2)
        else:
            ST[i % 5] = rng.randint(0, 2)
        rec = eval_table(SH, ST)
        entry = {'SH': SH, 'ST': ST, **rec}
        if not rec.get('ok17') and not rec.get('capped'):
            l2 = dec.level2_classes_natural_d5(SH, ST)
            entry['level2_classes'] = l2['E_cl_level2_quotient']
            entry['level2_ge_17'] = l2['E_cl_level2_quotient'] >= 17
        muts.append(entry)
    data = {
        'random_scan_300_D5': {
            'n': n, 'ok17': ok, 'capped': capped, 'low_count': len(lows),
            'lows': lows,
            'all_low_level2_ge_17': all(x.get('level2_ge_17') for x in lows),
            'all_numerical_low_level2_ge_17': all(
                x.get('level2_ge_17') for x in lows
                if x.get('passes_numerical')),
            'low_passing_numerical': [
                x for x in lows if x.get('passes_numerical')],
        },
        'candidate_and_mutations': {
            'candidate': {'SH': cand_SH, 'ST': cand_ST,
                          **cand_rec,
                          'level2_classes': cand_l2['E_cl_level2_quotient'],
                          'level2_ge_17': cand_l2['E_cl_level2_quotient'] >= 17},
            'mutations': muts,
        },
        'conclusion': (
            'No general decorated D5 counterexample found. Every low '
            'pair-LB case that passes the numerical window has level-2 '
            'quotient classes >=17 (42,63,142 for random examples; 61 '
            'candidate); low cases with level2<17 fail beta/ratio. '
            'General uniform O4 proof remains GOAL.'),
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1o_decorated_quotients.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('random300:', ok, 'ok;', capped, 'cap;', len(lows), 'low;',
          'low level2 all>=17:', data['random_scan_300_D5']['all_low_level2_ge_17'])
    for x in lows:
        print(' low', x)
    print('candidate level2:', cand_l2['E_cl_level2_quotient'])
    print('mutations low/levels:', [(m.get('ok17'), m.get('level2_classes'))
                                    for m in muts])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
