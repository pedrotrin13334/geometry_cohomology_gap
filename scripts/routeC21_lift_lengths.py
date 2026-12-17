#!/usr/bin/env python3
"""Route C21: free-section lifting cost of Basilica section pairs.

Facts measured (light, single-threaded):
  * exact free-group lift templates for the Basilica recursion:
      b=(1,a) length1, aa=(b,b) length2, abA=(a,1) length3
    and (a^k,1) has a free lift of length k+2;
  * exact bidirectional BFS certificates in the free section-pair graph:
      (Bab, baB)   min lift length 12  (sum 6, excess 6)
      (Baba, baBa) min lift length 14  (sum 8, excess 6)
      (a, empty)   min lift length 3   (sum 1, excess 2)
  * restricted 2-register emitter search (no cancellations of target
    letters) for the separated family (Baba)^k vs (baBa)^k gives excess
    4k+2 for k=1,2,3 (lengths 8k + 4k+2);
  * sampled A_4 section pairs from exact geodesic words in G_4:
    aligned free lift lengths and the fraction with total <= 32 (the
    critical radius at level 5), with budgets up to 10.

The restricted emitter lower-bound model forbids cancelling target
letters; for the small certified pairs bidirectional BFS confirms the
values are exact in the free section-pair graph.

Writes only output/routeC21_lift_lengths.json.
"""
import collections
import json
import os
import random
import sys
import time
from collections import deque
from functools import lru_cache

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC21_lift_lengths.json")

INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}


def free_red(w):
    st = []
    for x in w:
        if st and st[-1] == INV[x]:
            st.pop()
        else:
            st.append(x)
    return ''.join(st)


def free_mul(*ws):
    r = ''
    for w in ws:
        r = free_red(r + w)
    return r


# Symbolic sections with the left-multiplication loop convention used by
# routeC4_common: starting from identity, reading a word left to right
# updates p <- g o p.  A generator's root perm and sections:
# a: rho=1, secs=(1,b); A: rho=1, secs=(B,1);
# b: rho=0, secs=(1,a); B: rho=0, secs=(1,A).
SEC_MAP = {
    'a': (1, (), ('b',)),
    'A': (1, ('B',), ()),
    'b': (0, (), ('a',)),
    'B': (0, (), ('A',)),
}


def free_sections(w):
    rho = 0
    s0, s1 = (), ()
    for ch in w:
        rg, g0, g1 = SEC_MAP[ch]
        if rho == 0:
            ns0 = free_mul(''.join(g0), ''.join(s0))
            ns1 = free_mul(''.join(g1), ''.join(s1))
        else:
            ns0 = free_mul(''.join(g1), ''.join(s0))
            ns1 = free_mul(''.join(g0), ''.join(s1))
        rho ^= rg
        s0, s1 = tuple(ns0), tuple(ns1)
    return rho, ''.join(s0), ''.join(s1)


# Right-multiplication pair machine on reduced section words:
# b: (u,v)->(u, v a); B: (u,v)->(u, v A);
# a: (u,v)->(v, u b); A: (u,v)->(v B, u).
def pair_ops(st):
    u, v = st
    return [
        (u, free_red(v + 'a')),
        (u, free_red(v + 'A')),
        (v, free_red(u + 'b')),
        (free_red(v + 'B'), u),
    ]


def bidir_min(target, maxhalf, cap=200000):
    start = ('', '')
    if target == start:
        return {'min_length': 0, 'complete': True}
    df = {start: 0}
    q = deque([start])
    capped = False
    while q:
        st = q.popleft()
        d = df[st]
        if d >= maxhalf:
            continue
        for nb in pair_ops(st):
            if nb not in df:
                df[nb] = d + 1
                q.append(nb)
                if len(df) > cap:
                    capped = True
                    break
        if capped:
            break
    db = {target: 0}
    q = deque([target])
    best = None
    capped2 = False
    while q:
        st = q.popleft()
        d = db[st]
        if st in df:
            val = d + df[st]
            if best is None or val < best:
                best = val
        if d >= maxhalf:
            continue
        if best is not None and d + 1 >= best:
            continue
        for nb in pair_ops(st):
            if nb not in db:
                db[nb] = d + 1
                q.append(nb)
                if len(db) > cap:
                    capped2 = True
                    break
        if capped2:
            break
    return {
        'min_length': best,
        'forward_states': len(df),
        'backward_states': len(db),
        'capped': capped or capped2,
        'max_half_depth': maxhalf,
    }


