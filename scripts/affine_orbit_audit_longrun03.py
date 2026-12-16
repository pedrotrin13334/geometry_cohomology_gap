#!/usr/bin/env python3
"""Audit Lemma 9 (Q-class orbit bound) and affine orbit sizes for longrun_03.

Uses GAP only to extract the last nontrivial derived subgroup M of order 64
(C2^6, the unique minimal normal subgroup). All orbit/class/coset counting is
done in pure Python from the level-3 permutation representation.
"""
import json, math, os, subprocess, sys, collections, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group, class_ids
OUT = os.path.join(ROOT, 'output')


def get_m_elements(trans, out, A):
    S = len(trans)
    perms = [ir.level_perm(trans, out, s, 3, A) for s in range(S)]

    def pt(p):
        return 'PermList([' + ','.join(str(x + 1) for x in p) + '])'
    plist = ','.join(pt(p) for p in perms)
    gap_script = (
        'G:=Group(' + plist + ');;\n'
        'ds:=DerivedSeries(G);\n'
        'M:=ds[Length(ds)-1];\n'
        'els:=Elements(M);\n'
        'for m in els do\n'
        '  Print("MEL ", ListPerm(m,27), "\\n");\n'
        'od;\n'
        'QUIT;\n'
    )
    gp = '/tmp/affine_orbit_M.g'
    open(gp, 'w').write(gap_script)
    proc = subprocess.run(['gap', '-q', '-b', gp], capture_output=True, text=True, timeout=120)
    mel = []
    cur = None
    for line in proc.stdout.splitlines():
        if line.startswith('MEL '):
            cur = line[4:]
        elif cur is not None:
            cur += ' ' + line.strip()
        if cur is not None and ']' in cur:
            nums = [int(x) for x in cur[cur.find('[') + 1:cur.find(']')].replace('\n', '').split(',') if x.strip()]
            mel.append(tuple(x - 1 for x in nums))
            cur = None
    return mel


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    u = [x for x in uniq if x['hash'].startswith('d7a1e5a3')][0]
    trans, out, A = u['trans'], u['out'], u['A']
    elems, idx, gen_set = build_group(trans, out, A)
    order = len(elems)
    cid, nclasses = class_ids(elems, idx, gen_set)
    # level-3 class count check
    mel_perms = get_m_elements(trans, out, A)
    M_idx = []
    for p in mel_perms:
        if p not in idx:
            raise RuntimeError('M element missing from group enumeration: ' + str(p))
        M_idx.append(idx[p])
    Mset = set(M_idx)
    M_size = len(Mset)
    ident = tuple(range(A ** 3))
    ident_i = idx[ident]
    inv_gens = [ir.inv_perm(g) for g in gen_set]
    S_main = [ir.level_perm(trans, out, s, 3, A) for s in range(len(trans))]
    S_main = list(dict.fromkeys(S_main))

    # Build cosets gM by BFS from M using generator left multiplication.
    # coset_key = frozenset of element indices in the coset.
    def coset_of_rep(rep_idx):
        g = elems[rep_idx]
        return frozenset(idx[ir.compose(g, elems[mi])] for mi in M_idx)

    start = coset_of_rep(ident_i)
    coset_keys = {start: 0}
    cosets = [start]
    coset_reps = [ident_i]
    frontier = [ident_i]
    while frontier:
        nxt = []
        for ri in frontier:
            g = elems[ri]
            for s in S_main:
                h = ir.compose(s, g)
                hi = idx[h]
                key = coset_of_rep(hi)
                if key not in coset_keys:
                    coset_keys[key] = len(cosets)
                    cosets.append(key)
                    coset_reps.append(hi)
                    nxt.append(hi)
        frontier = nxt
    ncosets = len(cosets)
    coset_of_elem = [-1] * order
    for ci, key in enumerate(cosets):
        for ei in key:
            coset_of_elem[ei] = ci

    # conjugation action of generators on cosets -> Q-conjugacy class orbits
    qpar = list(range(ncosets))

    def qfind(x):
        while qpar[x] != x:
            qpar[x] = qpar[qpar[x]]
            x = qpar[x]
        return x

    def qunion(a, b):
        ra, rb = qfind(a), qfind(b)
        if ra != rb:
            qpar[rb] = ra

    for ci in range(ncosets):
        ri = coset_reps[ci]
        g = elems[ri]
        for s, si in zip(gen_set, inv_gens):
            h = ir.compose(ir.compose(s, g), si)
            cj = coset_of_elem[idx[h]]
            qunion(ci, cj)
    qmp = {}
    qid_of_coset = []
    for ci in range(ncosets):
        r = qfind(ci)
        if r not in qmp:
            qmp[r] = len(qmp)
        qid_of_coset.append(qmp[r])
    nqclasses = len(qmp)
    cosets_in_q = collections.defaultdict(list)
    for ci, q in enumerate(qid_of_coset):
        cosets_in_q[q].append(ci)

    # orbit (G-class intersection) sizes inside each coset
    coset_orbit_sizes = []
    coset_orbit_counts = []
    for ci, key in enumerate(cosets):
        cc = collections.Counter(cid[ei] for ei in key)
        coset_orbit_sizes.append(max(cc.values()))
        coset_orbit_counts.append(len(cc))
    q_cD = {}
    q_rhoD = {}
    for q, cis in cosets_in_q.items():
        q_cD[q] = len(cis)
        q_rhoD[q] = max(coset_orbit_sizes[ci] for ci in cis)

    # ball B_8 using the same symmetric closure as previous audits
    ball = {ident_i}
    frontier = [ident_i]
    for R in range(1, 9):
        nxt = []
        for xi in frontier:
            x = elems[xi]
            for s in gen_set:
                y = ir.compose(s, x)
                yi = idx[y]
                if yi not in ball:
                    ball.add(yi)
                    nxt.append(yi)
        frontier = nxt
    E_cl_ball = len({cid[ei] for ei in ball})

    # Lemma 9 corrected global Q-class sum:
    # E_cl^G(B) >= sum_D |B_D| / (c_D * rho_D)
    B_D = collections.Counter()
    ball_cosets = collections.Counter()
    ball_elements_by_coset = collections.defaultdict(list)
    for ei in ball:
        ci = coset_of_elem[ei]
        q = qid_of_coset[ci]
        B_D[q] += 1
        ball_cosets[ci] += 1
        ball_elements_by_coset[ci].append(ei)
    # r_z(B) = number of distinct G-classes represented by B inside coset z.
    r_z_ball = {}
    for ci in range(ncosets):
        eis = ball_elements_by_coset.get(ci, [])
        r_z_ball[ci] = len({cid[ei] for ei in eis})
    per_D = []
    lower = 0.0
    lower_percoset_rho = 0.0
    lower_percoset_exact_r = 0.0
    for q, sizeD in sorted(B_D.items()):
        cD = q_cD[q]
        rhoD = q_rhoD[q]
        term = sizeD / (cD * rhoD)
        lower += term
        # Improved valid incidence versions:
        # sum_cosets |B cap z| / rho_z <= sum_cosets r_z(B) <= c_D * E_D.
        sum_by_rho = sum(ball_cosets[ci] / coset_orbit_sizes[ci] for ci in cosets_in_q[q])
        sum_exact_r = sum(r_z_ball[ci] for ci in cosets_in_q[q])
        lower_percoset_rho += sum_by_rho / cD
        lower_percoset_exact_r += sum_exact_r / cD
        per_D.append({'qclass': q, 'B_D': sizeD, 'c_D': cD, 'rho_D': rhoD,
                      'term': term,
                      'percoset_rho_bound': sum_by_rho / cD,
                      'percoset_exact_r_bound': sum_exact_r / cD,
                      'num_cosets_in_D_met': len([ci for ci in cosets_in_q[q] if ball_cosets[ci] > 0])})
    # Compare also: total number of G-classes met in each Q class and
    # how many cosets of D the ball meets; splitting info.
    all_orbit_sizes = collections.Counter(coset_orbit_sizes)
    result = {
        'status': 'OK',
        'elapsed_seconds': round(time.time() - t0, 2),
        'order_G': order,
        'order_M': M_size,
        'order_Q': ncosets,
        'num_G_classes': nclasses,
        'num_Q_classes': nqclasses,
        'ball_B8': len(ball),
        'E_cl_B8': E_cl_ball,
        'affine_orbit_size_distribution_over_cosets': dict(sorted(all_orbit_sizes.items())),
        'max_affine_orbit_size': max(coset_orbit_sizes),
        'max_linear_like_orbit_claim_note': 'previous worklog recorded G-orbits on M sizes 1,9,27,27; here coset orbit intersections computed directly',
        'lemma9_global_lower_bound': lower,
        'lemma9_certifies_17': lower >= 17.0,
        'lemma9_percoset_rho_lower_bound': lower_percoset_rho,
        'lemma9_percoset_rho_certifies_17': lower_percoset_rho >= 17.0,
        'lemma9_percoset_exact_r_lower_bound': lower_percoset_exact_r,
        'lemma9_percoset_exact_r_certifies_17': lower_percoset_exact_r >= 17.0,
        'per_Q_class': per_D,
        'Q_class_summary': [
            {'qclass': q, 'c_D': q_cD[q], 'rho_D': q_rhoD[q],
             'n_cosets_met_ball': len([ci for ci in cis if ball_cosets[ci] > 0]),
             'B_D': B_D.get(q, 0)}
            for q, cis in sorted(cosets_in_q.items())
        ],
    }
    json.dump(result, open(os.path.join(OUT, 'affine_orbit_audit_longrun03.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in result.items() if k not in ('per_Q_class', 'Q_class_summary')}, indent=1))


if __name__ == '__main__':
    main()
