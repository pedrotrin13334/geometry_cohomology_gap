#!/usr/bin/env python3
"""G2e: exponent of J_2, sharpened small-order abelian edge lists, and
explicit q=5 order-10 edge examples.

Part A (PROVED certificate):
  For q in {5,9,11}, P_q = V ⋊ C_q with V the even-flip normal
  elementary abelian 2-group.  Compute element-order distributions,
  verify V rank and that every element with nonzero rotation has order
  dividing q, so exp(P_q) = lcm(2,q) = 2q (10,18,22).  Since
  J_2 <= P_q^A with identity top permutation, elements of J_2 multiply
  coordinatewise and g^n is componentwise; hence exp(J_2) | 2q.
  If chi(H)^q != 1 and ord(chi(H)) <= 16 for a state H whose root is a
  rotation generator, then ord(chi(H)^q) = n/gcd(n,q) divides 2q.
  Enumerating n <= 16 gives the sharpened edge sets:
      q=5: {2,10}; q=9: {2,6}; q=11: {2}.

Part B (COMPUTATIONAL exact GAP):
  q=5 two-state example H(root r, sections M everywhere), M(root m,
  sections identity):
      |G_2| = 160, G_2^ab = [2,5], ord(H)=10, ord(H_ab image)=10,
      exact E_cl(B_8)=16, B_7=158, B_8=160 (saturated), G_3=160
  (levels stabilize at level 2).  A second variant H sections M on even
  letters has |G_2|=2560, Ab=[2,5], exact E_cl=18 > 16.
  Also record the root-identity extra-state example (root-only P states
  plus T with root 1, sections M everywhere) giving Ab=[2,5].

Output: output/g2e_small_order_edges.json
"""
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import (  # noqa: E402
    build_root, level_perm, inv_perm, cycle_type, p_class,
)


