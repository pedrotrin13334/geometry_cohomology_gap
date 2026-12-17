#!/usr/bin/env python3
"""G2g gate (3): q=5 small-order edge, finiteness/saturation/ratio.

Records:
  A. Finite-tower theorem for the acyclic 3-state q=5 family
     I,H,M with H root r, H-sections in {M,I}, M root m root-only:
     every first-level section of any word lies in {I,M} (M^2=1), so
     G_n embeds in a fixed finite group of order <= |P_5| * 2^10 = 81920
     for all n>=2; level growth stabilizes and cannot be non-finite.
     This includes all q=5 order-10 edge examples with H->M sections
     (including the even-letter variant and the small G2f batch).
  B. Exact F8 window metrics for known examples (from G2e/G2f JSON):
     - H-sections=M all: order 160, B8=160 (saturation 1), B8/B7=1.013<1.5,
       E_cl=16, G3=G2 finite -> excluded by saturation, ratio, finiteness.
     - even-letter variant: order2560, ratio1.679, saturation0.172, LB17,
       E_cl=18>16 -> budget fails.
     - root-identity extra state: E_cl=16, saturated finite.
  C. In the 8-mask G2f batch no unsaturated order-10 mask with E_cl<=16
     exists; the one unsaturated low-LB mask (two_alt) has H image order5.
  D. Residual: a non-finite unsaturated q=5 presentation with abelian
     image order 2 or 10 and E_cl(B8)<=16 remains GOAL. Any such
     non-finite realization must have a cycle in its state transition
     graph (a self-section or cyclic state transition), outside the
     acyclic finite-tower family above.

Output: output/g2g_q5_edge_finiteness.json
"""
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def main():
    t0 = time.time()
    g2e = json.load(open(os.path.join(ROOT, 'output',
                                      'g2e_small_order_edges.json')))
    g2f = json.load(open(os.path.join(ROOT, 'output',
                                      'g2f_q5_edge_boundary.json')))
    out = {'meta': {
        'script': 'scripts/g2g_q5_edge_finiteness.py',
        'date': '2026-12-17',
        'scope': 'q=5 order-2/10 edge vs F8 non-finite/unsaturated window',
        'no_shared_docs_modified': True,
    }}
    all_ex = g2e['q5_small_order_edge_examples']['H_sections_M_all']
    py = all_ex['python_ball']
    out['known_examples'] = {
        'H_sections_M_all_order10': {
            'group_order_level2': 160,
            'B7': py['B7'], 'B8': py['B8'],
            'ratio_B8_over_B7': round(py['B8'] / py['B7'], 4),
            'saturation_B8_over_G2': 1.0,
            'exact_E_cl': 16,
            'level3_audit': all_ex['gap_level3_full_audit'],
            'finite_tower_by_acyclic_lemma': True,
            'excluded_by_F8_window': ['saturation=1>=1/2',
                                      'ratio=1.013<1.5',
                                      'levels stabilize (finite)'],
        },
        'g2f_batch_summary': {
            'all/pair0_order10': {
                'group_order': 160, 'B8': 160, 'ratio': 1.0127,
                'LB': 16, 'saturated': True,
            },
            'even/odd/singleton0/all_but0': {
                'group_order': 2560, 'B8': 440, 'ratio': 1.6794,
                'saturation': round(440 / 2560, 4), 'LB': 17,
                'exact_E_cl_even': 18,
                'verdict': 'cycle LB>=17 clears; even exact E=18>16',
            },
            'two_alt': {
                'group_order': 160, 'B8': 146, 'ratio': 1.187,
                'LB': 14, 'ord_chi_H_image': 5,
                'verdict': 'unsaturated but not order-2/10 edge for H',
            },
        },
    }
    out['finite_tower_theorem'] = {
        'statement': (
            'For states I,H,M with root outputs 1,r,m, transitions '
            'I->I, M->I, H->M or I (no H self-section), every '
            'first-level section of every word in {H,M} lies in {I,M}; '
            'M^2=1 and M has trivial sections, so for all n>=2 the '
            'level-n group is a quotient of the fixed finite group '
            'C_2^A semidirect P_5 of order at most 80*2^10=81920. '
            'Hence levels stabilize and no such presentation is '
            'non-finite.'),
        'uniform_order_bound': 81920,
        'scope': ('all masks H-sections in {M,I}, M root-only; '
                  'includes the known order-10 edge examples'),
        'non_finite_escape_condition': (
            'A non-finite q=5 realization must have a cycle in the '
            'state-transition graph (a state with itself or another '
            'state in its cyclic section closure); outside this family.'),
    }
    out['verdict'] = {
        'known_finite_edge_examples_excluded_by_F8_window': True,
        'no_non_finite_unsaturated_order2_10_E_le_16_constructed': True,
        'residual_status': (
            'GOAL: construct or obstruct a non-finite unsaturated q=5 '
            'order-2/10 presentation with E_cl(B8)<=16; the acyclic '
            'family is proved finite, so any candidate must be cyclic '
            'in state transitions.'),
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2g_q5_edge_finiteness.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
