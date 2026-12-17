#!/usr/bin/env python3
"""Route D7 audit (light, single-threaded).

Computes:
  1. exact finite-quotient ball cycle-type / new-sphere-type stats at
     level 4 for a2t_0a03c6c6c6, a2t_a15d2e5ada and the level-transitive
     ternary candidate a2t_78170470ab (finite-window only);
  2. orbit profiles through level 5 for the same groups (to test the
     D6 spine-orbit behavior for a2t_a15);
  3. light GAP check of Basilica derived-quotient minimal generator
     numbers at levels 2-5 (for the weak-branch localization discussion).

Writes output/routeD7_audit.json only.
"""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
import tempfile
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD7_audit.json")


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

    def state_perms(self, lev):
        return [self.level_perm(s, lev)
                for s in range(len(self.recs))]

    def gens(self, lev):
        out = []
        seen = set()
        for p in self.state_perms(lev):
            if p not in seen:
                seen.add(p)
                out.append(p)
        for p in list(out):
            q = inv_perm(p)
            if q not in seen:
                seen.add(q)
                out.append(q)
        return out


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


def ball_types(aut, n, rmax=8, cap=6000):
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
            "new_types": len(new_types),
            "cumulative_types": len(cum),
            "log_new_over_R": round(math.log(len(new_types)) / R, 4)
            if new_types else 0.0,
        })
        if len(dist) >= cap:
            rows[-1]["capped"] = True
            break
    return {
        "level": n, "degree": npts,
        "ball_elements": len(dist),
        "closed": len(dist) < cap and not frontier,
        "rows": rows,
    }


def orbit_profile(aut, nmax=5):
    rows = []
    for n in range(1, nmax + 1):
        npts = aut.d ** n
        gens = aut.gens(n)
        osz = orbits_of(gens, npts)
        rows.append({
            "level": n, "degree": npts,
            "orbit_count": len(osz), "orbit_sizes": osz,
        })
    return rows


def gap_basilica_derived():
    script = (
        'LoadPackage("fr");;\n'
        'G := BasilicaGroup;;\n'
        'for n in [2..5] do\n'
        '  GG := Group(ActivityPerm(GeneratorsOfGroup(G)[1],n), '
        'ActivityPerm(GeneratorsOfGroup(G)[2],n));;\n'
        '  D := DerivedSubgroup(GG);;\n'
        '  Print("BAS ",n," ",Size(GG)," ",Size(D)," ",'
        'Length(MinimalGeneratingSet(D))," ",AbelianInvariants(D),"\\n");\n'
        'od;\nQUIT;\n'
    )
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        res = subprocess.run(["gap", "-q", path], capture_output=True,
                             text=True, timeout=60)
    except Exception:
        return None
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass
    out = []
    for line in res.stdout.splitlines():
        m = re.match(r"BAS (\d+) (\d+) (\d+) (\d+) (.*)", line.strip())
        if m:
            n, order, dorder, mingen, ab = m.groups()
            out.append({
                "level": int(n), "G_order": int(order),
                "D_order": int(dorder), "D_mingen": int(mingen),
                "D_ab": ab.strip(),
            })
    return out


def main():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    names = ["a2t_0a03c6c6c6", "a2t_a15d2e5ada",
             "a2t_78170470ab"]
    balls = {}
    orbits = {}
    for nm in names:
        aut = build_from_sweep(D["representatives"][nm], 3)
        balls[nm] = ball_types(aut, 4, rmax=8, cap=6000)
        orbits[nm] = orbit_profile(aut, nmax=5)
    res = {
        "source": "routeD7_audit",
        "level4_ball_type_stats": balls,
        "orbit_profiles_levels_1_5": orbits,
        "basilica_derived_gap_check": gap_basilica_derived(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
