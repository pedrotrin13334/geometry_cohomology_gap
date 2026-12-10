#!/usr/bin/env python3
"""Fast exhaustive Mealy-automaton scan using the C core.

The GAP sweep of the 4-state binary universe costs about 107 seconds
per 2000 automata at level 4 alone.  The C core of the search
(automata_core.c) enumerates the level groups and counts conjugacy
classes with an orbit method and OpenMP, and reproduces the GAP level
data exactly.  On the same 2000 automata it takes about 2.5 seconds at
level 4 with two threads, a factor of about forty, and the gap grows
with the batch size.

This script screens a whole universe with the C core.  For every
automaton and level it records the order, the class number and a status
code.  The fingerprints are the level sequences of order and class
number.  The spectrum, abelianization and derived data are not computed
here; a GAP pass on the shortlist adds them.  The candidate rule is the
class-rate screen, with the metabelian orbit bound deferred to the GAP
pass.

Usage: python3 -u automata_scan_c.py [seconds] [threads] [nmax] [cap]
        [states] [alphabet] [batch] [class_cap] [screen_rate]

The screen evaluates levels 1 to 3 for every automaton and level 4 only
for the shortlist whose three-level class rate is at most screen_rate,
or whose step rate is decaying, or which is too short to decide.  The
default screen_rate is 0.8, which keeps the adding-machine and finite
classes and drops the clearly exponential branch types from the level-4
pass.
"""

import hashlib
import itertools
import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCH = os.path.join(os.path.dirname(HERE), "searches", "cloud_selection")
sys.path.insert(0, SEARCH)
import automata_c

OUT = os.path.join(HERE, "shards_scan_c")
os.makedirs(OUT, exist_ok=True)

SECONDS = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
THREADS = int(sys.argv[2]) if len(sys.argv) > 2 else 8
NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 4
CAP = int(sys.argv[4]) if len(sys.argv) > 4 else 1000000
STATES = int(sys.argv[5]) if len(sys.argv) > 5 else 4
ALPH = int(sys.argv[6]) if len(sys.argv) > 6 else 2
BATCH = int(sys.argv[7]) if len(sys.argv) > 7 else 50000
CLASSCAP = int(sys.argv[8]) if len(sys.argv) > 8 else 1000000
SCREEN = float(sys.argv[9]) if len(sys.argv) > 9 else 0.8
SCREEN_LEVELS = int(sys.argv[10]) if len(sys.argv) > 10 else min(3, NMAX)

PERMS = list(itertools.permutations(range(ALPH)))
NPERM = len(PERMS)
CODES = NPERM * STATES ** ALPH
TOTAL = CODES ** STATES

PREFIX = {(4, 2): "a4b", (3, 2): "a3", (2, 3): "a2t",
          (3, 3): "a3t"}.get((STATES, ALPH),
                             "a%dt%d" % (STATES, ALPH))
JSON_NAME = {"a4b": "automata4b_sweep.json",
             "a3": "automata3_sweep.json"}.get(
    PREFIX, "automata_%d_%d_sweep.json" % (STATES, ALPH))


def decode(idx):
    """0-based transition and output tables for the C core."""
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


def features(rows):
    ok = sorted((r for r in rows if r["status"] == 0),
                key=lambda r: r["n"])
    out = dict(label="insufficient", class_rate=None, order_rate=None,
               finite=False, orbit_ratio=None)
    if len(ok) < 2:
        return out
    ns = [r["n"] for r in ok]
    orders = [r["order"] for r in ok]
    ks = [r["classes"] for r in ok]
    lk = [math.log(k) if k > 0 else 0.0 for k in ks]
    lo = [math.log(o) if o > 0 else 0.0 for o in orders]

    def slope(xs, ys):
        if len(xs) < 2:
            return None
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = sum((x - mx) ** 2 for x in xs)
        return num / den if den else None

    w = min(4, len(ok))
    first = len(ok) - w
    order_rate = slope(ns[first:], lo[first:])
    class_rate = slope(ns[first:], lk[first:])
    prev = None
    if first >= 2:
        prev = slope(ns[:first + 1], lk[:first + 1])
    finite = (orders[-1] == orders[-2] and ks[-1] == ks[-2])
    excluded = None
    if finite:
        excluded = "finite"
    elif class_rate is not None and class_rate > 0.02 \
            and (prev is None or class_rate >= 0.8 * prev):
        excluded = "heuristic_rate"
    out.update(label=excluded or "candidate", class_rate=class_rate,
               order_rate=order_rate, finite=finite)
    return out


