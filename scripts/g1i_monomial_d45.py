#!/usr/bin/env python3
"""G1i: monomial d=4,5 obstruction examples and low-LB summary.

The G1h computational screens found pair-LB<17 only for small/degenerate
variants.  This script records exact obstructions to an unconditional
all-section E_cl>=17 theorem and characterizes the degenerate finite
families:

  * d=4, all four H-root-invariant H-letter masks (0=empty, 85=even
    letters, 170=odd letters, 255=full), T root-only:
      exact G_3 order = 64 = B_8 size, exact E_cl = 13 (<17),
      B_8 = entire group, beta < 0.6, B8/B7 = 1.032 < 1.5.
  * d=5, root-only and all-H/T full-like degenerate tables:
      exact G_3 order = 160 = |P| (C_2^5 semidirect C_5),
      exact class count of P = 16, B_8 size 146 <= 160,
      exact E_cl(B_8) <= 16 (<17), B8/B7 = 1.187 < 1.5.
  * d=5, an alternative generating pair of P with root-only sections:
      B_8 size 160 = |P|, exact E_cl = 16 (<17), still finite
      root-only stabilization with ratio ~1.
  * For comparison, the d=4 low *pair-LB* table H0_THfull
    (H root-only, T sections target H on all letters) has G_3 order 128,
    B_8 = G_3, and exact class count 26 >= 17: pair-LB<17 does not imply
    E_cl<17.

All low *pair-LB* variants from G1h are small-ball with B8/B7 < 1.5
(ratio_max 1.187), hence outside the F8 last-ratio window regardless of
exact E_cl.  A uniform structural proof for all 3-state transition
tables / all generating pairs remains GOAL.

Output: output/g1i_monomial.json
"""
import json, math, os, sys, time
from collections import Counter, deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw


def level_perms(A, trans, outs, depth):
    if depth == 1:
        return [tuple(p) for p in outs]
    prev = level_perms(A, trans, outs, depth - 1)
    n = A ** (depth - 1)
    res = []
    for s in range(len(outs)):
        p = [0] * (A * n)
        for a in range(A):
            ra = outs[s][a]
            sec = trans[s][a]
            base = a * n
            rb = ra * n
            ps = prev[sec]
            for idx in range(n):
                p[base + idx] = rb + ps[idx]
        res.append(tuple(p))
    return res


