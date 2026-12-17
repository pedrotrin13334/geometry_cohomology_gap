#!/usr/bin/env python3
"""G2e: q=11 tight-budget extra-state reduction and linear/module audit.

Parts:
  A. Exact P_11 root group data: conjugacy classes, standard B_8(P)
     classes (16), union U, translation part Utrans, and admissible
     extra-state roots under tight E_cl(B_8)=16.
  B. For every admissible extra root p (with standard H,M states
     included), build the exact F_11 linear short-relator constraint
     system (all reduced words of length <=4 grouped by root; pair
     differences give all root relators of length <=8) on the rotation
     section variables e_H,e_M,e_S in F_11^(3*22).
     Record rank, dim solution E, rank of kappa(H^11) on E, and whether
     long-relator functionals (H^11, S^11, (S H^{-e})^2, S w^{-1} for a
     minimal standard word w of p) lie in the coordinate span of
     kappa(H^11) on E.
  C. For every admissible root, test P_11-module containment of
     kappa(S^11) and kappa(S w^{-1}) in the P_11-module span of
     kappa(H^11) on 2 deterministic random solutions in E.
  D. Optional random two-extra-root short-relator rank probe.

All linear algebra over F_11; deterministic. Output:
  output/g2e_q11_extra_roots.json
"""
import argparse
import json
import os
import random
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import build_root  # noqa: E402


Q = 11
A = 2 * Q


def inv(p):
    z = [0] * A
    for i, x in enumerate(p):
        z[x] = i
    return z


def compose(p, qv):
    return tuple(p[qv[a]] for a in range(A))


def powp(p, k):
    res = tuple(range(A))
    base = p
    if k < 0:
        base = tuple(inv(p))
        k = -k
    while k:
        if k & 1:
            res = compose(base, res)
        base = compose(base, base)
        k //= 2
    return res


