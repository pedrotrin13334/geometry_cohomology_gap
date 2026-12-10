#!/usr/bin/env python3
"""Orbital and Gibbs barcode site payloads for the atlas.

For every presentation collected by the atlas, build the level action at
each collected level and compute two things on the level points:

  orbital  the orbital rank of the action and the colored Betti data
           of the level Schreier graph (group-level invariant)
  gibbs    the lower-star Gibbs barcode of the Fisher-weighted colored
           Schreier graph (presentation-level invariant, because it
           depends on the generator set)

One TSV is written per presentation under shards_sites/, level by level,
so a crash loses only the current level.  The collector merges the
shards into sites_v0.tsv or sites_family.tsv and a summary JSON.

Sources:
  v0      the eleven presentations of atlas_v0.json (FR groups and the
          two champion automata)
  family  the 363 generalized Grigorchuk words of family_sweep.json

Usage: python3 -u site_pass.py v0|family [workers]
"""

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

import atlas_run as ar

HERE = os.path.dirname(os.path.abspath(__file__))
SHARDS = os.path.join(HERE, "shards_sites")
os.makedirs(SHARDS, exist_ok=True)
os.makedirs(os.path.join(HERE, "scripts"), exist_ok=True)

SOURCE = sys.argv[1] if len(sys.argv) > 1 else "v0"
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 8
TIMEOUT = 300
HEADER = ("name\tn\tdegree\torank\tob1\toverts\toedges\tocolored\t"
          "ocomponents\tgverts\tgedges\tgnbars\tbirths\tgtotal\tgentropy\t"
          "ms\tstatus")

DEGREE = {
    "grig012": 2, "grig0": 2, "grig01": 2, "grig001": 2, "grig002": 2,
    "basilica": 2, "hanoi3": 3, "gs3": 3, "fg": 3,
    "champ_m3": 2, "champ_m4": 2,
}

BODY = """  t0 := Runtime();;
  deg := %(degree)d^n;;
  if deg = 0 or deg > 1024 or Length(gens) = 0 then
    line := Concatenation("%(name)s", "\\t", String(n), "\\t", String(deg),
      "\\t0\\t0\\t0\\t0\\t0\\t0\\t0\\t0\\t0\\t\\t0\\t0\\t",
      String(Runtime() - t0), "\\tNOGENS\\n");;
  else
    pts := [1..deg];;
    rank := OrbitalRank(P, pts);;
    cb := ColoredBettiNumbers(P, pts, gens);;
    theta := List(gens, i -> 1.0 / Length(gens));;
    b := GibbsBarcodeC(P, pts, gens, theta);;
    births := JoinL(List(b.births, x -> String(x)), ",");;
    line := Concatenation("%(name)s", "\\t", String(n), "\\t", String(deg),
      "\\t", String(rank), "\\t", String(cb.b1), "\\t",
      String(cb.vertexCount), "\\t", String(cb.edgeCount), "\\t",
      String(cb.coloredEdgeCount), "\\t", String(cb.components), "\\t",
      String(b.vertexCount), "\\t", String(b.coloredEdgeCount), "\\t",
      String(Length(b.births)), "\\t", births, "\\t",
      String(b.totalPersistence), "\\t", String(b.entropy), "\\t",
      String(Runtime() - t0), "\\tOK\\n");;
  fi;
  outstream := OutputTextFile("%(path)s", true);;
  WriteAll(outstream, line);;
  CloseStream(outstream);;
"""


def source_records():
    if SOURCE == "v0":
        path = os.path.join(HERE, "atlas_v0.json")
        with open(path) as fh:
            payload = json.load(fh)
        records = payload["presentations"]
        names = list(ar.FR_SETUPS) + list(ar.CHAMPIONS)
        return names, records
    if SOURCE == "automata3":
        path = os.path.join(HERE, "automata3_sweep.json")
        with open(path) as fh:
            payload = json.load(fh)
        records = payload["presentations"]
        return sorted(records), records
    if SOURCE == "automata2t":
        path = os.path.join(HERE, "automata2t_sweep.json")
        with open(path) as fh:
            payload = json.load(fh)
        records = payload["presentations"]
        return sorted(records), records
    if SOURCE == "towers":
        path = os.path.join(HERE, "classpoor_towers.json")
        with open(path) as fh:
            payload = json.load(fh)
        records = payload["presentations"]
        return sorted(records), records
    path = os.path.join(HERE, "family_sweep.json")
    with open(path) as fh:
        payload = json.load(fh)
    records = payload["presentations"]
    return sorted(records), records


