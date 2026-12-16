#!/usr/bin/env python3
"""Relative entropy decomposition of the T-coset ladder for abelian-normal
extensions:
  H(Y|D) = H(V|D) - H(V|O,D),
where V is the T_x-coset label in M/T_x (transported to the representative
coset) and O is the affine-orbit/G-class label. Test the a priori-style
bound H(V|O,D) <= log qmax_D and the resulting lower bound on H(Y).
"""
import collections, itertools, json, math, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group, class_ids
from lemma13_generic_nonsplit_audit import (
    gap_m_elements, build_coords_pure, additive_subgroup, vadd, vscale)
OUT = os.path.join(ROOT, 'output')


def entropy_counts(counter):
    N = sum(counter.values())
    if N == 0: return 0.0
    return -sum((v / N) * math.log(v / N) for v in counter.values() if v)


def cond_entropy_from_counts(joint_counter, first_key_index=0):
    """H(B|A) where counter maps tuples (A,B)."""
    byA = collections.defaultdict(collections.Counter)
    for tup, c in joint_counter.items():
        byA[tup[0]][tup[1]] += c
    total = sum(joint_counter.values())
    H = 0.0
    for a, cnt in byA.items():
        n = sum(cnt.values())
        H += (n / total) * entropy_counts(cnt)
    return H


