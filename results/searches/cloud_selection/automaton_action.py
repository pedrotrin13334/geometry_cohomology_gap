#!/usr/bin/env python3
"""Action functional and minimization on the self-similar automaton space.

The atoms are the d-state automata over q letters.  Every atom is an
actual self-similar group.  Its action is the asymptotic exponential
rate of the level class numbers k_n, estimated from exact finite-level
data.  The continuous space is the relaxation whose points are
distributions over table entries and whose atoms are the automata
obtained by snapping a sample.  Minimizing the relaxed action therefore
returns an actual group together with finite-level evidence.

Action-invariant transformations: the class numbers of the level
quotients depend only on the isomorphism class of the group.  Relabeling
the states, changing the alphabet by a tree automorphism at the root,
and conjugating the whole generating set by a tree automorphism leave
the action exactly invariant.  The first two are implemented and
verified here.  They generate flat directions along which the action
cannot improve, which separates the presentation orbit from the
transverse directions where the group itself changes.

Usage:
    python3 -I automaton_action.py tower
    python3 -I automaton_action.py analyze SCAN_CSV
    python3 -I automaton_action.py invariance SIGNATURE
    python3 -I automaton_action.py match SCAN_CSV NMAX
    python3 -I automaton_action.py search q d nmax samples generations
"""

import itertools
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

# The natural Nottingham tower, levels 1 to 12.
TOWER_NS = list(range(1, 13))
TOWER_KS = [3, 9, 11, 17, 35, 41, 59, 113, 131, 185, 219, 273]


# ----------------------------------------------------------------------
# Basic helpers
# ----------------------------------------------------------------------


def automaton_from_signature(sig):
    """Parse q{Q}d{D}t{trans}o{out} with single-digit q and d."""
    if sig[0] != "q" or sig[2] != "d" or sig[4] != "t":
        raise ValueError("bad signature %r" % sig)
    q = int(sig[1])
    d = int(sig[3])
    body = sig[5:]
    if "o" not in body:
        raise ValueError("bad signature %r" % sig)
    tpart, opart = body.split("o")
    if len(tpart) != d * q or len(opart) != d * q:
        raise ValueError("bad signature lengths in %r" % sig)
    trans = [[int(tpart[s * q + x]) for x in range(q)] for s in range(d)]
    out = [[int(opart[s * q + x]) for x in range(q)] for s in range(d)]
    return automata.Automaton(q, trans, out)


def load_scan(path):
    """Return signature -> list of (n, order, classes), sorted by n."""
    data = {}
    with open(path) as fh:
        header = fh.readline().strip().split(",")
        pos = {name: i for i, name in enumerate(header)}
        for line in fh:
            parts = line.rstrip("\n").split(",")
            if len(parts) < len(header):
                continue
            sig = parts[pos["signature"]]
            n = int(parts[pos["n"]])
            order = parts[pos["order"]]
            classes = parts[pos["classes"]]
            if order == "" or classes == "":
                continue
            rec = (n, int(order), int(classes))
            data.setdefault(sig, []).append(rec)
    for sig in data:
        data[sig].sort()
    return data


def fit_stats(y, pred, kparams):
    rss = float(np.sum((y - pred) ** 2))
    n = len(y)
    aic = n * math.log(rss / n) + 2 * kparams if rss > 0 else float("-inf")
    bic = n * math.log(rss / n) + kparams * math.log(n) if rss > 0 else float("-inf")
    return rss, aic, bic