def batch_path(bid):
    return os.path.join(OUT, PREFIX + "_c_batch_%05d.tsv" % bid)


def cycle_string(perm):
    seen = set()
    cycles = []
    for i in range(1, len(perm) + 1):
        if i in seen:
            continue
        cyc = []
        x = i
        while x not in seen:
            seen.add(x)
            cyc.append(x)
            x = perm[x - 1]
        if len(cyc) > 1:
            cycles.append("(" + ",".join(str(v) for v in cyc) + ")")
    return "".join(cycles) if cycles else "()"


def gap_rep(autoid):
    """The representative tables in the GAP MealyElement format."""
    trans, out = decode(autoid)
    tr = [[v + 1 for v in row] for row in trans]
    ou = [cycle_string([v + 1 for v in img]) for img in out]
    return dict(autoid=autoid, trans=tr, outs=ou)


def run(start, deadline):
    total_batches = (TOTAL + BATCH - 1) // BATCH
    mon = open(os.path.join(HERE, "monitor_scan_c_%s.log" % PREFIX), "a")
    mon.write("# scan_c %s start %s total %d batches %d threads %d"
              " screen %.2f\n"
              % (PREFIX, datetime.now(timezone.utc).isoformat(), TOTAL,
                 total_batches, THREADS, SCREEN))
    mon.flush()
    start_time = time.time()
    done = 0
    flagged_total = 0
    level4_total = 0
    for bid in range(total_batches):
        if time.time() > deadline:
            break
        lo_idx = bid * BATCH
        hi_idx = min(lo_idx + BATCH, TOTAL)
        tables = []
        for idx in range(lo_idx, hi_idx):
            trans, out = decode(idx)
            tables.append((trans, out))
        count = len(tables)
        rows = []
        levels = {}
        per_auto = [[] for _ in range(count)]
        top_level = min(SCREEN_LEVELS, NMAX)
        for n in range(1, top_level + 1):
            t0 = time.time()
            res = automata_c.evaluate_level_batch(
                ALPH, STATES, tables, n, CAP, CLASSCAP, threads=THREADS)
            levels[n] = (time.time() - t0, len(res))
            for j, (order, classes, status) in enumerate(res):
                rows.append((lo_idx + j, n, order, classes, status))
                per_auto[j].append((n, order, classes, status))
        next_time = 0.0
        next_count = 0
        next_level = top_level + 1
        if next_level <= NMAX:
            flagged = []
            for j in range(count):
                ok = sorted((r for r in per_auto[j] if r[3] == 0),
                            key=lambda r: r[0])
                if len(ok) < 2:
                    flagged.append(j)
                    continue
                ns = [r[0] for r in ok]
                ks = [r[2] for r in ok]
                lk = [math.log(k) if k > 0 else 0.0 for k in ks]
                finite = (ok[-1][1] == ok[-2][1]
                          and ok[-1][2] == ok[-2][2])
                if finite:
                    continue
                cr = 0.0
                mx = sum(ns) / len(ns)
                my = sum(lk) / len(lk)
                den = sum((x - mx) ** 2 for x in ns)
                if den:
                    cr = sum((x - mx) * (y - my)
                             for x, y in zip(ns, lk)) / den
                steps = [lk[i] - lk[i - 1]
                         for i in range(1, len(lk))]
                decaying = (len(steps) >= 2
                            and steps[-1] < steps[-2] - 0.05)
                if cr <= SCREEN or decaying:
                    flagged.append(j)
            flagged_total += len(flagged)
            if flagged:
                sub = [tables[j] for j in flagged]
                t0 = time.time()
                res = automata_c.evaluate_level_batch(
                    ALPH, STATES, sub, next_level, CAP, CLASSCAP,
                    threads=THREADS)
                next_time = time.time() - t0
                next_count = len(flagged)
                level4_total += next_count
                for j, (order, classes, status) in zip(flagged, res):
                    rows.append((lo_idx + j, next_level, order, classes,
                                 status))
        with open(batch_path(bid), "w") as fh:
            for r in rows:
                fh.write("%d\t%d\t%d\t%d\t%d\n" % r)
        done += 1
        timings = " ".join("L%d=%.1fs" % (n, levels[n][0])
                           for n in range(1, top_level + 1))
        mon.write("%s batch %d/%d automata %d..%d %s"
                  " flagged %d L%d=%.1fs\n"
                  % (datetime.now(timezone.utc).isoformat(), bid + 1,
                     total_batches, lo_idx, hi_idx, timings,
                     next_count, next_level, next_time))
        mon.flush()
        print("batch %d/%d %s flagged %d L%d=%.1fs"
              % (bid + 1, total_batches, timings, next_count,
                 next_level, next_time),
              flush=True)
    mon.write("# scan_c done %.0f s, %d batches, flagged %d,"
              " level%d %d\n"
              % (time.time() - start_time, done, flagged_total,
                 next_level, level4_total))
    mon.close()
    return done, flagged_total, level4_total


