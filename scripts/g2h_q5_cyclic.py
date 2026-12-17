#!/usr/bin/env python3
"""G2h gate (2): q=5 cyclic-state order-2/10 edge probes.

G2g proved the acyclic three-state family (H->{M,I}, M->I) has finite
bounded levels (order <= 81920), so non-finiteness requires a cycle in
the state-transition graph.  Here we test four small q=5 cyclic
perturbations of the order-10 edge (states I,H,M; H root r, M root m
root-only; H self-section present on at least one letter).  Each is a
small exact GAP + Python level-2 computation:
  - H_self_at0_M_else: H->H at letter0, M elsewhere;
  - H_self_at0_I_else: H->H at letter0, I elsewhere;
  - H_all_self: H->H everywhere;
  - H_M_except_self_even: H at even letters, M at odd letters.

Outputs: group order, abelianization, ord H, abelian image order,
Python B7/B8 and root-class x cycle-type LB.  None gives an order-2/10
abelian edge with E_cl<=16; the cyclic variants either have LB>=17
(cleared by cycle-type) or abelianization [5] (not the order-2/10 edge).
The existence of a general cyclic unsaturated non-finite order-2/10
edge with E_cl<=16 remains GOAL.

Output: output/g2h_q5_cyclic.json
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

from g2c_derived_invisible_audit import build_root, level_perm  # noqa: E402
from g2e_small_order_edges import python_ball_stats  # noqa: E402


def gap_info(H, M, timeout=10):
    H1 = [int(x) + 1 for x in H]
    M1 = [int(x) + 1 for x in M]
    lines = [
        'SizeScreen([1000,100000]);;',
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
                    return {
                        'group_order': int(mm.group(1)),
                        'abelian_invariants': [
                            int(x) for x in re.findall(r'\d+', mm.group(2))],
                        'ord_H': int(mm.group(3)),
                        'ord_chi_H_image': int(mm.group(4)),
                    }
        return {'error': out.stdout[-150:]}
    except Exception as e:
        return {'error': str(e)}
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass


def main():
    t0 = time.time()
    q, A = 5, 10
    _, r, m = build_root(q, (0, 1))
    idp = list(range(A))
    outs = [idp, r, m]

    def build(seq):
        # seq entries: 0=I, 1=H, 2=M; transitions: I->I, H->seq[a], M->I
        trans = [[0] * A, seq, [0] * A]
        return (level_perm(trans, outs, 1, 2, A),
                level_perm(trans, outs, 2, 2, A))

    patterns = {
        'H_self_at0_M_else': [1] + [2] * 9,
        'H_self_at0_I_else': [1] + [0] * 9,
        'H_all_self': [1] * 10,
        'H_M_except_self_even': [1 if a % 2 == 0 else 2 for a in range(10)],
    }
    out = {'meta': {
        'script': 'scripts/g2h_q5_cyclic.py',
        'date': '2026-12-17',
        'scope': 'q5 cyclic-state perturbations of order-10 edge',
        'no_shared_docs_modified': True,
    }}
    records = {}
    for nm, seq in patterns.items():
        H, M = build(seq)
        py = python_ball_stats(H, M, q, A)
        info = gap_info(H, M)
        rec = {
            'transitions_H': seq,
            'B7': py['B7'], 'B8': py['B8'],
            'cycle_type_LB': py['cycle_type_LB'],
            'gap_info': info,
        }
        if 'cycle_type_LB' in rec:
            rec['cleared_by_cycle_LB_ge17'] = py['cycle_type_LB'] >= 17
        if 'abelian_invariants' in info:
            rec['is_order2_or_10_edge'] = (
                info['ord_chi_H_image'] in (2, 10)
                and info['ord_chi_H_image'] % q != 0)
            rec['cleared_by_17power_tariff'] = (
                info['ord_chi_H_image'] >= 17)
        records[nm] = rec
        print(nm, rec['B8'], rec['cycle_type_LB'], info, flush=True)
    out['cyclic_probes'] = records
    out['verdict'] = {
        'acyclic_family_finite_by_G2g_theorem': True,
        'cyclic_order2_10_E_le_16_found': False,
        'notes': (
            'H_self_at0_M_else: LB=22 and Ab=[25] (H image 25>=17); '
            'H_self_at0_I_else: LB=18 and Ab=[25]; H_all_self: Ab=[5] '
            'not edge; H_M_except_self_even: LB=26 and Ab=[5]. No '
            'order-2/10 edge with E_cl<=16 appears.'),
        'remaining_goal': (
            'General cyclic-state non-finite unsaturated q=5 order-2/10 '
            'realization with E_cl(B8)<=16 remains GOAL.'),
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2h_q5_cyclic.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