def fit_models(ns, ks):
    """Fit the growth laws to an exact sequence.

    E: log k = a + b n                    exponential in the level
    P: log k = a + b log n                polynomial in the level
    M: log k = a + b n + c log n          mixed
    S: log k = a + c n^d, 0 < d < 1       subexponential in the level
    I: log k = a + c (log n)^d            intermediate
    """
    ns = np.asarray(ns, float)
    lnk = np.log(np.asarray(ks, float))
    ln = np.log(ns)
    out = {}
    coef = np.polyfit(ns, lnk, 1)
    out["E"] = dict(pred=np.polyval(coef, ns), params=2, rate=float(coef[0]))
    coef = np.polyfit(ln, lnk, 1)
    out["P"] = dict(pred=np.polyval(coef, ln), params=2,
                    exponent=float(coef[0]))
    X = np.vstack([np.ones_like(ns), ns, ln]).T
    coef = np.linalg.lstsq(X, lnk, rcond=None)[0]
    out["M"] = dict(pred=X @ coef, params=3,
                    rate=float(coef[1]), logcoef=float(coef[2]))
    best = None
    for d in np.linspace(0.05, 1.0, 96):
        X = np.vstack([np.ones_like(ns), ns ** d]).T
        coef = np.linalg.lstsq(X, lnk, rcond=None)[0]
        rss = float(np.sum((lnk - X @ coef) ** 2))
        if best is None or rss < best[0]:
            best = (rss, float(d), coef, X)
    out["S"] = dict(pred=best[3] @ best[2], params=3, d=best[1],
                    amp=float(best[2][1]))
    best = None
    for d in np.linspace(0.05, 2.0, 196):
        X = np.vstack([np.ones_like(ns), ln ** d]).T
        coef = np.linalg.lstsq(X, lnk, rcond=None)[0]
        rss = float(np.sum((lnk - X @ coef) ** 2))
        if best is None or rss < best[0]:
            best = (rss, float(d), coef, X)
    out["I"] = dict(pred=best[3] @ best[2], params=3, d=best[1],
                    amp=float(best[2][1]))
    for name, m in out.items():
        rss, aic, bic = fit_stats(lnk, m["pred"], m["params"])
        m.update(rss=rss, aic=aic, bic=bic)
    return out


def reference_k(n):
    """The natural tower class number at level n.

    Levels 1 to 12 are exact.  Beyond them the late-window exponential
    fit is used as the reference extension.
    """
    if 1 <= n <= len(TOWER_KS):
        return float(TOWER_KS[n - 1])
    ns = np.array(TOWER_NS[5:], float)
    ks = np.log(np.array(TOWER_KS[5:], float))
    slope, intercept = np.polyfit(ns, ks, 1)
    return float(np.exp(intercept + slope * n))


def relative_action(ns, ks, orders=None):
    """Action of a sequence relative to the tower reference path.

    t_n = log k_n - log k_n^ref.  A negative fitted slope rho means the
    candidate beats the tower profile asymptotically.  The tower itself
    has t_n = 0 identically.  Subtracting the reference removes the
    common transient shape from the comparison.
    """
    act = sequence_action(ns, ks, orders)
    if act is None:
        return None
    t = [math.log(k) - math.log(reference_k(n)) for n, k in zip(ns, ks)]
    rho = (float(np.polyfit(np.asarray(ns, float), np.asarray(t, float), 1)[0])
           if len(ns) >= 2 else None)
    act["rel_t"] = t
    act["rel_rate"] = rho
    act["rel_increment"] = (t[-1] - t[-2]) if len(t) >= 2 else None
    return act


def tail_relative_action(ns, ks, orders=None, window=5):
    """Relative action fitted on the last `window` levels.

    The full-window slope rewards an early deficit.  The tail slope is
    the local asymptotic signal, and with the four-level growth
    certificate it rejects plateaus and transients.
    """
    act = relative_action(ns, ks, orders)
    if act is None:
        return None
    if len(ns) >= window:
        xn = np.asarray(ns[-window:], float)
        yn = np.asarray(act["rel_t"][-window:], float)
        act["tail_rho"] = float(np.polyfit(xn, yn, 1)[0])
    else:
        act["tail_rho"] = None
    return act


