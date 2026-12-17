#!/usr/bin/env python3
"""Route D2 non-level-transitive reduction audit (light, sequential).

Computes:
  1. first-level orbit decompositions and root-stabilizer section
     images for the two root-transitive-but-not-level-transitive
     2-state ternary fingerprints a2t_0a03c6c6c6 and a2t_a15d2e5ada;
  2. level orbits of the lamplighter-with-fixed-third-letter
     a2t_cf9be944d3, illustrating a non-level-transitive action whose
     reachable subtree is the classical level-transitive binary
     lamplighter;
  3. summary counts of non-level-transitive fingerprints from the
     structural scan output (read-only if present).

Writes output/routeD2_reduction_audit.json only.
"""

from __future__ import annotations

import json
import os
import re
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD2_reduction_audit.json")
SCAN = os.path.join(ROOT, "output", "routeD2_structure_scan.json")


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


def build_level(n, d, S, root, sec):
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


def orbits_of_group(group, npts):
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
                for g in group:
                    y = g[x]
                    if not seen[y]:
                        seen[y] = 1
                        q.append(y)
            sizes.append(sz)
    return sorted(sizes)


def section_images(name, rep, d=3, n=3):
    S, root, sec = decode_rep(rep, d)
    words, idx, perms = build_level(n, d, S, root, sec)
    G = closure(perms)
    if G is None:
        return {"name": name, "error": "closure cap"}
    block = d ** (n - 1)
    # root stabilizer = elements fixing every first-level letter
    H = [g for g in G
         if all(g[i] // block == words[i][0] for i in range(d ** n))]
    subwords = list(product(range(d), repeat=n - 1))
    subidx = {w: i for i, w in enumerate(subwords)}
    out = {
        "name": name,
        "level": n,
        "group_order": len(G),
        "root_stabilizer_order": len(H),
        "sections": {},
    }
    for x in range(d):
        sec_perms = set()
        for g in H:
            p = [0] * (d ** (n - 1))
            ok = True
            for i, w in enumerate(subwords):
                src = idx[(x,) + w]
                outw = words[g[src]]
                if outw[0] != x:
                    ok = False
                    break
                p[i] = subidx[outw[1:]]
            if ok:
                sec_perms.add(tuple(p))
        Q = closure(list(sec_perms)) if sec_perms else None
        out["sections"][str(x)] = {
            "order": len(Q) if Q else None,
            "orbit_sizes_at_suffix_degree": (
                orbits_of_group(Q, d ** (n - 1)) if Q else None),
        }
    return out


def lamplighter_fixed_letter():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    rep = D["representatives"]["a2t_cf9be944d3"]
    S, root, sec = decode_rep(rep, 3)
    rows = []
    for n in [1, 2, 3]:
        words, idx, perms = build_level(n, 3, S, root, sec)
        G = closure(perms)
        oc = len(orbits_of_group(G, 3 ** n))
        rows.append({
            "level": n, "degree": 3 ** n, "group_order": len(G),
            "orbits": oc, "orbit_sizes": orbits_of_group(G, 3 ** n),
        })
    return {
        "representative": rep,
        "rows": rows,
        "note": "one letter is fixed; the reachable binary subtree is "
                "the 2-state binary lamplighter C2 wr Z",
    }


def scan_summary():
    if not os.path.exists(SCAN):
        return None
    d = json.load(open(SCAN))
    out = {}
    for tag, v in d.get("sweep_transitivity", {}).items():
        nt = v.get("non_level_transitive", [])
        exp = []
        for item in nt:
            g = item.get("growth") if isinstance(item, dict) else None
            if g and not g.get("finite") and g.get("heuristic_label") == \
                    "exponential":
                exp.append({
                    "name": item["name"],
                    "metabelian": g.get("metabelian"),
                    "class_rate": g.get("class_rate"),
                })
        out[tag] = {
            "checked": v.get("checked"),
            "non_level_transitive_count": len(nt),
            "non_level_transitive_exponential_labeled": exp,
        }
    return out


def main():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    rt = {}
    for nm in ["a2t_0a03c6c6c6", "a2t_a15d2e5ada"]:
        rt[nm] = section_images(nm, D["representatives"][nm])
    res = {
        "source": "routeD2_reduction_audit",
        "root_transitive_intransitive_sections": rt,
        "lamplighter_fixed_letter": lamplighter_fixed_letter(),
        "scan_summary": scan_summary(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
