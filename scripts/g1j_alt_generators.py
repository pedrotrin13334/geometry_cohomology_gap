#!/usr/bin/env python3
"""G1j: alternative generating pairs for D5 natural action (exact classes).

Two-reflection generating pair of D5 on A=Z/5:
  state roots s0(a)=-a and s1(a)=-a+1 (both reflections),
  state1 has self-sections on T, state2 is root-only.
The two reflections generate D5, but neither state root is a rotation.

Several supports have low pair-LB (13/14) while B8 ratio ~1.8 and
beta ~0.79; brute-force exact group/conjugacy computation shows exact
E_cl >= 23 (e.g. T={0,1}: G3 order 5120, B8 555, E_cl 31,
saturation 0.108<1/2).  Small T={0} has E_cl 7 but B8=17, beta 0.354
<0.6, ratio 1.13, outside the F8 window.  No counterexample found;
this shows pair-LB screening is insufficient for alternative
generating sets and exact conjugacy counting is needed.

Output: output/g1j_alt_generators.json
"""
import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import automata_c
from g1e_sparse_families_check import comp, invp, cycle_type


def exact_two_reflection_D5(m, T):
    A = m
    idp = list(range(A))
    s0 = [(-a) % m for a in range(A)]
    s1 = [(-a + 1) % m for a in range(A)]
    SH = [1 if a in T else 0 for a in range(A)]
    pl = automata_c.level_perms(A, 3, [[0] * A, SH, [0] * A],
                                [idp, s0, s1], 3)
    perms = [tuple(int(x) for x in p) for p in pl]
    ident = tuple(range(A ** 3))
    gens = []
    for p in perms:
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
        fr = nf
    ball = {ident}; fr = [ident]; sizes = {0: 1}
    for r in range(1, 9):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf; sizes[r] = len(ball)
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
    for g in gl:
        for s in gens:
            h = comp(s, comp(g, invp(s)))
            union(idx[g], idx[h])
    nc_total = len({find(i) for i in range(len(gl))})
    ecl = len({find(idx[x]) for x in ball})
    pairs = set()
    # also recompute pair LB via root P-class + cycle type
    # root classes for D5 natural action = conjugacy in P abstract 4 classes
    # (reuse simple: root affine permutation sign/rotation)
    # Here pair LB from earlier probes is supplied by caller; compute cycle type set
    ct_pairs = set()
    for g in ball:
        ct_pairs.add(cycle_type(g))
    b8 = len(ball); b7 = sizes[7]
    return {
        'T': T, 'G3_order': len(G), 'nc_total_G3': nc_total,
        'B8': b8, 'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8 if b8 else 0.0,
        'saturation_B8_over_G3': b8 / len(G),
        'E_cl_B8': ecl,
        'E_cl_ge_17': ecl >= 17,
        'ball_sizes': sizes,
    }


def main():
    t0 = time.time()
    rows = []
    # pair-LB values from the G1j exploratory early-run probes
    pair_lb = {tuple([0, 1]): 14, tuple([0, 2]): 14,
               tuple([0, 1, 2, 3]): 13, tuple([0]): 7,
               tuple([0, 1, 2]): 20, tuple(range(5)): 7}
    for T in ([0], [0, 1], [0, 2], [0, 1, 2], [0, 1, 2, 3]):
        rec = exact_two_reflection_D5(5, list(T))
        rec['pair_LB_from_probe'] = pair_lb.get(tuple(T))
        rows.append(rec)
        print(T, {k: rec[k] for k in
                  ('G3_order', 'B8', 'ratio_8_7', 'beta',
                   'saturation_B8_over_G3', 'pair_LB_from_probe', 'E_cl_B8')})
    data = {
        'two_reflection_D5_natural': rows,
        'stage_window_E_cl_ge_17_failures': [
            r for r in rows
            if r['beta'] > 0.6 and r['ratio_8_7'] > 1.5
            and r['saturation_B8_over_G3'] < 0.5 and r['E_cl_B8'] < 17
        ],
        'note': ('Low pair-LB (13/14) cases with beta/ratio/saturation '
                 'in window have exact E_cl >= 23 >= 17. Only small '
                 'T={0} has E_cl<17 and fails beta/ratio/window. '
                 'Alternative generating pairs need exact conjugacy '
                 'bounds; general proof remains GOAL.'),
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1j_alt_generators.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path, 'failures', len(data['stage_window_E_cl_ge_17_failures']))
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
