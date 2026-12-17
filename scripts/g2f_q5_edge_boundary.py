#!/usr/bin/env python3
"""G2f goal (3): q=5 small-order edge vs the F8 window.

Known G2e-6 facts (read from output/g2e_small_order_edges.json):
  - Order-10 edge example H-sections=M everywhere, M root-only:
    |G_2|=160, Ab=[2,5], ord(H)=10, ord(chi(H))=10, exact E_cl(B_8)=16,
    B_8=G_2=160 (saturation 1), B_8/B_7=160/158=1.013<1.5, and
    G_3=G_2=160 (levels stabilize, finite tower).
  - Variant even-letter H-sections M: |G_2|=2560, Ab=[2,5], ord(H)=10,
    E_cl=18 (>16), B_8=440, B_8/B_7=440/262=1.679>1.5,
    saturation=440/2560=0.172<1/2 (passes ratio/saturation but fails
    class budget and is finite-stabilizing? only level-2 data here).
  - Root-identity extra state example: |G_2|=160, Ab=[2,5], E_cl=16,
    B_8=160 saturated.

Additional small batch (8 fixed three-state masks H root r with H->M on
S, H->I elsewhere; M root m root-only).  No exhaustive sweep:
  - all/pair0 masks: saturated |G_2|=B_8=160, LB=16, order10;
  - even/odd/singleton/all_but0: |G_2|=2560, LB=17>=17 (cleared by
    cycle-type LB), unsaturated and ratio 1.679;
  - first2pairs: |G_2|=B_8=80, Ab=[5] (not edge);
  - two_alt: |G_2|=160, B_8=146 (unsaturated), LB=14, but H image order
    5 (chi(H)^5=1; not a small-order edge for H).

Verdict: the known finite saturated order-10 edge examples are excluded
by the F8 window on three independent grounds (saturation, ratio, and
finiteness).  Whether a non-finite unsaturated order-2/10 presentation
with E_cl<=16 exists is not excluded by these data and remains GOAL.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import build_root  # noqa: E402
from g2e_small_order_edges import (  # noqa: E402
    build_H_general, root_only, python_ball_stats,
)


def gap_info(H, M, timeout=20):
    H1 = [int(x) + 1 for x in H]
    M1 = [int(x) + 1 for x in M]
    lines = [
        'H:=PermList(%s);; M:=PermList(%s);; G:=Group(H,M);;' % (H1, M1),
        'phi:=MaximalAbelianQuotient(G);;',
        'Print("INFO ",Size(G)," ",AbelianInvariants(G)," ",Order(H),'
        ' " ",Order(Image(phi,H)),"\\n");', 'QUIT;']
    path = tempfile.mktemp(suffix='.g')
    with open(path, 'w') as f:
        f.write('\n'.join(lines))
    try:
        out = subprocess.run(['gap', '-q', path], capture_output=True,
                             text=True, timeout=timeout)
        for l in out.stdout.splitlines():
            if l.startswith('INFO'):
                mm = re.match(r'INFO (\d+) \[([^\]]*)\] (\d+) (\d+)', l)
                if mm:
                    ab = [int(x) for x in
                          re.findall(r'\d+', mm.group(2))]
                    return {
                        'group_order': int(mm.group(1)),
                        'abelian_invariants': ab,
                        'ord_H': int(mm.group(3)),
                        'ord_chi_H_image': int(mm.group(4)),
                    }
        return {'error': out.stdout[-200:]}
    except Exception as e:
        return {'error': str(e)}
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass


def main():
    t0 = time.time()
    out = {'meta': {
        'script': 'scripts/g2f_q5_edge_boundary.py',
        'date': '2026-12-17',
        'scope': 'q=5 small-order edge vs F8 stage-1 unsaturated non-finite window',
        'no_shared_docs_modified': True,
    }}
    old = json.load(open(os.path.join(ROOT, 'output',
                                      'g2e_small_order_edges.json')))
    ex = old['q5_small_order_edge_examples']
    all_py = ex['H_sections_M_all']['python_ball']
    out['known_g2e_examples_f8_window'] = {
        'H_sections_M_all_order10_edges': {
            'B7': all_py['B7'], 'B8': all_py['B8'],
            'ratio_B8_over_B7': round(all_py['B8'] / all_py['B7'], 4),
            'group_order_level2': 160,
            'saturation_B8_over_G2': 1.0,
            'exact_E_cl_B8': 16,
            'level3_audit': ex['H_sections_M_all']['gap_level3_full_audit'],
            'passes_ratio_gt_1.5': False,
            'passes_saturation_lt_0.5': False,
            'passes_E_cl_le_16': True,
            'non_finite_level_growth': False,
            'verdict': 'excluded by saturation, ratio, and finiteness independently',
        },
        'H_sections_M_even_variant': {
            'B7': ex['H_sections_M_even_letters']['python_ball']['B7'],
            'B8': ex['H_sections_M_even_letters']['python_ball']['B8'],
            'ratio_B8_over_B7': round(
                ex['H_sections_M_even_letters']['python_ball']['B8'] /
                ex['H_sections_M_even_letters']['python_ball']['B7'], 4),
            'group_order_level2': 2560,
            'saturation_B8_over_G2': round(440 / 2560, 4),
            'cycle_type_LB': 17,
            'exact_E_cl_B8': 18,
            'passes_ratio_gt_1.5': True,
            'passes_saturation_lt_0.5': True,
            'passes_E_cl_le_16': False,
            'verdict': 'budget fails (E_cl=18; already LB=17)',
        },
        'root_identity_extra_state': {
            'gap_exact': ex['root_identity_extra_state']['gap_exact'],
            'E_cl_le_16': True,
            'saturation': 1.0,
            'verdict': 'saturated finite example (levels finite)',
        },
    }
    q, A = 5, 10
    _, r, m = build_root(q, (0, 1))
    Mstd = root_only(m, A)
    idp = list(range(A))
    masks = {
        'all': list(range(10)),
        'even': list(range(0, 10, 2)),
        'odd': list(range(1, 10, 2)),
        'first2pairs': [0, 1, 2, 3],
        'pair0': [0, 1],
        'singleton0': [0],
        'two_alt': [0, 2],
        'all_but0': list(range(1, 10)),
    }
    batch = {}
    for nm, S in masks.items():
        Sm = [m if a in set(S) else idp for a in range(A)]
        H = build_H_general(r, Sm, A)
        py = python_ball_stats(H, Mstd, q, A)
        ratio = round(py['B8'] / py['B7'], 4) if py['B7'] else None
        info = gap_info(H, Mstd)
        rec = {
            'S': S, 'B7': py['B7'], 'B8': py['B8'],
            'ratio_B8_over_B7': ratio,
            'cycle_type_LB': py['cycle_type_LB'],
            'cycle_LB_clears_17': py['cycle_type_LB'] >= 17,
            'gap_info': info,
        }
        if 'group_order' in info:
            rec['saturation_B8_over_G2'] = round(
                py['B8'] / info['group_order'], 4)
            rec['saturated'] = py['B8'] >= info['group_order']
            rec['is_order10_edge_for_H'] = (
                info.get('ord_chi_H_image') == 10)
        batch[nm] = rec
    out['small_three_state_H_to_M_batch'] = batch
    out['verdict'] = {
        'known_order10_finite_examples_excluded_by_F8_window': True,
        'reasons': ['saturation=1 >= 1/2', 'B8/B7=1.013 < 1.5',
                    'levels stabilize at level 2 (finite)'],
        'unsaturated_batch_order10_E_le_16_found': False,
        'remaining_goal': (
            'No non-finite unsaturated q=5 presentation with abelian image '
            'order 2 or 10 and E_cl(B8)<=16 was constructed or proved '
            'impossible in general; this remains OPEN/GOAL.'),
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2f_q5_edge_boundary.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))
    for nm, rec in batch.items():
        print(nm, rec['B8'], rec['ratio_B8_over_B7'], rec['cycle_type_LB'],
              rec['gap_info'])


if __name__ == '__main__':
    main()
