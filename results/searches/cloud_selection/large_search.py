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
                    threads=0, screen_level=None, keep_frac=0.5,
                    budget=1 << 30):
    """Exact level sequences for a list of template points.

    With screen_level set, every sample is evaluated to that level and
    only the better keep_frac is extended to nmax.  The high levels
    dominate the cost, so successive halving cuts the rung time.
    `budget` is the total memory budget handed to max_order_for, in the
    same units.  The default 1 GB keeps a parallel batch around 128 MB
    per thread.  A long-window certificate needs levels 12 to 13, where
    large groups need 2 to 8 GB, so the budget is raised explicitly
    for those runs.
    """
    d = 1 << m
    autos = [bitwise_automaton(p, m, k) for p in params_list]
    res = [dict(ns=[], orders=[], classes=[], central=[], maxclass=[])
           for _ in autos]
    alive = list(range(len(autos)))
    for n in range(1, nmax + 1):
        if not alive:
            break
        tables = [(autos[i].trans, autos[i].out) for i in alive]
        deg = 1 << n
        cap_n = automata_c.max_order_for(deg, threads=threads,
                                         total_budget=budget,
                                         order_cap=cap)
        cres = automata_c.evaluate_level_batch_full(
            2, d, tables, n, cap_n, kcap, threads=threads, ngens=k)
        nxt = []
        for i, (order, classes, central, maxclass, status) in zip(alive, cres):
            if status == 0:
                res[i]["ns"].append(n)
                res[i]["orders"].append(order)
                res[i]["classes"].append(classes)
                res[i]["central"].append(central)
                res[i]["maxclass"].append(maxclass)
                if classes <= kcap:
                    nxt.append(i)
            elif status == -2:
                res[i]["ns"].append(n)
                res[i]["orders"].append(order)
                res[i]["classes"].append(kcap + 1)
                res[i]["central"].append(central)
                res[i]["maxclass"].append(maxclass)
        alive = nxt
        if (screen_level is not None and n == screen_level
                and n < nmax and len(alive) > 1):
            prov = []
            for i in alive:
                act = aa.tail_relative_action(
                    res[i]["ns"], res[i]["classes"], res[i]["orders"])
                if act is None or not act["growing"]:
                    key = float("inf")
                else:
                    key = (act["tail_rho"] if act["tail_rho"] is not None
                           else act["rel_rate"])
                prov.append((key, i))
            prov.sort(key=lambda t: t[0])
            keep = max(1, int(keep_frac * len(prov)))
            alive = [i for _, i in prov[:keep]]
    return res


# ----------------------------------------------------------------------
# Cross entropy over the template bits
# ----------------------------------------------------------------------


class BitDistribution:
    def __init__(self, m, seed_params=None, alpha=0.0, eps=0.1):
        self.m = m
        self.eps = float(eps)
        self.pa = [[0.5] * m for _ in range(2)]
        self.pb = [[0.5] * m for _ in range(2)]
        self.po = [0.5] * m
        if seed_params is not None:
            self.concentrate(seed_params, alpha)

    def _clamp(self, p):
        """Entropy floor, so the search keeps exploring."""
        if p < self.eps:
            return self.eps
        if p > 1.0 - self.eps:
            return 1.0 - self.eps
        return p

    def concentrate(self, p, alpha):
        for x in range(2):
            for j in range(self.m):
                self.pa[x][j] = self._clamp(
                    (1 - alpha) * self.pa[x][j] + alpha * p["a"][x][j])
                self.pb[x][j] = self._clamp(
                    (1 - alpha) * self.pb[x][j] + alpha * p["b"][x][j])
        for j in range(self.m):
            self.po[j] = self._clamp(
                (1 - alpha) * self.po[j] + alpha * p["omask"][j])

    def sample(self, rng, uniform_mix=0.0):
        # A uniform component guarantees global coverage at rate
        # uniform_mix.  The entropy floor alone cannot reach a distant
        # basin, because its per-bit probability is eps^d.
        if uniform_mix > 0.0 and rng.random() < uniform_mix:
            a = [[rng.randint(0, 1) for _ in range(self.m)]
                 for _ in range(2)]
            b = [[rng.randint(0, 1) for _ in range(self.m)]
                 for _ in range(2)]
            omask = [rng.randint(0, 1) for _ in range(self.m)]
            return dict(a=a, b=b, omask=omask)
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
                self.pa[x][j] = self._clamp(
                    (1 - blend) * self.pa[x][j] + blend * na)
                self.pb[x][j] = self._clamp(
                    (1 - blend) * self.pb[x][j] + blend * nb)
        for j in range(self.m):
            co = sum(p["omask"][j] for p in elites)
            no = (co + smoothing) / (t + 2 * smoothing)
            self.po[j] = self._clamp(
                (1 - blend) * self.po[j] + blend * no)


