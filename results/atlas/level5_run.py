#!/usr/bin/env python3
"""Targeted level-5 pass for the four Grigorchuk presentations.

The first-hour run stopped the class computation above one million
elements.  The level-5 orders are 4,194,304 for (012) and (01), and
2,097,152 for (001) and (002), so a five-million cap makes their class
numbers computable.  The paper's level-5 class counts are 619, 700 and
2708, which makes this pass a direct certificate at depth 5.

Each shard writes one TSV line to shards_level5/<name>.tsv.  The four
shards run in parallel, using four of the cores that the main run
leaves free.  The monitor log is monitor_level5.log.

Usage: python3 -u level5_run.py [cap] [workers]
"""

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

import atlas_run as ar

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shards_level5")
os.makedirs(OUT, exist_ok=True)

CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 5000000
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 4
NAMES = ["grig012", "grig01", "grig001", "grig002"]
EXPECT = {"grig012": 619, "grig01": 700, "grig001": 2708,
          "grig002": 2708}
TIMEOUT = 1800


def make_script(name):
    out_path = os.path.join(OUT, name + ".tsv")
    header = ('LoadPackage("fr");;\n'
              'LoadPackage("geometry_cohomology_gap");;\n' + ar.JOIN + "\n")
    body = ar.FR_SETUPS[name] + "\n"
    ar.CLASS_CAP = CAP
    loop = ("\nfor n in [5] do\n"
            "  t0 := Runtime();;\n"
            + ar.level_body(name, out_path, True)
            + "od;\nQUIT;\n")
    path = os.path.join(HERE, "scripts", name + "_level5.g")
    with open(path, "w") as fh:
        fh.write(header + body + loop)
    return path


def main():
    scripts = {name: make_script(name) for name in NAMES}
    for name in NAMES:
        tsv = os.path.join(OUT, name + ".tsv")
        if os.path.exists(tsv):
            os.remove(tsv)
    running = {}
    queue = list(NAMES)
    status = {}
    t_start = time.time()
    with open(os.path.join(HERE, "monitor_level5.log"), "a") as mon:
        mon.write("# level5 monitor start %s\n"
                  % datetime.now(timezone.utc).isoformat())
    while queue or running:
        while queue and len(running) < WORKERS:
            name = queue.pop(0)
            log = os.path.join(OUT, name + ".log")
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["timeout", str(TIMEOUT), "gap", "-q", "-b", scripts[name]],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[name] = (proc, fh, time.time())
            status[name] = "running"
            print("start %s" % name, flush=True)
        time.sleep(2)
        for name in [n for n, (p, fh, _) in running.items()
                     if p.poll() is not None]:
            proc, fh, t0 = running.pop(name)
            fh.close()
            status[name] = "exit %d in %.0f s" % (proc.returncode,
                                                  time.time() - t0)
            print("done %s: %s" % (name, status[name]), flush=True)
        with open(os.path.join(HERE, "monitor_level5.log"), "a") as mon:
            mon.write("%s load %.2f running %d\n"
                      % (datetime.now(timezone.utc).isoformat(),
                         os.getloadavg()[0], len(running)))
    results = {}
    for name in NAMES:
        path = os.path.join(OUT, name + ".tsv")
        rows = []
        if os.path.exists(path):
            for line in open(path):
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 10:
                    _, n, order, k, ab, d2, cen, spec, ms, st = parts[:10]
                    rows.append(dict(n=int(n), order=int(order),
                                     classes=int(k), abelian=ab,
                                     derived2=(int(d2) if d2 not in ("-", "") else None),
                                     center=(int(cen) if cen not in ("-", "") else None),
                                     spectrum=spec,
                                     seconds=float(ms) / 1000.0,
                                     status=st))
        results[name] = rows
    cert = {name: (rows[0]["classes"] if rows else None)
            for name, rows in results.items()}
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   cap=CAP, elapsed=time.time() - t_start,
                   status=status, results=results,
                   expected=EXPECT, certificate=cert)
    with open(os.path.join(HERE, "level5.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    print("certificate %s" % json.dumps(cert), flush=True)
    print("wrote level5.json", flush=True)


if __name__ == "__main__":
    main()
