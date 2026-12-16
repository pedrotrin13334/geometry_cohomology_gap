#!/usr/bin/env python3
"""Ball-side incidence lower bound using affine orbit size spectra.

For longrun_03, compute for each Q-class D:
  - affine orbit size spectrum from Lemma 11 (split extension),
  - B_z=|B_8 cap z| for each coset z in D,
  - k_z = minimum number of affine orbits in z needed to cover B_z
    (fill largest orbits first),
  - E_D(B_8) >= ceil(sum_{z in D} k_z / c_D)  (Lemma 13).
Sum over D gives a valid ball-restricted class lower bound.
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


def main():
    t0 = time.time()
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--hash', default='d7a1e5a3')
    ap.add_argument('--out', default='ball_affine_orbit_incidence_audit.json')
    args = ap.parse_args()
    entries, uniq = collect_tables()
    u = [x for x in uniq if x['hash'].startswith(args.hash)][0]
    tr, ou, A = u['trans'], u['out'], u['A']
    S = len(tr)
    orderM, orderH, M, H = gap_split_data(tr, ou, A)
    coords, basis, ident = build_m_coords(M)
    Hset = set(H)
    phi = {g: mat_from_perm_conj(g, basis, coords) for g in H}
    invH = {g: ir.inv_perm(g) for g in H}
    # group at level3
    elems, idx, genset = build_group(tr, ou, A, m=3, order_cap=60000)
    order = len(elems)
    ident3 = tuple(range(A ** 3)); ident3_i = idx[ident3]
    M_idx = [idx[m] for m in M]
    # cosets and map to unique H element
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
    coset_of = [-1] * order
    coset_h = []
    for ci, key in enumerate(cosets):
        hfound = None
        for ei in key:
            coset_of[ei] = ci
            p = elems[ei]
            if p in Hset:
                hfound = p
        coset_h.append(hfound)
    # Q-conjugacy orbits on cosets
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
    qmp = {}
    qid_of_coset = []
    for ci in range(ncosets):
        r = qfind(ci)
        if r not in qmp: qmp[r] = len(qmp)
        qid_of_coset.append(qmp[r])
    cosets_in_q = collections.defaultdict(list)
    for ci, q in enumerate(qid_of_coset):
        cosets_in_q[q].append(ci)
    # conjugators g_ci with g_ci h g_ci^{-1} M = z_ci for each Q class
    gmap_by_q = {}
    for q, cis in cosets_in_q.items():
        start = cis[0]
        gmap = {start: ident3}
        fr = [start]
        while fr:
            nxt = []
            for ci in fr:
                gcur = gmap[ci]
                hci = coset_h[ci]
                for s, si in zip(genset, invgens):
                    cj = coset_of[idx[ir.compose(ir.compose(s, hci), si)]]
                    if cj not in gmap:
                        gmap[cj] = ir.compose(s, gcur)
                        nxt.append(cj)
            fr = nxt
        if len(gmap) != len(cis):
            raise RuntimeError('Q-class conjugation BFS did not cover all cosets')
        gmap_by_q[q] = gmap

    # affine orbit size spectrum for each Q class (using representative h)
    qdata = {}
    for q, cis in cosets_in_q.items():
        h = coset_h[cis[0]]
        if h is None:
            raise RuntimeError('no H representative in coset')
        hinv = invH[h]
        Ac = phi[hinv]
        cols_T = tuple(Ac[i] ^ (1 << i) for i in range(len(basis)))
        Tbasis = span_basis(cols_T)
        Tset = subspace_set(Tbasis)
        allv = list(range(1 << len(basis)))
        coset_T = {}
        cosets_T = []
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
                w = mat_apply(Mg, v)
                qunionV(ciV, coset_T[w])
        orbit_counts = collections.Counter(qfindV(i) for i in range(nV))
        orbit_id_V = [qfindV(i) for i in range(nV)]
        # orbit id for each M vector
        vec_orbit = [orbit_id_V[coset_T[v]] for v in range(len(allv))]
        vec_Tcoset = [coset_T[v] for v in range(len(allv))]
        aff_sizes = sorted([len(Tset) * cnt for cnt in orbit_counts.values()], reverse=True)
        qdata[q] = {'c_D': len(cis), 'h': h, 'T_size': len(Tset),
                    'rank_T': int(math.log2(len(Tset))),
                    'orbit_sizes': aff_sizes, 'r_h': len(aff_sizes),
                    'max_V_orbit_size': max(orbit_counts.values()),
                    'vec_orbit': vec_orbit, 'vec_Tcoset': vec_Tcoset}

    # ball B_8 and per-coset counts
    statep = [ir.level_perm(tr, ou, s, 3, A) for s in range(S)]
    statep = list(dict.fromkeys(statep + [ir.inv_perm(p) for p in statep]))
    ball = {ident3_i}; fr = [ident3_i]
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems[xi]
            for g in statep:
                yi = idx[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
    B_z = collections.Counter(coset_of[ei] for ei in ball)
    orbits_per_coset = collections.defaultdict(set)
    Tcosets_per_coset = collections.defaultdict(set)
    for ei in ball:
        ci = coset_of[ei]
        q = qid_of_coset[ci]
        h = qdata[q]['h']
        gcur = gmap_by_q[q][ci]
        gi = ir.inv_perm(gcur)
        eprime = ir.compose(ir.compose(gi, elems[ei]), gcur)
        m = ir.compose(invH[h], eprime)
        v = coords.get(m)
        if v is None:
            continue
        orbits_per_coset[ci].add(qdata[q]['vec_orbit'][v])
        Tcosets_per_coset[ci].add(qdata[q]['vec_Tcoset'][v])

    # Lemma 13 bound (sum-incidence version) + stronger single-coset bound:
    # in one fixed coset z in D, every G-class over D meets z in a single
    # affine orbit, so distinct affine orbits hit in z are distinct classes.
    total_bound_sum = 0
    total_bound_single = 0
    total_bound_Tcoset = 0
    rows = []
    for q, cis in sorted(cosets_in_q.items()):
        sizes = qdata[q]['orbit_sizes']
        cD = len(cis)
        klist = []
        incidences = 0
        for ci in cis:
            bz = B_z.get(ci, 0)
            if bz <= 0:
                klist.append(0); continue
            cum = 0; k = 0
            for s in sizes:
                cum += s; k += 1
                if cum >= bz:
                    break
            klist.append(k); incidences += k
        bound_D_sum = min(qdata[q]['r_h'], math.ceil(incidences / cD))
        max_orbits_one_coset = max((len(orbits_per_coset.get(ci, ())) for ci in cis), default=0)
        bound_D_single = min(qdata[q]['r_h'], max_orbits_one_coset)
        maxT = qdata[q]['max_V_orbit_size']
        bound_D_T = min(qdata[q]['r_h'],
                        max((math.ceil(len(Tcosets_per_coset.get(ci, ())) / maxT)
                             for ci in cis), default=0))
        total_bound_sum += bound_D_sum
        total_bound_single += bound_D_single
        total_bound_Tcoset += bound_D_T
        rows.append({
            'qclass': q, 'c_D': cD, 'r_h_total_classes': qdata[q]['r_h'],
            'rank_T': qdata[q]['rank_T'], 'T_size': qdata[q]['T_size'],
            'max_V_orbit_size': maxT,
            'orbit_sizes': sizes,
            'B_D': sum(B_z.get(ci, 0) for ci in cis),
            'cosets_met': sum(1 for ci in cis if B_z.get(ci, 0) > 0),
            'B_z_max': max((B_z.get(ci, 0) for ci in cis), default=0),
            'sum_k_z': incidences,
            'E_D_bound_sum': bound_D_sum,
            'max_affine_orbits_hit_in_one_coset': max_orbits_one_coset,
            'E_D_bound_single_coset': bound_D_single,
            'max_Tcosets_hit_in_one_coset': max((len(Tcosets_per_coset.get(ci, ())) for ci in cis), default=0),
            'E_D_bound_Tcoset': bound_D_T,
        })
    out = {
        'status': 'OK',
        'elapsed_seconds': round(time.time() - t0, 2),
        'ball_size': len(ball),
        'num_cosets_met': len(B_z),
        'max_B_z': max(B_z.values()) if B_z else 0,
        'full_cosets_in_ball': sum(1 for ci in range(ncosets) if B_z.get(ci, 0) == 64),
        'lemma13_sum_incidence_total_lower_bound': total_bound_sum,
        'lemma13_single_coset_total_lower_bound': total_bound_single,
        'lemma13_Tcoset_total_lower_bound': total_bound_Tcoset,
        'lemma13_certifies_17': max(total_bound_sum, total_bound_single, total_bound_Tcoset) >= 17,
        'per_Q_class': rows,
    }
    json.dump(out, open(os.path.join(OUT, args.out), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'per_Q_class'}, indent=1))
    for r in rows:
        print(r)


if __name__ == '__main__':
    main()
