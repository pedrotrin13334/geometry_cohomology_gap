#!/usr/bin/env python3
"""Route D2 structural scan (light, sequential).

Reads the atlas sweeps read-only and computes:

  1. exact level-transitivity (levels 1..3) of every fingerprint in the
     fully swept small classes (a3, a2t, a2t4, a4b), with growth labels
     from atlas.sqlite where present;
  2. the two root-transitive but not level-transitive non-metabelian
     2-state ternary fingerprints a2t_0a03c6c6c6 and a2t_a15d2e5ada:
     level orders, orbit decompositions, and a few derived lengths;
  3. the 2-state ternary fingerprint a2t_78170470ab (represented by
     a=(1,1,1)sigma, b=(b,b,a)): support counts, level transitivity,
     ball growth/type counts to R=12, and small GAP checks of derived
     lengths and rigid block stabilizers.

No shared docs are touched.  Writes output/routeD2_structure_scan.json.
"""

from __future__ import annotations

import json
import math
import os
import re
import sqlite3
import subprocess
import tempfile
from collections import deque
from itertools import permutations, product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD2_structure_scan.json")


# ---------------------------------------------------------------------------
# Basic permutation and Mealy helpers
# ---------------------------------------------------------------------------

def comp(p, q):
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


def parse_cycle_string(s, d):
    mp = list(range(d))
    if s in ("()", "", None):
        return tuple(mp)
    for c in re.findall(r"\(([^)]*)\)", s):
        nums = [int(x) - 1 for x in re.findall(r"\d+", c)]
        for i, a in enumerate(nums):
            mp[a] = nums[(i + 1) % len(nums)]
    return tuple(mp)


def decode_rep(rep, d):
    """Representatives in sweep JSON: sections are 1-based state ids."""
    trans = rep["trans"]
    outs = rep["outs"]
    S = len(trans)
    root = [parse_cycle_string(s, d) for s in outs]
    sec = [[v - 1 for v in row] for row in trans]
    return S, root, sec


def decode_a4b(idx):
    """Decode a 4-state binary automaton index (same as enrich_a4b.py)."""
    perms = list(permutations(range(2)))
    nperm = len(perms)
    states, alph = 4, 2
    codes = nperm * states ** alph
    trans = []
    out = []
    for _ in range(states):
        code = idx % codes
        idx //= codes
        pi = code % nperm
        rest = code // nperm
        row = []
        for _ in range(alph):
            row.append(rest % states)
            rest //= states
        trans.append(row)
        out.append(list(perms[pi]))
    return trans, out


def decode_a4b_rep(rep, d=2):
    # decode_a4b returns 0-based sections and root permutations as lists
    trans, out = decode_a4b(rep["autoid"])
    S = len(trans)
    root = [tuple(o) for o in out]
    sec = [list(row) for row in trans]
    return S, root, sec


def build_level_perms(n, d, S, root, sec):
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
    return words, perms


def orbit_count(gens, npts):
    seen = bytearray(npts)
    count = 0
    sizes = []
    for start in range(npts):
        if not seen[start]:
            count += 1
            seen[start] = 1
            q = [start]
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
    return count, sorted(sizes)


def transitivity_rows(S, root, sec, d, nmax=3):
    rows = []
    for n in range(1, nmax + 1):
        words, perms = build_level_perms(n, d, S, root, sec)
        # Use the generators as given (inverses generate same orbits)
        oc, osz = orbit_count(perms, d ** n)
        rows.append({
            "level": n,
            "degree": d ** n,
            "orbits": oc,
            "orbit_sizes": osz,
            "level_transitive": oc == 1,
        })
    return rows


# ---------------------------------------------------------------------------
# GAP helper (small sequential checks only)
# ---------------------------------------------------------------------------

def gap_available():
    try:
        subprocess.run(["gap", "--version"], stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL, timeout=10, check=False)
        return True
    except Exception:
        return False


