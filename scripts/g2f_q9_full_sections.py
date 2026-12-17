#!/usr/bin/env python3
"""G2f goal (4): full P9-valued section-level constraints for q=9.

Two-state model with root outputs h,m generating P_9, standard mask {0,3},
and arbitrary P_9-valued sections sigma_H(a), sigma_M(a) in P_9 (a in A=18).
For each word root relator of length <=8 (117 relators, 2106 section
equations) we impose that the level-2 section product equals 1 in P_9.

Part A (exact Z/9 rotation constraints):
  - All 117 relators have zero functional on the H-rotation variables
    e_H(a); e_H in (Z/9)^18 is completely unconstrained.
  - The M-rotation variables e_M(a) satisfy a rank-16 primitive Z/9
    system (SNF diagonal 1^16); the kernel is rank 2, supported on the
    two m-swapped letter pairs (0,1) and (6,7) with opposite values
    e_M(0)=-e_M(1), e_M(6)=-e_M(7).
Part B (F2 V-part equations):
  For fixed rotation solution e=(e_H,e_M), the P_9 section equations
  reduce to an F2-linear homogeneous system on 2*18*6=216 V-component
  variables. We compute its exact rank for sampled rotation solutions
  (zero, binary g2c, and deterministic random e_H with nonzero e_M).
  All tested ranks equal 36 (kernel dimension 180, independent of e).
  Thus the full P9-valued section relaxation leaves huge V freedom and
  does not kill the q=9 sector; it does not impose additional constraints
  on e_H beyond M^2. The missing constraints for actual Mealy
  realizations are discrete state-name/section-alphabet restrictions and
  class-budget conditions.
"""
import json
import os
import random
import sys
import time
from collections import Counter, defaultdict

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import build_root  # noqa: E402

A = 18
Q = 9