# Restricted emitter search (no target-letter cancellations).  State
# o=0/1, allowed emissions (coord, letter, new_o).
ALLOWED = {
    0: [(0, 'b', 1), (1, 'a', 0), (1, 'A', 0), (1, 'B', 1)],
    1: [(0, 'a', 1), (0, 'A', 1), (0, 'B', 0), (1, 'b', 0)],
}


def min_extra(U, V, budget, nodecap=1500000):
    n, m = len(U), len(V)
    count = [0]

    @lru_cache(maxsize=None)
    def dfs(i, j, o, s0, s1, used):
        count[0] += 1
        if count[0] > nodecap:
            return False
        if used > budget:
            return False
        if i == n and j == m and o == 0 and not s0 and not s1:
            return True
        if used + len(s0) + len(s1) > budget:
            return False
        for coord, ch, no in ALLOWED[o]:
            stack = s0 if coord == 0 else s1
            idx = i if coord == 0 else j
            tgt = U if coord == 0 else V
            if stack:
                if ch == INV[stack[-1]]:
                    ns = stack[:-1]
                    nu = used + 1
                    if coord == 0:
                        if dfs(i, j, no, ns, s1, nu):
                            return True
                    else:
                        if dfs(i, j, no, s0, ns, nu):
                            return True
                else:
                    nu = used + 1
                    if nu + len(stack) + 1 > budget:
                        continue
                    ns = stack + ch
                    if coord == 0:
                        if dfs(i, j, no, ns, s1, nu):
                            return True
                    else:
                        if dfs(i, j, no, s0, ns, nu):
                            return True
            else:
                if idx < len(tgt) and tgt[idx] == ch:
                    if coord == 0:
                        if dfs(i + 1, j, no, s0, s1, used):
                            return True
                    else:
                        if dfs(i, j + 1, no, s0, s1, used):
                            return True
                else:
                    nu = used + 1
                    if nu + 1 <= budget:
                        ns = stack + ch
                        if coord == 0:
                            if dfs(i, j, no, ns, s1, nu):
                                return True
                        else:
                            if dfs(i, j, no, s0, ns, nu):
                                return True
        return False

    ok = dfs(0, 0, 0, '', '', 0)
    return {'ok': ok, 'states': count[0], 'capped': count[0] > nodecap}


def find_min_extra(U, V, budgets, nodecap=1500000):
    for b in budgets:
        r = min_extra(U, V, b, nodecap=nodecap)
        if r['capped']:
            return {'min_extra': None, 'capped_at_budget': b, 'budget': b}
        if r['ok']:
            return {'min_extra': b, 'states': r['states'], 'budget': b}
    return {'min_extra': None, 'capped_at_budget': None}


def build_G4():
    auto = C.build_named_automaton("basilica")
    gens = auto.level_gens(4, unique=True)
    G, _ = C.group_closure(gens, cap=100000)
    d4, _ = C.ball_distances(gens, 60, cap=100000)
    e = C.identity(len(gens[0]))
    allg = [gens[0], gens[1], C.inv(gens[0]), C.inv(gens[1])]
    names = ['a', 'b', 'A', 'B']
    parent = {e: None}
    q = deque([e])
    while q:
        x = q.popleft()
        for nm, g in zip(names, allg):
            y = C.compose(g, x)
            if y not in d4:
                continue
            if y not in parent:
                parent[y] = (x, nm)
                q.append(y)

    def red(w):
        st = []
        for ch in w:
            if st and st[-1] == INV[ch]:
                st.pop()
            else:
                st.append(ch)
        return ''.join(st)

    def wordof(x):
        out = []
        while parent[x] is not None:
            x, nm = parent[x]
            out.append(nm)
        return red(''.join(out)[::-1])

    return auto, gens, G, d4, wordof