def long_window_certificate(ns, ks, orders=None, window=6):
    """Growth certificate over the last `window` exact levels.

    The four-level test in `sequence_action` is local.  A slow group can
    spend two or three levels on a plateau and then grow again, so a
    short window can reject a live group, and a window that stops just
    before a plateau can accept a dead one.  The long-window test asks
    for order growth from the first to the last level of the window and
    for no order decrease, and reports the strict, flat and decreasing
    step counts, the final plateau length, the class behaviour, and the
    relative action fitted on the same window.
    """
    ns = [int(n) for n in ns]
    ks = [int(k) for k in ks]
    n = min(window, len(ns), len(ks))
    if orders is not None:
        orders = [int(o) for o in orders]
        n = min(n, len(orders))
    if n < 2:
        return None
    ns_w, ks_w = ns[-n:], ks[-n:]
    out = dict(window=n, ns=ns_w, ks=ks_w,
               orders=list(orders[-n:]) if orders is not None else None)
    if orders is not None:
        ow = out["orders"]
        strict = sum(1 for i in range(n - 1) if ow[i + 1] > ow[i])
        flat = sum(1 for i in range(n - 1) if ow[i + 1] == ow[i])
        dec = sum(1 for i in range(n - 1) if ow[i + 1] < ow[i])
        tail = 0
        for i in range(n - 1, 0, -1):
            if ow[i] == ow[i - 1]:
                tail += 1
            else:
                break
        out.update(order_strict_steps=strict, order_flat_steps=flat,
                   order_decreases=dec, order_tail_plateau=tail,
                   order_growth=ow[-1] > ow[0],
                   order_nondecreasing=dec == 0)
    out["class_nondecreasing"] = all(
        ks_w[i + 1] >= ks_w[i] for i in range(n - 1))
    out["class_growth"] = ks_w[-1] > ks_w[0]
    t = [math.log(k) - math.log(reference_k(m))
         for m, k in zip(ns_w, ks_w)]
    out["rel_t"] = t
    out["rel_slope"] = float(np.polyfit(
        np.asarray(ns_w, float), np.asarray(t, float), 1)[0])
    out["rel_increment"] = t[-1] - t[-2]
    out["growing"] = bool(
        orders is not None and out["order_growth"]
        and out["order_nondecreasing"])
    return out


def sequence_action(ns, ks, orders=None):
    """The action of one exact sequence and its growth-law diagnostics."""
    ns = list(ns)
    ks = list(ks)
    if len(ns) < 3:
        return None
    fits = fit_models(ns, ks)
    lnk = np.log(np.asarray(ks, float))
    rate_n = float(lnk[-1] / ns[-1])
    growing = True
    if orders is not None and len(orders) >= 2:
        growing = orders[-1] > orders[-2]
        if len(orders) >= 3:
            growing = growing and orders[-2] > orders[-3]
        if len(orders) >= 4:
            # A finite group, or a transient, can grow and then
            # plateau, so require strict growth across the last four
            # observed levels.
            growing = growing and orders[-3] > orders[-4]
    # finite-size scaling of the rate, r_n = r_inf + a/n
    rate_inf = None
    if len(ns) >= 4:
        r = lnk / np.asarray(ns, float)
        X = np.vstack([np.ones_like(r), 1.0 / np.asarray(ns, float)]).T
        coef = np.linalg.lstsq(X, r, rcond=None)[0]
        rate_inf = float(coef[0])
    return dict(
        ns=ns, ks=ks, orders=orders, fits=fits,
        rate_n=rate_n, rate_exp=fits["E"]["rate"],
        rate_mixed=fits["M"]["rate"], rate_inf=rate_inf,
        power_exponent=fits["P"]["exponent"],
        subexp_d=fits["S"]["d"], inter_d=fits["I"]["d"],
        growing=growing,
        aic_best=min(fits, key=lambda m: fits[m]["aic"]),
        bic_best=min(fits, key=lambda m: fits[m]["bic"]),
    )


