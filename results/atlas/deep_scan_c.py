#!/usr/bin/env python3
"""Deep tiered screen: levels 1-2 for all, then 3 and 4 for the
class-poor corner.

The level-1--3 fingerprints of the larger automata classes collapse
onto the fingerprints of the smaller classes.  This script pushes one
level deeper on the flagged corner: level 3 for automata whose
level-1--2 class rate is small or decaying, and level 4 for the ones
that remain class-poor afterwards.  Fingerprints keep the full level
sequence of every automaton.

Usage: python3 -u deep_scan_c.py N STATES ALPH [threads] [cap]
           [class_cap] [screen_rate] [seed]
"""

import hashlib
import itertools
import json
import math
import os
import sys
import time
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCH = os.path.join(os.path.dirname(HERE), "searches", "cloud_selection")
sys.path.insert(0, SEARCH)
import automata_c

N_SAMPLE = int(sys.argv[1])
STATES = int(sys.argv[2])
ALPH = int(sys.argv[3])
THREADS = int(sys.argv[4]) if len(sys.argv) > 4 else 8
CAP = int(sys.argv[5]) if len(sys.argv) > 5 else 100000
CLASSCAP = int(sys.argv[6]) if len(sys.argv) > 6 else 2000
SCREEN = float(sys.argv[7]) if len(sys.argv) > 7 else 0.8
SEED = int(sys.argv[8]) if len(sys.argv) > 8 else 4

PERMS = list(itertools.permutations(range(ALPH)))
NPERM = len(PERMS)
CODES = NPERM * STATES ** ALPH
TOTAL = CODES ** STATES
PREFIX = "a%dt%d" % (STATES, ALPH)
OUT = os.path.join(HERE, "deep_scan_%s.json" % PREFIX)
BATCH = 50000


def decode(idx):
    trans = []
    out = []
    for _ in range(STATES):
        code = idx % CODES
        idx //= CODES
        pi = code % NPERM
        rest = code // NPERM
        row = []
        for _ in range(ALPH):
            row.append(rest % STATES)
            rest //= STATES
        trans.append(row)
        out.append(list(PERMS[pi]))
    return trans, out


def slope(xs, ys):
    if len(xs) < 2:
        return None
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    if not den:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


def keep(rows):
    """The screen flag rule on a list of level rows."""
    ok = sorted((r for r in rows if r["status"] == 0),
                key=lambda r: r["n"])
    if len(ok) < 2:
        return True
    if ok[-1]["order"] == ok[-2]["order"] \
            and ok[-1]["classes"] == ok[-2]["classes"]:
        return False
    ns = [r["n"] for r in ok]
    lk = [math.log(r["classes"]) if r["classes"] > 0 else 0.0
          for r in ok]
    cr = slope(ns, lk)
    if cr is None:
        return True
    steps = [lk[i] - lk[i - 1] for i in range(1, len(lk))]
    decaying = (len(steps) >= 2 and steps[-1] < steps[-2] - 0.05)
    return cr <= SCREEN or decaying


def features(rows):
    ok = sorted((r for r in rows if r["status"] == 0),
                key=lambda r: r["n"])
    out = dict(label="insufficient", class_rate=None, order_rate=None,
               finite=False)
    if len(ok) < 2:
        return out
    ns = [r["n"] for r in ok]
    lk = [math.log(r["classes"]) if r["classes"] > 0 else 0.0
          for r in ok]
    lo = [math.log(r["order"]) if r["order"] > 0 else 0.0 for r in ok]
    first = max(0, len(ok) - 4)
    class_rate = slope(ns[first:], lk[first:])
    order_rate = slope(ns[first:], lo[first:])
    finite = (ok[-1]["order"] == ok[-2]["order"]
              and ok[-1]["classes"] == ok[-2]["classes"])
    label = "finite" if finite else "candidate"
    if not finite and class_rate is not None and class_rate > 0.02:
        label = "heuristic_rate"
    return dict(label=label, class_rate=class_rate,
                order_rate=order_rate, finite=finite)