def main():
    t0 = time.time()
    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC21_lift_lengths",
        "templates": {},
        "bidir_certificates": [],
        "emitter_separated_family": [],
        "sampled_A4_pairs": {},
    }

    # Templates in the free recursion
    for w in ['b', 'aa', 'abA']:
        res["templates"][w] = {
            "root_perm": free_sections(w)[0],
            "sections": [free_sections(w)[1], free_sections(w)[2]],
        }
    # (a^k,1) word a b^k A length k+2
    res["templates"]["a_bk_A_family"] = []
    for k in range(1, 7):
        w = 'a' + 'b' * k + 'A'
        rho, s0, s1 = free_sections(w)
        res["templates"]["a_bk_A_family"].append({
            "k": k, "word": w, "length": len(w),
            "root_perm": rho, "sections": [s0, s1],
        })

    # Exact bidirectional certificates in the free section-pair graph
    for U, V, half in [
        ('a', '', 2),  # length 3: ball 2 + 2 sufficient?
        ('Bab', 'baB', 6),
        ('Baba', 'baBa', 7),
    ]:
        # For (a,''), use half 3 to be safe
        h = 3 if (U, V) == ('a', '') else half
        info = bidir_min((U, V), h)
        info.update({
            "pair": [U, V], "sum_free_lengths": len(U) + len(V),
            "excess": (None if info['min_length'] is None
                       else info['min_length'] - len(U) - len(V)),
        })
        res["bidir_certificates"].append(info)

    # Emitter search on separated family
    for k in range(1, 4):
        U = 'Baba' * k
        V = 'baBa' * k
        budgets = list(range(0, 4 * k + 8, 2))
        r = find_min_extra(U, V, budgets, nodecap=1000000)
        r.update({
            "k": k, "U": U, "V": V,
            "sum_free_lengths": len(U) + len(V),
            "total_if_min": (None if r['min_extra'] is None
                             else len(U) + len(V) + r['min_extra']),
        })
        res["emitter_separated_family"].append(r)

    # Sampled A4 section pairs and free lift lengths vs R=32
    auto, gens, G, d4, wordof = build_G4()
    gens3 = auto.level_gens(3, unique=True)
    G3, _ = C.group_closure(gens3, cap=100000)
    N3, _, _, _ = C.derived_subgroup(G3, gens3, cap=100000)
    N3set = set(N3)
    N4, _, _, _ = C.derived_subgroup(G, gens, cap=100000)

    def sections_at_root(p, d, lev):
        M = d ** (lev - 1)
        root, secs = [], []
        for a in range(d):
            img0 = p[a * M] // M
            root.append(img0)
            s = []
            for w in range(M):
                s.append(p[a * M + w] % M)
            secs.append(tuple(s))
        return tuple(root), tuple(secs)

    A4 = []
    for y in N4:
        root, secs = sections_at_root(y, 2, 4)
        if root == (0, 1) and secs[0] in N3set and secs[1] in N3set:
            A4.append(y)
    words = [wordof(y) for y in A4]

    def eb(w):
        return w.count('b') - w.count('B')

    def align(U, V):
        diff = eb(U) - eb(V)
        if diff > 0:
            return U, V + 'b' * diff
        if diff < 0:
            return U + 'B' * (-diff), V
        return U, V

    random.seed(3)
    sample = []
    resolved = []
    fails = 0
    for _ in range(120):
        U, V = random.choice(words), random.choice(words)
        U2, V2 = align(U, V)
        r = find_min_extra(U2, V2, [2, 4, 6, 8, 10], nodecap=600000)
        sample.append(r)
        if r['min_extra'] is None:
            fails += 1
        else:
            resolved.append((len(U2) + len(V2), r['min_extra'],
                             len(U2) + len(V2) + r['min_extra']))
    res["sampled_A4_pairs"] = {
        "num_A4": len(A4),
        "word_length_counts": {
            str(k): v for k, v in sorted(collections.Counter(
                len(w) for w in words).items())
        },
        "eb_counts": {
            str(k): v for k, v in sorted(collections.Counter(
                eb(w) for w in words).items())
        },
        "sample_size": 120,
        "resolved": len(resolved),
        "unresolved_budget_gt_10": fails,
        "aligned_sum_mean": (
            sum(r[0] for r in resolved) / len(resolved) if resolved else None
        ),
        "excess_distribution": dict(collections.Counter(r[1] for r in resolved)),
        "total_mean": (
            sum(r[2] for r in resolved) / len(resolved) if resolved else None
        ),
        "resolved_total_le_32": sum(1 for r in resolved if r[2] <= 32),
        "resolved_fraction_total_le_32": (
            sum(1 for r in resolved if r[2] <= 32) / len(resolved)
            if resolved else None
        ),
    }

    res["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
