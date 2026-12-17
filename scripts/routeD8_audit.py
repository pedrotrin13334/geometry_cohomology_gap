#!/usr/bin/env python3
"""Route D8 audit (light, single-threaded).

Computes:
  1. level-6 new-sphere cycle-type increments for GS3 and Hanoi3 at
     R<=8 (faithful higher-level window than D6 level 4);
  2. small-level Basilica word-metric distortion ratio between B_n and
     B_n' (levels 3 and 4), using a minimal-size generating set of the
     derived quotient;
  3. finite-abelianization candidate scan among transitive
     non-metabelian small-sweep fingerprints (abelianization orders at
     levels 2-4 from atlas.sqlite).

Writes output/routeD8_audit.json only.
"""

from __future__ import annotations

import json
import math
import os
import re
import sqlite3
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD8_audit.json")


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


def build_basilica():
    recs = [((1, 0), [-1, 1]),
            ((0, 1), [-1, 0])]
    return Automaton(2, recs)


def build_from_sweep(rep, d=3):
    def parse_cycle3(s):
        if s in ("()", ""):
            return (0, 1, 2)
        cyc = [int(x) - 1 for x in s.strip("()").split(",")]
        p = list(range(3))
        for i in range(len(cyc)):
            p[cyc[i]] = cyc[(i + 1) % len(cyc)]
        return tuple(p)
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


def bfs_sphere(aut, n, rmax=8, cap=3000):
    d = aut.d
    npts = d ** n
    gens = aut.gens(n)
    ident = tuple(range(npts))
    dist = {ident: 0}
    frontier = [ident]
    cum = set()
    rows = []
    for R in range(1, rmax + 1):
        nxt = []
        capped = False
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in dist:
                    dist[y] = R
                    nxt.append(y)
                    if len(dist) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        if not frontier:
            break
        st = {cycle_type(y) for y in frontier}
        new = st - cum
        cum |= st
        rows.append({
            "R": R, "sphere_elements": len(frontier),
            "sphere_types": len(st), "new_types": len(new),
            "cumulative_types": len(cum),
            "log_new_over_R": round(math.log(len(new)) / R, 4)
            if new else 0.0,
        })
        if capped:
            rows[-1]["capped"] = True
            break
    return {"level": n, "degree": npts, "ball_elements": len(dist),
            "rows": rows}


def closure(gens, cap=20000):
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


def bfs_dist(gens, group):
    ident = tuple(range(len(gens[0])))
    dist = {ident: 0}
    q = deque([ident])
    ag = list(dict.fromkeys(list(gens) + [inv_perm(g) for g in gens]))
    while q:
        x = q.popleft()
        dx = dist[x]
        for g in ag:
            y = compose(g, x)
            if y not in dist and y in group:
                dist[y] = dx + 1
                q.append(y)
    return dist


def basilica_distortion_small():
    aut = build_basilica()
    out = {}
    for n in [3, 4]:
        d = 2
        npts = d ** n
        a, b = aut.level_perm(0, n), aut.level_perm(1, n)
        B = closure([a, b], cap=6000)
        # derived subgroup normal closure of [a,b]
        comm = compose(compose(a, b), compose(inv_perm(a), inv_perm(b)))
        conj = {compose(compose(h, comm), inv_perm(h)) for h in B}
        D = closure(list(conj) + [comm], cap=6000)
        # greedy small generating set of D from its elements
        Dlist = list(D)
        gens_D = []
        sub = {tuple(range(npts))}
        idx = 0
        while len(sub) < len(D) and idx < len(Dlist):
            cand = Dlist[idx]
            if cand not in sub:
                gens_D.append(cand)
                sub = closure(gens_D, cap=6000)
            idx += 1
        dB = bfs_dist([a, b], B)
        dD = bfs_dist(gens_D, D)
        ratios = []
        for x in D:
            if dD.get(x, 0) > 0 and dB.get(x, 0) > 0:
                ratios.append(dD[x] / dB[x])
        out[str(n)] = {
            "B_order": len(B), "D_order": len(D),
            "D_generators_found": len(gens_D),
            "max_D_over_B_length": round(max(ratios), 3) if ratios else None,
            "median_ratio": round(sorted(ratios)[len(ratios)//2], 3)
            if ratios else None,
            "max_D_length": max(dD.values()) if dD else None,
            "max_B_length_on_D": max(dB[x] for x in D) if dB else None,
        }
    return out


def finite_ab_candidates():
    scan_path = os.path.join(ROOT, "output", "routeD2_structure_scan.json")
    if not os.path.exists(scan_path):
        return None
    scan = json.load(open(scan_path))["sweep_transitivity"]
    con = sqlite3.connect("file:" + os.path.join(ATLAS, "atlas.sqlite")
                          + "?mode=ro", uri=True)
    cur = con.cursor()
    rows = []
    for tag in ["a3", "a2t", "a4b"]:
        nontrans = {x["name"] for x in scan.get(tag, {}).get(
            "non_level_transitive", []) if isinstance(x, dict)}
        names = [r[0] for r in cur.execute(
            "select p.name from presentation p join growth g on "
            "g.presentation_id=p.id where p.name like ? and g.finite=0 "
            "and g.metabelian=0", (tag + "_%",))]
        for nm in names:
            if not nm.startswith(tag + "_"):
                continue
            if nm in nontrans:
                continue
            lev = cur.execute(
                "select l.n,l.abelian,l.order_text from presentation p "
                "join level l on l.presentation_id=p.id where p.name=? "
                "order by l.n", (nm,)).fetchall()
            if not lev:
                continue
            rows.append({
                "name": nm, "tag": tag,
                "levels": [{"n": r[0], "abelian": r[1],
                            "order": r[2]} for r in lev[:4]],
            })
    con.close()
    return rows[:80]


def main():
    gs3 = build_gs3()
    hanoi = build_hanoi3()
    res = {
        "source": "routeD8_audit",
        "level6_sphere_types": {
            "gs3_L6": bfs_sphere(gs3, 6, rmax=8, cap=3000),
            "hanoi3_L6": bfs_sphere(hanoi, 6, rmax=8, cap=3000),
        },
        "basilica_distortion_small": basilica_distortion_small(),
        "finite_ab_transitive_candidates": finite_ab_candidates(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
