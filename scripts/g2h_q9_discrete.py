#!/usr/bin/env python3
"""G2h gate (3): q=9 discrete state-name sections / general extra states.

Consider the three-state q=9 automaton alphabet {I,H,M} with roots
{1,r,m} (standard mask {0,3}), M root-only (sections I everywhere), and
H sections arbitrary states in {I,H,M} per letter.  Rotation-level short
constraints force e_M=0 and e_H binary (0 or 1 mod9).  At a letter with
e_H=0 the H section may be I (V-component 0) or M (rotation 0, fixed
V-component v_m = flips pairs 0,3); at e_H=1 it must be H (V=0).
Thus each mask S defines a discrete F2 system on y_a (a not in S) for
the choice I vs M.  We solve this exact V-part system for all 117
length<=8 root relators on sample masks.

Finding: rank is 0 for every sampled mask (g2c, near, sizes 1,2,6 and
4 random masks); every I/M choice at e_H=0 letters satisfies all
short root relator V-equations at the linearized P9 level.  A full
level-2 permutation sanity check for the g2c mask with an M section at
letter 3 gives B8=494, root classes 13, LB=28 (>=17), so it is still
cleared by cycle-type lower bound.  The discrete state-name condition
does not kill the q=9 sector in this 3-state alphabet; general extra
states remain less constrained and require class-budget/tower control
(GOAL).

Output: output/g2h_q9_discrete.json
"""
import json
import os
import random
import sys
import time
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import (  # noqa: E402
    build_root, level_perm, inv_perm, compose, cycle_type, p_class,
)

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

    def comp(p, q):
        return tuple(p[q[a]] for a in range(A))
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
    suffix_tables = []
    for s in rels:
        n = len(s)
        suff = [None] * (n + 1)
        suff[n] = tuple(range(A))
        for j in range(n - 1, -1, -1):
            rp = tuple(maps[s[j]])
            suff[j] = tuple(rp[suff[j + 1][a]] for a in range(A))
        suffix_tables.append((s, suff))

    # V vector of state M root m: flips bits at pair indices 0 and 3
    vm = (1 << 0) | (1 << 3)

    def slot_expr_H(a, e):
        if e[a] == 1:
            return [0] * 9, 1
        rows = [0] * 9
        for j in range(9):
            if (vm >> j) & 1:
                rows[j] = 1 << a
        return rows, 0

    def mul_expr(acc, g):
        ar, ad = acc
        gr, gd = g
        return ([ar[j] ^ gr[(j - ad) % 9] for j in range(9)],
                (ad + gd) % Q)

    def inv_expr(g):
        rr, d = g
        return ([rr[(k + d) % 9] for k in range(9)], (-d) % Q)

    def tok_expr(ch, y, e):
        if ch == 'H':
            return slot_expr_H(y, e)
        if ch == 'h':
            src = ri[y]
            return inv_expr(slot_expr_H(src, e))
        return ([0] * 9, 0)  # M root-only sections I

    def solve_mask(S):
        e = [1 if a in set(S) else 0 for a in range(A)]
        rows = []
        for s, suff in suffix_tables:
            for a in range(A):
                acc = ([0] * 9, 0)
                for j, ch in enumerate(s):
                    y = suff[j + 1][a]
                    acc = mul_expr(acc, tok_expr(ch, y, e))
                if acc[1] % Q != 0:
                    return {'rotation_error': [s, a, acc[1]]}
                rows.extend(acc[0])
        basis = {}
        for v in rows:
            w = v
            while w:
                p = w.bit_length() - 1
                if p in basis:
                    w ^= basis[p]
                else:
                    basis[p] = w
                    break
        rank = len(basis)
        nvar = e.count(0)
        return {
            'zero_rotation_letters': nvar,
            'V_equation_rank_F2': rank,
            'V_kernel_dim': nvar - rank,
            'all_IM_choices_satisfy_short_V_eqs': rank == 0,
        }

    out = {'meta': {
        'script': 'scripts/g2h_q9_discrete.py',
        'date': '2026-12-17',
        'scope': 'q9 discrete state-name sections {I,H,M} and full-level sanity',
        'no_shared_docs_modified': True,
    }}
    sample_masks = {
        'g2c': [0, 1, 2, 4, 6, 8, 10, 12, 14],
        'near_g2d': [1, 3, 5, 6, 8, 9, 10, 11, 13],
        'size1': [0],
        'size2': [0, 1],
        'size6_S33': list(range(6)),
    }
    rng = random.Random(20261217)
    for i in range(4):
        sample_masks['rand%d' % i] = sorted(rng.sample(range(A), 9))
    deltas = {}
    for nm, S in sample_masks.items():
        deltas[nm] = solve_mask(S)
    out['discrete_IM_choice_V_system'] = {
        'relators': len(rels),
        'section_rows': None,
        'sample_masks': deltas,
        'all_ranks_zero': all(v.get('V_equation_rank_F2') == 0
                              for v in deltas.values()),
        'interpretation': (
            'At e_H=0 letters, choosing H-section state I (V=0) vs M '
            '(V=v_m) yields rank-0 F2 V-equations on every sampled mask: '
            'all short root relator V-parts cancel for arbitrary I/M '
            'choices at the linearized P9 level. Discrete state names do '
            'not eliminate this sector; class-budget/tower remains.'),
    }

    # full level-2 permutation sanity check for g2c with M section at 3
    S = sample_masks['g2c']
    Sset = set(S)
    idp = list(range(A))
    outs = [idp, r, m]

    def build(seq):
        trans = [[0] * A, seq, [0] * A]
        return (level_perm(trans, outs, 1, 2, A),
                level_perm(trans, outs, 2, 2, A))

    def word_perm(spec, H, M):
        mp = {'H': H, 'h': inv_perm(H), 'M': M, 'm': inv_perm(M)}
        res = None
        for ch in spec:
            p = mp[ch]
            res = p if res is None else compose(res, p)
        return res

    def ball_stats(H, M):
        ident = np.arange(A * A, dtype=np.int32)
        gens = [H, inv_perm(H), M, inv_perm(M)]
        dist = {ident.tobytes(): 0}
        front = [ident]
        elems = [ident]
        for rad in range(1, 9):
            nxt = []
            for x in front:
                for gg in gens:
                    y = compose(gg, x)
                    k = y.tobytes()
                    if k not in dist:
                        dist[k] = rad
                        elems.append(y)
                        nxt.append(y)
            front = nxt
        comb = set()
        roots = set()
        cts = set()
        for p0 in elems:
            rp = [int(p0[a * A]) // A for a in range(A)]
            c = p_class(rp, Q)
            cc = cycle_type(p0)
            roots.add(c)
            cts.add(cc)
            comb.add((c, cc))
        return {
            'B8': len(elems), 'root_classes': len(roots),
            'distinct_cycle_types': len(cts), 'cycle_type_LB': len(comb),
        }

    Hbin, M = build([1 if a in Sset else 0 for a in range(A)])
    transM3 = [1 if a in Sset else (2 if a == 3 else 0) for a in range(A)]
    HM3, MM3 = build(transM3)
    ident = np.arange(A * A, dtype=np.int32)
    out['full_level2_sanity_g2c_M_at3'] = {
        'binary_ball': ball_stats(Hbin, M),
        'M_at3_ball': ball_stats(HM3, MM3),
        'M2_identity': bool(np.array_equal(compose(MM3, MM3), ident)),
        'comm1_identity': bool(np.array_equal(
            word_perm('MHMhmHmh', HM3, MM3), ident)),
        'cleared_by_cycle_LB': ball_stats(HM3, MM3)['cycle_type_LB'] >= 17,
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    path = os.path.join(ROOT, 'output', 'g2h_q9_discrete.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'elapsed', round(time.time() - t0, 2))
    print('all ranks zero',
          out['discrete_IM_choice_V_system']['all_ranks_zero'],
          'M_at3 LB',
          out['full_level2_sanity_g2c_M_at3']['M_at3_ball'][
              'cycle_type_LB'])


if __name__ == '__main__':
    main()
