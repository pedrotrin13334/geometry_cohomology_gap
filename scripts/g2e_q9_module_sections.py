#!/usr/bin/env python3
"""G2e: q=9 exact Z/9 rotation-relation module and mod-3 degeneracy audit.

For the standard q=9 seed mask {0,3}:
  1. Exact Z/9 row-module lattices of rotation-section functionals for
     short relators M^2, [M,M^H]; short + H^9; and all long relators
     (H^9, commutators k=1..8, three residue-class module products).
     Smith normal form of the lifted integer lattice determines ranks and
     membership over Z/9.
  2. Identifies the one extra Z/9 direction missed by short + H^9
     (supplied by comm k=3 and the three module products; already present
     mod 3), constructs an explicit mod-3 witness and a mod-9 lift.
  3. Verifies at full level-2 permutation level that the H-section
     rotation-only model is exact there (sections lie in <r>), and that
     [M,M^{H^3}] is a nonidentity order-9 kernel element with the
     predicted kappa vector on the g2c binary mask.
  4. Records the mod-3 visibility on binary H-section masks.

Output: output/g2e_q9_module_sections.json
"""
import json
import os
import random
import sys
import time
from collections import Counter

import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form, hermite_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import (  # noqa: E402
    build_root, level_perm, inv_perm, compose, power_perm,
)

Q = 9
MASKPAIR = (0, 3)


def make_ops():
    A, rp, mp = build_root(Q, MASKPAIR)

    def inv_list(p):
        z = [0] * A
        for i, x in enumerate(p):
            z[x] = i
        return z
    ri, mi = inv_list(rp), inv_list(mp)
    root = {'H': rp, 'h': ri, 'M': mp, 'm': mi}

    def comp(p1, p2):
        return [p1[p2[i]] for i in range(A)]

    def sec(tok, y):
        if tok == 'H':
            return (0, y, 1)
        if tok == 'h':
            return (0, ri[y], -1)
        if tok == 'M':
            return (1, y, 1)
        if tok == 'm':
            return (1, mi[y], -1)

    def mat(spec):
        toks = list(spec)
        n = len(toks)
        suffix = [list(range(A)) for _ in range(n + 1)]
        for j in range(n - 1, -1, -1):
            suffix[j] = comp(root[toks[j]], suffix[j + 1])
        M = [[0] * (2 * A) for _ in range(A)]
        for j, t in enumerate(toks):
            S = suffix[j + 1]
            for a in range(A):
                typ, vi, sg = sec(t, S[a])
                col = (0 if typ == 0 else A) + vi
                M[a][col] += sg
        return M, tuple(suffix[0])

    return A, mat


def rows_of(mat, A, spec, mod=Q):
    M, rt = mat(spec)
    assert rt == tuple(range(A)), ('root not identity', spec)
    return [[x % mod for x in row] for row in M]


def lattice_data(rows_list, ncols):
    L = rows_list + [[Q if i == j else 0 for j in range(ncols)]
                     for i in range(ncols)]
    S = smith_normal_form(sp.Matrix(L).T, domain=sp.ZZ)
    invf = [int(S[i, i]) for i in range(min(S.shape))]
    cnt = Counter(invf)
    # rank of row module over Z/9 = # invariant factor 1 (direct summand rank)
    rank_free = cnt.get(1, 0) + cnt.get(3, 0) * 0 + cnt.get(9, 0) * 0
    # careful: the row module is the lattice modulo 9; count non-9 factors
    rank_module = sum(v for k, v in cnt.items() if k != Q)
    H = hermite_normal_form(sp.Matrix(L).T)
    return {
        'snf_factor_counts': {str(k): v for k, v in sorted(cnt.items())},
        'quotient_order': __import__('math').prod(invf),
        'rank_module_over_Z9': rank_module,
        'Hinv': H.inv(),
    }


def in_lattice(Hinv, v):
    x = Hinv * sp.Matrix(v)
    return all(sp.fraction(sp.nsimplify(val))[1] == 1 for val in x)


def rank_mod3(rows_list, ncols):
    M = [[x % 3 for x in row] for row in rows_list]
    rr = 0
    for c in range(ncols):
        p = None
        for i in range(rr, len(M)):
            if M[i][c] % 3:
                p = i
                break
        if p is None:
            continue
        M[rr], M[p] = M[p], M[rr]
        ip = pow(M[rr][c], -1, 3)
        row = M[rr] = [(v * ip) % 3 for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] % 3:
                fac = M[i][c] % 3
                M[i] = [(M[i][j] - fac * row[j]) % 3 for j in range(ncols)]
        rr += 1
        if rr == len(M):
            break
    return rr


