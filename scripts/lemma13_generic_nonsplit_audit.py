#!/usr/bin/env python3
"""Lemma 13' single-coset / T_x-coset audit for general (possibly non-split)
extensions with abelian normal M, applied to the five remaining wreath-hard
cores. Computes exact coset class intersections and T_x translation
subgroups without requiring a complement."""
import collections, itertools, json, math, os, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from random_walk_class_audit import build_group, class_ids
OUT = os.path.join(ROOT, 'output')


def gap_m_elements(tr, ou, A):
    N = A ** 3
    perms = [ir.level_perm(tr, ou, s, 3, A) for s in range(len(tr))]
    def pt(p): return 'PermList([' + ','.join(str(x + 1) for x in p) + '])'
    plist = ','.join(pt(p) for p in perms)
    lines = [
        'SizeScreen([1000,100000]);;',
        f'G:=Group({plist});;',
        'ds:=DerivedSeries(G);;',
        'M:=ds[Length(ds)-1];;',
        'Print("ORDERM ",Size(M),"\\n");',
        'for m in Elements(M) do',
        '  Print("MEL ");',
        f'  for j in [1..{N}] do Print(ListPerm(m,{N})[j], ","); od;',
        '  Print("\\n");',
        'od;',
        'QUIT;',
    ]
    gp = '/tmp/generic_M.g'
    open(gp, 'w').write('\n'.join(lines))
    p = subprocess.run(['gap', '-q', '-b', gp], capture_output=True, text=True, timeout=120)
    M = []; orderM = None
    for line in p.stdout.splitlines():
        if line.startswith('ORDERM '):
            orderM = int(line.split()[1])
        elif line.startswith('MEL '):
            s = line[4:].strip().rstrip(',')
            M.append(tuple(int(x) - 1 for x in s.split(',') if x.strip()))
    return orderM, M


def build_coords_pure(M, mod):
    ident = tuple(range(len(M[0])))
    current = {ident: ()}
    orderM = len(M)
    while len(current) < orderM:
        found = False
        for m in M:
            if m in current:
                continue
            powers = [ident]
            for c in range(1, mod):
                powers.append(ir.compose(powers[-1], m))
            if powers[-1] == ident:  # order divides mod-1? not full
                if ir.compose(powers[-1], m) != ident:
                    pass
            old = list(current.items())
            new = {}
            ok = True
            for g, v in old:
                for c in range(mod):
                    h = ir.compose(g, powers[c])
                    nv = v + (c,)
                    if h in new:
                        ok = False; break
                    new[h] = nv
                if not ok: break
            if ok and len(new) == len(old) * mod:
                current = new; found = True; break
        if not found:
            raise RuntimeError('basis selection failed')
    return current, len(next(iter(current.values())))


def vadd(a, b, mod): return tuple((x + y) % mod for x, y in zip(a, b))
def vscale(c, a, mod): return tuple((c * x) % mod for x in a)


def additive_subgroup(gens, mod, rank):
    vals = {tuple([0] * rank)}
    for g in gens:
        new = set()
        for v in vals:
            for c in range(mod):
                new.add(vadd(v, vscale(c, g, mod), mod))
        vals = new
    return vals


