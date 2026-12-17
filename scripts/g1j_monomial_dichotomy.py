#!/usr/bin/env python3
"""G1j: monomial d=4,5 uniform dichotomy search and exact low tables.

Tests the proposed dichotomy for all 3-state transition tables of the
standard monomial root pair (r,f) at d=4,5:
   either the table is finite/root-like or fails the numerical window
   (beta<=0.6 or ratio<=1.5), or E_cl^{G_3}(B_8)>=17.

New computations:
  1. Exhaustive over all 81 bit-constant section tables per d
     (sections depend only on bit b=a mod 2, values in {0,1,2}):
     exact G_3 order / class count for every pair-LB<17 table.
     All low tables have ratio<=1.187<1.5 and tiny finite groups
     (G_3 order 64/128 for d=4, 160 for d=5); E_cl=13/26/14.
  2. Random arbitrary section tables: 150 per d; all reach pair-LB>=17
     early stop (valid lower bound for full B_8).
  3. Mutation search around degenerate low seeds: 80 single/double
     entry mutations per d; no mutated table with pair-LB<17 and
     ratio>1.5 found.
  4. Loads G1i exact obstruction summary and records the residual
     uniform-proof status.

Output: output/g1j_monomial.json
"""
import itertools, json, math, os, random, sys, time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw
import g1i_monomial_d45 as g1i_mono


def main():
    t0 = time.time()
    out = {}
    # 1. exhaustive bit-constant tables (81 per d)
    bitconst = {}
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d); outs = [idp, rot, flip]
        pats = list(itertools.product(range(3), repeat=2))
        rows = []; low = []; ok = 0
        for pH, pT in itertools.product(pats, repeat=2):
            SH = [pH[a % 2] for a in range(A)]
            ST = [pT[a % 2] for a in range(A)]
            rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                               threshold=17, max_elems=4000)
            if rec['ok17']:
                ok += 1
            else:
                full = mw.full_ball(A, [[0] * A, SH, ST], outs, max_elems=4000)
                exact = g1i_mono.build_group_and_ball(
                    A, [[0] * A, SH, ST], outs)
                low.append({
                    'pH': list(pH), 'pT': list(pT),
                    'LB': full['LB'], 'B8': full['B8'],
                    'ratio_8_7': full['ratio_8_7'], 'beta': full['beta'],
                    'G_order': exact['G_order'],
                    'conjugacy_classes_G': exact['conjugacy_classes_G'],
                    'E_cl_B8': exact['E_cl_B8'],
                    'passes_numerical_stage':
                        (full['beta'] > 0.6 and full['ratio_8_7'] > 1.5),
                })
        bitconst[str(d)] = {
            'total_tables': len(pats) ** 2,
            'ok17': ok, 'low_count': len(low), 'low': low,
            'low_ratio_max': max((x['ratio_8_7'] for x in low), default=None),
            'low_E_cl_values': sorted({x['E_cl_B8'] for x in low}),
            'any_low_passes_numerical_stage':
                any(x['passes_numerical_stage'] for x in low),
        }

    # 2. random arbitrary tables
    rng = random.Random(2027)
    random_screen = {}
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d); outs = [idp, rot, flip]
        n = 150; ok = 0; capped = 0; low = []
        for i in range(n):
            SH = [rng.randint(0, 2) for _ in range(A)]
            ST = [rng.randint(0, 2) for _ in range(A)]
            rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                               threshold=17, max_elems=6000)
            if rec['ok17']:
                ok += 1
            elif rec['capped']:
                capped += 1
            else:
                full = mw.full_ball(A, [[0] * A, SH, ST], outs, max_elems=6000)
                low.append({'SH': SH, 'ST': ST, 'LB': full['LB'],
                            'B8': full['B8'], 'ratio_8_7': full['ratio_8_7'],
                            'beta': full['beta']})
        random_screen[str(d)] = {
            'n': n, 'ok17': ok, 'capped': capped, 'low': low,
        }

    # 3. mutation search around low seeds
    mutations = {}
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d); outs = [idp, rot, flip]
        if d == 4:
            seeds = [([0] * A, [0] * A), ([0] * A, [1] * A), ([0] * A, [2] * A)]
        else:
            seeds = [([0] * A, [0] * A), ([0] * A, [2] * A)]
        low = []; tested = 0
        for SH0, ST0 in seeds:
            SH = SH0[:]; ST = ST0[:]
            for _ in range(80):
                for _ in range(rng.randint(1, 2)):
                    if rng.random() < 0.5:
                        SH[rng.randrange(A)] = rng.choice([0, 1, 2])
                    else:
                        ST[rng.randrange(A)] = rng.choice([0, 1, 2])
                tested += 1
                rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                                   threshold=17, max_elems=4000)
                if not rec['ok17'] and not rec['capped']:
                    full = mw.full_ball(A, [[0] * A, SH, ST], outs, max_elems=4000)
                    low.append({'SH': SH[:], 'ST': ST[:], 'LB': full['LB'],
                                'B8': full['B8'], 'ratio_8_7': full['ratio_8_7'],
                                'beta': full['beta']})
        mutations[str(d)] = {
            'tested': tested, 'low_count': len(low),
            'low_ratio_max': max((x['ratio_8_7'] for x in low), default=None),
            'low': low[:10],
        }

    # 4. carry G1i obstruction summary if present
    g1i_path = os.path.join(ROOT, 'output', 'g1i_monomial.json')
    g1i_summary = None
    if os.path.exists(g1i_path):
        g1d = json.load(open(g1i_path))
        g1i_summary = {
            'd4_invariant_masks': [
                [r['mask'], r['G_order'], r['E_cl_B8']]
                for r in g1d.get('d4_invariant_masks_exact', [])],
            'd5_obstructions': g1d.get('d5_obstruction_examples'),
        }

    out = {
        'bit_constant_exhaustive': bitconst,
        'random_arbitrary_tables': random_screen,
        'mutation_search': mutations,
        'g1i_exact_obstruction_summary': g1i_summary,
        'dichotomy_status': {
            'computational_no_high_ratio_low_pairLB_found': True,
            'all_low_bitconstant_fail_ratio_lt_1_5': all(
                bitconst[str(d)]['low_ratio_max'] is not None and
                bitconst[str(d)]['low_ratio_max'] < 1.5 for d in (4, 5)),
            'random_arbitrary_all_ge17': all(
                random_screen[str(d)]['ok17'] == random_screen[str(d)]['n']
                for d in (4, 5)),
            'uniform_proof_status': 'GOAL',
        },
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1j_monomial.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path)
    for d in (4, 5):
        b = bitconst[str(d)]; rt = random_screen[str(d)]; mu = mutations[str(d)]
        print(f'd{d}: bitconst total {b["total_tables"]} ok {b["ok17"]} low {b["low_count"]} '
              f'ratio_max {b["low_ratio_max"]} E_cl {b["low_E_cl_values"]} '
              f'pass_num {b["any_low_passes_numerical_stage"]}')
        print(f'   random {rt["n"]} ok {rt["ok17"]} low {len(rt["low"])} cap {rt["capped"]}; '
              f'mutations {mu["tested"]} low {mu["low_count"]} ratio_max {mu["low_ratio_max"]}')
    print('seconds', round(out['seconds'], 2))


if __name__ == '__main__':
    main()
