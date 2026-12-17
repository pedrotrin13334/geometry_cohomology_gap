#!/usr/bin/env python3
"""Route D6 audit (light, single-threaded).

Computes:
  1. exact new-sphere cycle-type increments s_R for GS3 and Hanoi3
     finite level actions (small R, capped BFS) - finite-window
     illustration of D5-1;
  2. orbit profiles and local section-quotient child actions for the
     root-transitive intransitive ternary candidates
     a2t_0a03c6c6c6 and a2t_a15d2e5ada, checking the local criterion:
     G transitive on L_{n-1} but not L_n iff a vertex-stabilizer
     section quotient is intransitive on children;
  3. smooth cycle-length counts and free decoration-subset counts to
     quantify the D4-3 assignment-multiplicity caveat.

Writes output/routeD6_audit.json only.
"""

from __future__ import annotations

import json
import math
import os
import re
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD6_audit.json")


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
    def __init__(self, d, recs):
        self.d = d
        self.recs = recs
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


def build_gs3():
    recs = [((1, 2, 0), [-1, -1, -1]),
            ((2, 0, 1), [-1, -1, -1]),
            ((0, 1, 2), [0, 1, 2]),
            ((0, 1, 2), [1, 0, 3])]
    return Automaton(3, recs)


def build_hanoi3():
    recs = [((0, 2, 1), [0, -1, -1]),
            ((2, 1, 0), [-1, 1, -1]),
            ((1, 0, 2), [-1, -1, 2])]
    return Automaton(3, recs)


def parse_cycle3(s):
    if s in ("()", ""):
        return (0, 1, 2)
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(3))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def build_from_sweep(rep, d=3):
    outs = rep["outs"]
    trans = rep["trans"]
    sigs = [parse_cycle3(o) for o in outs]
    recs = []
    for s in range(len(outs)):
        secs = []
        for a in range(d):
            t = trans[s][a]
            secs.append(-1 if t == 0 else t - 1)
        recs.append((sigs[s], tuple(secs)))
    return Automaton(d, recs)