def analyze(cid, tr, ou, A):
    t0 = time.time()
    orderM, M = gap_m_elements(tr, ou, A)
    # derive modulus/exponent and rank
    ident = tuple(range(A ** 3))
    # find max order element in M
    mod = 1
    for m in M:
        x = m; o = 1
        while x != tuple(range(A ** 3)):
            x = ir.compose(x, m); o += 1
            if o > 20: break
        if o > mod: mod = o
    rank = 0
    while mod ** rank < orderM: rank += 1
    if mod ** rank != orderM:
        raise RuntimeError('M not pure cyclic-power for %s (ord %d mod %d)' % (cid, orderM, mod))
    coords, rank2 = build_coords_pure(M, mod)
    rank = rank2
    # build G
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
    ncos = len(cosets)
    coset_of = [-1] * order
    for ci, key in enumerate(cosets):
        for ei in key: coset_of[ei] = ci
    # Q conjugacy classes on cosets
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
    ball = {ident3_i}; fr = [ident3_i]
    for R in range(1, 9):
        nxt = []
        for xi in fr:
            x = elems[xi]
            for g in sym:
                yi = idx[ir.compose(g, x)]
                if yi not in ball:
                    ball.add(yi); nxt.append(yi)
        fr = nxt
    ball_by_coset = collections.defaultdict(list)
    for ei in ball:
        ball_by_coset[coset_of[ei]].append(ei)
    gcid, ng = class_ids(elems, idx, genset)
    # helper translations T_x for coset ci relative rep r
    def t_subgroup_for_coset(ci):
        r = elems[reps[ci]]
        ri = ir.inv_perm(r)
        gens_coords = set()
        for m in M:
            # t = r^{-1} m r m^{-1} in M
            t = ir.compose(ir.compose(ir.compose(ri, m), r), ir.inv_perm(m))
            c = coords.get(t)
            if c is not None:
                gens_coords.add(c)
        return additive_subgroup(gens_coords, mod, rank)
    # cache T subgroups per coset only for needed cosets
    T_cache = {}
    def get_T(ci):
        if ci not in T_cache:
            T_cache[ci] = t_subgroup_for_coset(ci)
        return T_cache[ci]
    # per Q class compute max orbit size per T-coset (qmax) from rep coset
    total_single = 0; total_T = 0; total_actual = 0
    rows = []
    for q, cis in sorted(collections.defaultdict(list, {q: [] for q in set(q_of_coset)}).items()):
        pass
    cosets_in_q = collections.defaultdict(list)
    for ci, q in enumerate(q_of_coset):
        cosets_in_q[q].append(ci)
    for q, cis in sorted(cosets_in_q.items()):
        # representative coset class intersection
        ci0 = cis[0]
        in_coset0 = [ei for ei in range(order) if coset_of[ei] == ci0]
        cls_counts = collections.Counter(int(gcid[ei]) for ei in in_coset0)
        r_D = len(cls_counts)
        T0 = get_T(ci0)
        # max T-coset multiplicity per affine orbit = max class size in coset / |T0|
        max_orbit_size = max(cls_counts.values())
        qmax = max(1, max_orbit_size // len(T0))
        # exact classes met in coset0? but max over ball cosets in D:
        max_single = 0; max_T_bound = 0; max_tz = 0
        for ci in cis:
            eis = ball_by_coset.get(ci)
            if not eis:
                continue
            max_single = max(max_single, len({int(gcid[ei]) for ei in eis}))
            T = get_T(ci)
            # T-order expected len(T0)
            # cosets of T in M
            allv = list(itertools.product(range(mod), repeat=rank))
            coset_T = {}; nT = 0
            for v in allv:
                if v in coset_T: continue
                cset = frozenset(vadd(v, t, mod) for t in T)
                for x in cset: coset_T[x] = nT
                nT += 1
            r = elems[reps[ci]]; ri = ir.inv_perm(r)
            hit = set()
            for ei in eis:
                m = ir.compose(ri, elems[ei])
                c = coords.get(m)
                if c is not None:
                    hit.add(coset_T[c])
            tz = len(hit)
            max_tz = max(max_tz, tz)
            max_T_bound = max(max_T_bound, min(r_D, math.ceil(tz / qmax)))
        b_single = min(r_D, max_single)
        b_T = min(r_D, max_T_bound)
        total_single += b_single; total_T += b_T; total_actual += r_D
        rows.append({'qclass': q, 'c_D': len(cis), 'r_D_total_classes': r_D,
                     'T_size_rep': len(T0), 'qmax': qmax,
                     'max_single_coset_hits': max_single, 'single_bound': b_single,
                     'max_t_z': max_tz, 'Tcoset_bound': b_T})
    out = {
        'status': 'OK', 'core_id': cid, 'A': A,
        'elapsed_seconds': round(time.time() - t0, 2),
        'orderM': orderM, 'mod': mod, 'rank': rank,
        'order_G': order, 'num_Q_classes': len(cosets_in_q),
        'ball': len(ball), 'actual_E_cl_B8': len({int(gcid[ei]) for ei in ball}),
        'single_coset_total_bound': total_single,
        'Tcoset_total_bound': total_T,
        'certifies_17': max(total_single, total_T) >= 17,
        'sum_r_D': total_actual,
        'per_Q_class': rows,
    }
    return out


def main():
    ids = ['904f3ce2e274', '6ac5a1bccf03', 'cb2754f581ed',
           '1d264d4bba99', 'db3a93a40507']
    er = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
    ru = {r['core_id']: r for r in er['ranked_unsaturated_exact_l3']}
    out_recs = []
    for cid in ids:
        r = ru[cid]
        print('START', cid, flush=True)
        res = analyze(cid, r['core_trans'], r['core_out'], r['A'])
        print(cid, {k: v for k, v in res.items() if k != 'per_Q_class'}, flush=True)
        out_recs.append(res)
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'records': out_recs}
    json.dump(out, open(os.path.join(OUT, 'lemma13_generic_nonsplit_audit.json'), 'w'), indent=1)
    print('wrote lemma13_generic_nonsplit_audit.json')


if __name__ == '__main__':
    main()
