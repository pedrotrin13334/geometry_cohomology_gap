#!/usr/bin/env python3
"""Fiber-bound sweep over the atlas automata families.

For every presentation in the a3, a2t, a3t and a4b families with an
explicit automaton index, census the level-m ball and measure

  beta      = log(ball)/R
  gamma_max = log(max cycle-type fiber)/R
  margin    = beta - gamma_max

A falsifier candidate of the entropy-gap conjecture is a group with
beta>0 (exponential word growth) and margin<=0 (the ball concentrates
in few cycle types).  The output is written incrementally so partial
results survive.

Usage: python3 automata_fiber_sweep.py [families] [R] [cap]
  families: comma list, default a3,a2t,a3t,a4b
"""

import itertools
import json
import math
import os
import sqlite3
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FAMILIES = (sys.argv[1].split(",") if len(sys.argv) > 1
            else ["a3", "a2t", "a3t", "a4b"])
REQ_R = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
OUT = os.path.join(HERE, "automata_fiber_sweep.tsv")

# family -> (states, alphabet, level)
PARAMS = {"a3": (3, 2, 8), "a2t": (2, 3, 6),
          "a3t": (3, 3, 4), "a4b": (4, 2, 10)}


def load_maps():
    maps = {}
    d = json.load(open(os.path.join(HERE, "automata3_sweep.json")))
    maps["a3"] = {g["name"]: g["automata"][0] for g in d["fingerprint_groups"]}
    d = json.load(open(os.path.join(HERE, "automata2t_sweep.json")))
    maps["a2t"] = {g["name"]: g["automata"][0] for g in d["fingerprint_groups"]}
    d = json.load(open(os.path.join(HERE, "automata4b_sweep.json")))
    maps["a4b"] = {g["name"]: g["automata"][0] for g in d["fingerprint_groups"]}
    d = json.load(open(os.path.join(HERE, "automata_3_3_enriched.json")))
    maps["a3t"] = {k: v["autoid"] for k, v in d["representatives"].items()}
    return maps


def decode(idx, states, alph):
    perms = list(itertools.permutations(range(1, alph + 1)))
    nperm = len(perms)
    codes = nperm * states ** alph
    trans = []
    root = []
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
        root.append([v - 1 for v in perms[pi]])
    return root, trans


def level_perms(root, trans, m, states, alph):
    if m == 0:
        return [[0] for _ in range(states)]
    prev = level_perms(root, trans, m - 1, states, alph)
    d = alph
    half = d ** (m - 1)
    out = []
    for s in range(states):
        p = [0] * (d * half)
        for x in range(d):
            img = root[s][x]
            sec = prev[trans[s][x]]
            base = x * half
            ibase = img * half
            for v in range(half):
                p[base + v] = ibase + sec[v]
        out.append(p)
    return out


def cycle_type(p, n):
    seen = np.zeros(n, dtype=bool)
    lengths = []
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lengths.append(l)
    lengths.sort()
    return tuple(lengths)


def census(states, alph, idx, m, R, cap):
    root, trans = decode(idx, states, alph)
    perms = level_perms(root, trans, m, states, alph)
    n = alph ** m
    gens = [np.array(p, dtype=np.uint32) for p in perms]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))
    ident = np.arange(n, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    hist = {}
    capped = False
    prev_ball = 1
    last_ratio = None
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    t = cycle_type(list(y), n)
                    hist[t] = hist.get(t, 0) + 1
                    if len(ball) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        last_ratio = len(ball) / prev_ball if prev_ball else None
        prev_ball = len(ball)
        if capped or not nxt:
            break
    return dict(ball=len(ball), types=len(hist) + (1 if hist else 0),
                max_fiber=max(hist.values()) if hist else 1,
                mean_fiber=(sum(hist.values()) / len(hist)) if hist else 1,
                capped=capped, last_ratio=last_ratio, reached=r)


def main():
    maps = load_maps()
    db_family = {"a3": "automata3", "a2t": "automata2t",
                 "a3t": "automata3t", "a4b": "automata4b"}
    con = sqlite3.connect(os.path.join(HERE, "atlas.sqlite"))
    names = {}
    for fam in FAMILIES:
        q = ("SELECT p.name FROM presentation p JOIN growth g "
             "ON g.presentation_id=p.id "
             "WHERE p.family=? AND g.heuristic_label='exponential' "
             "ORDER BY p.name")
        names[fam] = [r[0] for r in
                      con.execute(q, (db_family.get(fam, fam),))]
    con.close()
    for fam in FAMILIES:
        print("family %s: %d exponential presentations"
              % (fam, len(names.get(fam, []))), flush=True)

    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            parts = line.rstrip("\n").split("\t")
            if len(parts) > 2 and parts[0] != "family":
                done.add((parts[0], parts[1]))

    with open(OUT, "a") as out:
        if os.path.getsize(OUT) == 0:
            out.write("family\tname\tstates\talph\tindex\tlevel\tR\tball\t"
                      "types\tmax_fiber\tmean_fiber\tbeta\tgamma_max\t"
                      "margin\tlast_ratio\tcapped\tfaithful\n")
        for fam in FAMILIES:
            if fam not in PARAMS:
                continue
            states, alph, level = PARAMS[fam]
            for name in names.get(fam, []):
                if (fam, name) in done:
                    continue
                idx = maps[fam].get(name)
                if idx is None:
                    print("skip %s %s (no index)" % (fam, name), flush=True)
                    continue
                t0 = time.time()
                try:
                    r = census(states, alph, idx, level, REQ_R, CAP)
                except MemoryError:
                    print("oom %s %s" % (fam, name), flush=True)
                    continue
                R = r["reached"]
                beta = math.log(r["ball"]) / R
                gmax = math.log(r["max_fiber"]) / R
                margin = beta - gmax
                # faithful heuristic: ball grew with the last step and
                # is not capped; a capped or saturated ball is flagged
                free_ratio = (2 * states - 1)
                faithful = (not r["capped"] and
                            r["last_ratio"] is not None and
                            r["last_ratio"] > 1.02)
                out.write("%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%.3f\t"
                          "%.4f\t%.4f\t%.4f\t%.4f\t%d\t%d\n"
                          % (fam, name, states, alph, idx, level, R,
                             r["ball"], r["types"], r["max_fiber"],
                             r["mean_fiber"], beta, gmax, margin,
                             r["last_ratio"] or 0, int(r["capped"]),
                             int(faithful)))
                out.flush()
                flag = ""
                if margin <= 0.05 and beta > 0.3:
                    flag = "  <-- CANDIDATE"
                print("%s %s idx=%d R=%d ball=%d types=%d maxfib=%d "
                      "beta=%.3f gmax=%.3f margin=%.3f ratio=%.2f%s"
                      % (fam, name, idx, R, r["ball"], r["types"],
                         r["max_fiber"], beta, gmax, margin,
                         r["last_ratio"] or 0, flag), flush=True)


if __name__ == "__main__":
    main()
