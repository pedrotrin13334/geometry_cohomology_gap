#!/usr/bin/env python3
"""Relative conjugacy-entropy profile of the uniform level-3 ball.

For the monolithic examples (longrun_03/04, counterex_03/11, 35172, dcd13),
compute for X uniform on B_8:
  H(Y)  class entropy of G_3,
  H(D)  quotient Q-class entropy,
  H(Y|D), H(C) coset entropy, H(C|D), H(Y|C), H(C|Y), H(D|C),
using the split-extension coset decomposition relative to M.
"""
import collections, json, math, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group, class_ids
from ball_affine_orbit_incidence_audit_p3 import gap_split_data_generic
OUT = os.path.join(ROOT, 'output')


def entropy(counter):
    N = sum(counter.values())
    if N <= 0: return 0.0
    return -sum((v / N) * math.log(v / N) for v in counter.values() if v)


def joint_entropy(pairs):
    c = collections.Counter(pairs)
    return entropy(c)


def profile(name, tr, ou, A):
    t0 = time.time()
    orderM, orderH, M, H = gap_split_data_generic(tr, ou, A)
    elems, idx, genset = build_group(tr, ou, A, m=3, order_cap=60000)
    order = len(elems)
    ident = tuple(range(A ** 3)); ii = idx[ident]
    M_idx = [idx[m] for m in M]

    def coset_key(ri):
        g = elems[ri]
        return frozenset(idx[ir.compose(g, elems[mi])] for mi in M_idx)
    start = coset_key(ii)
    ck = {start: 0}; cosets = [start]; reps = [ii]; fr = [ii]
    while fr:
        nxt = []
        for ri in fr:
            g = elems[ri]
            for s in genset:
                hi = idx[ir.compose(s, g)]
                key = coset_key(hi)
                if key not in ck:
                    ck[key] = len(cosets); cosets.append(key); reps.append(hi); nxt.append(hi)
        fr = nxt
    ncos = len(cosets)
    coset_of = [-1] * order
    for ci, key in enumerate(cosets):
        for ei in key: coset_of[ei] = ci
    # Q classes on cosets
    qpar = list(range(ncos))
    def qfind(x):
        while qpar[x] != x:
            qpar[x] = qpar[qpar[x]]; x = qpar[x]
        return x
    def qunion(a, b):
        ra, rb = qfind(a), qfind(b)
        if ra != rb: qpar[rb] = ra
    invgens = [ir.inv_perm(g) for g in genset]
    for ci in range(ncos):
        g = elems[reps[ci]]
        for s, si in zip(genset, invgens):
            cj = coset_of[idx[ir.compose(ir.compose(s, g), si)]]
            qunion(ci, cj)
    qmp = {}; q_of_coset = []
    for ci in range(ncos):
        r = qfind(ci)
        if r not in qmp: qmp[r] = len(qmp)
        q_of_coset.append(qmp[r])
    # ball B8
    statep = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
    sym = list(dict.fromkeys(statep + [ir.inv_perm(p) for p in statep]))
    ball = {ii}; fr = [ii]
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems[xi]
            for g in sym:
                yi = idx[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
    gcid, ng = class_ids(elems, idx, genset)
    Ys, Cs, Ds = [], [], []
    for ei in ball:
        Ys.append(int(gcid[ei]))
        ci = coset_of[ei]
        Cs.append(ci)
        Ds.append(q_of_coset[ci])
    HY = entropy(collections.Counter(Ys))
    HD = entropy(collections.Counter(Ds))
    HC = entropy(collections.Counter(Cs))
    H_YD = joint_entropy(zip(Ys, Ds))
    H_YC = joint_entropy(zip(Ys, Cs))
    H_DC = joint_entropy(zip(Ds, Cs))
    H_YDC = joint_entropy(zip(Ys, Ds, Cs))
    res = {
        'status': 'OK', 'name': name, 'A': A, 'order_G': order,
        'order_M': orderM, 'order_Q': ncos, 'num_Q_classes': len(qmp),
        'ball': len(ball), 'num_classes_G': ng,
        'E_cl_B8': len(set(Ys)),
        'H_Y': HY, 'H_D': HD, 'H_C': HC,
        'H_Y_given_D': H_YD - HD,
        'H_C_given_D': H_DC - HD,
        'H_Y_given_C': H_YC - HC,
        'H_C_given_Y': H_YC - HY,
        'H_D_given_Y': H_YD - HY,
        'H_Y_given_DC': H_YDC - H_DC,
        'H_C_given_DY': H_YDC - H_YD,
        'H_ge_log17': HY >= math.log(17),
        'elapsed': round(time.time() - t0, 2),
    }
    return res


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    byname = {u['name']: u for u in uniq}
    er = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
    bycore = {r['core_id']: r for r in er['ranked_unsaturated_exact_l3']}
    targets = [
        ('longrun_03', byname['longrun_03_d7a1e5a3']),
        ('longrun_04', byname['longrun_04_14d9a2ab']),
        ('counterex_03', byname['counterex_03_27537034']),
        ('counterex_11', byname['counterex_11_f8945264']),
        ('35172bffeb7b', {'trans': bycore['35172bffeb7b']['core_trans'],
                          'out': bycore['35172bffeb7b']['core_out'],
                          'A': bycore['35172bffeb7b']['A']}),
        ('dcd13be98ecf', {'trans': bycore['dcd13be98ecf']['core_trans'],
                          'out': bycore['dcd13be98ecf']['core_out'],
                          'A': bycore['dcd13be98ecf']['A']}),
    ]
    recs = []
    for name, u in targets:
        print('START', name, flush=True)
        r = profile(name, u['trans'], u['out'], u['A'])
        print(name, {k: round(v, 4) if isinstance(v, float) else v for k, v in r.items() if k not in ('name', 'status')}, flush=True)
        recs.append(r)
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'elapsed_seconds': round(time.time() - t0, 2), 'records': recs}
    json.dump(out, open(os.path.join(OUT, 'relative_conjugacy_entropy_profile.json'), 'w'), indent=1)
    print('wrote relative_conjugacy_entropy_profile.json')


if __name__ == '__main__':
    main()
