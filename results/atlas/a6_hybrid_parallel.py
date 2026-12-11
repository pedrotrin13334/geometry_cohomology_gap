#!/usr/bin/env python3
"""Parallel hybrid A6-tower profile.

Same 2,744 classes as a6_tower_parallel.py, but each class uses the
cheaper of two exact methods:

  IMG  enumerate the image H of the centralizer on the cycles of g and
       average c_A^(cycles of h) directly, when |H| <= THRESH;
  CLS  fall back to the conjugacy classes of the centralizer.

The 82 classes already computed by the class-based run are seeded from
a6_parallel/profile_<w>.tsv as CLS rows, so that work is reused.  A
rerun parses the existing shard indices and only computes the missing
classes.  The merged profile is a6_hybrid_profile.tsv.

Usage: python3 -u a6_hybrid_parallel.py [workers] [timeout_s]
"""

import json
import math
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "a6_hybrid")
os.makedirs(WORK, exist_ok=True)

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 8
TIMEOUT = int(sys.argv[2]) if len(sys.argv) > 2 else 7200
THRESH = 200000

CLASSES = os.path.join(HERE, "a6_parallel", "classes.tsv")
OUT = os.path.join(HERE, "a6_hybrid_tower.json")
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


def classes_complete():
    if not os.path.exists(CLASSES):
        return False
    for line in read_joined(CLASSES):
        if line.startswith("CLASSDONE"):
            return int(line.split("\t")[1]) == 2744
    return False


def parse_classes():
    reps = {}
    for line in read_joined(CLASSES):
        parts = line.split("\t")
        if parts[0] == "CLASS":
            reps[int(parts[1])] = [int(x) for x in parts[2].split(",")]
    return reps


def is_base(images):
    """True when sigma = id, i.e. every block maps to itself."""
    p = [x - 1 for x in images]
    for i in range(6):
        for j in range(6):
            if p[6 * i + j] // 6 != i:
                return False
    return True


def shard_path(w):
    return os.path.join(WORK, "hybrid_profile_%d.tsv" % w)


def seed_from_class_run(w):
    """Reuse the class-based partial shard as CLS rows."""
    path = shard_path(w)
    if os.path.exists(path):
        return
    old = os.path.join(HERE, "a6_parallel", "profile_%d.tsv" % w)
    if not os.path.exists(old):
        return
    seeded = []
    for line in read_joined(old):
        parts = line.split("\t")
        if parts[0] != "PROF" or len(parts) < 6:
            continue
        try:
            int(parts[1])
            int(parts[2])
            int(parts[3])
            int(parts[5])
        except ValueError:
            continue
        seeded.append("CLS\t" + "\t".join(parts[1:6]))
    if seeded:
        with open(path, "w") as fh:
            fh.write("\n".join(seeded) + "\n")
        print("seeded %d classes into %s" % (len(seeded), path), flush=True)


def existing_indices(w):
    path = shard_path(w)
    seen = set()
    if not os.path.exists(path):
        return seen
    for line in read_joined(path):
        parts = line.split("\t")
        if parts[0] in ("IMG", "CLS") and len(parts) >= 6:
            try:
                seen.add(int(parts[1]))
            except ValueError:
                pass
    return seen


def worker_script(w, indices, reps):
    path = shard_path(w)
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
  H := Action(C, cycSets, OnSets);;
  hsize := Size(H);;
  if hsize <= %d then
    hist := 0 * [1 .. ncyc];;
    for h in Elements(H) do
      n := Length(Cycles(h, [1 .. ncyc]));;
      hist[n] := hist[n] + 1;;
    od;;
    AppendTo("%s", "IMG\\t", String(idx[j]), "\\t", String(hsize), "\\t",
             String(ncyc), "\\t",
             JoinStringsWithSeparator(List(hist, String), ","), "\\t",
             String(Runtime() - t0), "\\n");;
  else
    hist := 0 * [1 .. ncyc];;
    for clc in ConjugacyClasses(C) do
      c := Representative(clc);;
      img := List(cycSets, x -> OnSets(x, c));;
      perm := List([1 .. ncyc], k -> Position(cycSets, img[k]));;
      n := Length(Cycles(PermList(perm), [1 .. ncyc]));;
      hist[n] := hist[n] + Size(clc);;
    od;;
    AppendTo("%s", "CLS\\t", String(idx[j]), "\\t", String(Size(C)),
             "\\t", String(ncyc), "\\t",
             JoinStringsWithSeparator(List(hist, String), ","), "\\t",
             String(Runtime() - t0), "\\n");;
  fi;