def setup_for(name):
    """Return (gap setup text, mode, degree)."""
    if name in ar.FR_SETUPS:
        return ar.FR_SETUPS[name] + "\n", "fr", DEGREE[name]
    if name in ar.CHAMPIONS:
        return ar.champion_setup(*ar.CHAMPIONS[name]) + "\n", "mealy", 2
    if name.startswith("grig_"):
        digits = name[len("grig_"):]
        setup = "G := GrigorchukGroups([%s]);;\n" % ",".join(digits)
        return setup, "fr", 2
    if name.startswith("a3_"):
        path = os.path.join(HERE, "automata3_sweep.json")
        with open(path) as fh:
            payload = json.load(fh)
        rep = payload["representatives"][name]
        trans = rep["trans"]
        outs = rep["outs"]
        tr = "[" + ",".join(
            "[" + ",".join(str(v) for v in row) + "]" for row in trans) + "];;\n"
        ou = "[" + ",".join(outs) + "];;\n"
        setup = ("trans := " + tr + "outs := " + ou
                 + "g1 := MealyElement(trans, outs, 1);;\n"
                 + "g2 := MealyElement(trans, outs, 2);;\n"
                 + "g3 := MealyElement(trans, outs, 3);;\n")
        return setup, "mealy3", 2
    if name.startswith("a2t_"):
        path = os.path.join(HERE, "automata2t_sweep.json")
        with open(path) as fh:
            payload = json.load(fh)
        rep = payload["representatives"][name]
        trans = rep["trans"]
        outs = rep["outs"]
        tr = "[" + ",".join(
            "[" + ",".join(str(v) for v in row) + "]" for row in trans) + "];;\n"
        ou = "[" + ",".join(outs) + "];;\n"
        setup = ("trans := " + tr + "outs := " + ou
                 + "g1 := MealyElement(trans, outs, 1);;\n"
                 + "g2 := MealyElement(trans, outs, 2);;\n")
        return setup, "mealy", 3
    if name.startswith("tw_"):
        parts = name.split("_")
        d = int(parts[1])
        i = int(parts[2])
        return ("A := TransitiveGroup(%d, %d);;\n" % (d, i),
                "tower", d)
    raise KeyError("unknown presentation %s" % name)


def max_ok_level(rows):
    return max((r["n"] for r in rows if r.get("status") == "OK"),
               default=0)


def make_script(name, max_level):
    setup, mode, degree = setup_for(name)
    pre = ""
    post = ""
    if mode == "tower":
        action = ("  P := G;;\n"
                  "  gens := GeneratorsOfGroup(P);;\n")
        pre = "G := A;;\n"
        post = ("  if n < %d then G := WreathProduct(A, G);; fi;\n"
                % max_level)
    elif mode == "fr":
        action = ("  P := PermGroup(G, n);;\n"
                  "  gens := GeneratorsOfGroup(P);;\n")
    elif mode == "mealy3":
        action = ("  G1 := ActivityPerm(g1, n);;\n"
                  "  G2 := ActivityPerm(g2, n);;\n"
                  "  G3 := ActivityPerm(g3, n);;\n"
                  "  P := Group(G1, G2, G3);;\n"
                  "  gens := [G1, G2, G3];;\n")
    else:
        action = ("  G1 := ActivityPerm(g1, n);;\n"
                  "  G2 := ActivityPerm(g2, n);;\n"
                  "  P := Group(G1, G2);;\n"
                  "  gens := [G1, G2];;\n")
    path = os.path.join(SHARDS, name + ".tsv")
    script = ("LoadPackage(\"fr\");;\n"
              "LoadPackage(\"geometry_cohomology_gap\");;\n"
              + ar.JOIN + "\n" + setup + pre
              + "\nfor n in [1..%d] do\n" % max_level
              + action
              + BODY % dict(name=name, path=path, degree=degree)
              + post
              + "od;\nQUIT;\n")
    out = os.path.join(HERE, "scripts", "sites_" + name + ".g")
    with open(out, "w") as fh:
        fh.write(script)
    return out


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def collect(names, results, elapsed):
    out_path = os.path.join(HERE, "sites_%s.tsv" % SOURCE)
    rows = 0
    failures = []
    with open(out_path, "w") as out:
        out.write(HEADER + "\n")
        for name in names:
            path = os.path.join(SHARDS, name + ".tsv")
            if not os.path.exists(path):
                failures.append(name)
                continue
            with open(path) as fh:
                lines = [line for line in fh if line.strip()]
            if not lines:
                failures.append(name)
                continue
            out.writelines(lines)
            rows += len(lines)
    summary = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source=SOURCE, presentations=len(names), rows=rows,
                   elapsed=elapsed, workers=WORKERS,
                   failures=failures, status=results)
    with open(os.path.join(HERE, "sites_%s.json" % SOURCE), "w") as fh:
        json.dump(summary, fh, indent=1)
    print("wrote %s: %d presentations, %d level rows, %d failures"
          % (out_path, len(names), rows, len(failures)), flush=True)


def main():
    names, records = source_records()
    tasks = []
    for name in names:
        ml = max_ok_level(records.get(name, []))
        if ml == 0:
            print("skip %s: no OK levels" % name, flush=True)
            continue
        tasks.append((name, make_script(name, ml), ml))
    for name, _, _ in tasks:
        path = os.path.join(SHARDS, name + ".tsv")
        if os.path.exists(path):
            os.remove(path)
    t_start = time.time()
    queue = list(tasks)
    running = {}
    results = {}
    completed = 0
    mon = open(os.path.join(HERE, "monitor_sites.log"), "a")
    mon.write("# site pass %s start %s tasks %d\n"
              % (SOURCE, datetime.now(timezone.utc).isoformat(),
                 len(queue)))
    mon.flush()
    while queue or running:
        while queue and len(running) < WORKERS:
            name, script, ml = queue.pop(0)
            log = os.path.join(SHARDS, name + ".log")
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", script],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[name] = (proc, fh, time.time())
            results[name] = "running"
        mon.write("%s load %.2f mem %.0f MB running %d queue %d done %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0], free_mb(), len(running),
                     len(queue), completed))
        mon.flush()
        time.sleep(2)
        done = [n for n, (p, _, _) in running.items() if p.poll() is not None]
        for name in done:
            proc, fh, t0 = running.pop(name)
            fh.close()
            results[name] = "exit %d in %.0f s" % (proc.returncode,
                                                   time.time() - t0)
            completed += 1
    mon.write("# site pass %s done %.0f s\n"
              % (SOURCE, time.time() - t_start))
    mon.close()
    collect(names, results, time.time() - t_start)


if __name__ == "__main__":
    main()
