#!/usr/bin/env python3
"""Route D4 audit (light, sequential).

Computes:
  1. finite-quotient Goursat/section-kernel data for Bellaterra,
     lamplighter and the Z^2 3-state binary automaton: order of G,
     St_G(1), section-image orders at each first-level letter, and
     finite-level outside-block kernels;
  2. sphere vs cumulative cycle-type profiles for Grigorchuk (level 4),
     Basilica (level 4), GS3 (level 3), Bellaterra (level 4);
  3. randomized section-word total-length budget checks for bounded
     automata (Grigorchuk, Basilica, GS3): sum of lengths of all
     level-k section words of a word of length R is <= K R.

Writes output/routeD4_audit.json only.
"""

from __future__ import annotations

import json
import os
import random
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD4_audit.json")


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv_perm(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def cycle_type(p):
    n = len(p)
    seen = bytearray(n)
    out = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = 1
                j = p[j]
                l += 1
            out.append(l)
    out.sort()
    return tuple(out)


class Automaton:
    def __init__(self, d, recs, names):
        self.d = d
        self.recs = recs
        self.names = names
        self._cache = {}

    def level_perm(self, s, lev):
        key = (s, lev)
        if key in self._cache:
            return self._cache[key]
        if lev == 0:
            res = (0,)
        else:
            sig, secs = self.recs[s]
            M = self.d ** (lev - 1)
            subs = [self.level_perm(t, lev - 1) if t >= 0
                    else tuple(range(M)) for t in secs]
            out = [0] * (self.d * M)
            for a in range(self.d):
                b = sig[a]
                sp = subs[a]
                for w in range(M):
                    out[a * M + w] = b * M + sp[w]
            res = tuple(out)
        self._cache[key] = res
        return res

    def gens(self, lev):
        out = []
        seen = set()
        for s in range(len(self.recs)):
            p = self.level_perm(s, lev)
            if p not in seen:
                seen.add(p)
                out.append(p)
        for p in list(out):
            q = inv_perm(p)
            if q not in seen:
                seen.add(q)
                out.append(q)
        return out


def build_grig():
    recs = [((1, 0), [-1, -1]),
            ((0, 1), [0, 2]),
            ((0, 1), [0, 3]),
            ((0, 1), [-1, 1])]
    return Automaton(2, recs, ["a", "b", "c", "d"])


def build_basilica():
    recs = [((1, 0), [-1, 1]),
            ((0, 1), [-1, 0])]
    return Automaton(2, recs, ["a", "b"])


def build_bell():
    recs = [((1, 0), [2, 2]),
            ((0, 1), [0, 1]),
            ((0, 1), [1, 0])]
    return Automaton(2, recs, ["a", "b", "c"])


def build_gs3():
    recs = [((1, 2, 0), [-1, -1, -1]),
            ((2, 0, 1), [-1, -1, -1]),
            ((0, 1, 2), [0, 1, 2]),
            ((0, 1, 2), [1, 0, 3])]
    return Automaton(3, recs, ["a", "a^-1", "t", "t^-1"])


def build_lamplighter():
    recs = [((1, 0), [1, 0]),
            ((0, 1), [1, 0])]
    return Automaton(2, recs, ["a", "b"])


def build_z2_automaton98():
    # A=(B,B), B=(C,A)sigma, C=(A,A)
    recs = [((0, 1), [1, 1]),
            ((1, 0), [2, 0]),
            ((0, 1), [0, 0])]
    return Automaton(2, recs, ["A", "B", "C"])


def closure_bfs(gens, npts, cap=20000):
    ident = tuple(range(npts))
    dist = {ident: 0}
    frontier = [ident]
    R = 0
    capped = False
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in dist:
                    dist[y] = R + 1
                    nxt.append(y)
                    if len(dist) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        R += 1
        if capped:
            break
    return dist, capped


def section_kernel_data(name, aut, n):
    d = aut.d
    npts = d ** n
    block = npts // d
    gens = aut.gens(n)
    dist, capped = closure_bfs(gens, npts, cap=20000)
    G = dist
    # root stabilizer: elements fixing every first-level letter
    H = [p for p in G
         if all(p[i] // block == i // block for i in range(npts))]
    out = {
        "name": name, "level": n, "degree": npts,
        "group_order_lower_bound": len(G),
        "group_closed": not capped,
        "group_order": len(G) if not capped else None,
        "root_stabilizer_order": len(H),
        "section_images": {},
        "outside_block_kernels": {},
    }
    subwords = list(product(range(d), repeat=n - 1))
    subidx = {w: i for i, w in enumerate(subwords)}
    for x in range(d):
        sec_perms = set()
        for p in H:
            q = [0] * (d ** (n - 1))
            for i, w in enumerate(subwords):
                src = x * (d ** (n - 1)) + i
                val = p[src]
                outw = []
                rem = val
                for j in range(n):
                    pw = d ** (n - 1 - j)
                    outw.append(rem // pw)
                    rem %= pw
                q[i] = subidx[tuple(outw[1:])]
            sec_perms.add(tuple(q))
        # group generated by sec_perms (closure)
        if sec_perms:
            sg = list(sec_perms)
            # add inverses
            ag = list(dict.fromkeys(sg + [inv_perm(z) for z in sg]))
            ident = tuple(range(d ** (n - 1)))
            seen = {ident}
            dq = deque([ident])
            while dq:
                a = dq.popleft()
                for b in ag:
                    c = compose(b, a)
                    if c not in seen:
                        seen.add(c)
                        dq.append(c)
            out["section_images"][str(x)] = {
                "order": len(seen),
                "is_2_power": (len(seen) & (len(seen) - 1)) == 0,
            }
        else:
            out["section_images"][str(x)] = {"order": 1, "is_2_power": True}
        # outside-block kernel: elements fixing all level-n vertices outside block x
        outside = [i for i in range(npts) if i // block != x]
        ker = [p for p in G if all(p[i] == i for i in outside)]
        out["outside_block_kernels"][str(x)] = len(ker)
    return out


def sphere_type_profiles(name, aut, n, cap=20000):
    d = aut.d
    npts = d ** n
    gens = aut.gens(n)
    dist, capped = closure_bfs(gens, npts, cap=cap)
    if capped:
        return {"name": name, "level": n, "capped": True,
                "order_lower_bound": len(dist)}
    by_R = {}
    for p, R in dist.items():
        by_R.setdefault(R, []).append(cycle_type(p))
    cum = set()
    rows = []
    for R in range(0, max(dist.values()) + 1):
        sphere_cts = by_R.get(R, [])
        cum.update(sphere_cts)
        rows.append({
            "R": R,
            "sphere_elements": len(sphere_cts),
            "sphere_types": len(set(sphere_cts)),
            "cumulative_types": len(cum),
        })
    return {
        "name": name, "level": n, "degree": npts,
        "order": len(dist), "diameter": max(dist.values()),
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Section-word budget random check
# ---------------------------------------------------------------------------

def reduce_word(w):
    st = []
    for l in w:
        if st and st[-1][0] == l[0] and st[-1][1] == -l[1]:
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def sections_word(aut, w):
    d = aut.d
    # precompute inverse root perms/state transitions lazily
    sig = [r[0] for r in aut.recs]
    secs = [r[1] for r in aut.recs]
    sinv = [inv_perm(s) for s in sig]
    # inverse state section: need inverse state of same index? For our
    # checks use only positive state words, so exponents +1.
    root = tuple(range(d))
    sec = [[] for _ in range(d)]
    for (s, e) in w:
        assert e == 1
        rl = sig[s]
        root = tuple(root[rl[i]] for i in range(d))
        newsec = [None] * d
        for a in range(d):
            sa = rl[a]
            t = secs[s][a]
            add = [] if t < 0 else [(t, 1)]
            newsec[a] = sec[sa] + add
        sec = newsec
    return root, [reduce_word(tuple(z)) for z in sec]


def total_section_length(aut, w, level):
    if level == 0:
        return len(w)
    root, secs = sections_word(aut, w)
    return sum(total_section_length(aut, z, level - 1) for z in secs)


def budget_check():
    random.seed(4242)
    specs = [("grigorchuk", build_grig(), 2), ("basilica", build_basilica(), 1),
             ("gs3", build_gs3(), 3)]
    out = {}
    for name, aut, K in specs:
        rows = []
        for R in [5, 10, 15, 20]:
            ratios = []
            for _ in range(12):
                w = tuple((random.randrange(len(aut.recs)), 1)
                          for _ in range(R))
                for lv in [1, 2]:
                    tot = total_section_length(aut, w, lv)
                    ratios.append((tot, lv))
            max_ratio = max(tot / R for tot, _ in ratios)
            rows.append({"R": R, "max_total_section_length_over_R":
                         round(max_ratio, 3), "K_expected": K})
        out[name] = rows
    return out


def main():
    section_data = {
        "bellaterra_L3": section_kernel_data("bellaterra", build_bell(), 3),
        "bellaterra_L4": section_kernel_data("bellaterra", build_bell(), 4),
        "lamplighter_L4": section_kernel_data(
            "lamplighter", build_lamplighter(), 4),
        "z2_automaton98_L4": section_kernel_data(
            "z2_automaton98", build_z2_automaton98(), 4),
    }
    profiles = {
        "grigorchuk_L4": sphere_type_profiles(
            "grigorchuk", build_grig(), 4, cap=10000),
        "basilica_L4": sphere_type_profiles(
            "basilica", build_basilica(), 4, cap=10000),
        "gs3_L3": sphere_type_profiles("gs3", build_gs3(), 3, cap=10000),
        "bellaterra_L4": sphere_type_profiles(
            "bellaterra", build_bell(), 4, cap=10000),
    }
    res = {
        "source": "routeD4_audit",
        "section_kernel_data": section_data,
        "sphere_type_profiles": profiles,
        "section_budget_random_check": budget_check(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
