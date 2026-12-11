#!/usr/bin/env python3
"""Parallel A6-tower level-3 profile.

The profile of A6 wr A6 has 2744 classes.  The bottleneck is GAP's
generic conjugacy-class enumeration of each centralizer, and some
centralizers have tens of thousands of classes.  The 2744 class
computations are independent, so the representatives are serialized
once and then split over workers.  Each worker profiles its classes
and writes weighted histograms; the driver merges them, verifies that
every histogram sums to the centralizer order, and evaluates the exact
class number of B wr (A6 wr A6) for several bases.

The C core is not the right tool for this stage: it handles Mealy level
groups, not conjugacy classes of centralizers.  The parallelism is the
immediate optimisation, and the structural centralizer recursion is the
next algorithmic one.

Usage: python3 -u a6_tower_parallel.py [workers] [timeout_s]
"""

import json
import math
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "a6_parallel")
os.makedirs(WORK, exist_ok=True)

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 8
TIMEOUT = int(sys.argv[2]) if len(sys.argv) > 2 else 7200

CLASSES = os.path.join(WORK, "classes.tsv")
CLASSGEN = os.path.join(WORK, "classgen.g")
OUT = os.path.join(HERE, "a6_tower.json")
DEGREE = 36
TOP_ORDER = 360 ** 7

BASES = [
    ("A4", 12, 4),
    ("A5", 60, 5),
    ("PSL27", 168, 6),
    ("A6", 360, 7),
    ("A7", 2520, 9),
    ("A8", 20160, 14),
    ("M11", 7920, 10),
    ("M12", 95040, 15),
]


def read_joined(path):
    lines = []
    buf = ""
    for raw in open(path):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        lines.append(buf + line)
        buf = ""
    if buf:
        lines.append(buf)
    return lines


def classes_done():
    if not os.path.exists(CLASSES):
        return False
    for line in read_joined(CLASSES):
        if line.startswith("CLASSDONE"):
            return True
    return False


def classes_complete():
    if not classes_done():
        return False
    for line in read_joined(CLASSES):
        if line.startswith("CLASSDONE"):
            parts = line.split("\t")
            return int(parts[1]) == 2744
    return False


def make_classgen():
    text = """A6 := AlternatingGroup(6);;
G := WreathProduct(A6, A6);;
cls := ConjugacyClasses(G);;
for i in [1 .. Length(cls)] do
  g := Representative(cls[i]);;
  AppendTo("%s", "CLASS\\t", String(i), "\\t",
           JoinStringsWithSeparator(List(ListPerm(g, 36), String), ","),
           "\\n");;
od;;
AppendTo("%s", "CLASSDONE\\t", String(Length(cls)), "\\n");;
QUIT;
""" % (CLASSES, CLASSES)
    with open(CLASSGEN, "w") as fh:
        fh.write(text)
    return CLASSGEN


def parse_classes():
    reps = {}
    for line in read_joined(CLASSES):
        parts = line.split("\t")
        if parts[0] == "CLASS":
            reps[int(parts[1])] = [int(x) for x in parts[2].split(",")]
    return reps


def worker_script(w, indices, reps):
    path = os.path.join(WORK, "profile_%d.tsv" % w)
    idx = "[" + ",".join(str(i) for i in indices) + "]"
    body = "[" + ",".join(
        "[" + ",".join(str(x) for x in reps[i]) + "]" for i in indices) + "]"
    text = """A6 := AlternatingGroup(6);;
G := WreathProduct(A6, A6);;
idx := %s;;
reps := %s;;
t0 := Runtime();;
for j in [1 .. Length(idx)] do
  g := PermList(reps[j]);;
  C := Centralizer(G, g);;
  cyc := Cycles(g, [1 .. 36]);;
  cycSets := List(cyc, Set);;
  ncyc := Length(cyc);;
  hist := 0 * [1 .. ncyc];;
  for clc in ConjugacyClasses(C) do
    c := Representative(clc);;
    img := List(cycSets, x -> OnSets(x, c));;
    perm := List([1 .. ncyc], k -> Position(cycSets, img[k]));;
    n := Length(Cycles(PermList(perm), [1 .. ncyc]));;
    hist[n] := hist[n] + Size(clc);;
  od;;
  AppendTo("%s", "PROF\\t", String(idx[j]), "\\t", String(Size(C)), "\\t",
           String(ncyc), "\\t",
           JoinStringsWithSeparator(List(hist, String), ","), "\\t",
           String(Runtime() - t0), "\\n");;
od;;
AppendTo("%s", "PROFDONE\\t%s\\t", String(Length(idx)), "\\n");;
QUIT;
""" % (idx, body, path, path, w)
    script = os.path.join(WORK, "worker_%d.g" % w)
    with open(script, "w") as fh:
        fh.write(text)
    return script, path