def report_action(act, label=""):
    if act is None:
        print("%s insufficient levels" % label)
        return
    print("%s k=%s" % (label, act["ks"]))
    print("  rate_n=%.4f rate_exp=%.4f rate_inf=%s power_exp=%.3f "
          "subexp_d=%.2f" % (
              act["rate_n"], act["rate_exp"],
              "none" if act["rate_inf"] is None
              else "%.4f" % act["rate_inf"],
              act["power_exponent"], act["subexp_d"]))
    if "rel_rate" in act:
        print("  relative rho=%.4f (log k_n / k_n^ref slope), "
              "last increment %.4f"
              % (act["rel_rate"], act["rel_increment"]))
    print("  AIC best %s, BIC best %s, growing order %s" % (
        act["aic_best"], act["bic_best"], act["growing"]))
    print("  %8s %8s %8s %8s" % ("model", "RSS", "AIC", "BIC"))
    for name in ("E", "P", "M", "S", "I"):
        m = act["fits"][name]
        print("  %8s %8.4f %8.2f %8.2f%s" % (
            name, m["rss"], m["aic"], m["bic"],
            " d=%.2f" % m["d"] if "d" in m else ""))


# ----------------------------------------------------------------------
# Action-invariant transformations
# ----------------------------------------------------------------------


def permute_alphabet(a, pi):
    """Conjugate the generating set by the root alphabet permutation pi.

    This is conjugation by the tree automorphism acting on the first
    letter by pi with trivial sections, so the group is isomorphic and
    every k_n is unchanged.
    """
    q = a.q
    inv = [0] * q
    for x in range(q):
        inv[pi[x]] = x
    trans = [[0] * q for _ in range(a.d)]
    out = [[0] * q for _ in range(a.d)]
    for s in range(a.d):
        for x in range(q):
            xin = inv[x]
            trans[s][x] = a.trans[s][xin]
            out[s][x] = pi[a.out[s][xin]]
    return automata.Automaton(q, trans, out)


def invariance_check(sig, levels=(1, 2, 3), timeout=180):
    a = automaton_from_signature(sig)
    q, d = a.q, a.d
    rho = list(range(d))
    if d >= 2:
        rho[0], rho[1] = 1, 0
    pi = list(reversed(range(q)))
    variants = [
        ("identity", a),
        ("relabel", a.relabeled(rho)),
        ("alphabet", permute_alphabet(a, pi)),
    ]
    items = []
    for name, aut in variants:
        for n in levels:
            items.append(("%s_%d" % (name, n), aut.level_perms(n)))
    got = automata.gap_batch(items, chunk=20, timeout=timeout)
    ok = True
    print("invariance check %s" % sig)
    for n in levels:
        base = got.get("identity_%d" % n, (None, None))
        if base == (None, None):
            print("  level %d base computation failed" % n)
            ok = False
            continue
        row = []
        for name, _ in variants:
            val = got.get("%s_%d" % (name, n), (None, None))
            row.append((name, val))
            if val != base:
                ok = False
        print("  level %d base %s" % (n, base))
        for name, val in row[1:]:
            print("    %-15s %s %s" % (name, val,
                                       "ok" if val == base else "MISMATCH"))
    print("  invariant:", ok)
    return ok


# ----------------------------------------------------------------------
# Tower benchmark
# ----------------------------------------------------------------------


def tower_report():
    act = sequence_action(TOWER_NS, TOWER_KS, orders=None)
    report_action(act, "tower full")
    # The late window n >= 6 is the one used in growth_evidence.py.
    late_n = TOWER_NS[5:]
    late_k = TOWER_KS[5:]
    late = sequence_action(late_n, late_k, orders=None)
    report_action(late, "tower n>=6")
    lnk = np.log(np.array(late_k, float))
    n = np.array(late_n, float)
    r = lnk / n
    X = np.vstack([np.ones_like(r), 1.0 / n]).T
    coef = np.linalg.lstsq(X, r, rcond=None)[0]
    print("  late rate scaling r_inf = %.4f (one correction)" % coef[0])
    print("  finite rate ln(k_12)/12 = %.4f" % (math.log(273) / 12))
    return act


# ----------------------------------------------------------------------
# Scan analysis
# ----------------------------------------------------------------------


