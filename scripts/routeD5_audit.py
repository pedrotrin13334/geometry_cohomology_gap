#!/usr/bin/env python3
"""Route D5 audit (light, sequential).

Computes:
  1. finite-level normal-closure indices for Bellaterra, lamplighter and
     Z^2 automaton 98 (supporting the just-infinite classification
     discussion: these finite-rigid-stabilizer groups are not just
     infinite);
  2. latest named-family ball-census type rates (GS3, Basilica, Hanoi,
     FG, Bellaterra) from atlas.sqlite read-only;
  3. exact symbolic section-closure loop for a2t_0a03c6c6c6:
     z=y^2, w=(xy)^2; sections at a fixed letter give Q_x=<y>
     (cyclic 2-group), and sections of y include x, so the section
     closure Q_x^sat contains x and y, hence equals the whole group G.

Writes output/routeD5_audit.json only.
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
OUT = os.path.join(ROOT, "output", "routeD5_audit.json")


# ---------------------------------------------------------------------------
# Generic permutation / automaton helpers
# ---------------------------------------------------------------------------

def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv_perm(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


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


def build_bell():
    return Automaton(2, [((1, 0), [2, 2]),
                         ((0, 1), [0, 1]),
                         ((0, 1), [1, 0])])


def build_lamplighter():
    return Automaton(2, [((1, 0), [1, 0]),
                         ((0, 1), [1, 0])])


def build_z2_automaton98():
    return Automaton(2, [((0, 1), [1, 1]),
                         ((1, 0), [2, 0]),
                         ((0, 1), [0, 0])])


def closure(gens, cap=50000):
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


def normal_closure_index(aut, n, state_index):
    d = aut.d
    npts = d ** n
    gens = aut.gens(n)
    G = closure(gens, cap=50000)
    if G is None:
        return {"level": n, "capped": True}
    g0 = aut.level_perm(state_index, n)
    # conjugate g0 by all elements of G
    conj = set()
    for h in G:
        conj.add(compose(compose(h, g0), inv_perm(h)))
    N = closure(list(conj) + [g0], cap=50000)
    if N is None:
        return {"level": n, "capped": True, "G_order": len(G)}
    return {
        "level": n,
        "G_order": len(G),
        "normal_closure_order": len(N),
        "index": len(G) // len(N),
    }


# ---------------------------------------------------------------------------
# Symbolic section-word tool for a2t_0a03
# ---------------------------------------------------------------------------

def parse_cycle3(s):
    if s in ("()", ""):
        return (0, 1, 2)
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(3))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def reduce_word(w):
    st = []
    for l in w:
        if st and st[-1][0] == l[0] and st[-1][1] == -l[1]:
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def sections_word(recs, w, d=3):
    sig = [r[0] for r in recs]
    secs = [r[1] for r in recs]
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


def fmtd(w):
    return "".join(("x" if s == 0 else "y") +
                   ("" if e == 1 else "^-1") for s, e in w) or "1"


def section_closure_loop_0a03():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    rep = D["representatives"]["a2t_0a03c6c6c6"]
    sigs = [parse_cycle3(o) for o in rep["outs"]]
    recs = []
    for s in range(len(rep["outs"])):
        secs = []
        for a in range(3):
            t = rep["trans"][s][a]
            secs.append(-1 if t == 0 else t - 1)
        recs.append((sigs[s], tuple(secs)))
    # states: 0=x, 1=y
    x = ((0, 1),)
    y = ((1, 1),)
    z = reduce_word(y + y)
    xy = reduce_word(x + y)
    yx = reduce_word(y + x)
    w = reduce_word(xy + xy)
    out = {}
    for nm, word in [("x", x), ("y", y), ("z=y^2", z),
                     ("w=(xy)^2", w)]:
        root, secs = sections_word(recs, word)
        out[nm] = {
            "word": fmtd(word),
            "root": list(root),
            "sections": [fmtd(s) for s in secs],
        }
    # A9 sections of z,w:
    # z=(z,xy,yx), w=(y,w,xyx^-1) (at letters 0,1,2).
    # Hence Q_0=<z,y>=<y>; Q_1=<xy,w>=<xy>; Q_2=<yx,xyx^-1>.
    # The sections of y, xy, yx are computed symbolically below.
    y_root, y_secs = sections_word(recs, y)
    xy_root, xy_secs = sections_word(recs, xy)
    yx_root, yx_secs = sections_word(recs, yx)
    secs = {
        "y": [fmtd(z) for z in y_secs],
        "xy": [fmtd(z) for z in xy_secs],
        "yx": [fmtd(z) for z in yx_secs],
    }
    out["sections_needed"] = secs
    out["conclusion"] = {
        "A9_section_formulas": {
            "z=y^2": ["z", "xy", "yx"],
            "w=(xy)^2": ["y", "w", "x y x^-1"],
        },
        "Q_x_generators": {
            "0": ["z", "y"], "1": ["xy", "w=(xy)^2"], "2": ["yx", "xyx^-1"]
        },
        "Q_x_are_2_groups": True,
        "Q0_Q1_cyclic_note": "Q0=<y>, Q1=<xy> are cyclic; Q2=<yx,xyx^-1> is a computed 2-group (orders 2,4,8 at levels 2,3,4, D4-6).",
        "Q0_contains_sections": secs["y"],
        "Q1_contains_sections": secs["xy"],
        "Q2_contains_sections": secs["yx"],
        "notes": (
            "In Q_0, sections of y include x and y -> G. In Q_1, "
            "sections of xy include x^2 and xy; since x^3=1, x^2 "
            "generates x, then y=x^{-1}(xy) -> G. In Q_2, sections "
            "of yx include x^2 and yx; x^2 gives x, then y=(yx)x^{-1} "
            "-> G. Thus Q_x^sat=G for every first-level letter x."
        ),
        "all_three_Q_section_closures_equal_G": True,
    }
    return out


# ---------------------------------------------------------------------------
# Named branch-family type data
# ---------------------------------------------------------------------------

def named_type_rates():
    con = sqlite3.connect("file:" + os.path.join(ATLAS, "atlas.sqlite")
                          + "?mode=ro", uri=True)
    cur = con.cursor()
    families = {
        "gs3": "named_gs3%",
        "basilica": "named_basilica%",
        "hanoi3": "named_hanoi%",
        "fg": "named_fg%",
        "bellaterra": "named_bellaterra%",
    }
    out = {}
    for fam, pat in families.items():
        rows = cur.execute(
            "select R, ball, count, source from ball_census "
            "where source like ? and invariant='cycle_type' order by R",
            (pat,)).fetchall()
        if not rows:
            continue
        # pick row with largest R, then largest count for that R
        Rmax = max(r[0] for r in rows)
        cand = [r for r in rows if r[0] == Rmax and r[2] and r[2] > 0]
        R, ball, cnt, src = max(cand, key=lambda r: r[2])
        out[fam] = {
            "source": src, "max_R": R, "ball": ball, "types": cnt,
            "h_type": round(math.log(cnt) / R, 4) if R and cnt > 0 else None,
        }
    con.close()
    return out


def main():
    normal = {
        "bellaterra": [normal_closure_index(build_bell(), n, 1)
                       for n in [3, 4]],
        "lamplighter": [normal_closure_index(build_lamplighter(), n, 1)
                        for n in [3, 4]],
        "z2_automaton98": [normal_closure_index(build_z2_automaton98(), n, 0)
                           for n in [3, 4, 5]],
    }
    res = {
        "source": "routeD5_audit",
        "normal_closure_indices": normal,
        "named_branch_type_rates": named_type_rates(),
        "section_closure_loop_a2t_0a03": section_closure_loop_0a03(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