def root_group_data(q, maskpair):
    A, r, m = build_root(q, maskpair)

    def inv_list(p):
        z = [0] * A
        for i, x in enumerate(p):
            z[x] = i
        return z
    ri, mi = inv_list(r), inv_list(m)
    gens = [(r, ri), (ri, r), (m, mi), (mi, m)]
    ident = tuple(range(A))
    seen = {ident: 0}
    front = [ident]
    elems = [ident]
    while front:
        nxt = []
        for x in front:
            for g, _gi in gens:
                y = tuple(g[a] for a in x)
                if y not in seen:
                    seen[y] = seen[x] + 1
                    nxt.append(y)
                    elems.append(y)
        front = nxt

    def perm_order(p):
        seen2 = [False] * A
        o = 1
        for i in range(A):
            if not seen2[i]:
                j = i
                l = 0
                while not seen2[j]:
                    seen2[j] = True
                    j = p[j]
                    l += 1
                o = math.lcm(o, l)
        return o

    orders = Counter(perm_order(p) for p in elems)
    rot_nonzero_orders = Counter()
    v_size = 0
    for p in elems:
        d = (p[0] // 2) % q
        if d == 0:
            v_size += 1
        else:
            rot_nonzero_orders[perm_order(p)] += 1
    expP = 1
    for o in orders:
        expP = math.lcm(expP, o)
    # allowed small orders n<=16 with n not dividing q and n/gcd(n,q)|expP
    allowed = []
    for n in range(1, 17):
        # chi(H)^q != 1  <=>  n does not divide q
        if q % n == 0:
            continue
        rpart = n // math.gcd(n, q)
        if expP % rpart == 0:
            allowed.append(n)
    return {
        'q': q, 'maskpair': list(maskpair), 'A': A,
        'P_order': len(elems),
        'V_rank_log2': int(round(math.log2(v_size))),
        'V_size': v_size,
        'diameter_h_m': max(seen.values()),
        'exponent_P': expP,
        'element_order_distribution': dict(sorted(orders.items())),
        'nonzero_rotation_order_distribution': dict(sorted(rot_nonzero_orders.items())),
        'J2_exponent_divides': expP,
        'sharpened_small_orders_le16_with_chiHq_nontrivial': allowed,
    }


# ---------- q=5 edge constructions ----------

def root_only(p, A):
    arr = np.empty(A * A, dtype=np.int32)
    for a in range(A):
        for b in range(A):
            arr[a * A + b] = p[a] * A + b
    return arr


def build_H_general(r, Smap, A):
    arr = np.empty(A * A, dtype=np.int32)
    for a in range(A):
        for b in range(A):
            arr[a * A + b] = r[a] * A + Smap[a][b]
    return arr


def section_state(sigma_list, A):
    arr = np.empty(A * A, dtype=np.int32)
    for a in range(A):
        for b in range(A):
            arr[a * A + b] = a * A + sigma_list[a][b]
    return arr


def python_ball_stats(H, M, q, A):
    ident = np.arange(A * A, dtype=np.int32)
    gens = [H, inv_perm(H), M, inv_perm(M)]
    dist = {ident.tobytes(): 0}
    front = [ident]
    elems = [ident]
    sizes = {}
    for rad in range(1, 9):
        nxt = []
        for x in front:
            for g in gens:
                y = g[x]
                key = y.tobytes()
                if key not in dist:
                    dist[key] = rad
                    elems.append(y)
                    nxt.append(y)
        front = nxt
        sizes[rad] = len(elems)
    comb = set()
    roots = set()
    cts = set()
    for p in elems:
        rp = [int(p[a * A]) // A for a in range(A)]
        c = p_class(rp, q)
        cc = cycle_type(p)
        roots.add(c)
        cts.add(cc)
        comb.add((c, cc))
    return {
        'B7': sizes.get(7), 'B8': sizes.get(8),
        'ball_sizes': sizes,
        'root_classes': len(roots),
        'distinct_cycle_types': len(cts),
        'cycle_type_LB': len(comb),
    }


def gap_exact_and_ab(gens_list, n_generators_names=None, timeout=40):
    lines = ['SizeScreen([1000,100000]);;']
    names = []
    for i, p in enumerate(gens_list):
        nm = 'g%d' % i
        names.append(nm)
        lines.append('%s:=PermList(%s);;' % (nm, [int(x) + 1 for x in p]))
    lines.append('G:=Group(%s);;' % ','.join(names))
    lines += [
        'id:=One(G);; gs:=[];; for x in [%s] do Add(gs,x); Add(gs,x^-1); od;;' % ','.join(names),
        'ball:=[id];; bset:=Set([id]);; front:=[id];;',
        'for rad in [1..8] do new:=[];',
        '  for x in front do for g in gs do y:=g*x;',
        '    if not y in bset then AddSet(bset,y); Add(ball,y); Add(new,y); fi;',
        '  od; od; front:=new; od;',
        'cl:=ConjugacyClasses(G);; cnt:=0;;',
        'for c in cl do if not Intersection(AsList(c),bset)=[] then cnt:=cnt+1; fi; od;',
        'phi:=MaximalAbelianQuotient(G);; hq:=Image(phi,g0);;',
        'Print("ROWEXACT ",Length(ball)," ",Length(cl)," ",cnt," ",Size(G),'
        ' " ",AbelianInvariants(G)," ",Order(g0)," ",Order(hq),"\\n");',
        'QUIT;',
    ]
    path = tempfile.mktemp(suffix='.g')
    with open(path, 'w') as f:
        f.write('\n'.join(lines))
    try:
        out = subprocess.run(['gap', '-q', path], capture_output=True,
                             text=True, timeout=timeout)
        rows = [l for l in out.stdout.splitlines() if l.startswith('ROWEXACT')]
        return rows[-1] if rows else {'error': out.stdout[-300:]}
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
        'script': 'scripts/g2e_small_order_edges.py',
        'date': '2026-12-17',
        'note': 'G2e exponent bound, sharpened edge lists, q=5 order-10 edge audit; no shared docs edited.',
    }}
    seeds = [(5, (0, 1)), (9, (0, 3)), (11, (0, 1))]
    out['root_group_exponents_and_edge_lists'] = {
        str(q): root_group_data(q, mp) for q, mp in seeds
    }

    # q=5 explicit edge examples
    q = 5
    A, r, m = build_root(q, (0, 1))
    idp = list(range(A))
    Mstd = root_only(m, A)
    q5_examples = {}
    # H sections M everywhere
    H_allM = build_H_general(r, [m] * A, A)
    py = python_ball_stats(H_allM, Mstd, q, A)
    gap = gap_exact_and_ab([H_allM, Mstd], timeout=40)
    # level3 check (transitions: I->I, H->M, M->I; root outputs id,r,m)
    trans3 = [[0] * A, [2] * A, [0] * A]
    outs3 = [idp, r, m]
    H3 = level_perm(trans3, outs3, 1, 3, A)
    M3 = level_perm(trans3, outs3, 2, 3, A)
    level3_gap = gap_exact_and_ab([H3, M3], timeout=60)
    # parse level3 only size/ab quickly via a tiny separate call avoiding classes?
    q5_examples['H_sections_M_all'] = {
        'description': 'H root r, H-sections M on every letter; M root m root-only.',
        'python_ball': py,
        'gap_level2_exact': gap,
        'gap_level3_full_audit': level3_gap,
    }
    # H sections M on even letters (0,2,4,6,8)
    H_evenM = build_H_general(r, [m if a % 2 == 0 else idp for a in range(A)], A)
    py2 = python_ball_stats(H_evenM, Mstd, q, A)
    gap2 = gap_exact_and_ab([H_evenM, Mstd], timeout=60)
    q5_examples['H_sections_M_even_letters'] = {
        'description': 'H root r, H-sections M on even letters only; M root m root-only.',
        'python_ball': py2,
        'gap_level2_exact': gap2,
    }
    # root-identity extra state example: root-only P states Hr,Mm plus T
    # with root identity and sections M everywhere
    Hr = root_only(r, A)
    Mm = root_only(m, A)
    T_id = section_state([m] * A, A)
    gap3 = gap_exact_and_ab([Hr, Mm, T_id], timeout=40)
    q5_examples['root_identity_extra_state'] = {
        'description': 'root-only states of roots r,m plus T with root identity and M-sections everywhere.',
        'gap_exact': gap3,
    }
    # root-only extra V state batch summary (no C2 observed in selected cases)
    out['q5_small_order_edge_examples'] = q5_examples
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    out_path = os.path.join(ROOT, 'output', 'g2e_small_order_edges.json')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', out_path, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
