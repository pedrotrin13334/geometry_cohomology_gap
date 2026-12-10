#!/usr/bin/env python3
"""Atlas v0: sharded invariant fingerprints of self-similar presentations.

For each presentation the driver launches a GAP shard that computes, at
levels 1 to NMAX and with an order cap, the order, class number,
abelianization, second derived subgroup, center and centralizer
spectrum.  Every level is appended to the shard TSV immediately, so a
timeout or crash loses only the current level.

The shards run in a pool of eight GAP processes, one per core.  A
monitor log records the load average and available memory every ten
seconds.  The collector builds atlas_v0.json, the summary table and the
certificate checks (the level-4 class counts 61, 73, 73 and the
(001)=(002) identity).

Usage: python3 -u atlas_run.py [nmax] [class_cap] [workers]
"""

import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
SHARDS = os.path.join(HERE, "shards")
SCRIPTS = os.path.join(HERE, "scripts")
os.makedirs(SHARDS, exist_ok=True)
os.makedirs(SCRIPTS, exist_ok=True)

def arg_int(index, default):
    try:
        return int(sys.argv[index])
    except (IndexError, ValueError):
        return default


NMAX = arg_int(1, 6)
CLASS_CAP = arg_int(2, 1000000)
WORKERS = arg_int(3, 8)
SHARD_TIMEOUT = 900

JOIN = ('JoinL := function(l, sep) local s, i; s := "";; '
        'for i in [1..Length(l)] do if i > 1 then '
        's := Concatenation(s, sep); fi; '
        's := Concatenation(s, l[i]); od; return s; end;;')

FR_SETUPS = {
    "grig012": "G := GrigorchukGroups([1,2,3]);;",
    "grig0": "G := GrigorchukGroups([1]);;",
    "grig01": "G := GrigorchukGroups([1,2]);;",
    "grig001": "G := GrigorchukGroups([1,1,2]);;",
    "grig002": "G := GrigorchukGroups([1,1,3]);;",
    "basilica": "G := BasilicaGroup;;",
    "hanoi3": "G := HanoiGroup(3);;",
    "gs3": "G := GuptaSidkiGroups(3);;",
    "fg": "G := FabrykowskiGuptaGroups(3);;",
}

CHAMPIONS = {
    "champ_m3": ("champion_m3.json",),
    "champ_m4": ("champion_m4.json",),
}


def gap_join_list(values):
    return "[" + ",".join(str(v) for v in values) + "]"


def champion_setup(fname):
    path = os.path.join(os.path.dirname(HERE), "searches", "cloud_selection",
                        fname)
    with open(path) as fh:
        d = json.load(fh)
    trans = [[y + 1 for y in row] for row in d["trans"]]
    outs = ["(1,2)" if s else "()" for s in d["out_swap"]]
    tr = "[" + ",".join("[" + ",".join(str(y) for y in row) + "]"
                        for row in trans) + "]"
    ou = "[" + ",".join(outs) + "]"
    return ("trans := %s;; outs := %s;;\n"
            "g1 := MealyElement(trans, outs, 1);;\n"
            "g2 := MealyElement(trans, outs, 2);;\n" % (tr, ou))


def level_body(name, out_path, fr_mode):
    if fr_mode:
        build = "  P := SelfSimilarLevelQuotient(G, n);;\n"
    else:
        build = ("  GG := Group(ActivityPerm(g1, n), ActivityPerm(g2, n));;\n"
                 "  P := Image(IsomorphismPcGroup(GG));;\n")
    return build + """  ord := Size(P);;
  if ord <= %d then
    k := Length(ConjugacyClasses(P));;
    ab := AbelianInvariants(P);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
    cen := Size(Center(P));;
    spec := CentralizerSpectrum(P).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":", String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    t := Runtime() - t0;;
    line := Concatenation("%s", "\\t", String(n), "\\t", String(ord), "\\t", String(k), "\\t", abstr, "\\t", String(d2), "\\t", String(cen), "\\t", specstr, "\\t", String(t), "\\tOK\\n");;
    outstream := OutputTextFile("%s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    t := Runtime() - t0;;
    line := Concatenation("%s", "\\t", String(n), "\\t", String(ord), "\\t0\\t-\\t-\\t-\\t-\\t", String(t), "\\tORDERCAP\\n");;
    outstream := OutputTextFile("%s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  fi;
""" % (CLASS_CAP, name, out_path, name, out_path)


MAX_LEVEL = {"fg": 4, "hanoi3": 4}


def make_script(name):
    out_path = os.path.join(SHARDS, name + ".tsv")
    header = ('LoadPackage("fr");;\n'
              'LoadPackage("geometry_cohomology_gap");;\n' + JOIN + "\n")
    if name in FR_SETUPS:
        body = FR_SETUPS[name] + "\n"
        fr_mode = True
    else:
        body = champion_setup(*CHAMPIONS[name])
        fr_mode = False
    ml = MAX_LEVEL.get(name, NMAX)
    loop = ("\nfor n in [1..%d] do\n" % ml
            + "  t0 := Runtime();;\n"
            + level_body(name, out_path, fr_mode)
            + "od;\nQUIT;\n")
    path = os.path.join(SCRIPTS, name + ".g")
    with open(path, "w") as fh:
        fh.write(header + body + loop)
    return path