# ----------------------------------------------------------------------
# Scoring core and evolutionary search
# ----------------------------------------------------------------------


def random_params(m, rng):
    return dict(
        a=[[rng.randint(0, 1) for _ in range(m)] for _ in range(2)],
        b=[[rng.randint(0, 1) for _ in range(m)] for _ in range(2)],
        omask=[rng.randint(0, 1) for _ in range(m)])


def embed_params(p, m_new, fill=0):
    """Warm start: embed an m-bit point into a larger template."""
    m_old = len(p["a"][0])
    if m_new <= m_old:
        return p

    def ext(row):
        return list(row) + [fill] * (m_new - m_old)

    return dict(a=[ext(row) for row in p["a"]],
                b=[ext(row) for row in p["b"]],
                omask=list(p["omask"]) + [fill] * (m_new - m_old))


def crossover(p1, p2, rng, m):
    def mix(x1, x2):
        return [[x1[x][j] if rng.random() < 0.5 else x2[x][j]
                 for j in range(m)] for x in range(2)]
    return dict(a=mix(p1["a"], p2["a"]),
                b=mix(p1["b"], p2["b"]),
                omask=[p1["omask"][j] if rng.random() < 0.5
                       else p2["omask"][j] for j in range(m)])


def mutate(p, rng, m, rate):
    def flip(x):
        return [[bit ^ (1 if rng.random() < rate else 0) for bit in row]
                for row in x]
    return dict(a=flip(p["a"]), b=flip(p["b"]),
                omask=[bit ^ (1 if rng.random() < rate else 0)
                       for bit in p["omask"]])


def _score_all(params, m, k, nmax, cap, kcap, threads,
               min_levels=None, econ_max=0.5, econ_central_max=0.5,
               econ_penalty=2.0, econ_window=5,
               screen_level=None, keep_frac=0.5,
               budget=1 << 30, cert_window=None):
    """Score every parameter point.  key is None for rejected points.

    With cert_window set, the growth gate and the key are the long
    window certificate over the last cert_window levels.  The window
    must exceed the length of the plateaus a live group can spend
    between growth steps, and the evaluation must reach its end, so
    nmax and budget have to be raised together.
    """
    res = evaluate_params(params, m, nmax, k=k, cap=cap, kcap=kcap,
                          threads=threads, screen_level=screen_level,
                          keep_frac=keep_frac, budget=budget)
    floor = min_levels if min_levels is not None else max(6, nmax - 3)
    need = floor if cert_window is None else max(floor, cert_window)
    out = []
    for p, r in zip(params, res):
        act = None
        cert = None
        key = None
        if len(r["ns"]) >= need:
            if cert_window is not None:
                cert = aa.long_window_certificate(
                    r["ns"], r["classes"], r["orders"],
                    window=cert_window)
                growth = cert is not None and cert["growing"]
                slope = cert["rel_slope"] if cert is not None else None
            else:
                act = aa.tail_relative_action(r["ns"], r["classes"],
                                              r["orders"])
                growth = act is not None and act["growing"]
                slope = ((act["tail_rho"] if act["tail_rho"] is not None
                          else act["rel_rate"])
                         if act is not None else None)
            if growth:
                if act is None:
                    act = aa.tail_relative_action(
                        r["ns"], r["classes"], r["orders"])
                    act["long_window"] = cert
                act["central"] = r["central"]
                act["maxclass"] = r["maxclass"]
                key = slope
                to = r["orders"][-econ_window:]
                tc = r["classes"][-econ_window:]
                ratio = (max(c / o for o, c in zip(to, tc))
                         if to else 1.0)
                key += econ_penalty * max(0.0, ratio - econ_max)
                cn = r["central"][-econ_window:]
                cl = r["classes"][-econ_window:]
                cf = (max(a / max(b, 1) for a, b in zip(cn, cl))
                      if cl else 1.0)
                key += econ_penalty * max(0.0, cf - econ_central_max)
        out.append((key, act, p))
    return out


def _rank_scores(scores):
    return sorted(scores, key=lambda t: (t[0] is None,
                                         t[0] if t[0] is not None else 0.0))


# ----------------------------------------------------------------------
# Search
# ----------------------------------------------------------------------


