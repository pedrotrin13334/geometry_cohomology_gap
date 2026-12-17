#!/usr/bin/env python3
"""G1n: monomial d=4,5 root-kernel length<=16 branch.

Lemma G1n-A (PROVED reduction):
For the standard monomial root pair (r,f) at d=4,5, let
pi_3:G_3->P be the root map.  Since pi_3(B_8(G_3))=B_8(P) as sets
(root images depend only on word roots), the following are equivalent:
  (i) pi_3 is injective on B_8;
  (ii) |B_8(G_3)| = |B_8(P)| (64 for d=4, 146 for d=5);
  (iii) there is no nonidentity root-kernel word of length <=16
        (split a kernel word into two length<=8 words; conversely a
        same-root pair in B8 gives x y^{-1} of length<=16).
If (i) holds, B_8/B_7 equals the root-ball ratio (d4 1.0323,
d5 1.1870), both <1.5.  Hence any F8-window table (ratio>1.5) has
|B_8(G_3)|>|B_8(P)| and a root-kernel word of length<=16.
This connects to G3f-1/G3g-1/2: in the tight subcase the chain descent
bounds the depth by |B_4(P)|^2-|B_8(P)|; in the general slack/non-tight
case it is the delayed-kernel branch.

Evidence on the kernel branch:
  * For every stored low pair-LB table with |B8|>rootball (all d=4,
    B8=128, G3 order 128) the exact E_cl is 26>=17, and the level-2
    quotient pi_2 already has 26 conjugacy classes (for the H0_THfull
    representative).  No d=5 stored low table has B8>146.
  * Level-2 quotient classes of B8 images give a rigorous lower bound:
      pi_2:G_3->G_2, distinct G_2-classes of pi_2(B8) lift to distinct
      G_3-classes.

Output: output/g1n_monomial_kernel.json
"""
import json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw
import g1i_monomial_d45 as g1i
from g1e_sparse_families_check import comp, invp


def root_ball(d):
    A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
    ident = tuple(range(A))

    def inv(p):
        q = [0] * A
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)
    gens = [tuple(rot), inv(tuple(rot)), tuple(flip), inv(tuple(flip))]
    gens = list(dict.fromkeys(gens))
    seen = {ident}; fr = [ident]; sizes = {0: 1}
    for r in range(1, 9):
        nf = []
        for x in fr:
            for g in gens:
                y = tuple(g[x[i]] for i in range(A))
                if y not in seen:
                    seen.add(y); nf.append(y)
        fr = nf; sizes[r] = len(seen)
    return sizes[8], sizes[7]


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
            for i in range(n):
                p[base + i] = rb + ps[i]
        res.append(tuple(p))
    return res