def collect(elapsed, done, flagged_total=0, level4_total=0):
    rows_by_id = {}
    for bid in range(done):
        path = batch_path(bid)
        if not os.path.exists(path):
            continue
        for line in open(path):
            p = line.rstrip().split("\t")
            if len(p) < 5:
                continue
            autoid, n, order, classes, status = (
                int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]))
            rows_by_id.setdefault(autoid, []).append(dict(
                n=n, order=order, classes=classes, status=status))
    groups = {}
    for autoid, rows in rows_by_id.items():
        rows.sort(key=lambda r: r["n"])
        key = tuple((r["n"], r["order"], r["classes"], r["status"])
                    for r in rows)
        groups.setdefault(key, []).append(autoid)
    presentations = {}
    representatives = {}
    fingerprint_groups = []
    for key, ids in sorted(groups.items(),
                           key=lambda kv: (-len(kv[1]), kv[0])):
        digest = hashlib.sha1(repr(key).encode()).hexdigest()[:10]
        name = PREFIX + "_" + digest
        rep = min(ids)
        rows = rows_by_id[rep]
        presentations[name] = [dict(r) for r in rows]
        representatives[name] = gap_rep(rep)
        fingerprint_groups.append(dict(name=name, automata=sorted(ids),
                                       size=len(ids),
                                       levels=[dict(r) for r in rows]))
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
                   source=PREFIX, states=STATES, alphabet=ALPH,
                   threads=THREADS, nmax=NMAX, cap=CAP,
                   class_cap=CLASSCAP, batch=BATCH, screen_rate=SCREEN,
                   screen_levels=SCREEN_LEVELS,
                   followup_level=(min(SCREEN_LEVELS, NMAX) + 1
                                   if min(SCREEN_LEVELS, NMAX) + 1 <= NMAX
                                   else None),
                   level4_flagged=flagged_total,
                   level4_evaluated=level4_total,
                   followup_flagged=flagged_total,
                   followup_evaluated=level4_total,
                   elapsed=elapsed, total_automata=TOTAL,
                   covered_automata=len(rows_by_id),
                   unique_fingerprints=len(presentations),
                   presentations=presentations,
                   representatives=representatives,
                   fingerprint_groups=fingerprint_groups,
                   candidates=candidates, near_misses=near)
    path = os.path.join(HERE, JSON_NAME)
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s: %d/%d automata, %d unique fingerprints,"
          " %d candidates" % (path, len(rows_by_id), TOTAL,
                             len(presentations), len(candidates)),
          flush=True)
    for c in candidates[:10]:
        print("  candidate %-16s rate=%s" % (c["name"],
                                             c["class_rate"]), flush=True)
    for c in near[:8]:
        print("  near %-21s rate=%.3f" % (c["name"], c["class_rate"]),
              flush=True)


def main():
    start_time = time.time()
    deadline = start_time + SECONDS
    done, flagged, level4 = run(start_time, deadline)
    collect(time.time() - start_time, done, flagged, level4)


if __name__ == "__main__":
    main()