def monitor(stop, running):
    path = os.path.join(HERE, "monitor.log")
    with open(path, "a") as fh:
        fh.write("# monitor start %s\n" % datetime.now(timezone.utc).isoformat())
        while not stop.is_set():
            try:
                load = os.getloadavg()[0]
                with open("/proc/meminfo") as mi:
                    mem = {line.split(":")[0]: line.split()[1]
                           for line in mi}
                avail = int(mem.get("MemAvailable", "0")) / 1024.0
                with running_lock:
                    nrun = len(running)
                fh.write("%s load %.2f mem_avail %.0f MB running %d\n"
                         % (datetime.now(timezone.utc).isoformat(),
                            load, avail, nrun))
                fh.flush()
            except Exception as exc:
                fh.write("monitor error %s\n" % exc)
            time.sleep(10)


def main():
    import threading
    global running_lock
    running_lock = threading.Lock()
    names = list(FR_SETUPS) + list(CHAMPIONS)
    scripts = {name: make_script(name) for name in names}
    for name in names:
        tsv = os.path.join(SHARDS, name + ".tsv")
        if os.path.exists(tsv):
            os.remove(tsv)
    status = {}
    queue = list(names)
    running = {}
    stop = threading.Event()
    mon = threading.Thread(target=monitor, args=(stop, running), daemon=True)
    mon.start()
    t_start = time.time()
    while queue or running:
        while queue and len(running) < WORKERS:
            name = queue.pop(0)
            log = os.path.join(SHARDS, name + ".log")
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(SHARD_TIMEOUT), "gap",
                 "-q", "-b", scripts[name]],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            with running_lock:
                running[name] = (proc, fh, time.time())
            status[name] = "running"
            print("start %s" % name, flush=True)
        time.sleep(2)
        with running_lock:
            done = [n for n, (p, fh, _) in running.items()
                    if p.poll() is not None]
        for name in done:
            with running_lock:
                proc, fh, t0 = running.pop(name)
            fh.close()
            status[name] = ("exit %d in %.0f s"
                            % (proc.returncode, time.time() - t0))
            print("done %s: %s" % (name, status[name]), flush=True)
    stop.set()
    mon.join(timeout=5)
    with open(os.path.join(HERE, "status.json"), "w") as fh:
        json.dump(dict(start=datetime.now(timezone.utc).isoformat(),
                       elapsed=time.time() - t_start, shards=status),
                  fh, indent=1)
    print("elapsed %.0f s" % (time.time() - t_start), flush=True)
    collect()


def collect():
    records = {}
    for name in list(FR_SETUPS) + list(CHAMPIONS):
        path = os.path.join(SHARDS, name + ".tsv")
        levels = []
        if os.path.exists(path):
            for line in open(path):
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 10:
                    continue
                _, n, order, k, ab, d2, cen, spec, secs, st = parts[:10]
                levels.append(dict(n=int(n), order=int(order),
                                   classes=int(k), abelian=ab,
                                   derived2=(int(d2) if d2 not in ("-", "") else None),
                                   center=(int(cen) if cen not in ("-", "") else None),
                                   spectrum=spec,
                                   seconds=float(secs) / 1000.0, status=st))
        records[name] = levels
    cert = {}
    by = {name: {r["n"]: r for r in rows}
          for name, rows in records.items()}
    if "grig012" in by and 4 in by["grig012"]:
        cert["grig012_level4_classes"] = by["grig012"][4]["classes"]
    if "grig01" in by and 4 in by["grig01"]:
        cert["grig01_level4_classes"] = by["grig01"][4]["classes"]
    for nm in ("grig001", "grig002"):
        if nm in by and 4 in by[nm]:
            cert[nm + "_level4_classes"] = by[nm][4]["classes"]
    same = True
    if "grig001" in by and "grig002" in by:
        for n in sorted(set(by["grig001"]) & set(by["grig002"])):
            a, b = by["grig001"][n], by["grig002"][n]
            for key in ("order", "classes", "spectrum", "derived2", "center"):
                if a[key] != b[key]:
                    same = False
    cert["grig001_equals_grig002"] = same
    cert["paper_expectation"] = {"grig012": 61, "grig01": 73,
                                 "grig001": 73, "grig002": 73}
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   nmax=NMAX, class_cap=CLASS_CAP,
                   presentations=records, certificates=cert)
    with open(os.path.join(HERE, "atlas_v0.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(os.path.join(HERE, "atlas_summary.tsv"), "w") as fh:
        fh.write("presentation\tlevel\torder\tclasses\tab\tder2\tcenter\t"
                 "spectrum\tstatus\n")
        for name in list(FR_SETUPS) + list(CHAMPIONS):
            for r in records[name]:
                fh.write("%s\t%d\t%d\t%d\t%s\t%s\t%s\t%s\t%s\n"
                         % (name, r["n"], r["order"], r["classes"],
                            r["abelian"], r["derived2"], r["center"],
                            r["spectrum"], r["status"]))
    print("certificates %s" % json.dumps(cert), flush=True)
    print("wrote atlas_v0.json and atlas_summary.tsv", flush=True)


if __name__ == "__main__":
    main()
