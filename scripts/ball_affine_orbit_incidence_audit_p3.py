#!/usr/bin/env python3
"""Affine-orbit / Lemma 13' audit for counterex_03 and counterex_11.

Here the last derived subgroup M is abelian C9^3 (order729, exponent9),
not elementary abelian; we use coordinates in Z/9^3 and additive subgroups
of M instead of F_3 linear algebra.
"""
import argparse, collections, itertools, json, math, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group, class_ids
from split_affine_orbit_audit_longrun03 import gap_split_data
OUT = os.path.join(ROOT, 'output')
MOD = 9
RANK = 3


def vzero(): return (0, 0, 0)
def vadd(a, b): return tuple((x + y) % MOD for x, y in zip(a, b))
def vscale(c, a): return tuple((c * x) % MOD for x in a)


def build_m_coords_mod9(M):
    ident = tuple(range(len(M[0])))
    Mset = set(M)
    # choose a generating basis greedily by subgroup size
    basis = []
    current = {ident}
    while len(current) < len(M) and len(basis) < RANK:
        best_m = None; best_seen = None; best_size = len(current)
        for m in M:
            if m in current:
                continue
            m3 = ir.compose(ir.compose(m, m), m)
            if m3 == ident:
                continue
            gens = basis + [m]
            seen = {ident}; fr = [ident]
            invgens = [ir.inv_perm(g) for g in gens]
            allgens = gens + invgens
            while fr:
                nxt = []
                for x in fr:
                    for g in allgens:
                        y = ir.compose(x, g)
                        if y not in seen:
                            seen.add(y); nxt.append(y)
                            if len(seen) == len(M):
                                break
                    if len(seen) == len(M):
                        break
                if len(seen) == len(M):
                    break
                fr = nxt
            if len(seen) > best_size:
                best_size = len(seen); best_m = m; best_seen = seen
        if best_m is None:
            break
        basis.append(best_m); current = best_seen
    if len(current) != len(M):
        raise RuntimeError('failed to generate M: %d vs %d' % (len(current), len(M)))
    if len(basis) != RANK:
        raise RuntimeError('expected rank 3 basis, got %d' % len(basis))
    powers = []
    for b in basis:
        p = [ident]
        for c in range(1, MOD):
            p.append(ir.compose(p[-1], b))
        powers.append(p)
    coords = {}
    for a in range(MOD):
        for b in range(MOD):
            for c in range(MOD):
                g = ir.compose(ir.compose(powers[0][a], powers[1][b]), powers[2][c])
                key = (a, b, c)
                if g in coords and coords[g] != key:
                    raise RuntimeError('duplicate coordinate')
                coords[g] = key
    if len(coords) != len(M):
        raise RuntimeError('coordinate map size mismatch')
    return coords, basis, ident


def mat_from_perm_conj(g, basis, coords):
    gi = ir.inv_perm(g)
    cols = []
    for b in basis:
        img = ir.compose(ir.compose(g, b), gi)
        if img not in coords:
            raise RuntimeError('conjugate not in M')
        cols.append(coords[img])
    return tuple(cols)


def mat_apply(cols, v):
    res = [0, 0, 0]
    for i, vi in enumerate(v):
        if vi:
            col = cols[i]
            for j in range(RANK):
                res[j] = (res[j] + vi * col[j]) % MOD
    return tuple(res)


def additive_subgroup(gens):
    vals = {vzero()}
    for g in gens:
        new = set()
        for v in vals:
            for c in range(MOD):
                new.add(vadd(v, vscale(c, g)))
        vals = new
    return vals


