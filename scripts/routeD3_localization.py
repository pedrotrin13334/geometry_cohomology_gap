#!/usr/bin/env python3
"""Route D3 localization and multiset audit (light, sequential).

Computes:
  1. shallow rigid elements supported in a first-level subtree for
     Grigorchuk (level 4), Basilica (level 4), GS3 (level 3) and
     Hanoi3 (level 2): finite quotient outside-block stabilizer order,
     shortest nontrivial rigid word length, and cumulative local cycle
     types by word radius.  These are finite-quotient approximations to
     depth-1 H-local supply.
  2. colored-partition / multiset counts for bounded and subexponential
     sphere-color profiles t_l, illustrating the D3 multiset lemma.

Writes output/routeD3_localization.json only.
"""

from __future__ import annotations

import json
import math
import os
from collections import defaultdict
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD3_localization.json")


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


def build_hanoi3():
    recs = [((0, 2, 1), [0, -1, -1]),
            ((2, 1, 0), [-1, 1, -1]),
            ((1, 0, 2), [-1, -1, 2])]
    return Automaton(3, recs, ["a", "b", "c"])


def bfs_dist(gens, npts, cap=20000):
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


def shallow_rigid(name, aut, n):
    d = aut.d
    npts = d ** n
    block = npts // d
    gens = aut.gens(n)
    dist, capped = bfs_dist(gens, npts, cap=20000)
    rigid = [(p, R) for p, R in dist.items()
             if all(p[i] == i for i in range(block, npts))]
    nontriv = [(p, R) for p, R in rigid
               if any(p[i] != i for i in range(block))]
    minlen = min((R for _, R in nontriv), default=None)
    rows = []
    for R in range(0, max(dist.values()) + 1):
        types = {
            cycle_type(tuple(p[i] for i in range(block)))
            for p, R0 in nontriv if R0 <= R
        }
        if types:
            rows.append({"R": R, "cumulative_local_types": len(types)})
    return {
        "level": n,
        "degree": npts,
        "quotient_order_lower_bound": len(dist),
        "quotient_closed": not capped,
        "quotient_order": len(dist) if not capped else None,
        "diameter": max(dist.values()) if not capped else None,
        "outside_block_stabilizer_order": len(rigid),
        "nontrivial_rigid_count": len(nontriv),
        "shortest_nontrivial_rigid_length": minlen,
        "local_type_rows": rows,
    }


def multiset_counts():
    """Number of multisets of colored parts of total weight <= R."""
    profiles = {
        "bounded_2": lambda l: 2,
        "subexp_sqrt_l": lambda l: max(2, int(round(math.exp(math.sqrt(l))))),
        "exp_0.25_l": lambda l: max(2, int(round(math.exp(0.25 * l)))),
        "exp_0.50_l": lambda l: max(2, int(round(math.exp(0.50 * l)))),
    }
    Rmax = 40
    res = {}
    for pname, tf in profiles.items():
        dp = [0] * (Rmax + 1)
        dp[0] = 1
        for l in range(1, Rmax + 1):
            t = tf(l)
            ndp = [0] * (Rmax + 1)
            # multiply by (1-x^l)^(-t):
            # coefficient of x^(m*l) is binom(t+m-1, m)
            for w in range(Rmax + 1):
                if dp[w] == 0:
                    continue
                m = 0
                while w + m * l <= Rmax:
                    coeff = math.comb(t + m - 1, m)
                    ndp[w + m * l] += dp[w] * coeff
                    m += 1
            dp = ndp
        cum = []
        s = 0
        for w in range(Rmax + 1):
            s += dp[w]
            cum.append(s)
        rows = []
        for R in [10, 20, 30, 40]:
            n = cum[R]
            rows.append({
                "R": R,
                "log_count": round(math.log(n), 4) if n > 1 else 0.0,
                "log_count_over_R": round(math.log(n) / R, 4)
                if n > 1 else 0.0,
                "log_count_over_sqrtR": round(math.log(n) / math.sqrt(R), 4)
                if n > 1 else 0.0,
            })
        res[pname] = rows
    return {
        "Rmax": Rmax,
        "profiles": res,
        "notes": "t_l is the number of colors of a part of weight l; "
                 "the generating function is prod_l (1-x^l)^(-t_l). "
                 "Finite-window rows only illustrate the asymptotic "
                 "separation proved in the report.",
    }

def main():
    specs = [
        ("grigorchuk", build_grig(), 4),
        ("basilica", build_basilica(), 4),
        ("gs3", build_gs3(), 3),
        ("hanoi3", build_hanoi3(), 2),
        ("bellaterra", build_bell(), 4),
    ]
    shallow = {}
    for name, aut, n in specs:
        try:
            shallow[name] = shallow_rigid(name, aut, n)
        except Exception as exc:
            shallow[name] = {"error": str(exc)}
    res = {
        "source": "routeD3_localization",
        "shallow_rigid_depth1": shallow,
        "multiset_colored_partitions": multiset_counts(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
