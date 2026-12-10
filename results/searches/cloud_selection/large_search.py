#!/usr/bin/env python3
"""Cross-entropy search over large-state bitwise machine templates.

Template.  The state set is the bit strings of length m, so d = 2^m.
Only the first k states generate the group; every state is a section.
For each letter x and bit j the section update is

    s_j' = s_j XOR (a[x][j] AND s_{j+1}) XOR b[x][j],

and the output permutation of a state s is the swap of the alphabet iff
the parity of (s AND omask) is one.  The parameters a, b and omask are
binary, so the template has 5m bits and every parameter point is an
actual self-similar group with d = 2^m states.

Action.  The action of a point is the tower-relative rate rho, the
slope of log(k_n / k_n^ref) against the level n, with the strict growth
certificate on the level orders.  The cross-entropy method maintains
independent Bernoulli distributions over the template bits and updates
them from an elitist archive across generations.

Usage:
    python3 -I large_search.py m k nmax samples generations [threads]
    python3 -I large_search.py m k nmax samples generations threads seed.json out.json
"""

import json
import math
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import automata
import automata_c
import automaton_action as aa


# ----------------------------------------------------------------------
# Template
# ----------------------------------------------------------------------


def bitwise_automaton(params, m, k=2):
    """Build the d = 2^m bitwise automaton from a parameter point."""
    d = 1 << m
    q = 2
    a = params["a"]
    b = params["b"]
    omask = 0
    for j, bit in enumerate(params["omask"]):
        if bit:
            omask |= 1 << j
    trans = []
    for s in range(d):
        row = []
        for x in range(q):
            ns = 0
            for j in range(m):
                bit = (s >> j) & 1
                nxt = (s >> ((j + 1) % m)) & 1
                v = bit ^ (a[x][j] & nxt) ^ b[x][j]
                ns |= (v & 1) << j
            row.append(ns)
        trans.append(row)
    out = []
    for s in range(d):
        par = bin(s & omask).count("1") & 1
        out.append((1, 0) if par else (0, 1))
    return automata.Automaton(q, trans, out)


# ----------------------------------------------------------------------
# Evaluation
# ----------------------------------------------------------------------


def evaluate_params(params_list, m, nmax, k=2, cap=100000, kcap=5000,
                    threads=0):
    """Exact level sequences for a list of template points."""
    d = 1 << m
    autos = [bitwise_automaton(p, m, k) for p in params_list]
    res = [dict(ns=[], orders=[], classes=[]) for _ in autos]
    alive = list(range(len(autos)))
    for n in range(1, nmax + 1):
        if not alive:
            break
        tables = [(autos[i].trans, autos[i].out) for i in alive]
        cres = automata_c.evaluate_level_batch(
            2, d, tables, n, cap, kcap, threads=threads, ngens=k)
        nxt = []
        for i, (order, classes, status) in zip(alive, cres):
            if status == 0:
                res[i]["ns"].append(n)
                res[i]["orders"].append(order)
                res[i]["classes"].append(classes)
                if classes <= kcap:
                    nxt.append(i)
            elif status == -2:
                res[i]["ns"].append(n)
                res[i]["orders"].append(order)
                res[i]["classes"].append(kcap + 1)
        alive = nxt
    return res


# ----------------------------------------------------------------------
# Cross entropy over the template bits
# ----------------------------------------------------------------------