def analyze_scan(path, top=20, min_levels=4):
    data = load_scan(path)
    scored = []
    finite = 0
    for sig, recs in data.items():
        ns = [r[0] for r in recs]
        orders = [r[1] for r in recs]
        ks = [r[2] for r in recs]
        if len(ns) < min_levels:
            continue
        act = sequence_action(ns, ks, orders)
        if act is None:
            continue
        if not act["growing"]:
            finite += 1
            continue
        scored.append((act, sig))
    scored.sort(key=lambda t: (t[0]["rate_exp"], t[0]["rate_n"]))
    print("analyze %s: %d automata with >=%d levels, %d finite, "
          "%d growing" % (path, len(data), min_levels, finite, len(scored)))
    seen = set()
    shown = 0
    for act, sig in scored:
        key = tuple(act["ks"])
        if key in seen:
            continue
        seen.add(key)
        report_action(act, sig)
        shown += 1
        if shown >= top:
            break
    return scored


# ----------------------------------------------------------------------
# Evaluation of a list of automata
# ----------------------------------------------------------------------


def evaluate_automata(autos, nmax, kcap=5000, sizecap=10 ** 11,
                      chunk=40, timeout=240, verbose=False, use_c=True,
                      threads=0, order_cap=100000, budget=1 << 30,
                      ngens=None):
    """Exact sequences for a list of automata, level by level.

    The C core handles groups below the order cap.  Larger groups are
    handed to parallel GAP shards.  With ngens set, only the first
    ngens states generate the group and the rest are sections.  The
    default uses all states, which is the convention of the exhaustive
    scans.
    """
    res = [dict(ns=[], orders=[], classes=[]) for _ in autos]
    alive = list(range(len(autos)))
    if not autos:
        return res
    q, d = autos[0].q, autos[0].d
    core = automata._try_core() if use_c else None
    if threads is None or threads <= 0:
        threads = os.cpu_count() or 1
    for n in range(1, nmax + 1):
        results = {}
        fallback = []
        if core is not None:
            deg = q ** n
            cap = core.max_order_for(deg, threads=threads,
                                     total_budget=budget,
                                     order_cap=order_cap)
            for start in range(0, len(alive), chunk):
                part = alive[start:start + chunk]
                tables = [(autos[i].trans, autos[i].out) for i in part]
                cres = core.evaluate_level_batch(q, d, tables, n, cap,
                                                 kcap, threads, ngens)
                for i, (order, classes, status) in zip(part, cres):
                    if status == 0:
                        results[i] = (order, classes)
                    elif status == -2:
                        results[i] = (order, kcap + 1)
                    else:
                        fallback.append(i)
        else:
            fallback = list(alive)
        if fallback:
            items = []
            for i in fallback:
                perms = autos[i].level_perms(n)
                if ngens is not None:
                    perms = perms[:ngens]
                items.append(("%d_%d" % (i, n), perms))
            got = automata.gap_batch_parallel(items, shards=threads,
                                              timeout=timeout,
                                              verbose=False)
            for i in fallback:
                results[i] = got.get("%d_%d" % (i, n), (None, None))
        nxt = []
        for i in alive:
            order, classes = results.get(i, (None, None))
            if order is None or classes is None:
                continue
            res[i]["ns"].append(n)
            res[i]["orders"].append(order)
            res[i]["classes"].append(classes)
            if order <= sizecap and classes <= kcap:
                nxt.append(i)
        alive = nxt
        if verbose:
            print("  level %d: %d alive" % (n, len(alive)), flush=True)
    return res


# ----------------------------------------------------------------------
# Continuous relaxation: cross entropy over table distributions
# ----------------------------------------------------------------------


def _softmax_choice(rng, probs):
    r = rng.random()
    acc = 0.0
    for i, p in enumerate(probs):
        acc += p
        if r <= acc:
            return i
    return len(probs) - 1


