#!/usr/bin/env python3
"""GAP enrichment of the C-screened four-state binary fingerprints.

The C screen leaves order and class sequences for the 25 coarse
four-state fingerprints, but not the centralizer spectrum, the
abelianization or the derived data, and not the orbital and Gibbs site
payloads.  This driver takes the representative automaton of each
fingerprint, builds its Mealy group in GAP, computes the full level
data at levels 1 to 4 with the class cap, and computes the orbital rank
and Gibbs barcode at every level.  It writes automata4b_enriched.json
for the database ingest and sites_automata4b.tsv for the site layer.

Usage: python3 -u enrich_a4b.py [workers] [nmax] [cap]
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
LEVELS = os.path.join(HERE, "shards_enrich_a4b")
SITES = os.path.join(HERE, "shards_enrich_a4b_sites")
SCRIPTS = os.path.join(HERE, "scripts_enrich_a4b")
for d in (LEVELS, SITES, SCRIPTS):
    os.makedirs(d, exist_ok=True)

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 4
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 1000000
TIMEOUT = 1800

HEADER = ("name\tn\tdegree\torank\tob1\toverts\toedges\tocolored\t"
          "ocomponents\tgverts\tgedges\tgnbars\tbirths\tgtotal\tgentropy\t"
          "ms\tstatus")


def load_scan():
    with open(os.path.join(HERE, "automata4b_sweep.json")) as fh:
        return json.load(fh)


def decode(idx, states, alph):
    perms = list(itertools.permutations(range(alph)))
    nperm = len(perms)
    codes = nperm * states ** alph
    trans = []
    out = []
    for _ in range(states):
        code = idx % codes
        idx //= codes
        pi = code % nperm
        rest = code // nperm
        row = []
        for _ in range(alph):
            row.append(rest % states)
            rest //= states
        trans.append([v + 1 for v in row])
        out.append(list(perms[pi]))
    return trans, out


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


def gap_tables(autoid, states, alph):
    trans, out = decode(autoid, states, alph)
    tr = "[" + ",".join(
        "[" + ",".join(str(v) for v in row) + "]" for row in trans) + "]"
    ou = "[" + ",".join(cycle_string([x + 1 for x in img])
                        for img in out) + "]"
    return tr, ou


def make_script(name, autoid, states, alph):
    tr, ou = gap_tables(autoid, states, alph)
    level_path = os.path.join(LEVELS, name + ".tsv")
    site_path = os.path.join(SITES, name + ".tsv")
    gs = "\n".join("  g%d := MealyElement(trans, outs, %d);;"
                   % (s, s) for s in range(1, states + 1))
    ps = "\n".join("  G%d := ActivityPerm(g%d, n);;" % (s, s)
                   for s in range(1, states + 1))
    gens = ",".join("G%d" % s for s in range(1, states + 1))
    body = """  t0 := Runtime();;
  GG := Group(%(gens)s);;
  gens := [%(gens)s];;
  ord := Size(GG);;
  if ord <= %(cap)d then
    P := Image(IsomorphismPcGroup(GG));;
    k := Length(ConjugacyClasses(P));;
    ab := AbelianInvariants(P);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
    cen := Size(Center(P));;
    spec := CentralizerSpectrum(P).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
      String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    t := Runtime() - t0;;
    line := Concatenation("%(name)s", "\\t", String(n), "\\t",
      String(ord), "\\t", String(k), "\\t", abstr, "\\t", String(d2),
      "\\t", String(cen), "\\t", specstr, "\\t", String(t),
      "\\tOK\\n");;
    outstream := OutputTextFile("%(lpath)s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    deg := %(alph)d^n;;
    pts := [1..deg];;
    rank := OrbitalRank(GG, pts);;
    cb := ColoredBettiNumbers(GG, pts, gens);;
    theta := List(gens, i -> 1.0 / Length(gens));;
    b := GibbsBarcodeC(GG, pts, gens, theta);;
    births := JoinL(List(b.births, x -> String(x)), ",");;
    t := Runtime() - t0;;
    line := Concatenation("%(name)s", "\\t", String(n), "\\t",
      String(deg), "\\t", String(rank), "\\t", String(cb.b1), "\\t",
      String(cb.vertexCount), "\\t", String(cb.edgeCount), "\\t",
      String(cb.coloredEdgeCount), "\\t", String(cb.components), "\\t",
      String(b.vertexCount), "\\t", String(b.coloredEdgeCount), "\\t",
      String(Length(b.births)), "\\t", births, "\\t",
      String(b.totalPersistence), "\\t", String(b.entropy), "\\t",
      String(t), "\\tOK\\n");;
    outstream := OutputTextFile("%(spath)s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    line := Concatenation("%(name)s", "\\t", String(n), "\\t",
      String(ord), "\\t0\\t-\\t-\\t-\\t-\\t", String(Runtime() - t0),
      "\\tORDERCAP\\n");;
    outstream := OutputTextFile("%(lpath)s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    break;;
  fi;""" % dict(gens=gens, cap=CAP, name=name, lpath=level_path,
                spath=site_path, alph=alph)
    script = ("LoadPackage(\"fr\");;\n"
              "LoadPackage(\"geometry_cohomology_gap\");;\n"
              + ar.JOIN + "\n"
              + "trans := " + tr + ";;\n"
              + "outs := " + ou + ";;\n"
              + gs + "\n"
              + "\nfor n in [1..%d] do\n" % NMAX
              + ps + "\n" + body + "\nod;\nQUIT;\n")
    path = os.path.join(SCRIPTS, name + ".g")
    with open(path, "w") as fh:
        fh.write(script)
    return path


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def collect(results, elapsed):
    scan = load_scan()
    presentations = {}
    representatives = {}
    site_lines = []
    for group in scan["fingerprint_groups"]:
        name = group["name"]
        autoid = min(group["automata"])
        level_path = os.path.join(LEVELS, name + ".tsv")
        rows = []
        if os.path.exists(level_path):
            for line in open(level_path):
                p = line.rstrip("\n").split("\t")
                if len(p) < 10:
                    continue
                try:
                    rows.append(dict(
                        n=int(p[1]), order=int(p[2]), classes=int(p[3]),
                        abelian=p[4],
                        derived2=(int(p[5]) if p[5] not in ("-", "")
                                  else None),
                        center=(int(p[6]) if p[6] not in ("-", "")
                                else None),
                        spectrum=p[7], seconds=float(p[8]) / 1000.0,
                        status=p[9]))
                except ValueError:
                    pass
        presentations[name] = rows
        states = scan["states"]
        alph = scan["alphabet"]
        tr, ou = gap_tables(autoid, states, alph)
        representatives[name] = dict(autoid=autoid, trans=tr, outs=ou)
        site_path = os.path.join(SITES, name + ".tsv")
        if os.path.exists(site_path):
            site_lines.extend(line for line in open(site_path)
                              if line.strip())
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source="automata4b",
                   states=scan["states"], alphabet=scan["alphabet"],
                   nmax=NMAX, cap=CAP, elapsed=elapsed,
                   presentations=presentations,
                   representatives=representatives,
                   failures={str(k): v for k, v in results.items()})
    with open(os.path.join(HERE, "automata4b_enriched.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(os.path.join(HERE, "sites_automata4b.tsv"), "w") as fh:
        fh.write(HEADER + "\n")
        fh.writelines(site_lines)
    print("wrote automata4b_enriched.json: %d fingerprints, %d site rows"
          % (len(presentations), len(site_lines)), flush=True)


def main():
    scan = load_scan()
    tasks = []
    for group in scan["fingerprint_groups"]:
        name = group["name"]
        autoid = min(group["automata"])
        script = make_script(name, autoid, scan["states"],
                             scan["alphabet"])
        tasks.append((name, script))
    for name, _ in tasks:
        for d in (LEVELS, SITES):
            path = os.path.join(d, name + ".tsv")
            if os.path.exists(path):
                os.remove(path)
    t_start = time.time()
    queue = list(tasks)
    running = {}
    results = {}
    mon = open(os.path.join(HERE, "monitor_enrich_a4b.log"), "a")
    mon.write("# enrich a4b start %s tasks %d\n"
              % (datetime.now(timezone.utc).isoformat(), len(tasks)))
    mon.flush()
    while queue or running:
        while queue and len(running) < WORKERS:
            name, script = queue.pop(0)
            log = os.path.join(LEVELS, name + ".log")
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", script],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[name] = (proc, fh, time.time())
            results[name] = "running"
        mon.write("%s load %.2f mem %.0f MB running %d queue %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0], free_mb(), len(running),
                     len(queue)))
        mon.flush()
        time.sleep(2)
        for name in [n for n, (p, _, _) in running.items()
                     if p.poll() is not None]:
            proc, fh, t0 = running.pop(name)
            fh.close()
            results[name] = "exit %d in %.0f s" % (
                proc.returncode, time.time() - t0)
    mon.write("# enrich a4b done %.0f s\n" % (time.time() - t_start))
    mon.close()
    collect(results, time.time() - t_start)


if __name__ == "__main__":
    main()