class BitDistribution:
    def __init__(self, m, seed_params=None, alpha=0.0):
        self.m = m
        self.pa = [[0.5] * m for _ in range(2)]
        self.pb = [[0.5] * m for _ in range(2)]
        self.po = [0.5] * m
        if seed_params is not None:
            self.concentrate(seed_params, alpha)

    def concentrate(self, p, alpha):
        for x in range(2):
            for j in range(self.m):
                self.pa[x][j] = ((1 - alpha) * self.pa[x][j]
                                 + alpha * p["a"][x][j])
                self.pb[x][j] = ((1 - alpha) * self.pb[x][j]
                                 + alpha * p["b"][x][j])
        for j in range(self.m):
            self.po[j] = ((1 - alpha) * self.po[j] + alpha * p["omask"][j])

    def sample(self, rng):
        a = [[1 if rng.random() < self.pa[x][j] else 0
              for j in range(self.m)] for x in range(2)]
        b = [[1 if rng.random() < self.pb[x][j] else 0
              for j in range(self.m)] for x in range(2)]
        omask = [1 if rng.random() < self.po[j] else 0
                 for j in range(self.m)]
        return dict(a=a, b=b, omask=omask)

    def update(self, elites, smoothing=1.0, blend=0.5):
        t = len(elites)
        if t == 0:
            return
        for x in range(2):
            for j in range(self.m):
                ca = sum(p["a"][x][j] for p in elites)
                cb = sum(p["b"][x][j] for p in elites)
                na = (ca + smoothing) / (t + 2 * smoothing)
                nb = (cb + smoothing) / (t + 2 * smoothing)
                self.pa[x][j] = (1 - blend) * self.pa[x][j] + blend * na
                self.pb[x][j] = (1 - blend) * self.pb[x][j] + blend * nb
        for j in range(self.m):
            co = sum(p["omask"][j] for p in elites)
            no = (co + smoothing) / (t + 2 * smoothing)
            self.po[j] = (1 - blend) * self.po[j] + blend * no


# ----------------------------------------------------------------------
# Search
# ----------------------------------------------------------------------


def search(m, k, nmax, samples, generations, threads=0, cap=100000,
           kcap=5000, seed_params=None, seed=0, save_path=None,
           verbose=True):
    rng = random.Random(seed)
    dist = BitDistribution(m, seed_params=seed_params,
                           alpha=0.3 if seed_params is not None else 0.0)
    archive = []
    best = None
    history = []
    print("large search m=%d d=%d k=%d nmax=%d samples=%d generations=%d"
          % (m, 1 << m, k, nmax, samples, generations), flush=True)
    for gen in range(generations):
        params = [dist.sample(rng) for _ in range(samples)]
        res = evaluate_params(params, m, nmax, k=k, cap=cap, kcap=kcap,
                              threads=threads)
        scored = []
        for p, r in zip(params, res):
            act = aa.relative_action(r["ns"], r["classes"], r["orders"])
            if act is None or not act["growing"]:
                continue
            scored.append((act["rel_rate"], act, p))
        scored.sort(key=lambda t: t[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            archive.extend((key, p) for key, _, p in scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(4, int(0.2 * samples))]
            dist.update([p for _, p in archive], smoothing=1.0, blend=0.5)
            history.append(dict(
                gen=gen, growing=len(scored),
                gen_best=scored[0][0], global_best=best[0],
                best_orders=best[1]["orders"], best_ks=best[1]["ks"],
                best_params=best[2]))
            if verbose:
                print("gen %d: %d growing, gen best rho % .4f, "
                      "global best rho % .4f k=%s"
                      % (gen, len(scored), scored[0][0], best[0],
                         best[1]["ks"]), flush=True)
            if save_path:
                with open(save_path, "w") as fh:
                    json.dump(dict(m=m, k=k, nmax=nmax, history=history,
                                   best=history[-1]), fh, indent=2)
        elif verbose:
            print("gen %d: no growing sample" % gen, flush=True)
    if best is not None:
        print("\nbest rho % .4f" % best[0])
        aa.report_action(best[1], "template")
        print("params", json.dumps(best[2]))
    else:
        print("\nno growing template point found")
    return best, history


def main(argv):
    if len(argv) < 6:
        print(__doc__)
        return 1
    m = int(argv[1])
    k = int(argv[2])
    nmax = int(argv[3])
    samples = int(argv[4])
    generations = int(argv[5])
    threads = int(argv[6]) if len(argv) > 6 else 0
    seed_params = None
    save_path = None
    if len(argv) > 8:
        with open(argv[7]) as fh:
            seed_params = json.load(fh)["best"]["best_params"]
        save_path = argv[8]
    elif len(argv) > 7:
        save_path = argv[7]
    search(m, k, nmax, samples, generations, threads=threads,
           seed_params=seed_params, save_path=save_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