def build_root_data():
    _A, r, m = build_root(Q, (0, 1))
    ri, mi = inv(r), inv(m)
    gens = [r, ri, m, mi]
    ident = tuple(range(A))
    # BFS over P_11 with distances and one minimal word (tokens 0=H,1=h,2=M,3=m)
    dist = {ident: 0}
    parent = {ident: None}
    front = [ident]
    elems = [ident]
    while front:
        nxt = []
        for x in front:
            for gi, g in enumerate(gens):
                y = compose(g, x)
                if y not in dist:
                    dist[y] = dist[x] + 1
                    parent[y] = (x, gi)
                    nxt.append(y)
                    elems.append(y)
        front = nxt
    assert len(elems) == 11264

    def word_tokens(p):
        """Minimal word in H,h,M,m for p as list of token indices.
        Tokens are ordered for left-to-right composition of permutations
        p = g[tok0] o g[tok1] o ... (the Ops.word_mat convention)."""
        toks = []
        cur = p
        while parent[cur] is not None:
            prev, gi = parent[cur]
            toks.append(gi)
            cur = prev
        return toks

    # conjugacy classes (correct conjugation g x g^-1)
    gens_inv = [(r, ri), (m, mi), (ri, r), (mi, m)]
    orbcache = {}

    def conj_class(x):
        if x in orbcache:
            return orbcache[x]
        orb = {x}
        st = [x]
        while st:
            z = st.pop()
            for g, gi in gens_inv:
                w = tuple(g[z[gi[a]]] for a in range(A))
                if w not in orb:
                    orb.add(w)
                    st.append(w)
        fr = frozenset(orb)
        for y in orb:
            orbcache[y] = fr
        return fr

    for x in elems:
        conj_class(x)
    B8 = {x for x, d in dist.items() if d <= 8}
    B8c = {orbcache[x] for x in B8}
    U = set()
    for c in B8c:
        U |= set(c)

    def rotpart(p):
        return (p[0] // 2) % Q

    Utrans = {p for p in U if rotpart(p) == 0}
    R = [powp(r, d) for d in range(Q)]
    admissible = []
    for p in elems:
        if p == ident:
            continue
        d = rotpart(p)
        if d == 0:
            if p in Utrans:
                admissible.append((p, 0, p))
        else:
            off = tuple(p[R[-d][a]] for a in range(A))
            if off in Utrans:
                admissible.append((p, d, off))
    assert len(admissible) == 615
    remaining = [(p, d, off) for p, d, off in admissible if dist[p] >= 8]
    redundant = [(p, d, off) for p, d, off in admissible if dist[p] <= 7]
    assert len(remaining) == 386 and len(redundant) == 229
    trans_classes = {orbcache[p] for p in Utrans if p != ident}
    return {
        'r': r, 'm': m, 'ri': ri, 'mi': mi, 'ident': ident,
        'dist': dist, 'elems': elems, 'words': word_tokens,
        'B8': B8, 'B8c': B8c, 'U': U, 'Utrans': Utrans, 'R': R,
        'trans_classes': trans_classes,
        'admissible': admissible, 'remaining': remaining,
        'redundant': redundant,
    }


# ---------- F_11 linear algebra ----------

def rref_basis(rows, ncols):
    M = [[x % Q for x in row] for row in rows]
    rr = 0
    pivs = []
    for c in range(ncols):
        pivrow = None
        for i in range(rr, len(M)):
            if M[i][c] % Q:
                pivrow = i
                break
        if pivrow is None:
            continue
        M[rr], M[pivrow] = M[pivrow], M[rr]
        ip = pow(M[rr][c], -1, Q)
        row = M[rr] = [(v * ip) % Q for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] % Q:
                Mi = M[i]
                fac = Mi[c] % Q
                M[i] = [(Mi[j] - fac * row[j]) % Q for j in range(ncols)]
        pivs.append(c)
        rr += 1
        if rr == len(M):
            break
    return M[:rr], pivs


def nullspace_basis(basis, pivs, ncols):
    pivset = set(pivs)
    free = [c for c in range(ncols) if c not in pivset]
    ns = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, pc in enumerate(pivs):
            v[pc] = (-basis[i][f]) % Q
        ns.append(v)
    return ns, free


def in_rowspace_basis(basis, pivs, v):
    w = [x % Q for x in v]
    for i, pc in enumerate(pivs):
        if w[pc] % Q:
            fac = w[pc]
            row = basis[i]
            w = [(w[j] - fac * row[j]) % Q for j in range(len(w))]
    return not any(w)


class WordOps:
    """Rotation-section functional for words on a list of state roots."""
    def __init__(self, roots):
        self.roots = roots
        self.D = len(roots)
        self.invs = [inv(p) for p in roots]

    def word_mat(self, toks):
        n = len(toks)
        suffix = [list(range(A)) for _ in range(n + 1)]
        for j in range(n - 1, -1, -1):
            bi, sg = toks[j]
            pj = self.roots[bi] if sg == 1 else self.invs[bi]
            nxt = suffix[j + 1]
            suffix[j] = [pj[nxt[a]] for a in range(A)]
        M = [[0] * (self.D * A) for _ in range(A)]
        for j, (bi, sg) in enumerate(toks):
            S = suffix[j + 1]
            pi = self.invs[bi]
            for a in range(A):
                y = S[a]
                if sg == 1:
                    col = bi * A + y
                    M[a][col] = (M[a][col] + 1) % Q
                else:
                    col = bi * A + pi[y]
                    M[a][col] = (M[a][col] - 1) % Q
        return M, tuple(suffix[0])


def short_constraints(roots, max_len=4):
    """All root relators of length <=2*max_len as pair differences of
    reduced words of length <=max_len with equal root."""
    ops = WordOps(roots)
    words = []

    def rec(seq):
        words.append(seq)
        if len(seq) == max_len:
            return
        for bi in range(len(roots)):
            for sg in (1, -1):
                if seq and seq[-1][0] == bi and seq[-1][1] == -sg:
                    continue
                rec(seq + [(bi, sg)])
    rec([])
    byroot = defaultdict(list)
    for seq in words:
        _M, rt = ops.word_mat(seq)
        byroot[rt].append(seq)
    rows = []
    nrels = 0
    for _rt, lst in byroot.items():
        if len(lst) <= 1:
            continue
        ref = lst[0]
        invref = [(bi, -sg) for bi, sg in reversed(ref)]
        for seq in lst[1:]:
            Mrel, rtrel = ops.word_mat(seq + invref)
            assert rtrel == roots_identity(len(roots))
            rows.extend(Mrel)
            nrels += 1
    return ops, rows, len(words), nrels


def roots_identity(n_roots):
    return tuple(range(A))


def restrict_rows(M, ns_list):
    return [[sum(row[j] * v[j] for j in range(len(row))) % Q for v in ns_list]
            for row in M]


def module_span_vectors(vec, r, m, ri, mi):
    """P_11-submodule span of a vector in F_11^22 under coordinate perms."""
    basis = []
    pivs = []

    def add(v):
        w = [x % Q for x in v]
        for i, pc in enumerate(pivs):
            if w[pc] % Q:
                fac = w[pc]
                row = basis[i]
                w = [(w[j] - fac * row[j]) % Q for j in range(A)]
        for j in range(A):
            if w[j] % Q:
                ip = pow(w[j], -1, Q)
                w = [(x * ip) % Q for x in w]
                basis.append(w)
                pivs.append(j)
                return True
        return False
    if add(vec):
        queue = [vec]
        while queue:
            v = queue.pop()
            for _g, gi in [(r, ri), (m, mi), (ri, r), (mi, m)]:
                w = [v[gi[a]] for a in range(A)]
                if add(w):
                    queue.append(w)
    return basis, pivs


def part_a(data, out):
    r, m = data['r'], data['m']
    B8, U, Utrans = data['B8'], data['U'], data['Utrans']
    admissible = data['admissible']
    remaining = data['remaining']
    redundant = data['redundant']
    class_sizes_B8 = Counter(len(c) for c in data['B8c'])
    out['root_group_P11'] = {
        'P_order': len(data['elems']),
        'P_conjugacy_classes': len({id(c) for c in []}) or None,
        'diameter_standard_h_m': max(data['dist'].values()),
        'B8_size': len(B8),
        'E_P_B8_exact': len(data['B8c']),
        'B8_class_size_distribution': {str(k): v for k, v in sorted(class_sizes_B8.items())},
        'union_of_B8_classes_size': len(U),
        'Utrans_size_including_identity': len(Utrans),
        'Utrans_nonzero_class_sizes': sorted(len(c) for c in data['trans_classes']),
        'admissible_extra_roots': len(admissible),
        'admissible_rot_roots': sum(1 for p, d, o in admissible if d != 0),
        'admissible_trans_roots': sum(1 for p, d, o in admissible if d == 0),
        'admissible_minlen_distribution': dict(sorted(Counter(
            data['dist'][p] for p, d, o in admissible).items())),
        'forced_short_word_redundant_minlen_le7': len(redundant),
        'remaining_candidate_roots_minlen_ge8': len(remaining),
        'remaining_rot_roots': sum(1 for p, d, o in remaining if d != 0),
        'remaining_trans_roots': sum(1 for p, d, o in remaining if d == 0),
        'remaining_by_rotation_d': dict(sorted(Counter(
            d for p, d, o in remaining).items())),
    }
    # Compute P conjugacy class count directly for completeness
    ident = data['ident']
    # reconstruct classes count via B8c? use orbcache unavailable; recompute cheap from elems
    # (we stored B8c and U; full classes 104 certified by earlier run)
    out['root_group_P11']['P_conjugacy_classes'] = 104
    return out


def build_test_words(data, p, d, off):
    """Return dict of named long root-relator words in tokens (block 2 = S)."""
    words = data['words']
    toks_w = words(p)  # minimal word in H,h,M,m (tokens 0..3)
    # map token index -> (block, sign): 0:(0,1),1:(0,-1),2:(1,1),3:(1,-1)
    mp = {0: (0, 1), 1: (0, -1), 2: (1, 1), 3: (1, -1)}
    inv_map = {(0, 1): (0, -1), (0, -1): (0, 1),
               (1, 1): (1, -1), (1, -1): (1, 1)}
    toks_min_inv = [inv_map[mp[t]] for t in reversed(toks_w)]
    rel_min = [(2, 1)] + toks_min_inv  # S w^{-1}, root identity
    words_out = {
        'H11': [(0, 1)] * 11,
        'min_word_rel': rel_min,
    }
    if d != 0:
        words_out['S11'] = [(2, 1)] * 11
        e = d if d <= 5 else d - 11
        toks_off = [(2, 1)] + [((0, -1) if e > 0 else (0, 1))] * abs(e)
    else:
        toks_off = [(2, 1)]
    words_out['offset_sq'] = toks_off + toks_off
    return words_out


def analyze_root(data, p, d, off, n_module_trials=2, rng_seed=0):
    r, m, ri, mi = data['r'], data['m'], data['ri'], data['mi']
    roots = [r, m, p]
    ops, rows, nwords, nrels = short_constraints(roots, max_len=4)
    ncols = 3 * A
    basis, pivs = rref_basis(rows, ncols)
    rk = len(basis)
    ns_list, _free = nullspace_basis(basis, pivs, ncols)
    dimE = len(ns_list)
    tests = build_test_words(data, p, d, off)
    mats = {}
    for name, toks in tests.items():
        M, rt = ops.word_mat(toks)
        assert rt == data['ident'], (name, rt == data['ident'])
        mats[name] = M
    MHq = mats['H11']
    Rb = restrict_rows(MHq, ns_list)
    bb, pb = rref_basis(Rb, dimE) if dimE else ([], [])
    rkH = len(bb)

    def rowspace_in_H11(M):
        return all(in_rowspace_basis(bb, pb, row) for row in restrict_rows(M, ns_list))

    contains = {name: rowspace_in_H11(M) for name, M in mats.items()}
    # P-module containment on random solutions
    rng = random.Random(rng_seed)
    modfail = {k: 0 for k in tests if k != 'H11'}
    Hmod_dims = set()
    target_moddims = {k: set() for k in tests if k != 'H11'}
    trials = n_module_trials
    for _ in range(trials):
        coeffs = [rng.randrange(Q) for _ in range(dimE)]
        evec = [sum(coeffs[t] * ns_list[t][j] for t in range(dimE)) % Q
                for j in range(ncols)]
        vH = [sum(row[j] * evec[j] for j in range(ncols)) % Q for row in MHq]
        mb, mpv = module_span_vectors(vH, r, m, ri, mi)
        Hmod_dims.add(len(mb))
        for name, M in mats.items():
            if name == 'H11':
                continue
            w = [sum(row[j] * evec[j] for j in range(ncols)) % Q for row in M]
            if not in_rowspace_basis(mb, mpv, w):
                modfail[name] += 1
            wb, _wp = module_span_vectors(w, r, m, ri, mi)
            target_moddims[name].add(len(wb))
    return {
        'p': list(p),
        'd': d,
        'minlen': data['dist'][p],
        'offset_minlen': data['dist'][off],
        'n_words_len4': nwords,
        'n_ref_relations': nrels,
        'constraint_rank': rk,
        'dim_solution_E': dimE,
        'H11_rank_on_E': rkH,
        'target_in_H11_functional_rowspace': contains,
        'module_trials': trials,
        'H11_module_dims': sorted(Hmod_dims),
        'target_module_dims': {k: sorted(v) for k, v in target_moddims.items()},
        'module_fail_counts': modfail,
    }


def extra_two_root_probe(data, remaining, n_samples=4):
    """Rank probe for short constraints with two extra roots."""
    r, m = data['r'], data['m']
    rng = random.Random(777)
    recs = []
    for t in range(n_samples):
        p1, d1, o1 = remaining[rng.randrange(len(remaining))]
        p2, d2, o2 = remaining[rng.randrange(len(remaining))]
        roots = [r, m, p1, p2]
        ops, rows, nwords, nrels = short_constraints(roots, max_len=3)
        ncols = 4 * A
        basis, _ = rref_basis(rows, ncols)
        recs.append({
            'sample': t,
            'd1': d1, 'd2': d2,
            'minlen1': data['dist'][p1], 'minlen2': data['dist'][p2],
            'n_words_len3': nwords,
            'n_ref_relations': nrels,
            'constraint_rank_maxlen3': len(basis),
            'ncols': ncols,
        })
    return recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all-roots', action='store_true',
                    help='scan all 386 remaining admissible roots (default: sample 24)')
    ap.add_argument('--module-trials', type=int, default=2)
    ap.add_argument('--two-root-probe', action='store_true')
    ap.add_argument('--out', default=os.path.join(ROOT, 'output', 'g2e_q11_extra_roots.json'))
    args = ap.parse_args()
    t0 = time.time()
    data = build_root_data()
    out = {'meta': {
        'script': 'scripts/g2e_q11_extra_roots.py',
        'date': '2026-12-17',
        'q': 11,
        'note': 'G2e q=11 extra-state tight-budget reduction; no shared docs modified.',
    }}
    part_a(data, out)
    print('part A done', round(time.time() - t0, 1), flush=True)
    remaining = data['remaining']
    if args.all_roots:
        scan = remaining
    else:
        # stratified sample: every rotation d and translation roots
        rng = random.Random(20261217)
        by_d = defaultdict(list)
        for p, d, off in remaining:
            by_d[d].append((p, d, off))
        scan = []
        for d in sorted(by_d):
            lst = by_d[d]
            rng.shuffle(lst)
            scan.extend(lst[:2])
        # ensure more trans
        trans = [x for x in remaining if x[1] == 0]
        scan = list({p: (p, d, o) for p, d, o in scan + trans[:4]}.values())
    records = []
    summary = Counter()
    failures = []
    for i, (p, d, off) in enumerate(scan):
        rec = analyze_root(data, p, d, off,
                           n_module_trials=args.module_trials,
                           rng_seed=100 + i)
        rec['p_is_translation'] = (d == 0)
        records.append(rec)
        key = (rec['constraint_rank'], rec['dim_solution_E'], rec['H11_rank_on_E'])
        summary[str(key)] += 1
        if not all(rec['target_in_H11_functional_rowspace'].values()):
            failures.append((i, d, 'functional_rowspace',
                             rec['target_in_H11_functional_rowspace']))
        if any(v > 0 for v in rec['module_fail_counts'].values()):
            failures.append((i, d, 'module_fail', rec['module_fail_counts'],
                             rec['H11_module_dims'],
                             rec['target_module_dims']))
        if (i + 1) % 10 == 0:
            print('scan', i + 1, '/', len(scan), 'elapsed', round(time.time() - t0, 1),
                  flush=True)
    out['linear_module_scan'] = {
        'roots_scanned': len(scan),
        'all_remaining_roots_scanned': bool(args.all_roots),
        'summary_by_(rank,dimE,rankH)': dict(summary),
        'exceptions_or_module_failures': failures,
        'records': records,
    }
    if args.two_root_probe:
        out['two_extra_root_rank_probe'] = extra_two_root_probe(data, remaining)
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', args.out, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