def gap_split_data_generic(tr, ou, A):
    N = A ** 3
    perms = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]

    def pt(p):
        return 'PermList([' + ','.join(str(x + 1) for x in p) + '])'
    plist = ','.join(pt(p) for p in perms)
    lines = [
        'SizeScreen([1000,100000]);;',
        f'G:=Group({plist});;',
        'ds:=DerivedSeries(G);;',
        'M:=ds[Length(ds)-1];;',
        'cc:=ComplementClassesRepresentatives(G,M);;',
        'H:=cc[1];;',
        'Print("ORDERM ",Size(M),"\\n");',
        'Print("ORDERH ",Size(H),"\\n");',
        'for m in Elements(M) do',
        '  Print("MEL ");',
        f'  for j in [1..{N}] do Print(ListPerm(m,{N})[j], ","); od;',
        '  Print("\\n");',
        'od;',
        'for h in Elements(H) do',
        '  Print("HEL ");',
        f'  for j in [1..{N}] do Print(ListPerm(h,{N})[j], ","); od;',
        '  Print("\\n");',
        'od;',
        'QUIT;',
    ]
    gp = '/tmp/split_orbit_data_generic.g'
    open(gp, 'w').write('\n'.join(lines))
    import subprocess
    proc = subprocess.run(['gap', '-q', '-b', gp], capture_output=True, text=True, timeout=180)
    M, H = [], []
    orderM = orderH = None
    for line in proc.stdout.splitlines():
        if line.startswith('ORDERM '):
            orderM = int(line.split()[1])
        elif line.startswith('ORDERH '):
            orderH = int(line.split()[1])
        elif line.startswith('MEL ') or line.startswith('HEL '):
            s = line[4:].strip().rstrip(',')
            p = tuple(int(x) - 1 for x in s.split(',') if x.strip())
            (M if line.startswith('MEL ') else H).append(p)
    return orderM, orderH, M, H