def main():
    t_start = time.time()
    rng = np.random.default_rng(SEED)
    raw = rng.integers(0, TOTAL, size=N_SAMPLE, dtype=np.int64)
    idxs = np.unique(raw)
    n_sample = int(len(idxs))
    fp = {}
    batches = (n_sample + BATCH - 1) // BATCH
    for b in range(batches):
        chunk = idxs[b * BATCH:(b + 1) * BATCH]
        tables = [decode(int(i)) for i in chunk]
        per_auto = [[] for _ in range(len(tables))]
        for n in (1, 2):
            res = automata_c.evaluate_level_batch(
                ALPH, STATES, tables, n, CAP, CLASSCAP, threads=THREADS)
            for j, (order, classes, status) in enumerate(res):
                per_auto[j].append(dict(n=n, order=order,
                                        classes=classes, status=status))
        flag1 = [j for j in range(len(tables)) if keep(per_auto[j])]
        if flag1:
            sub = [tables[j] for j in flag1]
            res = automata_c.evaluate_level_batch(
                ALPH, STATES, sub, 3, CAP, CLASSCAP, threads=THREADS)
            for j, (order, classes, status) in zip(flag1, res):
                per_auto[j].append(dict(n=3, order=order,
                                        classes=classes, status=status))
            flag2 = [j for j in flag1 if keep(per_auto[j])]
            if flag2:
                sub2 = [tables[j] for j in flag2]
                res = automata_c.evaluate_level_batch(
                    ALPH, STATES, sub2, 4, CAP, CLASSCAP, threads=THREADS)
                for j, (order, classes, status) in zip(flag2, res):
                    per_auto[j].append(dict(n=4, order=order,
                                            classes=classes, status=status))
        for j in range(len(tables)):
            rows = sorted(per_auto[j], key=lambda r: r["n"])
            key = tuple((r["n"], r["order"], r["classes"], r["status"])
                        for r in rows)
            if key not in fp:
                fp[key] = [0, int(chunk[j]), rows]
            fp[key][0] += 1
        print("batch %d/%d elapsed %.1fs fingerprints %d"
              % (b + 1, batches, time.time() - t_start, len(fp)),
              flush=True)

    presentations = {}
    representatives = {}
    fingerprint_groups = []
    for key, (count, rep, rows) in sorted(
            fp.items(), key=lambda kv: (-kv[1][0], kv[0])):
        digest = hashlib.sha1(repr(key).encode()).hexdigest()[:10]
        name = PREFIX + "_" + digest
        presentations[name] = rows
        representatives[name] = dict(autoid=rep)
        fingerprint_groups.append(dict(name=name, automata=[rep],
                                       size=count, levels=rows))
    scored = []
    for name, rows in presentations.items():
        f = features(rows)
        scored.append((f["class_rate"] if f["class_rate"] is not None
                       else 1e9, name, f))
    scored.sort()
    candidates = [dict(name=n, **f) for _, n, f in scored
                  if f["label"] == "candidate"]
    near = [dict(name=n, **f) for _, n, f in scored
            if f["label"] == "heuristic_rate"][:30]
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source=PREFIX + "_deep", states=STATES,
                   alphabet=ALPH, sample_size=n_sample, seed=SEED,
                   threads=THREADS, tiers=[2, 3, 4], cap=CAP,
                   class_cap=CLASSCAP, screen_rate=SCREEN,
                   elapsed=time.time() - t_start, total_automata=TOTAL,
                   covered_automata=n_sample,
                   unique_fingerprints=len(presentations),
                   presentations=presentations,
                   representatives=representatives,
                   fingerprint_groups=fingerprint_groups,
                   candidates=candidates, near_misses=near)
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s: %d automata, %d fingerprints, %d candidates, %.0f s"
          % (OUT, n_sample, len(presentations), len(candidates),
             time.time() - t_start), flush=True)
    for c in candidates[:12]:
        print("  candidate %-20s cr=%s or=%s"
              % (c["name"], c["class_rate"], c["order_rate"]), flush=True)


if __name__ == "__main__":
    main()