def search(m, k, nmax, samples, generations, threads=0, cap=100000,
           kcap=5000, seed_params=None, seed=0, save_path=None,
           min_levels=None, econ_max=0.5, econ_central_max=0.5,
           econ_penalty=2.0, econ_window=5, uniform_mix=0.2,
           screen_level=None, keep_frac=0.5, verbose=True,
           budget=1 << 30, cert_window=None, top_a_zero=False):
    rng = random.Random(seed)
    dist = BitDistribution(m, seed_params=seed_params,
                           alpha=0.3 if seed_params is not None else 0.0)
    archive = []
    best = None
    history = []
    # The seed is evaluated explicitly, so the search starts from the
    # known baseline instead of hoping the distribution samples it.
    # With top_a_zero the top a-coefficients are held at zero, which is
    # exactly the condition for the zero-fill lift to m+1 to be exact.
    if seed_params is not None and top_a_zero:
        for x in range(2):
            seed_params["a"][x][m - 1] = 0
    if seed_params is not None:
        seed_scores = _score_all(
            [seed_params], m, k, nmax, cap, kcap, threads,
            min_levels=min_levels, econ_max=econ_max,
            econ_central_max=econ_central_max, econ_penalty=econ_penalty,
            econ_window=econ_window, screen_level=screen_level,
            keep_frac=keep_frac, budget=budget,
            cert_window=cert_window)
        for key, act, p in seed_scores:
            if key is not None:
                best = (key, act, p)
                archive.append((key, p))
    print("large search m=%d d=%d k=%d nmax=%d samples=%d generations=%d"
          % (m, 1 << m, k, nmax, samples, generations), flush=True)
    for gen in range(generations):
        params = [dist.sample(rng, uniform_mix) for _ in range(samples)]
        if top_a_zero:
            for p in params:
                for x in range(2):
                    p["a"][x][m - 1] = 0
        scores = _score_all(params, m, k, nmax, cap, kcap, threads,
                            min_levels=min_levels, econ_max=econ_max,
                            econ_central_max=econ_central_max,
                            econ_penalty=econ_penalty,
                            econ_window=econ_window,
                            screen_level=screen_level,
                            keep_frac=keep_frac, budget=budget,
                            cert_window=cert_window)
        scored = [(key, act, p) for key, act, p in scores
                  if key is not None]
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
                top = [dict(key=key, params=p)
                       for key, p in archive[:6]]
                with open(save_path, "w") as fh:
                    json.dump(dict(m=m, k=k, nmax=nmax, history=history,
                                   best=history[-1], top=top), fh, indent=2)
        elif verbose:
            print("gen %d: no growing sample" % gen, flush=True)
    if best is not None:
        print("\nbest rho % .4f" % best[0])
        aa.report_action(best[1], "template")
        print("params", json.dumps(best[2]))
    else:
        print("\nno growing template point found")
    return best, history