def bfs_sphere_types(aut, n, rmax=10, cap=12000):
    d = aut.d
    npts = d ** n
    gens = aut.gens(n)
    ident = tuple(range(npts))
    dist = {ident: 0}
    frontier = [ident]
    new_types_by_R = {}
    cum = set()
    rows = []
    for R in range(1, rmax + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in dist:
                    dist[y] = R
                    nxt.append(y)
                    if len(dist) >= cap:
                        break
            if len(dist) >= cap:
                break
        frontier = nxt
        if not frontier:
            break
        sphere_types = {cycle_type(y) for y in frontier}
        new_types = sphere_types - cum
        cum |= sphere_types
        rows.append({
            "R": R,
            "sphere_elements": len(frontier),
            "sphere_types": len(sphere_types),
            "new_sphere_types": len(new_types),
            "cumulative_types": len(cum),
            "log_new_over_R": round(math.log(len(new_types)) / R, 4)
            if new_types else 0.0,
        })
        if len(dist) >= cap:
            rows[-1]["capped"] = True
            break
    return {"level": n, "degree": npts, "rows": rows,
            "total_ball_elements": len(dist), "capped": len(dist) >= cap}


def orbits_of(gens, npts):
    seen = bytearray(npts)
    sizes = []
    for i in range(npts):
        if not seen[i]:
            seen[i] = 1
            q = [i]
            sz = 0
            while q:
                x = q.pop()
                sz += 1
                for g in gens:
                    y = g[x]
                    if not seen[y]:
                        seen[y] = 1
                        q.append(y)
            sizes.append(sz)
    return sorted(sizes)


def orbit_profiles():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    groups = {}
    for nm in ["a2t_0a03c6c6c6", "a2t_a15d2e5ada",
               "a2t_78170470ab"]:
        aut = build_from_sweep(D["representatives"][nm], 3)
        rows = []
        for n in [1, 2, 3, 4]:
            d = 3
            npts = d ** n
            # build level perms directly using aut.gens(n)
            gens = aut.gens(n)
            rows.append({
                "level": n, "degree": npts,
                "orbit_count": len(orbits_of(gens, npts)),
                "orbit_sizes": orbits_of(gens, npts),
            })
        groups[nm] = {"orbit_profile": rows}
    # local criterion at first failure level 2 for the two intransitive
    # candidates: vertex stabilizer St_G(v) section quotient on children
    for nm in ["a2t_0a03c6c6c6", "a2t_a15d2e5ada"]:
        aut = build_from_sweep(D["representatives"][nm], 3)
        n = 3
        npts = 3 ** n
        gens = aut.gens(n)
        G = closure(gens, cap=10000)
        block = 3 ** (n - 1)
        # stabilizer of vertex 0 at level1
        stab0 = [p for p in G if p[0] // block == 0]
        subwords = list(product(range(3), repeat=n - 1))
        subidx = {w: i for i, w in enumerate(subwords)}
        sec_perms = set()
        for p in stab0:
            q = [0] * (3 ** (n - 1))
            for i, w in enumerate(subwords):
                src = 0 * block + i
                val = p[src]
                outw = []
                rem = val
                for j in range(n):
                    pw = 3 ** (n - 1 - j)
                    outw.append(rem // pw)
                    rem %= pw
                q[i] = subidx[tuple(outw[1:])]
            sec_perms.add(tuple(q))
        Q = closure(list(sec_perms), cap=10000) if sec_perms else None
        # restriction of Q to its first-level action on children of 0:
        # degree 3 action from outw[0]? q on suffix first letter = index // 3^(n-2)
        deg = 3 ** (n - 1)
        child_perm_gens = set()
        for q in Q:
            # Q acts on suffix tree of depth n-1; its action on first
            # suffix letter is q[i] // (3^(n-2))
            cp = [0] * 3
            for a in range(3):
                src = a * (3 ** (n - 2))
                cp[a] = q[src] // (3 ** (n - 2))
            child_perm_gens.add(tuple(cp))
        groups[nm]["stab0_section_quotient"] = {
            "stab0_order_at_level3": len(stab0),
            "Q_order": len(Q) if Q else None,
            "child_action_gens": sorted(child_perm_gens),
            "child_action_orbits": orbits_of(list(child_perm_gens), 3),
        }
    return groups


def closure(gens, cap=10000):
    n = len(gens[0])
    e = tuple(range(n))
    ag = list(dict.fromkeys(list(gens) + [inv_perm(g) for g in gens]))
    seen = {e}
    q = deque([e])
    while q:
        x = q.popleft()
        for g in ag:
            y = compose(g, x)
            if y not in seen:
                seen.add(y)
                if len(seen) > cap:
                    return None
                q.append(y)
    return seen


def smooth_lengths(d, h):
    """P-smooth cycle lengths possible in Aut(T_d) on L_h, P=primes of |S_d|."""
    if d == 2:
        primes = [2]
    elif d == 3:
        primes = [2, 3]
    else:
        primes = [2, 3, 5]
    N = d ** h
    vals = set()
    def rec(i, cur):
        if i == len(primes):
            vals.add(cur)
            return
        p = primes[i]
        x = cur
        while x <= N:
            rec(i + 1, x)
            if x > N // p:
                break
            x *= p
    rec(0, 1)
    return len(vals)


def assignment_caveat_table():
    rows = []
    for d in [2, 3]:
        for h in [2, 4, 6, 8, 10]:
            q = smooth_lengths(d, h)
            # free decoration subset count for k=R=5 out of q lengths
            R = 5
            subsets = math.comb(q + R, R) if q + R < 10000 else None
            rows.append({
                "d": d, "h": h, "smooth_length_count": q,
                "binom_q_plus_5_5": subsets,
                "log_over_R": round(math.log(subsets) / R, 3)
                if subsets else None,
            })
    return rows


def main():
    gs3 = build_gs3()
    hanoi = build_hanoi3()
    res = {
        "source": "routeD6_audit",
        "new_sphere_types": {
            "gs3_L4": bfs_sphere_types(gs3, 4, rmax=10, cap=12000),
            "hanoi3_L4": bfs_sphere_types(hanoi, 4, rmax=10, cap=12000),
        },
        "orbit_profiles_local_criterion": orbit_profiles(),
        "assignment_multiplicity_table": assignment_caveat_table(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
