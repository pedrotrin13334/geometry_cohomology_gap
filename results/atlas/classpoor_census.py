#!/usr/bin/env python3
"""Class-poor finite groups: the seed census for the phase-two towers.

Phase two targets towers whose level quotients have k_n = |G_n|^{o(1)}.
The first ingredient is a library of finite groups with a small class
number relative to their order.  This script scans the SmallGroups
library up to the chosen order, computes the class number, the
abelianization, the second derived order, the center and the
centralizer spectrum of every group, and reports the class exponent

    alpha = log k(G) / log |G|

per group and the record holders per order.

The output is classpoor_census.json (all rows plus the records) and
classpoor_census.tsv (the flat table).  The tower constructor takes the
seeds from this census.

Usage: python3 -u classpoor_census.py [seconds] [workers] [max_order]
"""

import json
import math
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

import atlas_run as ar

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shards_census")
SCRIPTS = os.path.join(HERE, "scripts_census")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SCRIPTS, exist_ok=True)

SECONDS = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 8
MAX_ORDER = int(sys.argv[3]) if len(sys.argv) > 3 else 255
TIMEOUT = 1800

BODY = """cnt := NrSmallGroups(%(order)d);;
for i in [1..cnt] do
  G := SmallGroup(%(order)d, i);;
  t0 := Runtime();;
  k := Length(ConjugacyClasses(G));;
  ab := AbelianInvariants(G);;
  d2 := Size(DerivedSubgroup(DerivedSubgroup(G)));;
  cen := Size(Center(G));;
  spec := CentralizerSpectrum(G).spectrum;;
  specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
    String(x[2]))), ";");;
  abstr := JoinL(List(ab, String), ",");;
  t := Runtime() - t0;;
  line := Concatenation(String(%(order)d), "\\t", String(i), "\\t",
    String(Size(G)), "\\t", String(k), "\\t", abstr, "\\t",
    String(d2), "\\t", String(cen), "\\t", specstr, "\\t",
    String(t), "\\tOK\\n");;
  outstream := OutputTextFile("%(path)s", true);;
  WriteAll(outstream, line);;
  CloseStream(outstream);;
od;
QUIT;
"""


def make_script(order):
    path = os.path.join(OUT, "order_%03d.tsv" % order)
    script = os.path.join(SCRIPTS, "order_%03d.g" % order)
    text = ("LoadPackage(\"fr\");;\n"
            "LoadPackage(\"geometry_cohomology_gap\");;\n"
            + ar.JOIN + "\n"
            + BODY % dict(order=order, path=path))
    with open(script, "w") as fh:
        fh.write(text)
    return script


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def collect(elapsed, results):
    rows = []
    for order in range(2, MAX_ORDER + 1):
        path = os.path.join(OUT, "order_%03d.tsv" % order)
        if not os.path.exists(path):
            continue
        for line in open(path):
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 9:
                continue
            try:
                order_ = int(parts[0])
                gid = int(parts[1])
                size = int(parts[2])
                k = int(parts[3])
                ab = parts[4]
                d2 = int(parts[5]) if parts[5] not in ("-", "") else None
                cen = int(parts[6]) if parts[6] not in ("-", "") else None
                spec = parts[7]
                ms = float(parts[8])
            except ValueError:
                continue
            if k > 0 and size > 1:
                alpha = math.log(k) / math.log(size)
            else:
                alpha = 0.0
            rows.append(dict(order=order_, id=gid, size=size, classes=k,
                             abelian=ab, derived2=d2, center=cen,
                             spectrum=spec, seconds=ms / 1000.0,
                             alpha=alpha))
    by_order = {}
    for r in rows:
        cur = by_order.get(r["order"])
        if cur is None or r["alpha"] < cur["alpha"]:
            by_order[r["order"]] = r
    record = sorted(rows, key=lambda r: (r["alpha"], r["order"]))[:120]
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source="classpoor_census",
                   max_order=MAX_ORDER, elapsed=elapsed,
                   workers=WORKERS, total_groups=len(rows),
                   min_by_order={str(o): by_order[o] for o in
                                 sorted(by_order)},
                   record_holders=record,
                   failures=results,
                   rows=rows)
    with open(os.path.join(HERE, "classpoor_census.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(os.path.join(HERE, "classpoor_census.tsv"), "w") as fh:
        fh.write("order\tid\tsize\tclasses\talpha\tabelian\tderived2\t"
                 "center\tspectrum\n")
        for r in sorted(rows, key=lambda r: (r["order"], r["id"])):
            fh.write("%d\t%d\t%d\t%d\t%.6f\t%s\t%s\t%s\t%s\n"
                     % (r["order"], r["id"], r["size"], r["classes"],
                        r["alpha"], r["abelian"], r["derived2"],
                        r["center"], r["spectrum"]))
    print("wrote classpoor_census.json: %d groups up to order %d"
          % (len(rows), MAX_ORDER), flush=True)
    print("lowest class exponents:", flush=True)
    for r in record[:15]:
        print("  order %3d id %4d size %3d classes %3d alpha %.3f"
              % (r["order"], r["id"], r["size"], r["classes"],
                 r["alpha"]), flush=True)


def main():
    start = time.time()
    deadline = start + SECONDS
    orders = list(range(2, MAX_ORDER + 1))
    scripts = {o: make_script(o) for o in orders}
    for o in orders:
        path = os.path.join(OUT, "order_%03d.tsv" % o)
        if os.path.exists(path):
            os.remove(path)
    queue = list(orders)
    running = {}
    results = {}
    mon = open(os.path.join(HERE, "monitor_census.log"), "a")
    mon.write("# census start %s orders 2..%d\n"
              % (datetime.now(timezone.utc).isoformat(), MAX_ORDER))
    mon.flush()
    while time.time() < deadline and (queue or running):
        while queue and len(running) < WORKERS and time.time() < deadline:
            order = queue.pop(0)
            log = os.path.join(OUT, "order_%03d.log" % order)
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", scripts[order]],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[order] = (proc, fh, time.time())
            results[order] = "running"
        mon.write("%s load %.2f mem %.0f MB running %d queue %d done %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0], free_mb(), len(running),
                     len(queue), len(results) - len(running)))
        mon.flush()
        time.sleep(2)
        for order in [o for o, (p, _, _) in running.items()
                      if p.poll() is not None]:
            proc, fh, t0 = running.pop(order)
            fh.close()
            results[order] = "exit %d in %.0f s" % (
                proc.returncode, time.time() - t0)
    for order, (proc, fh, t0) in list(running.items()):
        proc.terminate()
        try:
            proc.wait(timeout=30)
        except Exception:
            proc.kill()
        fh.close()
        results[order] = "terminated at deadline"
        running.pop(order)
    mon.write("# census done %.0f s\n" % (time.time() - start))
    mon.close()
    collect(time.time() - start, results)


if __name__ == "__main__":
    main()