def analyze(name, tr, ou, A):
    t0 = time.time()
    orderM, M = gap_m_elements(tr, ou, A)
    # exponent mod
    identM = tuple(range(A ** 3))
    mod = 1
    for m in M:
        x = m; o = 1
        while x != identM:
            x = ir.compose(x, m); o += 1
            if o > 20: break
        mod = max(mod, o)
    rank = 0
    while mod ** rank < orderM: rank += 1
    coords, rank = build_coords_pure(M, mod)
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
    # Q classes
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
    cosets_in_q = collections.defaultdict(list)
    for ci, q in enumerate(q_of_coset):
        cosets_in_q[q].append(ci)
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
    allv = list(itertools.product(range(mod), repeat=rank))
    # precompute T partition per Q class representative and transport maps
    qinfo = {}
    ident3perm = tuple(range(A ** 3))
    for q, cis in cosets_in_q.items():
        ci0 = cis[0]; r0 = elems[reps[ci0]]; ir0 = ir.inv_perm(r0)
        gensT = set()
        for m in M:
            t = ir.compose(ir.compose(ir.compose(ir0, m), r0), ir.inv_perm(m))
            c = coords.get(t)
            if c is not None: gensT.add(c)
        Tset = additive_subgroup(gensT, mod, rank)
        coset_T = {}; nT = 0
        for v in allv:
            if v in coset_T: continue
            cset = frozenset(vadd(v, t, mod) for t in Tset)
            for x in cset: coset_T[x] = nT
            nT += 1
        # qmax and V->O map from full representative coset
        V_to_O = {}
        O_to_V = collections.defaultdict(set)
        for ei in range(order):
            if coset_of[ei] != ci0: continue
            m = ir.compose(ir0, elems[ei]); c = coords.get(m)
            if c is None: continue
            V = coset_T[c]; O = int(gcid[ei])
            V_to_O[V] = O; O_to_V[O].add(V)
        qmax = max((len(s) for s in O_to_V.values()), default=1)
        # conjugation BFS transport from ci0 to all cosets in q
        gmap = {ci0: ident3perm}; frq = [ci0]
        while frq:
            nxt = []
            for ci in frq:
                gcur = gmap[ci]; hci = elems[reps[ci]]
                for s, si in zip(genset, invgens):
                    cj = coset_of[idx[ir.compose(ir.compose(s, hci), si)]]
                    if cj not in gmap:
                        gmap[cj] = ir.compose(s, gcur); nxt.append(cj)
            frq = nxt
        qinfo[q] = {'ci0': ci0, 'coset_T': coset_T, 'V_to_O': V_to_O,
                    'qmax': qmax, 'gmap': gmap, 'nT': nT}
    # collect joint (D, coset, V, O) counts for ball elements
    counts = collections.Counter()
    for ei in ball:
        ci = coset_of[ei]; q = q_of_coset[ci]
        info = qinfo[q]; ci0 = info['ci0']
        gcur = info['gmap'][ci]; gi = ir.inv_perm(gcur)
        eprime = ir.compose(ir.compose(gi, elems[ei]), gcur)
        r0 = elems[reps[ci0]]; ir0 = ir.inv_perm(r0)
        m = ir.compose(ir0, eprime); c = coords.get(m)
        if c is None: continue
        V = info['coset_T'][c]; O = int(gcid[ei])
        counts[(q, ci, V, O)] += 1
    # entropies
    Dcount = collections.Counter()
    DV = collections.Counter(); DO = collections.Counter()
    DVO = collections.Counter(); DCO = collections.Counter()
    for (q, ci, V, O), cnt in counts.items():
        Dcount[q] += cnt
        DV[(q, V)] += cnt
        DO[(q, O)] += cnt
        DVO[(q, V, O)] += cnt
        DCO[(q, ci, O)] += cnt
    N = sum(Dcount.values())
    HD = entropy_counts(Dcount)
    HV_given_D = cond_entropy_from_counts(DV)
    HO_given_D = cond_entropy_from_counts(DO)
    HV_given_DO = cond_entropy_from_counts(collections.Counter({( (q,O), V): cnt for (q,V,O),cnt in DVO.items() }))
    HO_given_DV = cond_entropy_from_counts(collections.Counter({( (q,V), O): cnt for (q,V,O),cnt in DVO.items() }))
    # weighted log qmax
    avg_log_qmax = 0.0
    for q, cnt in Dcount.items():
        avg_log_qmax += (cnt / N) * math.log(qinfo[q]['qmax'])
    lower_bound = HD + HV_given_D - avg_log_qmax
    # check V->O consistency for ball and qmax per q
    consistency = {}
    for q, cis in cosets_in_q.items():
        V_to_O = qinfo[q]['V_to_O']
        bad = 0
        for (qq, ci, V, O), cnt in counts.items():
            if qq == q and V in V_to_O and V_to_O[V] != O:
                bad += 1
        consistency[q] = bad
    return {
        'status': 'OK', 'name': name, 'A': A,
        'elapsed_seconds': round(time.time() - t0, 2),
        'orderM': orderM, 'mod': mod, 'rank': rank,
        'order_G': order, 'num_Q_classes': len(cosets_in_q),
        'ball': len(ball), 'actual_E_cl': len({int(gcid[ei]) for ei in ball}),
        'H_D': HD, 'H_Y_given_D': HO_given_D,
        'H_V_given_D': HV_given_D,
        'H_V_given_DO': HV_given_DO,
        'H_O_given_DV': HO_given_DV,
        'H_Y': HD + HO_given_D,
        'avg_log_qmax': avg_log_qmax,
        'H_Y_lower_bound_from_HV': lower_bound,
        'bound_ge_log17': lower_bound >= math.log(17),
        'H_Y_ge_log17': (HD + HO_given_D) >= math.log(17),
        'V_to_O_bad_count': sum(consistency.values()),
        'qmax_by_q': {str(q): qinfo[q]['qmax'] for q in qinfo},
        'H_V_given_D_by_q': None,
    }


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    byname = {u['name']: u for u in uniq}
    er = json.load(open(os.path.join(OUT, 'exact_class_rerank_results.json')))
    bycore = {r['core_id']: r for r in er['ranked_unsaturated_exact_l3']}
    targets = [
        ('longrun_03', byname['longrun_03_d7a1e5a3']['trans'], byname['longrun_03_d7a1e5a3']['out'], 3),
        ('longrun_04', byname['longrun_04_14d9a2ab']['trans'], byname['longrun_04_14d9a2ab']['out'], 3),
        ('counterex_03', byname['counterex_03_27537034']['trans'], byname['counterex_03_27537034']['out'], 3),
        ('35172bffeb7b', bycore['35172bffeb7b']['core_trans'], bycore['35172bffeb7b']['core_out'], bycore['35172bffeb7b']['A']),
        ('904f3ce2e274', bycore['904f3ce2e274']['core_trans'], bycore['904f3ce2e274']['core_out'], bycore['904f3ce2e274']['A']),
    ]
    recs = []
    for name, tr, ou, A in targets:
        print('START', name, flush=True)
        r = analyze(name, tr, ou, A)
        print(name, {k: round(v, 4) if isinstance(v, float) else v for k, v in r.items() if k not in ('name','status','qmax_by_q','H_V_given_D_by_q')}, flush=True)
        recs.append(r)
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'elapsed_seconds': round(time.time() - t0, 2), 'records': recs}
    json.dump(out, open(os.path.join(OUT, 'relative_entropy_tcoset_profile.json'), 'w'), indent=1)
    print('wrote relative_entropy_tcoset_profile.json')


if __name__ == '__main__':
    main()
