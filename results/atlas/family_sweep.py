#!/usr/bin/env python3
"""Full-burn hour sweep of the generalized Grigorchuk family.

Words over {1,2,3} of length 1 to 5 define periodic sequences and
hence generalized Grigorchuk groups.  Each word is one shard; a shard
computes levels 1 to 5 with a five-million class cap, appending one
TSV line per level.  The shards run in a pool of eight processes for
one hour, then the running shards are terminated and the completed
levels are collected.  The collector groups the presentations by their
level fingerprint, so the (001) = (002) and other family identifications
appear as one unique fingerprint with several names.

Usage: python3 -u family_sweep.py [seconds] [workers] [nmax]
"""

import itertools
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

import atlas_run as ar

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shards_family")
os.makedirs(OUT, exist_ok=True)

SECONDS = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 8
NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 5
CAP = 5000000
TIMEOUT = 900

WORDS = []
for k in range(1, 6):
    for w in itertools.product([1, 2, 3], repeat=k):
        WORDS.append(w)


def name_of(word):
    return "grig_" + "".join(str(x) for x in word)


def make_script(word):
    name = name_of(word)
    out_path = os.path.join(OUT, name + ".tsv")
    header = ('LoadPackage("fr");;\n'
              'LoadPackage("geometry_cohomology_gap");;\n' + ar.JOIN + "\n")
    setup = "G := GrigorchukGroups([%s]);;\n" % ",".join(str(x) for x in word)
    ar.CLASS_CAP = CAP
    loop = ("\nfor n in [1..%d] do\n" % NMAX
            + "  t0 := Runtime();;\n"
            + ar.level_body(name, out_path, True)
            + "od;\nQUIT;\n")
    path = os.path.join(HERE, "scripts", name + ".g")
    with open(path, "w") as fh:
        fh.write(header + setup + loop)
    return path


def main():
    t_start = time.time()
    deadline = t_start + SECONDS
    scripts = {w: make_script(w) for w in WORDS}
    for w in WORDS:
        tsv = os.path.join(OUT, name_of(w) + ".tsv")
        if os.path.exists(tsv):
            os.remove(tsv)
    queue = list(WORDS)
    running = {}
    status = {}
    mon = open(os.path.join(HERE, "monitor_family.log"), "a")
    mon.write("# family sweep start %s words %d\n"
              % (datetime.now(timezone.utc).isoformat(), len(queue)))
    mon.flush()

    def reap():
        for name in [n for n, (p, fh, _) in running.items()
                     if p.poll() is not None]:
            proc, fh, t0 = running.pop(name)
            fh.close()
            status[name] = "exit %d in %.0f s" % (proc.returncode,
                                                  time.time() - t0)

    while time.time() < deadline and (queue or running):
        while queue and len(running) < WORKERS and time.time() < deadline:
            word = queue.pop(0)
            name = name_of(word)
            log = os.path.join(OUT, name + ".log")
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", scripts[word]],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[name] = (proc, fh, time.time())
            status[name] = "running"
        reap()
        mon.write("%s load %.2f mem %.0f MB running %d queue %d done %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0],
                     free_mb(), len(running), len(queue),
                     len(WORDS) - len(queue) - len(running)))
        mon.flush()
        time.sleep(5)
    # deadline: terminate what is still running
    for name, (proc, fh, t0) in list(running.items()):
        proc.terminate()
        try:
            proc.wait(timeout=30)
        except Exception:
            proc.kill()
        fh.close()
        status[name] = "terminated at deadline after %.0f s" % (time.time() - t0)
        running.pop(name)
    mon.write("# stopped at %s elapsed %.0f s\n"
              % (datetime.now(timezone.utc).isoformat(), time.time() - t_start))
    mon.close()
    collect(status, time.time() - t_start)


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def collect(status, elapsed):
    records = {}
    fingerprints = {}
    for w in WORDS:
        name = name_of(w)
        path = os.path.join(OUT, name + ".tsv")
        rows = []
        if os.path.exists(path):
            for line in open(path):
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 10:
                    _, n, order, k, ab, d2, cen, spec, ms, st = parts[:10]
                    try:
                        rows.append(dict(n=int(n), order=int(order),
                                         classes=int(k), abelian=ab,
                                         derived2=int(d2), center=int(cen),
                                         spectrum=spec,
                                         seconds=float(ms) / 1000.0,
                                         status=st))
                    except ValueError:
                        pass
        records[name] = rows
        if rows:
            key = tuple((r["n"], r["order"], r["classes"], r["spectrum"])
                        for r in rows)
            fingerprints.setdefault(key, []).append(name)
    classes = sorted(fingerprints.items(), key=lambda kv: -len(kv[1]))
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   seconds=SECONDS, workers=WORKERS, nmax=NMAX, cap=CAP,
                   elapsed=elapsed, status=status,
                   presentations=records,
                   unique_fingerprints=len(fingerprints),
                   fingerprint_groups=[
                       dict(names=names,
                            levels=[dict(n=n, order=o, classes=k,
                                         spectrum=sp)
                                    for n, o, k, sp in key])
                       for key, names in classes])
    with open(os.path.join(HERE, "family_sweep.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote family_sweep.json: %d presentations, %d unique fingerprints"
          % (len(records), len(fingerprints)), flush=True)
    for key, names in classes[:8]:
        print("%d presentations share %s" % (len(names), names[:4]),
              flush=True)


if __name__ == "__main__":
    main()
