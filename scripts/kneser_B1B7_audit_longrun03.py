#!/usr/bin/env python3
"""Kneser sumset audit for B1*B7 factorization on longrun_03.

For each Q-class representative coset hM and each pair of B1/B7 source
cosets whose product is hM, compute the affine coordinate sets in M,
their sumset S, the period subgroup H of S, and the Kneser lower bound
|S| >= |A'|+|B|-|H|. Convert the lower bound into a T_h-coset and class
bound via Lemma 13'.
"""
import collections, json, math, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group
from split_affine_orbit_audit_longrun03 import (
    gap_split_data, build_m_coords, mat_from_perm_conj, mat_apply,
    span_basis, subspace_set)
OUT = os.path.join(ROOT, 'output')


def vadd(a, b): return a ^ b


def period_subgroup(S):
    S = set(S)
    period = []
    for h in range(64):
        if all((s ^ h) in S for s in S):
            period.append(h)
    return period


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    u = [x for x in uniq if x['hash'].startswith('d7a1e5a3')][0]
    tr, ou, A = u['trans'], u['out'], u['A']
    orderM, orderH, M, H = gap_split_data(tr, ou, A)
    coords, basis, ident = build_m_coords(M)
    Hset = set(H)
    phi = {g: mat_from_perm_conj(g, basis, coords) for g in H}
    invH = {g: ir.inv_perm(g) for g in H}
    elems, idx, genset = build_group(tr, ou, A, m=3, order_cap=60000)
    order = len(elems)
    ident3 = tuple(range(A ** 3)); ident3_i = idx[ident3]
    M_idx = [idx[m] for m in M]

    def coset_key(ri):
        g = elems[ri]
        return frozenset(idx[ir.compose(g, elems[mi])] for mi in M_idx)
    start = coset_key(ident3_i)
    ck = {start: 0}; cosets = [start]; reps = [ident3_i]; fr = [ident3_i]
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
    ncosets = len(cosets)
    coset_of = [-1] * order; coset_h = []
    for ci, key in enumerate(cosets):
        hfound = None
        for ei in key:
            coset_of[ei] = ci
            if elems[ei] in Hset: hfound = elems[ei]
        coset_h.append(hfound)
    # Q classes on cosets
    qpar = list(range(ncosets))
    def qfind(x):
        while qpar[x] != x:
            qpar[x] = qpar[qpar[x]]; x = qpar[x]
        return x
    def qunion(a, b):
        ra, rb = qfind(a), qfind(b)
        if ra != rb: qpar[rb] = ra
    invgens = [ir.inv_perm(g) for g in genset]
    for ci in range(ncosets):
        g = elems[reps[ci]]
        for s, si in zip(genset, invgens):
            cj = coset_of[idx[ir.compose(ir.compose(s, g), si)]]
            qunion(ci, cj)
    qmp = {}; qid_of_coset = []
    for ci in range(ncosets):
        r = qfind(ci)
        if r not in qmp: qmp[r] = len(qmp)
        qid_of_coset.append(qmp[r])
    cosets_in_q = collections.defaultdict(list)
    for ci, q in enumerate(qid_of_coset):
        cosets_in_q[q].append(ci)

    # qdata T/orbit info with fixed h = coset_h[cis[0]]
    allv = list(range(64))
    qdata = {}
    for q, cis in cosets_in_q.items():
        h = coset_h[cis[0]]; hinv = invH[h]
        Ac = phi[hinv]
        cols_T = tuple(Ac[i] ^ (1 << i) for i in range(len(basis)))
        Tbasis = span_basis(cols_T); Tset = subspace_set(Tbasis)
        coset_T = {}; cosets_T = []
        for v in allv:
            if v in coset_T: continue
            c = frozenset(v ^ t for t in Tset)
            cid = len(cosets_T); cosets_T.append(c)
            for x in c: coset_T[x] = cid
        nV = len(cosets_T)
        C = [g for g in H if ir.compose(ir.compose(g, h), invH[g]) == h]
        qparV = list(range(nV))
        def qfindV(x):
            while qparV[x] != x:
                qparV[x] = qparV[qparV[x]]; x = qparV[x]
            return x
        def qunionV(a, b):
            ra, rb = qfindV(a), qfindV(b)
            if ra != rb: qparV[rb] = ra
        repsV = [min(c) for c in cosets_T]
        for g in C:
            Mg = phi[g]
            for ciV, v in enumerate(repsV):
                qunionV(ciV, coset_T[mat_apply(Mg, v)])
        orbit_counts = collections.Counter(qfindV(i) for i in range(nV))
        qdata[q] = {'h': h, 'T_size': len(Tset), 'h_vec': coords[h] if h in coords else None,
                    'r_h': len(orbit_counts), 'maxV': max(orbit_counts.values())}

    # Balls B1 and B7
    statep = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
    sym = list(dict.fromkeys(statep + [ir.inv_perm(p) for p in statep]))
    ball = {ident3_i}; fr = [ident3_i]
    balls = {0: {ident3_i}}
    for R in range(1, 8):
        nxt = []
        for xi in fr:
            x = elems[xi]
            for g in sym:
                yi = idx[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
        balls[R] = set(ball)
    B1 = balls[1]; B7 = balls[7]

    # group balls by coset and coordinates relative to local h
    def fiber_coords(ballset):
        by = collections.defaultdict(list)
        for ei in ballset:
            ci = coset_of[ei]
            hci = coset_h[ci]
            m = ir.compose(invH[hci], elems[ei])
            v = coords.get(m)
            if v is not None:
                by[ci].append(v)
        return by
    f1 = fiber_coords(B1)
    f7 = fiber_coords(B7)
    # element representative per nonempty coset
    rep1 = {ci: elems[next(ei for ei in B1 if coset_of[ei] == ci)] for ci in f1}
    rep7 = {ci: elems[next(ei for ei in B7 if coset_of[ei] == ci)] for ci in f7}

    rows = []
    total_bound = 0
    for q, cis in sorted(cosets_in_q.items()):
        z0 = cis[0]
        h = qdata[q]['h']
        Tsize = qdata[q]['T_size']
        maxV = qdata[q]['maxV']
        best_L = 0
        best_detail = None
        # all pairs of B1 coset and B7 coset whose product lands in z0
        for za, coordsA in f1.items():
            a_rep = rep1[za]
            for zb, coordsB in f7.items():
                prod = ir.compose(a_rep, rep7[zb])
                if coset_of[idx[prod]] != z0:
                    continue
                # coordinate transform on A by phi(h_b^{-1})
                hb = coset_h[zb]
                hbinv = invH[hb]
                Mphi = phi[hbinv]
                Atrans = {mat_apply(Mphi, v) for v in coordsA}
                Bset = set(coordsB)
                S = {vadd(a, b) for a in Atrans for b in Bset}
                if not S:
                    continue
                Hper = period_subgroup(S)
                lb = len(Atrans) + len(Bset) - len(Hper)
                if lb > best_L:
                    best_L = lb; best_detail = {
                        'za': za, 'zb': zb, '|A|': len(Atrans), '|B|': len(Bset),
                        '|S|': len(S), '|period|': len(Hper),
                        'kneser_lb_S': lb,
                    }
        t_lb = math.ceil(best_L / Tsize) if Tsize else 0
        class_lb = min(qdata[q]['r_h'], math.ceil(t_lb / maxV)) if maxV else 0
        total_bound += class_lb
        rows.append({'qclass': q, 'r_h': qdata[q]['r_h'], 'T_size': Tsize,
                     'maxV': maxV, 'best_kneser_lb_M': best_L,
                     't_lb': t_lb, 'class_bound': class_lb, 'detail': best_detail})
    out = {
        'status': 'OK', 'elapsed_seconds': round(time.time() - t0, 2),
        'B1_size': len(B1), 'B7_size': len(B7),
        'kneser_B1B7_total_class_lower_bound': total_bound,
        'certifies_17': total_bound >= 17,
        'per_Q_class': rows,
    }
    json.dump(out, open(os.path.join(OUT, 'kneser_B1B7_audit_longrun03.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'per_Q_class'}, indent=1))
    for r in rows:
        print(r)


if __name__ == '__main__':
    main()