def shard_done(path, expected):
    """True when the worker shard has its PROFDONE with the full count."""
    if not os.path.exists(path):
        return False
    for line in read_joined(path):
        if line.startswith("PROFDONE"):
            parts = line.split("\t")
            try:
                return int(parts[2]) == expected
            except (IndexError, ValueError):
                return False
    return False


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def wreath_class(cA, rows):
    total = 0
    for csize, hist in rows:
        s = 0
        for n, h in enumerate(hist, start=1):
            if h:
                s += h * cA ** n
        if s % csize:
            raise ArithmeticError("nonintegral Burnside sum")
        total += s // csize
    return total


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def main():
    start = time.time()
    runner = ["nice", "-n", "10", "timeout", "3600", "gap", "-q", "-b"]
    if not classes_complete():
        if os.path.exists(CLASSES):
            os.remove(CLASSES)
        script = make_classgen()
        print("enumerating the 2744 class representatives ...", flush=True)
        with open(os.path.join(WORK, "classgen.log"), "w") as log:
            subprocess.run(runner + [script], stdout=log,
                           stderr=subprocess.STDOUT, check=False)
        if not classes_complete():
            raise SystemExit("class representative enumeration failed")
    reps = parse_classes()
    print("classes", len(reps), flush=True)

    indices = list(range(1, len(reps) + 1))
    tasks = []
    cached = 0
    for w in range(WORKERS):
        own = [i for i in indices if (i - 1) % WORKERS == w]
        script, path = worker_script(w, own, reps)
        if shard_done(path, len(own)):
            cached += 1
            continue
        if os.path.exists(path):
            os.remove(path)
        tasks.append((w, script, path))
    print("cached worker shards %d/%d, running %d"
          % (cached, WORKERS, len(tasks)), flush=True)

    running = {}
    mon = open(os.path.join(WORK, "monitor_a6_parallel.log"), "a")
    mon.write("# a6 parallel start %s workers %d\n"
              % (datetime.now(timezone.utc).isoformat(), WORKERS))
    mon.flush()
    t_workers = time.time()
    queue = list(tasks)
    while queue or running:
        while queue and len(running) < WORKERS:
            w, script, path = queue.pop(0)
            log = os.path.join(WORK, "worker_%d.log" % w)
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", script],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[w] = (proc, fh, time.time())
        mon.write("%s load %.2f mem %.0f MB running %d queue %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0], free_mb(), len(running),
                     len(queue)))
        mon.flush()
        time.sleep(2)
        for w in [x for x, (p, _, _) in running.items()
                  if p.poll() is not None]:
            proc, fh, t0 = running.pop(w)
            fh.close()
    mon.write("# a6 parallel workers done %.0f s\n"
              % (time.time() - t_workers))
    mon.close()

    rows = []
    seen = set()
    bad = []
    for w in range(WORKERS):
        path = os.path.join(WORK, "profile_%d.tsv" % w)
        if not os.path.exists(path):
            bad.append(w)
            continue
        for line in read_joined(path):
            parts = line.split("\t")
            if parts[0] == "PROF":
                i = int(parts[1])
                csize = int(parts[2])
                hist = [int(x) for x in parts[4].split(",")] if parts[4] else []
                if sum(hist) != csize:
                    bad.append((w, i))
                rows.append((i, csize, hist))
                seen.add(i)
    coverage = len(seen)
    complete = coverage == len(reps) and not bad
    print("coverage %d/%d complete=%s bad=%s"
          % (coverage, len(reps), complete, bad[:5]), flush=True)

    results = []
    profile_file = os.path.join(WORK, "a6_profile.tsv")
    if complete:
        with open(profile_file, "w") as fh:
            for i, csize, hist in sorted(rows):
                fh.write("%d\t%d\t%s\n"
                         % (i, csize, ",".join(str(x) for x in hist)))
        prof = [(c, h) for (_, c, h) in rows]
        for bname, border, cA in BASES:
            k = wreath_class(cA, prof)
            order = border ** DEGREE * TOP_ORDER
            results.append(dict(
                base=bname, colors=cA, order=str(order), classes=str(k),
                log10_order=round(log_int(order) / math.log(10), 2),
                log10_classes=round(log_int(k) / math.log(10), 2),
                alpha=log_int(k) / log_int(order)))
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a6_tower", method="parallel weighted centralizer-class profile",
        workers=WORKERS, timeout=TIMEOUT,
        elapsed=time.time() - start, coverage=coverage,
        classes_total=len(reps), complete=complete, failures=bad[:20],
        profile_file=profile_file if complete else None,
        results=results)
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s" % OUT)
    for r in results:
        print("  %-5s order 1e%-7.2f classes 1e%-6.2f alpha=%.4f"
              % (r["base"], r["log10_order"], r["log10_classes"],
                 r["alpha"]))


if __name__ == "__main__":
    main()