od;;
AppendTo("%s", "PROFDONE\\t%s\\t", String(Length(idx)), "\\n");;
QUIT;
""" % (idx, body, THRESH, path, path, path, w)
    script = os.path.join(WORK, "worker_%d.g" % w)
    with open(script, "w") as fh:
        fh.write(text)
    return script


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def wreath_class(cA, prof):
    total = 0
    for size, hist in prof:
        s = sum(h * cA ** n for n, h in enumerate(hist, start=1))
        if s % size:
            raise ArithmeticError("nonintegral Burnside sum")
        total += s // size
    return total


def main():
    start = time.time()
    if not classes_complete():
        raise SystemExit("class representatives missing")
    reps = parse_classes()
    print("classes", len(reps), flush=True)
    base = {i for i, images in reps.items() if is_base(images)}
    indices = [i for i in range(1, len(reps) + 1) if i not in base]
    print("base classes %d, nonbase %d" % (len(base), len(indices)),
          flush=True)

    tasks = []
    reused = 0
    for w in range(WORKERS):
        seed_from_class_run(w)
        own = [i for i in indices if (i - 1) % WORKERS == w]
        seen = existing_indices(w)
        missing = [i for i in own if i not in seen]
        reused += len(seen & set(own))
        if not missing:
            continue
        tasks.append((w, worker_script(w, missing, reps), missing))
    print("reused %d classes, running %d workers" % (reused, len(tasks)),
          flush=True)

    running = {}
    mon = open(os.path.join(WORK, "monitor_a6_hybrid.log"), "a")
    mon.write("# a6 hybrid start %s workers %d\n"
              % (datetime.now(timezone.utc).isoformat(), len(tasks)))
    mon.flush()
    t_workers = time.time()
    queue = list(tasks)
    while queue or running:
        while queue and len(running) < WORKERS:
            w, script, missing = queue.pop(0)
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
    mon.write("# a6 hybrid done %.0f s\n" % (time.time() - t_workers))
    mon.close()

    merged = {}
    bad = []
    for w in range(WORKERS):
        path = shard_path(w)
        if not os.path.exists(path):
            continue
        for line in read_joined(path):
            parts = line.split("\t")
            if parts[0] not in ("IMG", "CLS") or len(parts) < 6:
                continue
            try:
                i = int(parts[1])
                size = int(parts[2])
                hist = [int(x) for x in parts[4].split(",")] if parts[4] else []
            except ValueError:
                continue
            if sum(hist) != size:
                bad.append(i)
            merged[i] = (size, hist)
    nonbase_set = set(indices)
    covered = {i for i in merged if i in nonbase_set}
    coverage = len(covered)
    complete = covered == nonbase_set and not bad
    print("nonbase coverage %d/%d complete=%s bad=%s"
          % (coverage, len(nonbase_set), complete, bad[:5]), flush=True)

    profile_file = os.path.join(WORK, "a6_hybrid_profile.tsv")
    sums = []
    if complete:
        nonbase_rows = {i: merged[i] for i in covered}
        with open(profile_file, "w") as fh:
            for i in sorted(nonbase_rows):
                size, hist = nonbase_rows[i]
                fh.write("%d\t%d\t%s\n"
                         % (i, size, ",".join(str(x) for x in hist)))
        prof = list(nonbase_rows.values())
        for bname, border, cA in BASES:
            k = wreath_class(cA, prof)
            sums.append(dict(base=bname, colors=cA, sum=str(k)))
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a6_hybrid_tower", method="parallel hybrid image/class profile",
        workers=WORKERS, timeout=TIMEOUT, threshold=THRESH,
        elapsed=time.time() - start, coverage=coverage,
        nonbase_total=len(nonbase_set), base_classes=len(base),
        complete=complete, failures=bad[:20],
        profile_file=profile_file if complete else None,
        nonbase_sums=sums)
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s" % OUT)
    for r in sums:
        print("  %-5s nonbase sum 1e%.2f"
              % (r["base"], log_int(int(r["sum"])) / math.log(10)))


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


if __name__ == "__main__":
    main()