def run_gap(script, timeout=60):
    if not gap_available():
        return None
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        res = subprocess.run(["gap", "-q", path], capture_output=True,
                             text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass
    return res.stdout


def gap_decode_checks(trans, outs_gap, levels):
    """Return level orders, derived lengths, and rigid stabilizer orders."""
    rows = []
    for n in levels:
        rows.append(
            '  n:=%d;; GG:=Group(ActivityPerm(g1,n),ActivityPerm(g2,n));;\n'
            '  N:=d^n;; outside:=[N/d+1..N];;\n'
            '  St:=Stabilizer(GG,outside,OnTuples);;\n'
            '  Print("ROW %d ",Size(GG)," ",DerivedLength(GG),'
            '" RIGID ",Size(St),"\\n");\n' % (n, n)
        )
    script = (
        'LoadPackage("fr");;\n'
        'trans := %s;; outs := %s;;\n'
        'g1 := MealyElement(trans, outs, 1);;\n'
        'g2 := MealyElement(trans, outs, 2);;\n'
        'd := %d;;\n'
        '%s'
        'QUIT;\n'
    ) % (json.dumps(trans), outs_gap, len(trans[0]), "".join(rows))
    out = run_gap(script, timeout=60)
    if out is None:
        return None
    vals = {}
    for line in out.splitlines():
        m = re.match(r"ROW (\d+) (\d+) (\d+) RIGID (\d+)", line.strip())
        if m:
            n, order, dlen, rigid = map(int, m.groups())
            vals[n] = {"order": order, "derived_length": dlen,
                       "outside_block_stabilizer_order": rigid}
    return vals


# ---------------------------------------------------------------------------
# 1. Sweep transitivity scan
# ---------------------------------------------------------------------------

def growth_lookup():
    con = sqlite3.connect("file:" + os.path.join(ATLAS, "atlas.sqlite")
                          + "?mode=ro", uri=True)
    cur = con.cursor()
    out = {}
    for row in cur.execute(
            "select p.name, p.degree, g.heuristic_label, g.finite, "
            "g.metabelian, g.class_rate, g.alpha from presentation p "
            "left join growth g on g.presentation_id=p.id"):
        out[row[0]] = {
            "degree": row[1], "heuristic_label": row[2],
            "finite": row[3], "metabelian": row[4],
            "class_rate": row[5], "alpha": row[6],
        }
    con.close()
    return out


def sweep_transitivity_scan():
    grow = growth_lookup()
    specs = [
        ("a3", "automata3_sweep.json", 2, "representatives", 3),
        ("a2t", "automata2t_sweep.json", 3, "representatives", 3),
        ("a2t4", "automata_2_4_sweep.json", 4, "representatives", 2),
        ("a4b", "automata4b_sweep.json", 2, "fingerprint_groups", 3),
    ]
    result = {}
    for tag, fn, d, mode, nmax in specs:
        path = os.path.join(ATLAS, fn)
        if not os.path.exists(path):
            continue
        D = json.load(open(path))
        entries = D.get("representatives")
        if entries is None:
            entries = {}
            first_idx = {g["name"]: g["automata"][0]
                         for g in D["fingerprint_groups"]}
            for name, idx in first_idx.items():
                entries[name] = {"autoid": idx}
        non_trans = []
        root_trans_not_level = []
        checked = 0
        for name, rep in entries.items():
            try:
                if tag == "a4b":
                    S, root, sec = decode_a4b_rep(rep, d)
                else:
                    S, root, sec = decode_rep(rep, d)
                rows = transitivity_rows(S, root, sec, d, nmax=nmax)
            except Exception as exc:
                non_trans.append({"name": name, "error": str(exc)})
                continue
            checked += 1
            if any(not r["level_transitive"] for r in rows):
                gl = grow.get(name)
                item = {
                    "name": name, "transitivity": rows, "growth": gl,
                }
                non_trans.append(item)
                if rows and rows[0]["level_transitive"]:
                    root_trans_not_level.append(item)
        result[tag] = {
            "checked": checked,
            "non_level_transitive": non_trans,
            "root_transitive_but_not_level_transitive":
                root_trans_not_level,
        }
    return result


# ---------------------------------------------------------------------------
# 2. Root-transitive-but-not-level-transitive candidates
# ---------------------------------------------------------------------------

def candidate_0a03_a15d():
    D = json.load(open(os.path.join(ATLAS, "automata2t_sweep.json")))
    out = {}
    for name in ["a2t_0a03c6c6c6", "a2t_a15d2e5ada"]:
        rep = D["representatives"][name]
        S, root, sec = decode_rep(rep, 3)
        rows = transitivity_rows(S, root, sec, 3, nmax=3)
        pres = D["presentations"][name]
        out[name] = {
            "representative": rep,
            "transitivity": rows,
            "level_rows": [
                {"n": p.get("n"), "order": p.get("order"),
                 "classes": p.get("classes")}
                for p in pres if p.get("status") == "OK"
            ],
        }
    # Exact GAP checks for these two automata at levels 1..5.
    gap_rows = {}
    script = (
        'LoadPackage("fr");;\n'
        'tests := [ ["a2t_0a03c6c6c6", [[1,1,1],[2,2,1]], '
        '[(1,3,2),(2,3)]], ["a2t_a15d2e5ada", [[1,1,1],[2,2,1]], '
        '[(1,3,2),(2,3)]] ];;\n'
    )
    # Note: the first representative is [[1,1,1],[2,2,1]] with outs
    # [(1,3,2),(2,3)], the second is [[1,1,2],[2,2,1]]; use exact ones.
    script = (
        'LoadPackage("fr");;\n'
        'tests := [ rec(name:="a2t_0a03c6c6c6", '
        'trans:=[[1,1,1],[2,2,1]], outs:=[(1,3,2),(2,3)]), '
        'rec(name:="a2t_a15d2e5ada", trans:=[[1,1,2],[2,2,1]], '
        'outs:=[(1,3,2),(2,3)]) ];;\n'
        'for t in tests do\n'
        '  g1:=MealyElement(t.trans,t.outs,1);;\n'
        '  g2:=MealyElement(t.trans,t.outs,2);;\n'
        '  for n in [1..4] do\n'
        '    GG:=Group(ActivityPerm(g1,n),ActivityPerm(g2,n));;\n'
        '    Print("ROW ",t.name," ",n," ",Size(GG)," ",'
        'DerivedLength(GG),"\\n");\n'
        '  od;\n'
        'od;\nQUIT;\n'
    )
    out_gap = run_gap(script, timeout=40)
    if out_gap:
        for line in out_gap.splitlines():
            m = re.match(r"ROW (\S+) (\d+) (\d+) (\d+)", line.strip())
            if m:
                nm, n, order, dlen = m.groups()
                gap_rows.setdefault(nm, {})[int(n)] = {
                    "order": int(order), "derived_length": int(dlen)}
    for nm in out:
        out[nm]["gap_levels_1_4"] = gap_rows.get(nm)
    return out


# ---------------------------------------------------------------------------
# 3. The 2-state ternary branch-like candidate
# ---------------------------------------------------------------------------

def ternary_candidate():
    # a = (1,1,1) sigma (3-cycle), b = (b,b,a)
    d = 3
    root = {0: (1, 2, 0), 1: (0, 1, 2)}
    sec = {0: [-1, -1, -1], 1: [1, 1, 0]}

    # Exact support of b at level n:
    # paths in {0,1}^n give b (2^n), paths in {0,1}^{n-1}2 give a
    # (2^{n-1}), all other sections are identity.
    support = {n: 3 * (2 ** (n - 1)) for n in range(1, 10)}

    # Level transitivity and level orders for small levels.
    trans_rows = []
    for n in range(1, 6):
        words, perms = build_level_perms(n, d, 2, root, sec)
        oc, osz = orbit_count(perms, d ** n)
        trans_rows.append({
            "level": n, "degree": d ** n, "orbits": oc,
            "orbit_sizes": osz, "level_transitive": oc == 1,
        })

    # Ball BFS on level 5 to radius 12, counting cycle types.
    n = 5
    words, perms = build_level_perms(n, d, 2, root, sec)
    a, b = perms
    ai, bi = inv_perm(a), inv_perm(b)
    gens = [a, ai, b, bi]
    idp = tuple(range(d ** n))
    ball = {idp}
    ball_rows = [{"R": 0, "ball": 1, "types": 1, "h_type": 0.0}]
    for R in range(1, 13):
        new = set()
        for x in ball:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    new.add(y)
        ball |= new
        if R in (1, 2, 4, 6, 8, 10, 11, 12):
            types = {cycle_type(x) for x in ball}
            ball_rows.append({
                "R": R, "ball": len(ball), "new": len(new),
                "types": len(types),
                "h_type": round(math.log(len(types)) / R, 4),
            })
        if not new:
            break

    gap_vals = gap_decode_checks(
        [[1, 1, 1], [2, 2, 1]], "[(1,2,3),()]", [1, 2, 3, 4]
    )

    # Level 5 order and derived length (single fast GAP call).
    script5 = (
        'LoadPackage("fr");;\n'
        'trans := [[1,1,1],[2,2,1]];; outs := [(1,2,3),()];;\n'
        'g1 := MealyElement(trans, outs, 1);;\n'
        'g2 := MealyElement(trans, outs, 2);;\n'
        'GG := Group(ActivityPerm(g1,5),ActivityPerm(g2,5));;\n'
        'Print("L5 ",Size(GG)," ",DerivedLength(GG),"\\n");\n'
        'QUIT;\n'
    )
    out5 = run_gap(script5, timeout=45)
    l5 = None
    if out5:
        for line in out5.splitlines():
            m = re.match(r"L5 (\d+) (\d+)", line.strip())
            if m:
                l5 = {"order": int(m.group(1)),
                      "derived_length": int(m.group(2))}
    return {
        "description": "a=(1,1,1)(123), b=(b,b,a), level-transitive "
                       "2-state ternary group",
        "fingerprint_relation": "a2t_78170470ab has the same level "
                                "orders 3,81,19683,3^23 and ball data",
        "support_of_b": support,
        "support_formula": "3*2^(n-1) nontrivial sections at level n",
        "transitivity": trans_rows,
        "ball_level5": ball_rows,
        "gap_levels_1_4": gap_vals,
        "gap_level5": l5,
    }


def main():
    res = {
        "source": "routeD2_structure_scan",
        "notes": "Light sequential computations; no shared docs edited.",
        "sweep_transitivity": sweep_transitivity_scan(),
        "intransitive_root_transitive_candidates": candidate_0a03_a15d(),
        "ternary_2state_candidate": ternary_candidate(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
