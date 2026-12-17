#!/usr/bin/env python3
"""Route D3 non-level-transitive audit (light, sequential).

Computes:
  1. GAP (FR) derived lengths of the two root-transitive but not
     level-transitive non-metabelian 2-state ternary groups
     a2t_0a03c6c6c6 and a2t_a15d2e5ada at levels 1..6;
  2. at level 4, the first-level stabilizer H=St_G(1), its section
     quotient images Q_x, and whether Q_x embeds in the level-3
     quotient G_3 (to test whether the orbit-section descent loops or
     shrinks).

Writes output/routeD3_intransitive.json only.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD3_intransitive.json")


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


def gap_derived_levels():
    if not any(os.access(os.path.join(p, "gap"), os.X_OK)
               for p in os.environ.get("PATH", "").split(":")):
        return None
    script = (
        'LoadPackage("fr");;\n'
        'tests := [ rec(name:="a2t_0a03c6c6c6", '
        'trans:=[[1,1,1],[2,2,1]], outs:=[(1,3,2),(2,3)]), '
        'rec(name:="a2t_a15d2e5ada", trans:=[[1,1,2],[2,2,1]], '
        'outs:=[(1,3,2),(2,3)]) ];;\n'
        'for t in tests do\n'
        '  g1:=MealyElement(t.trans,t.outs,1);;\n'
        '  g2:=MealyElement(t.trans,t.outs,2);;\n'
        '  for n in [1..6] do\n'
        '    GG:=Group(ActivityPerm(g1,n),ActivityPerm(g2,n));;\n'
        '    Print("ROW ",t.name," ",n," ",Size(GG)," ",'
        'DerivedLength(GG),"\\n");\n'
        '  od;\n'
        'od;\nQUIT;\n'
    )
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        res = subprocess.run(["gap", "-q", path], capture_output=True,
                             text=True, timeout=40)
    except subprocess.TimeoutExpired:
        return None
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass
    out = {}
    for line in res.stdout.splitlines():
        m = re.match(r"ROW (\S+) (\d+) (\d+) (\d+)", line.strip())
        if m:
            nm, n, order, dlen = m.groups()
            out.setdefault(nm, {})[int(n)] = {
                "order": int(order), "derived_length": int(dlen)}
    return out


def section_quotients(name, rep, d=3):
    S, root, sec = decode_rep(rep, d)
    n = 4
    words, idx, perms = build(n, d, S, root, sec)
    G = closure(perms)
    G3 = closure(build(3, d, S, root, sec)[2])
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
        secs[str(x)] = {
            "order": len(Q) if Q else None,
            "subset_of_G3": bool(Q and Q.issubset(G3)),
            "equals_G3": bool(Q and Q == G3),
        }
    return {
        "name": name,
        "level": n,
        "group_order": len(G),
        "G3_order": len(G3),
        "root_stabilizer_order": len(H),
        "section_quotients": secs,
    }


def main():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    names = ["a2t_0a03c6c6c6", "a2t_a15d2e5ada"]
    gap_rows = gap_derived_levels()
    sq = {}
    for nm in names:
        sq[nm] = section_quotients(nm, D["representatives"][nm])
    res = {
        "source": "routeD3_intransitive",
        "gap_derived_levels_1_6": gap_rows,
        "section_quotients_level4": sq,
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