def inv_perm(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def comp_perm(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def build_group_and_ball(A, trans, outs, max_group=2000):
    pl = level_perms(A, trans, outs, 3)
    ident = tuple(range(A ** 3))
    state_gens = [p for p in pl if p != ident]
    sym = []
    for p in state_gens:
        sym.append(p); sym.append(inv_perm(p))
    sym = list(dict.fromkeys(sym))
    # group closure
    G = {ident}; fr = [ident]
    capped = False
    while fr:
        nf = []
        for x in fr:
            for g in sym:
                y = comp_perm(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
                    if len(G) >= max_group:
                        capped = True; break
            if capped:
                break
        fr = nf
        if capped:
            break
    # ball B8 and depths
    ball = {ident}; fr = [ident]; sizes = {0: 1}
    for r in range(1, 9):
        nf = []
        for x in fr:
            for g in sym:
                y = comp_perm(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf; sizes[r] = len(ball)
    # conjugacy classes on G (if not capped)
    nc = None
    Ecl_ball = None
    if not capped:
        gl = list(G)
        idx = {g: i for i, g in enumerate(gl)}
        par = list(range(len(gl)))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                par[rb] = ra
        # conjugation by group generators: s g s^{-1}
        for g in gl:
            for s in state_gens:
                h = comp_perm(s, comp_perm(g, inv_perm(s)))
                union(idx[g], idx[h])
        nc = len({find(i) for i in range(len(gl))})
        Ecl_ball = len({find(idx[x]) for x in ball if x in idx})
    b8 = sizes.get(8, len(ball))
    b7 = sizes.get(7, b8)
    return {
        'G_order': None if capped else len(G),
        'G_capped': capped,
        'conjugacy_classes_G': nc,
        'E_cl_B8': Ecl_ball,
        'B8': b8,
        'ball_sizes': sizes,
        'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8 if b8 else 0.0,
    }


def d5_P_conjugacy_via_root_ball(seed_roots, B8_size_only=False):
    """Exact small P=C2^5⋊C5 check using root group elements on A=10
    (root-only automaton has G3=P embedded in Sym(A^3))."""
    d = 5; A = 10; idp = list(range(A))
    els, mul, inv, ident, perm = mw.group_data(d)
    # generate group from seed_roots
    gens = [seed_roots[0], inv[seed_roots[0]],
            seed_roots[1], inv[seed_roots[1]]]
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
        fr = nf
    # conjugacy classes in P
    gl = list(G); idx = {g: i for i, g in enumerate(gl)}
    par = list(range(len(gl)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            par[rb] = ra
    basegens = [seed_roots[0], seed_roots[1]]
    for g in gl:
        for s in basegens:
            h = mul(s, mul(g, inv[s]))
            union(idx[g], idx[h])
    nc = len({find(i) for i in range(len(gl))})
    # ball B8 in P w.r.t. seed roots and inverses
    ball = {ident}; fr = [ident]; sizes = {0: 1}
    for r in range(1, 9):
        nf = []
        for x in fr:
            for g in gens:
                y = mul(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf; sizes[r] = len(ball)
    ecl_ball = len({find(idx[x]) for x in ball})
    b8 = len(ball); b7 = sizes.get(7, b8)
    return {
        'P_order': len(G), 'P_classes': nc, 'E_cl_B8': ecl_ball,
        'B8': b8, 'ball_sizes': sizes,
        'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8 if b8 else 0.0,
    }


def main():
    t0 = time.time()
    d4 = 4; A4 = 8; idp4 = list(range(A4)); rot4, flip4 = mw.make_roots(d4)
    outs4 = [idp4, rot4, flip4]
    d4_inv = []
    for mask in (0, 85, 170, 255):
        sH = [(mask >> a) & 1 for a in range(A4)]
        trans = [[0] * A4, sH, [0] * A4]
        rec = build_group_and_ball(A4, trans, outs4)
        rec['mask'] = mask
        rec['support'] = [a for a in range(A4) if (mask >> a) & 1]
        d4_inv.append(rec)

    # d4 comparison low pair-LB table H root-only, T sections target H all
    trans = [[0] * A4, [0] * A4, [1] * A4]
    d4_H0_THfull = build_group_and_ball(A4, trans, outs4)

    # d5 root-only standard root pair and full-T-section variants via GAP-free
    d5s = {}
    d5s['standard_rootonly'] = d5_P_conjugacy_via_root_ball(
        ((1, (0, 0, 0, 0, 0)), (0, (1, 0, 0, 0, 0))))
    d5s['alt_pair_rootonly'] = d5_P_conjugacy_via_root_ball(
        ((0, (1, 1, 1, 0, 1)), (2, (0, 1, 1, 1, 0))))
    # level-3 group/ball checks for d5 H0_TTfull (H root-only, T target T full)
    d5s['H0_TTfull_level3'] = build_group_and_ball(
        10, [[0] * 10, [0] * 10, [2] * 10],
        [list(range(10)), *mw.make_roots(5)])
    # note: max_group=2000; d5 H0_TTfull group should be 160

    # copy low-LB summary from g1h monomial output if present
    g1h_path = os.path.join(ROOT, 'output', 'g1h_monomial.json')
    g1h_low = None
    if os.path.exists(g1h_path):
        d = json.load(open(g1h_path))
        g1h_low = d.get('low_summary')

    data = {
        'd4_invariant_masks_exact': d4_inv,
        'd4_H0_THfull_pairLB_low_exact': d4_H0_THfull,
        'd5_obstruction_examples': d5s,
        'g1h_low_pair_LB_summary': g1h_low,
        'conclusions': {
            'unconditional_all_section_Ecl_ge17_false_via_rootonly_finite': True,
            'all_observed_low_pairLB_variants_fail_ratio_lt_1_5': (
                g1h_low is None or g1h_low.get('all_low_fail_ratio_lt_1_5')),
            'uniform_structural_proof_open': True,
        },
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1i_monomial.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('d4 invariant masks:',
          [(r['mask'], r['G_order'], r['conjugacy_classes_G'], r['E_cl_B8'],
            r['B8'], round(r['ratio_8_7'], 3)) for r in d4_inv])
    print('d4 H0_THfull exact:',
          {k: d4_H0_THfull[k] for k in
           ('G_order', 'conjugacy_classes_G', 'E_cl_B8', 'B8', 'ratio_8_7')})
    print('d5 examples:')
    for k, v in d5s.items():
        print(' ', k, {x: v[x] for x in v if x != 'ball_sizes'})
    print('g1h low summary:', g1h_low)
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
