#!/usr/bin/env python3
"""Route D4 pro-2 section-quotient check (light, sequential).

For the two root-transitive but not level-transitive 2-state ternary
fingerprints a2t_0a03c6c6c6 and a2t_a15d2e5ada, computes the order of
the first-level stabilizer H=St_G(1) and the section-image quotient
Q_x=H|_x at levels 2,3,4, checking whether all are powers of 2 (hence
cannot act level-transitively on a ternary tree at level 1).

Writes output/routeD4_section_pro2.json only.
"""

from __future__ import annotations

import json
import os
import re
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD4_section_pro2.json")


def decode_rep(rep, d):
    trans = rep["trans"]
    outs = rep["outs"]
    S = len(trans)
    root = []
    for s in outs:
        mp = list(range(d))
        if s not in ("()", "", None):
            for c in re.findall(r"\(([^)]*)\)", s):
                nums = [int(x) - 1 for x in re.findall(r"\d+", c)]
                for i, a in enumerate(nums):
                    mp[a] = nums[(i + 1) % len(nums)]
        root.append(tuple(mp))
    sec = [[v - 1 for v in row] for row in trans]
    return S, root, sec


def build(n, d, S, root, sec):
    words = list(product(range(d), repeat=n))
    idx = {w: i for i, w in enumerate(words)}
    perms = []
    for s in range(S):
        p = [0] * len(words)
        for i, w in enumerate(words):
            st = s
            out = []
            for j, x in enumerate(w):
                if st < 0:
                    out.extend(w[j:])
                    break
                out.append(root[st][x])
                st = sec[st][x]
            p[i] = idx[tuple(out)]
        perms.append(tuple(p))
    return words, idx, perms


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def closure(gens, cap=60000):
    n = len(gens[0])
    e = tuple(range(n))
    ag = list(dict.fromkeys(list(gens) + [inv(g) for g in gens]))
    seen = {e}
    q = deque([e])
    while q:
        x = q.popleft()
        for g in ag:
            y = comp(g, x)
            if y not in seen:
                seen.add(y)
                if len(seen) > cap:
                    return None
                q.append(y)
    return seen


def section_data(name, rep, d=3):
    S, root, sec = decode_rep(rep, d)
    out = {"name": name, "levels": {}}
    for n in [2, 3, 4]:
        words, idx, perms = build(n, d, S, root, sec)
        G = closure(perms)
        block = d ** (n - 1)
        H = [g for g in G
             if all(g[i] // block == words[i][0] for i in range(d ** n))]
        subwords = list(product(range(d), repeat=n - 1))
        subidx = {w: i for i, w in enumerate(subwords)}
        secs = {}
        for x in range(d):
            qset = set()
            for g in H:
                p = [0] * (d ** (n - 1))
                for i, w in enumerate(subwords):
                    src = idx[(x,) + w]
                    outw = words[g[src]]
                    p[i] = subidx[outw[1:]]
                qset.add(tuple(p))
            Q = closure(list(qset))
            o = len(Q) if Q else None
            secs[str(x)] = {
                "order": o,
                "is_power_of_2": bool(o and (o & (o - 1)) == 0),
            }
        out["levels"][str(n)] = {
            "G_order": len(G),
            "H_order": len(H),
            "section_quotients": secs,
        }
    return out


def main():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    res = {
        "source": "routeD4_section_pro2",
        "groups": [
            section_data("a2t_0a03c6c6c6",
                         D["representatives"]["a2t_0a03c6c6c6"]),
            section_data("a2t_a15d2e5ada",
                         D["representatives"]["a2t_a15d2e5ada"]),
        ],
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