def analyze(hash_prefix, A, out_name, core_id=None):
    t0 = time.time()
    if core_id:
        d = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
        r = [x for x in d['ranked_unsaturated_exact_l3'] if x['core_id'] == core_id][0]
        tr, ou, A = r['core_trans'], r['core_out'], r['A']
        label = core_id
    else:
        entries, uniq = collect_tables()
        u = [x for x in uniq if x['hash'].startswith(hash_prefix)][0]
        tr, ou = u['trans'], u['out']
        label = hash_prefix
    orderM, orderH, M, H = gap_split_data_generic(tr, ou, A)
    if orderM != 729:
        raise RuntimeError('unexpected orderM %d' % orderM)
    coords, basis, ident = build_m_coords_mod9(M)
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
            p = elems[ei]
            if p in Hset: hfound = p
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
    # For each Q class, track conjugators g_ci with g_ci h g_ci^{-1} M = z_ci.
    ident3perm = tuple(range(A ** 3))
    gmap_by_q = {}
    for q, cis in cosets_in_q.items():
        start = cis[0]
        gmap = {start: ident3perm}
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

    allv = list(itertools.product(range(MOD), repeat=RANK))
    vidx = {v: i for i, v in enumerate(allv)}
    qdata = {}
    for q, cis in cosets_in_q.items():
        h = coset_h[cis[0]]; hinv = invH[h]
        Ac = phi[hinv]
        cols_T = []
        for i in range(RANK):
            col = list(Ac[i]); col[i] = (col[i] - 1) % MOD
            cols_T.append(tuple(col))
        Tset = additive_subgroup(cols_T)
        coset_T = {}; cosets_T = []
        for v in allv:
            if v in coset_T: continue
            c = frozenset(vadd(v, t) for t in Tset)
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
        vec_orbit = [orbit_id_V[coset_T[v]] for v in allv]
        vec_Tcoset = [coset_T[v] for v in allv]
        aff_sizes = sorted([len(Tset) * cnt for cnt in orbit_counts.values()], reverse=True)
        qdata[q] = {'c_D': len(cis), 'h': h, 'T_size': len(Tset),
                    'rank_T': 0, 'orbit_sizes': aff_sizes,
                    'r_h': len(aff_sizes), 'max_V_orbit_size': max(orbit_counts.values()),
                    'vec_orbit': vec_orbit, 'vec_Tcoset': vec_Tcoset}

    statep = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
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
    # debug/exact class counts per Q class
    gcid, ncg = class_ids(elems, idx, genset)
    D_of_class = {}
    for ei in range(order):
        D_of_class[int(gcid[ei])] = qid_of_coset[coset_of[ei]]
    actual_total_per_D = collections.Counter(D_of_class.values())
    ball_classes_by_D = collections.defaultdict(set)
    for ei in ball:
        gc = int(gcid[ei])
        ball_classes_by_D[D_of_class[gc]].add(gc)
    actual_ball_per_D = {d: len(s) for d, s in ball_classes_by_D.items()}
    orbits_per_coset = collections.defaultdict(set)
    Tcosets_per_coset = collections.defaultdict(set)
    for ei in ball:
        ci = coset_of[ei]; q = qid_of_coset[ci]
        h = qdata[q]['h']
        gcur = gmap_by_q[q][ci]
        gi = ir.inv_perm(gcur)
        eprime = ir.compose(ir.compose(gi, elems[ei]), gcur)
        m = ir.compose(invH[h], eprime)
        v = coords.get(m)
        if v is None:
            continue
        vi = vidx[v]
        orbits_per_coset[ci].add(qdata[q]['vec_orbit'][vi])
        Tcosets_per_coset[ci].add(qdata[q]['vec_Tcoset'][vi])

    total_bound_sum = 0; total_bound_single = 0; total_bound_Tcoset = 0
    total_r_h = 0; rows = []
    for q, cis in sorted(cosets_in_q.items()):
        sizes = qdata[q]['orbit_sizes']; cD = len(cis)
        incidences = 0; klist = []
        for ci in cis:
            bz = B_z.get(ci, 0)
            if bz <= 0:
                klist.append(0); continue
            cum = 0; kk = 0
            for s in sizes:
                cum += s; kk += 1
                if cum >= bz: break
            klist.append(kk); incidences += kk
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
        total_r_h += qdata[q]['r_h']
        rows.append({
            'qclass': q, 'c_D': cD, 'r_h_total_classes': qdata[q]['r_h'],
            'actual_total_classes_D': actual_total_per_D.get(q, 0),
            'actual_ball_classes_D': actual_ball_per_D.get(q, 0),
            'T_size': qdata[q]['T_size'], 'max_V_orbit_size': maxT,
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
        'status': 'OK', 'hash_prefix': hash_prefix, 'label': label,
        'elapsed_seconds': round(time.time() - t0, 2),
        'order_M': orderM, 'order_H': orderH, 'num_Q_classes': len(cosets_in_q),
        'sum_r_h': total_r_h,
        'actual_total_classes': ncg,
        'actual_ball_classes': len({int(gcid[ei]) for ei in ball}),
        'ball_size': len(ball), 'num_cosets_met': len(B_z),
        'max_B_z': max(B_z.values()) if B_z else 0,
        'full_cosets_in_ball': sum(1 for ci in range(ncosets) if B_z.get(ci, 0) == orderM),
        'lemma13_sum_incidence_total_lower_bound': total_bound_sum,
        'lemma13_single_coset_total_lower_bound': total_bound_single,
        'lemma13_Tcoset_total_lower_bound': total_bound_Tcoset,
        'lemma13_certifies_17': max(total_bound_sum, total_bound_single, total_bound_Tcoset) >= 17,
        'per_Q_class': rows,
    }
    json.dump(out, open(os.path.join(OUT, out_name), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'per_Q_class'}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hash', default='27537034')
    ap.add_argument('--core-id', default=None)
    ap.add_argument('--out', default='ball_affine_orbit_incidence_audit_counterex03.json')
    args = ap.parse_args()
    analyze(args.hash, 3, args.out, core_id=args.core_id)


if __name__ == '__main__':
    main()