def solve_mod3(A_rows, rhs):
    """Return one solution x of A_rows * x = rhs over F_3, or None."""
    n = len(A_rows[0])
    M = [[x % 3 for x in row] + [rhs[i] % 3] for i, row in enumerate(A_rows)]
    rr = 0
    pivs = []
    for c in range(n):
        p = None
        for i in range(rr, len(M)):
            if M[i][c] % 3:
                p = i
                break
        if p is None:
            continue
        M[rr], M[p] = M[p], M[rr]
        ip = pow(M[rr][c], -1, 3)
        row = M[rr] = [(v * ip) % 3 for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] % 3:
                fac = M[i][c] % 3
                M[i] = [(M[i][j] - fac * row[j]) % 3 for j in range(n + 1)]
        pivs.append(c)
        rr += 1
        if rr == len(M):
            break
    for i in range(rr, len(M)):
        if M[i][n] % 3:
            return None
    x = [0] * n
    for i, c in enumerate(pivs):
        x[c] = M[i][n] % 3
    return x


def full_perm_word(spec, H, M):
    Hinv = inv_perm(H)
    Minv = inv_perm(M)
    mp = {'H': H, 'h': Hinv, 'M': M, 'm': Minv}
    res = None
    for ch in spec:
        perm = mp[ch]
        res = perm if res is None else compose(res, perm)
    return res


def perm_order_arr(p):
    n = len(p)
    seen = np.zeros(n, dtype=bool)
    o = 1
    import math
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = int(p[j])
                l += 1
            o = math.lcm(o, l)
    return o