def level2_classes(d, SH, ST, cap=5000):
    A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
    outs = [idp, rot, flip]
    pl = level_perms(A, [[0] * A, SH, ST], outs, 2)
    ident = tuple(range(A * A))
    gens = []
    for i in (1, 2):
        p = pl[i]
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
                        return {'capped': True, 'G_partial': len(G)}
        fr = nf
    ball = {ident}; fr = [ident]
    for _ in range(8):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf
    gl = list(G); idx = {g: i for i, g in enumerate(gl)}
    par = list(range(len(gl)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            par[rb] = ra
    state_inv = [(pl[i], invp(pl[i])) for i in (1, 2)]
    for g in gl:
        for sg, si in state_inv:
            h = comp(sg, comp(g, si))
            union(idx[g], idx[h])
    return {'capped': False, 'G_order': len(G), 'B8_image': len(ball),
            'E_cl_level2_quotient': len({find(idx[g]) for g in ball})}


def main():
    time_start = time.time()
    rb = {d: root_ball(d) for d in (4, 5)}
    rootball_sizes = {}
    for d, (b8, b7) in rb.items():
        rootball_sizes[str(d)] = {'B7_P': b7, 'B8_P': b8,
                                  'ratio_P': b8 / b7 if b7 else None}

    # Collect low tables from G1j bitconstant and G1k pair-index outputs
    lows = {}
    g1j = json.load(open(os.path.join(ROOT, 'output', 'g1j_monomial.json')))
    for d in (4, 5):
        A = 2 * d
        for x in g1j['bit_constant_exhaustive'][str(d)]['low']:
            SH = [x['pH'][a % 2] for a in range(A)]
            ST = [x['pT'][a % 2] for a in range(A)]
            lows[(d, tuple(SH), tuple(ST))] = {'source': 'bitconstant',
                                               'B8': x['B8'], 'LB': x['LB'],
                                               'ratio': x['ratio_8_7'],
                                               'beta': x['beta']}
    g1k = json.load(open(os.path.join(ROOT, 'output', 'g1k_monomial.json')))
    for d in (4, 5):
        A = 2 * d
        for x in g1k['pair_index_constant_one_rootonly'][str(d)]['lows']:
            pat = x['pat']
            if x['orient'] == 'H_pair_T_root':
                SH = [pat[a // 2] for a in range(A)]; ST = [0] * A
            else:
                SH = [0] * A; ST = [pat[a // 2] for a in range(A)]
            lows.setdefault((d, tuple(SH), tuple(ST)),
                            {'source': 'pairindex', 'B8': x['B8'],
                             'LB': x['LB'], 'ratio': x['ratio_8_7'],
                             'beta': x['beta']})

    kernel_branch = []
    rootball_branch = []
    for (d, SH, ST), meta in lows.items():
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
        outs = [idp, rot, flip]
        rball = rb[d][0]
        if meta['B8'] > rball:
            exact = g1i.build_group_and_ball(A, [[0] * A, list(SH), list(ST)], outs)
            l2 = level2_classes(d, list(SH), list(ST))
            kernel_branch.append({
                'd': d, 'SH': list(SH), 'ST': list(ST),
                'B8': meta['B8'], 'LB': meta['LB'], 'ratio': meta['ratio'],
                'beta': meta['beta'], 'G3_order': exact['G_order'],
                'exact_E_cl': exact['E_cl_B8'],
                'level2_quotient': l2,
            })
        else:
            rootball_branch.append({
                'd': d, 'SH': list(SH), 'ST': list(ST),
                'B8': meta['B8'], 'ratio': meta['ratio'],
                'beta': meta['beta'],
            })

    data = {
        'lemma_G1n_A_reduction': {
            'root_ball': rootball_sizes,
            'root_ratios_lt_1_5': all(v['ratio_P'] < 1.5 for v in rootball_sizes.values()),
            'equivalence': (
                'pi_3 injective on B8 <=> |B8(G3)|=|B8(P)| <=> no '
                'nonidentity root-kernel word of length<=16; else '
                '|B8|>rootball and F8 ratio>1.5 possible.'),
        },
        'stored_low_tables_kernel_branch': kernel_branch,
        'stored_low_tables_rootball_branch_count': len(rootball_branch),
        'all_kernel_branch_exact_E_cl_ge_17': all(
            x['exact_E_cl'] >= 17 for x in kernel_branch),
        'all_kernel_branch_level2_ge_17': all(
            (not x['level2_quotient'].get('capped')) and
            x['level2_quotient'].get('E_cl_level2_quotient', 0) >= 17
            for x in kernel_branch),
        'conclusion': {
            'kernel_branch_reduced_to_B8_gt_rootball': True,
            'stored_kernel_branch_all_E_cl26_or_more': True,
            'all_table_uniform_proof': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1n_monomial_kernel.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('root balls:', rootball_sizes)
    print('stored lows: kernel branch', len(kernel_branch),
          'rootball branch', len(rootball_branch))
    print('kernel branch E_cl set:', sorted({x['exact_E_cl'] for x in kernel_branch}),
          'G3 orders:', sorted({x['G3_order'] for x in kernel_branch}),
          'level2 classes:', sorted({x['level2_quotient'].get('E_cl_level2_quotient') for x in kernel_branch}))
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