class TableDistribution:
    """A distribution over d-state automata tables over q letters."""

    def __init__(self, q, d, seed_automaton=None, alpha=0.0, rng=None):
        self.q = q
        self.d = d
        self.perms = list(itertools.permutations(range(q)))
        self.perm_index = {p: i for i, p in enumerate(self.perms)}
        self.trans = [[[1.0 / d] * d for _ in range(q)]
                      for _ in range(d)]
        self.out = [[1.0 / len(self.perms)] * len(self.perms)
                    for _ in range(d)]
        if seed_automaton is not None:
            self.concentrate(seed_automaton, alpha)

    def concentrate(self, a, alpha):
        """Mix the current distribution with the atom a."""
        d, q = self.d, self.q
        for s in range(d):
            for x in range(q):
                t = a.trans[s][x]
                cur = self.trans[s][x]
                self.trans[s][x] = [
                    (1 - alpha) * cur[j] + (alpha if j == t else 0.0)
                    for j in range(d)]
            idx = self.perm_index[tuple(a.out[s])]
            cur = self.out[s]
            self.out[s] = [
                (1 - alpha) * cur[j] + (alpha if j == idx else 0.0)
                for j in range(len(self.perms))]

    def sample(self, rng):
        d, q = self.d, self.q
        trans = [[_softmax_choice(rng, self.trans[s][x]) for x in range(q)]
                 for s in range(d)]
        out = [list(self.perms[_softmax_choice(rng, self.out[s])])
               for s in range(d)]
        return automata.Automaton(q, trans, out)

    def update(self, elites, smoothing=1.0, blend=0.5):
        """Cross-entropy update from the elite atoms.

        blend mixes the elite distribution with the previous one, so the
        search cannot collapse onto a two-sample elite.
        """
        d, q = self.d, self.q
        m = len(elites)
        if m == 0:
            return
        for s in range(d):
            for x in range(q):
                old = self.trans[s][x]
                counts = [0] * d
                for a in elites:
                    counts[a.trans[s][x]] += 1
                new = [(counts[j] + smoothing) / (m + smoothing * d)
                       for j in range(d)]
                self.trans[s][x] = [(1 - blend) * old[j] + blend * new[j]
                                    for j in range(d)]
            old = self.out[s]
            counts = [0] * len(self.perms)
            for a in elites:
                counts[self.perm_index[tuple(a.out[s])]] += 1
            new = [(counts[j] + smoothing) / (m + smoothing * len(self.perms))
                   for j in range(len(self.perms))]
            self.out[s] = [(1 - blend) * old[j] + blend * new[j]
                           for j in range(len(self.perms))]


def tower_match(path, nmax, ternary_only=False):
    """The surviving scanned automaton closest to the tower path in logs."""
    data = load_scan(path)
    best = None
    for sig, recs in data.items():
        a = automaton_from_signature(sig)
        if ternary_only and a.q != 3:
            continue
        if len(recs) < nmax:
            continue
        by_n = {r[0]: r for r in recs}
        if any(n not in by_n for n in range(1, nmax + 1)):
            continue
        dist = 0.0
        for n in range(1, nmax + 1):
            dist += (math.log(by_n[n][2]) - math.log(TOWER_KS[n - 1])) ** 2
        if best is None or dist < best[0]:
            best = (dist, sig, [by_n[n][2] for n in range(1, nmax + 1)])
    return best