def kappa_of_level2_element(P, A, q=Q):
    """For an element with identity root, read rotation part of sections."""
    kvec = []
    for a in range(A):
        secperm = [int(P[a * A + b]) - a * A for b in range(A)]
        e = (secperm[0] // 2) % q
        # verify it is rotation r^e (rotation on A letters)
        expected = list(range(A))
        for _ in range(e):
            expected = [(x // 2 + 1) % q * 2 + x % 2 for x in expected]
        kvec.append(e if secperm == expected else None)
    return kvec


def build_level2_binary_mask(S):
    A, rp, mp = build_root(Q, MASKPAIR)
    idp = list(range(A))
    Sset = set(S)
    trans = [[0] * A,
             [1 if a in Sset else 0 for a in range(A)],
             [0] * A]
    H = level_perm(trans, [idp, rp, mp], 1, 2, A)
    M = level_perm(trans, [idp, rp, mp], 2, 2, A)
    return A, H, M


def main():
    t0 = time.time()
    A, mat = make_ops()
    ncols = 2 * A
    out = {'meta': {
        'script': 'scripts/g2e_q9_module_sections.py',
        'date': '2026-12-17',
        'q': 9,
        'maskpair': list(MASKPAIR),
        'note': 'G2e q=9 Z/9 relation module / mod-3 degeneracy audit; no shared docs edited.',
    }}
    short_specs = ['MM', 'M' + 'HMh' + 'm' + 'Hmh']
    short = []
    for s in short_specs:
        short += rows_of(mat, A, s)
    H9spec = 'H' * Q
    H9 = rows_of(mat, A, H9spec)
    long_specs = {}
    long_specs['H9'] = H9
    for k in range(1, Q):
        sp_k = 'M' + ('H' * k) + 'M' + ('h' * k) + 'm' + ('H' * k) + 'm' + ('h' * k)
        long_specs[f'comm{k}'] = rows_of(mat, A, sp_k)
    for r in range(3):
        spec = ''.join(('H' * i) + 'M' + ('h' * i) for i in range(r, Q, 3))
        long_specs[f'modprod{r}'] = rows_of(mat, A, spec)

    L_short = lattice_data(short, ncols)
    L_shortH9 = lattice_data(short + H9, ncols)
    all_long_rows = list(short) + H9
    for k in range(1, Q):
        all_long_rows += long_specs[f'comm{k}']
    for r in range(3):
        all_long_rows += long_specs[f'modprod{r}']
    L_all = lattice_data(all_long_rows, ncols)

    out['lattice_modules'] = {
        'short': {k: v for k, v in L_short.items() if k != 'Hinv'},
        'short_first': {'rank_mod3_rows': rank_mod3(short, ncols)},
        'short_plus_H9': {k: v for k, v in L_shortH9.items() if k != 'Hinv'},
        'short_plus_H9_first': {
            'rank_mod3_rows': rank_mod3(short + H9, ncols)},
        'all_long_relators': {k: v for k, v in L_all.items() if k != 'Hinv'},
        'all_long_relators_first': {
            'rank_mod3_rows': rank_mod3(all_long_rows, ncols)},
        'extra_rank_of_all_long_over_short_plus_H9':
            L_all['rank_module_over_Z9'] - L_shortH9['rank_module_over_Z9'],
    }
    # Membership table of individual long relators in short and short+H9
    membership = {}
    for name, rs in long_specs.items():
        membership[name] = {
            'in_short_module':
                all(in_lattice(L_short['Hinv'], row) for row in rs),
            'in_short_plus_H9_module':
                all(in_lattice(L_shortH9['Hinv'], row) for row in rs),
        }
    out['relator_membership'] = membership

    # Explicit mod-3 witness and mod-9 lift
    B = sp.Matrix(short + H9)
    ns = B.applyfunc(lambda x: x % 3).nullspace()
    comm3 = sp.Matrix(long_specs['comm3'])
    chosen = None
    for idx, e in enumerate(ns):
        ev = [int(x) % 3 for x in (comm3 * e)]
        if any(ev):
            chosen = (idx, e, ev)
            break
    assert chosen is not None
    idx, e_sp, ev_mod3 = chosen
    e0vec = [int(x) % 3 for x in e_sp]
    # lift: e = e0 + 3 e1 with B e = 0 mod 9
    Be0 = B * sp.Matrix(e0vec)
    assert all(int(x) % 3 == 0 for x in Be0)
    d = [(int(x) // 3) % 3 for x in Be0]
    A3 = [[int(x) % 3 for x in row] for row in (short + H9)]
    e1vec = solve_mod3(A3, [(-x) % 3 for x in d])
    assert e1vec is not None
    evec = [(e0vec[i] + 3 * e1vec[i]) % Q for i in range(ncols)]
    assert all(int(x) % 9 == 0 for x in B * sp.Matrix(evec))
    comm3_val = [int(x) % Q for x in comm3 * sp.Matrix(evec)]
    H9_val = [int(x) % Q for x in sp.Matrix(H9) * sp.Matrix(evec)]
    out['explicit_mod3_witness_and_mod9_lift'] = {
        'nullspace_index': idx,
        'mod3_witness_e_nonzero': [(i, x) for i, x in enumerate(e0vec) if x],
        'mod3_comm3_value': [(a, x) for a, x in enumerate(ev_mod3) if x],
        'mod9_lift_nonzero': [(i, x) for i, x in enumerate(evec) if x],
        'mod9_H9_value_zero': not any(H9_val),
        'mod9_comm3_value': comm3_val,
        'mod9_comm3_nonzero': any(comm3_val),
        'binary_interpretation': (
            'e_H supported on letters 0 and 6 (same residue class mod3, '
            'pairs 0 and 3) with opposite values; e_M=0; H^9 kappa vanishes '
            'while [M,M^{H^3}] kappa is nonzero.'),
    }

    # Binary H-section evaluation of comm3 and modprod
    mats = {'H9': mat(H9spec)[0],
            'comm3': mat(
                'M' + 'H' * 3 + 'M' + 'h' * 3 + 'm' + 'H' * 3 + 'm' + 'h' * 3)[0],
            'modprod0': mat(
                ''.join(('H' * i) + 'M' + ('h' * i) for i in range(0, Q, 3)))[0]}

    def kappa_matrix(Mm, evec):
        return [sum(row[j] * evec[j] for j in range(2 * A)) % Q for row in Mm]
    rng = random.Random(20261217)
    nz = Counter()
    n_trials = 200
    for _ in range(n_trials):
        e = [0] * (2 * A)
        for a in range(A):
            e[a] = rng.randrange(2)
        if any(kappa_matrix(mats['comm3'], e)):
            nz['comm3_nonzero_mod9'] += 1
        if any(kappa_matrix(mats['modprod0'], e)):
            nz['modprod0_nonzero_mod9'] += 1
    g2c_mask = [0, 1, 2, 4, 6, 8, 10, 12, 14]
    e_mask = [0] * (2 * A)
    for a in g2c_mask:
        e_mask[a] = 1
    out['binary_H_section_visibility'] = {
        'n_random_binary_masks': n_trials,
        'counts_nonzero_mod9': dict(nz),
        'g2c_mask': g2c_mask,
        'g2c_mask_kappa_H9': kappa_matrix(mats['H9'], e_mask),
        'g2c_mask_kappa_comm3': kappa_matrix(mats['comm3'], e_mask),
        'g2c_mask_kappa_modprod0': kappa_matrix(mats['modprod0'], e_mask),
        'comm3_rows_6_7_coefficients_on_e_H': {
            'row6': [(j, mats['comm3'][6][j] % Q) for j in range(A)
                     if mats['comm3'][6][j] % Q],
            'row7': [(j, mats['comm3'][7][j] % Q) for j in range(A)
                     if mats['comm3'][7][j] % Q],
        },
    }

    # Full level-2 permutation verification for the g2c binary mask
    A2, H, M = build_level2_binary_mask(g2c_mask)
    comm3_spec = 'M' + 'H' * 3 + 'M' + 'h' * 3 + 'm' + 'H' * 3 + 'm' + 'h' * 3
    Pcomm = full_perm_word(comm3_spec, H, M)
    ident = np.arange(A2 * A2, dtype=np.int32)
    kfull = kappa_of_level2_element(Pcomm, A2, Q)
    M2spec = 'MM'
    comm1spec = 'M' + 'HMh' + 'm' + 'Hmh'
    out['full_level2_permutation_check_g2c_mask'] = {
        'mask': g2c_mask,
        'M2_identity': bool(np.array_equal(
            power_perm(M, 2), ident)),
        'comm1_identity': bool(np.array_equal(
            full_perm_word(comm1spec, H, M), ident)),
        'comm3_identity': bool(np.array_equal(Pcomm, ident)),
        'comm3_order': int(perm_order_arr(Pcomm)),
        'comm3_kappa_vector_from_permutation': kfull,
        'comm3_kappa_matches_rotation_model':
            (kfull == kappa_matrix(mats['comm3'], e_mask)),
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    out_path = os.path.join(ROOT, 'output', 'g2e_q9_module_sections.json')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', out_path, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