def evolve_search(m, k, nmax, pop_size, generations, offspring,
                  threads=0, cap=100000, kcap=5000, seed_params=None,
                  seed=0, save_path=None, min_levels=None,
                  econ_max=0.5, econ_central_max=0.5, econ_penalty=2.0,
                  econ_window=5, mutation_rate=0.05, elite_frac=0.25,
                  verbose=True):
    """Elitist evolutionary search with crossover and mutation.

    Crossover can maintain correlations between bits that the
    independent-Bernoulli cross-entropy cannot represent.
    """
    rng = random.Random(seed)
    pop = []
    if seed_params:
        for sp in seed_params:
            pop.append(embed_params(sp, m))
    while len(pop) < pop_size:
        pop.append(random_params(m, rng))
    ranked = _rank_scores(_score_all(
        pop, m, k, nmax, cap, kcap, threads, min_levels=min_levels,
        econ_max=econ_max, econ_central_max=econ_central_max,
        econ_penalty=econ_penalty, econ_window=econ_window))
    best = None
    for key, act, p in ranked:
        if key is not None:
            best = (key, act, p)
            break
    print("evolve m=%d d=%d k=%d pop=%d generations=%d offspring=%d"
          % (m, 1 << m, k, pop_size, generations, offspring), flush=True)
    history = []
    for gen in range(generations):
        elites = [p for key, _, p in ranked if key is not None]
        elites = elites[:max(2, int(elite_frac * pop_size))]
        if not elites:
            elites = [ranked[0][2]]
        children = []
        for _ in range(offspring):
            if len(elites) >= 2:
                p1, p2 = rng.sample(elites, 2)
            else:
                p1 = p2 = elites[0]
            c = crossover(p1, p2, rng, m)
            c = mutate(c, rng, m, mutation_rate)
            children.append(c)
        child_scores = _score_all(
            children, m, k, nmax, cap, kcap, threads,
            min_levels=min_levels, econ_max=econ_max,
            econ_central_max=econ_central_max, econ_penalty=econ_penalty,
            econ_window=econ_window)
        pool = _rank_scores(ranked + child_scores)
        pop = [p for _, _, p in pool[:pop_size]]
        while len(pop) < pop_size:
            pop.append(random_params(m, rng))
        ranked = _rank_scores(_score_all(
            pop, m, k, nmax, cap, kcap, threads, min_levels=min_levels,
            econ_max=econ_max, econ_central_max=econ_central_max,
            econ_penalty=econ_penalty, econ_window=econ_window))
        gen_best = None
        for key, act, p in ranked:
            if key is not None:
                gen_best = (key, act, p)
                if best is None or key < best[0]:
                    best = (key, act, p)
                break
        history.append(dict(gen=gen,
                            gen_best=None if gen_best is None else gen_best[0],
                            best=None if best is None else best[0]))
        if verbose:
            print("gen %d: gen best %s global %s"
                  % (gen,
                     "none" if gen_best is None else "%.4f" % gen_best[0],
                     "none" if best is None else "%.4f" % best[0]),
                  flush=True)
        if save_path and best is not None:
            with open(save_path, "w") as fh:
                json.dump(dict(m=m, k=k, nmax=nmax, method="evolve",
                               history=history,
                               best=dict(rate_exp=best[0],
                                         ks=best[1]["ks"],
                                         orders=best[1]["orders"],
                                         best_params=best[2])), fh,
                          indent=2)
    if best is not None:
        print("\nevolve best key % .4f" % best[0])
        aa.report_action(best[1], "evolve")
    return best, history


def search_multi(m, k, nmax, restarts, samples, generations, method="ce",
                 threads=0, cap=100000, kcap=5000, seed_params_list=None,
                 seed=0, save_path=None, pop_size=16, offspring=16,
                 verbose=True):
    """Run several independent chains and keep the best."""
    best = None
    allres = []
    for r in range(restarts):
        sp = None
        if seed_params_list and r < len(seed_params_list):
            sp = seed_params_list[r]
        if verbose:
            print("\n=== restart %d/%d method=%s"
                  % (r + 1, restarts, method), flush=True)
        if method == "evolve":
            b, _ = evolve_search(
                m, k, nmax, pop_size, generations, offspring,
                threads=threads, cap=cap, kcap=kcap,
                seed_params=([sp] if sp else None), seed=seed + r,
                verbose=verbose)
        else:
            b, _ = search(m, k, nmax, samples, generations,
                          threads=threads, cap=cap, kcap=kcap,
                          seed_params=sp, seed=seed + r, verbose=verbose)
        allres.append(b)
        if b is not None and (best is None or b[0] < best[0]):
            best = b
    if best is not None:
        print("\nMULTI BEST key % .4f" % best[0])
        aa.report_action(best[1], "multi")
    if save_path and best is not None:
        with open(save_path, "w") as fh:
            json.dump(dict(m=m, k=k, nmax=nmax, method=method,
                           restarts=restarts,
                           best=dict(rate_exp=best[0], ks=best[1]["ks"],
                                     orders=best[1]["orders"],
                                     best_params=best[2]),
                           all_best=[None if b is None else b[0]
                                     for b in allres]), fh, indent=2)
        print("wrote %s" % save_path)
    return best, allres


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
    # The long-window certificate needs a deeper evaluation and a larger
    # memory budget.  Keep the positional interface and take the two
    # values from the environment, for example
    #   LARGE_SEARCH_BUDGET=8589934592 LARGE_SEARCH_CERT_WINDOW=6
    budget = int(os.environ.get("LARGE_SEARCH_BUDGET", str(1 << 30)))
    cw = os.environ.get("LARGE_SEARCH_CERT_WINDOW")
    cert_window = int(cw) if cw else None
    tz = os.environ.get("LARGE_SEARCH_TOP_A_ZERO", "")
    top_a_zero = tz not in ("", "0")
    search(m, k, nmax, samples, generations, threads=threads,
           seed_params=seed_params, save_path=save_path,
           budget=budget, cert_window=cert_window,
           top_a_zero=top_a_zero)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