def search(q, d, nmax, samples, generations, scan_path=None,
           seed_sig=None, alpha=0.3, elite_frac=0.2, seed=0,
           kcap=5000, save_path=None, verbose=True):
    """Minimize the action over the relaxed automaton space.

    The distribution is continuous.  Each sample is snapped to an actual
    automaton, whose action is evaluated exactly.  Finite groups are
    excluded by the order-growth certificate.
    """
    rng = random.Random(seed)
    seed_a = None
    source = "uniform"
    if scan_path and os.path.exists(scan_path):
        m = tower_match(scan_path, nmax)
        if m is not None:
            seed_a = automaton_from_signature(m[1])
            source = "tower match %s (dist %.3f, k=%s)" % (
                m[1], m[0], m[2])
    if seed_sig is not None:
        seed_a = automaton_from_signature(seed_sig)
        source = "seed %s" % seed_sig
    dist = TableDistribution(q, d, seed_automaton=seed_a, alpha=alpha)
    print("search q=%d d=%d nmax=%d samples=%d generations=%d"
          % (q, d, nmax, samples, generations), flush=True)
    print("initialization: %s" % source, flush=True)
    best = None
    archive = []
    history = []
    for gen in range(generations):
        autos = [dist.sample(rng) for _ in range(samples)]
        res = evaluate_automata(autos, nmax, kcap=kcap, verbose=False)
        scored = []
        for a, r in zip(autos, res):
            act = relative_action(r["ns"], r["classes"], r["orders"])
            if act is None or not act["growing"]:
                continue
            key = (act["rel_rate"] if act["rel_rate"] is not None
                   else act["rate_exp"])
            scored.append((key, act, a))
        scored.sort(key=lambda t: t[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            # Elitist archive across generations, so the update cannot
            # regress to a noisy generation.
            archive.extend((r, a) for r, _, a in scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(4, int(elite_frac * samples))]
            dist.update([a for _, a in archive], smoothing=1.0, blend=0.5)
            history.append((gen, len(scored), scored[0][0],
                            scored[0][2].signature(), best[0],
                            best[2].signature()))
            if verbose:
                print("gen %d: %d growing, gen best rho %.4f, "
                      "global best rho %.4f %s"
                      % (gen, len(scored), scored[0][0], best[0],
                         best[2].signature()), flush=True)
        elif verbose:
            print("gen %d: no growing sample" % gen, flush=True)
    if best is not None:
        print("\nbest action rate_exp=%.4f" % best[0])
        report_action(best[1], best[2].signature())
    else:
        print("\nno growing automaton found")
    if save_path:
        payload = dict(
            q=q, d=d, nmax=nmax, samples=samples, generations=generations,
            seed=seed, initial=source, history=history,
            best=None if best is None else dict(
                signature=best[2].signature(),
                rate_exp=best[0],
                ns=best[1]["ns"], ks=best[1]["ks"],
                orders=best[1]["orders"],
                rate_n=best[1]["rate_n"],
                rate_inf=best[1]["rate_inf"],
                rel_rate=best[1]["rel_rate"],
                power_exponent=best[1]["power_exponent"],
                subexp_d=best[1]["subexp_d"],
                aic_best=best[1]["aic_best"],
                bic_best=best[1]["bic_best"],
            ))
        with open(save_path, "w") as fh:
            json.dump(payload, fh, indent=2)
        print("wrote %s" % save_path)
    return best, history


# ----------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    cmd = argv[1]
    if cmd == "tower":
        tower_report()
        return 0
    if cmd == "analyze":
        path = argv[2] if len(argv) > 2 else "scan_ternary_d2.csv"
        analyze_scan(path)
        return 0
    if cmd == "invariance":
        sig = argv[2]
        ok = invariance_check(sig)
        return 0 if ok else 1
    if cmd == "match":
        path = argv[2]
        nmax = int(argv[3]) if len(argv) > 3 else 6
        m = tower_match(path, nmax)
        if m is None:
            print("no automaton with all levels 1..%d" % nmax)
            return 1
        print("tower match dist=%.4f signature=%s k=%s"
              % (m[0], m[1], m[2]))
        return 0
    if cmd == "search":
        q = int(argv[2])
        d = int(argv[3])
        nmax = int(argv[4])
        samples = int(argv[5])
        generations = int(argv[6])
        scan_path = argv[7] if len(argv) > 7 and argv[7] != "-" else None
        save_path = argv[8] if len(argv) > 8 else None
        search(q, d, nmax, samples, generations, scan_path=scan_path,
               save_path=save_path)
        return 0
    print("unknown command", cmd)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