def main():
    t0 = time.time()
    _, r, m = build_root(Q, (0, 3))
    ri = [0] * A
    mi = [0] * A
    for i, x in enumerate(r):
        ri[x] = i
    for i, x in enumerate(m):
        mi[x] = i
    maps = {'H': r, 'h': ri, 'M': m, 'm': mi}

    def comp(p, qv):
        return tuple(p[qv[a]] for a in range(A))

    toks = 'HhMm'
    inv = {'H': 'h', 'h': 'H', 'M': 'm', 'm': 'M'}
    words = []

    def rec(seq):
        words.append(''.join(seq))
        if len(seq) == 4:
            return
        for t in toks:
            if seq and seq[-1] == inv[t]:
                continue
            rec(seq + [t])
    rec([])
    byroot = defaultdict(list)
    for s in words:
        p = tuple(range(A))
        for ch in s:
            p = comp(p, tuple(maps[ch]))
        byroot[p].append(s)
    rels = []
    for rt, lst in byroot.items():
        ref = lst[0]
        invref = ''.join(inv[c] for c in reversed(ref))
        for s in lst[1:]:
            rels.append(s + invref)
    assert len(rels) == 117

    # exact rotation rows from all relators
    rows = []
    for s in rels:
        # emulate g2e make_ops mat for arbitrary word, tracking root
        n = len(s)
        suffix = [tuple(range(A)) for _ in range(n + 1)]
        for j in range(n - 1, -1, -1):
            suffix[j] = comp(tuple(maps[s[j]]), suffix[j + 1])
        assert suffix[0] == tuple(range(A))
        Mrot = [[0] * (2 * A) for _ in range(A)]
        for j, ch in enumerate(s):
            S = suffix[j + 1]
            for a in range(A):
                y = S[a]
                if ch == 'H':
                    Mrot[a][y] += 1
                elif ch == 'h':
                    Mrot[a][ri[y]] -= 1
                elif ch == 'M':
                    Mrot[a][A + y] += 1
                elif ch == 'm':
                    Mrot[a][A + mi[y]] -= 1
        rows.extend([[x % Q for x in row] for row in Mrot])
    unique_rows = sorted({tuple(row) for row in rows})
    Hrows = [r[:A] for r in unique_rows]
    Mrows = [r[A:] for r in unique_rows if any(r[A:])]
    H_nonzero = sum(1 for r in Hrows if any(r))
    S = smith_normal_form(sp.Matrix(Mrows), domain=sp.ZZ)
    diag = [abs(int(S[i, i])) for i in range(min(S.rows, S.cols))
            if int(S[i, i]) != 0]
    # verify kernel basis e_M(x,y)
    Mmat = sp.Matrix(Mrows)
    basis_ok = True
    for (x, y) in [(1, 0), (0, 1), (3, 5), (4, 7)]:
        e = [0] * A
        e[0] = x % Q
        e[1] = (-x) % Q
        e[6] = y % Q
        e[7] = (-y) % Q
        vec = Mmat * sp.Matrix(e)
        if any(int(v) % Q != 0 for v in vec):
            basis_ok = False
    out = {'meta': {
        'script': 'scripts/g2f_q9_full_sections.py',
        'date': '2026-12-17',
        'scope': 'q=9 full P9-valued section-level rotation and V equations',
        'no_shared_docs_modified': True,
    }}
    out['rotation_constraints'] = {
        'relators': len(rels),
        'section_rows': len(rows),
        'unique_rows': len(unique_rows),
        'H_rotation_nonzero_rows': H_nonzero,
        'M_rotation_SNF_diagonal_counts': dict(Counter(str(x) for x in diag)),
        'M_rotation_rank_over_Z9': len(diag),
        'M_rotation_kernel_dim_over_Z9': A - len(diag),
        'kernel_basis_on_pairs_01_67_verified': basis_ok,
        'statement': (
            'e_H in (Z/9)^18 is free; e_M lies in the rank-2 free Z/9 '
            'submodule e_M(0)=-e_M(1), e_M(6)=-e_M(7) (other entries 0). '
            'All length<=8 root relators are already generated by M^2 on '
            'the rotation layer.'),
    }

    # V basis: even-parity-per-mod-3-class span of e_i+e_{i+3}
    gensV = [(1 << i) | (1 << ((i + 3) % 9)) for i in range(9)]
    basisV = []
    piv = []
    for v in gensV:
        w = v
        for b, pv in zip(basisV, piv):
            if (w >> pv) & 1:
                w ^= b
        if w:
            basisV.append(w)
            piv.append(w.bit_length() - 1)
    assert len(basisV) == 6
    NV = 2 * A * 6
    suffix_tables = []
    for s in rels:
        n = len(s)
        suff = [None] * (n + 1)
        suff[n] = tuple(range(A))
        for j in range(n - 1, -1, -1):
            rp = tuple(maps[s[j]])
            suff[j] = tuple(rp[suff[j + 1][a]] for a in range(A))
        suffix_tables.append((s, suff))

    def slot_expr(state, a, rot):
        rr = [0] * 9
        for b, B in enumerate(basisV):
            var = 1 << ((state * A + a) * 6 + b)
            for j in range(9):
                if (B >> j) & 1:
                    rr[j] ^= var
        return rr, rot

    def shift_expr_rows(rr, d):
        return [rr[(k + d) % 9] for k in range(9)]

    def mul_expr(acc, g):
        ar, ad = acc
        gr, gd = g
        return ([ar[j] ^ gr[(j - ad) % 9] for j in range(9)],
                (ad + gd) % Q)

    def inv_expr(g):
        rr, d = g
        return (shift_expr_rows(rr, d), (-d) % Q)

    def token_section_expr(ch, y, rot_sol):
        if ch == 'H':
            return slot_expr(0, y, rot_sol[0][y])
        if ch == 'h':
            src = ri[y]
            return inv_expr(slot_expr(0, src, rot_sol[0][src]))
        if ch == 'M':
            return slot_expr(1, y, rot_sol[1][y])
        if ch == 'm':
            src = mi[y]
            return inv_expr(slot_expr(1, src, rot_sol[1][src]))

    def build_eq_rows(rot_sol):
        erows = []
        for s, suff in suffix_tables:
            for a in range(A):
                acc = ([0] * 9, 0)
                for j, ch in enumerate(s):
                    y = suff[j + 1][a]
                    acc = mul_expr(acc, token_section_expr(ch, y, rot_sol))
                if acc[1] % Q != 0:
                    return None, (s, a, acc[1])
                erows.extend(acc[0])
        return erows, None

    def rank_mod2(erows):
        basis = {}
        for v in erows:
            w = v
            while w:
                p = w.bit_length() - 1
                if p in basis:
                    w ^= basis[p]
                else:
                    basis[p] = w
                    break
        return len(basis)

    def make_eM(x, y):
        e = [0] * A
        e[0] = x % Q
        e[1] = (-x) % Q
        e[6] = y % Q
        e[7] = (-y) % Q
        return e

    rng = random.Random(20261217)
    cases = {
        'zero': ([0] * A, make_eM(0, 0)),
        'binary_g2c_mask': ([1 if a in [0, 1, 2, 4, 6, 8, 10, 12, 14] else 0
                             for a in range(A)], make_eM(0, 0)),
    }
    for i in range(8):
        eH = [rng.randrange(Q) for _ in range(A)]
        eM = make_eM(rng.randrange(Q), rng.randrange(Q))
        cases['random_%d' % i] = (eH, eM)
    results = {}
    for nm, (eH, eM) in cases.items():
        erows, err = build_eq_rows({0: eH, 1: eM})
        if err:
            results[nm] = {'rotation_mismatch': err}
            continue
        rk = rank_mod2(erows)
        results[nm] = {
            'raw_F2_rows': len(erows),
            'rank_F2': rk,
            'kernel_dim': NV - rk,
            'V_variables': NV,
        }
    out['V_part_equations'] = {
        'V_basis_rank': 6,
        'V_variables': NV,
        'sampled_cases': results,
        'observed_rank_set': sorted({v.get('rank_F2') for v in results.values()
                                     if 'rank_F2' in v}),
        'statement': (
            'For all sampled rotation solutions the F2 V-part system has '
            'rank 36 and kernel dimension 180 (out of 216 V variables). '
            'Full P9-valued sections are therefore abundant; the equations '
            'do not impose extra rotation constraints beyond M^2 and leave '
            'large V freedom. State-alphabet/discrete state-name and '
            'class-budget constraints remain the substantive restrictions.'),
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2f_q9_full_sections.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))
    print('rotation rank', len(diag), 'kernel dim', A - len(diag),
          'H nonzero', H_nonzero)
    print('V rank set', out['V_part_equations']['observed_rank_set'])


if __name__ == '__main__':
    main()
