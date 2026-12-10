#!/usr/bin/env python3
"""Extension-depth pass on the near-miss classes.

The screens stop at level 4.  This pass takes the near-miss classes of
the 3-state binary, 2-state ternary and 4-state binary universes and
continues their level data from level 5 to the chosen horizon with the
GAP class enumeration and an order cap.  The goal is to see whether the
class rate, which is positive over levels 1 to 4, turns down on the
deeper levels.

Only classes whose level-4 row is OK are extended.  The output
depth_pass.json merges the existing levels 1 to 4 with the new rows and
reports the full class rates.  It can be ingested after the source
JSONs; the level rows are replaced and extended.

Usage: python3 -u depth_pass.py [workers] [nmax] [cap] [start_level]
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
OUT = os.path.join(HERE, "shards_depth")
SCRIPTS = os.path.join(HERE, "scripts_depth")
for d in (OUT, SCRIPTS):
    os.makedirs(d, exist_ok=True)

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 4
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 10000000
START = int(sys.argv[4]) if len(sys.argv) > 4 else 5
TIMEOUT = 1800

SOURCES = (
    ("automata3_sweep.json", "automata3"),
    ("automata2t_sweep.json", "automata2t"),
    ("automata4b_enriched.json", "automata4b"),
)


def gap_setup(rep, states, alph):
    if isinstance(rep["trans"], str):
        return rep["trans"], rep["outs"]
    tr = "[" + ",".join(
        "[" + ",".join(str(v) for v in row) + "]" for row in rep["trans"]) + "]"
    ou = "[" + ",".join(rep["outs"]) + "]"
    return tr, ou


def make_script(name, rep, states, alph):
    tr, ou = gap_setup(rep, states, alph)
    path = os.path.join(OUT, name + ".tsv")
    gs = "\n".join("g%d := MealyElement(trans, outs, %d);;"
                   % (s, s) for s in range(1, states + 1))
    acts = ",".join("ActivityPerm(g%d, n)" % s
                    for s in range(1, states + 1))
    body = """for n in [%(start)d..%(nmax)d] do
  t0 := Runtime();;
  GG := Group(%(acts)s);;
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
    line := Concatenation("%(name)s", "\\t", String(n), "\\t",
      String(ord), "\\t", String(k), "\\t", abstr, "\\t", String(d2),
      "\\t", String(cen), "\\t", specstr, "\\t",
      String(Runtime() - t0), "\\tOK\\n");;
    outstream := OutputTextFile("%(path)s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    line := Concatenation("%(name)s", "\\t", String(n), "\\t",
      String(ord), "\\t0\\t-\\t-\\t-\\t-\\t",
      String(Runtime() - t0), "\\tORDERCAP\\n");;
    outstream := OutputTextFile("%(path)s", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    break;;
  fi;
od;""" % dict(start=START, nmax=NMAX, cap=CAP, acts=acts, name=name,
              path=path)
    text = ("LoadPackage(\"fr\");;\n"
            "LoadPackage(\"geometry_cohomology_gap\");;\n"
            + ar.JOIN + "\n"
            + "trans := " + tr + ";;\n"
            + "outs := " + ou + ";;\n"
            + gs + "\n" + body + "\nQUIT;\n")
    out = os.path.join(SCRIPTS, name + ".g")
    with open(out, "w") as fh:
        fh.write(text)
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


def features(rows):
    ok = sorted((r for r in rows if r["status"] == "OK"),
                key=lambda r: r["n"])
    out = dict(label="insufficient", class_rate=None, class_rate_prev=None,
               alpha_g=None, order_rate=None)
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
    class_rate = slope(ns[first:], lk[first:])
    order_rate = slope(ns[first:], lo[first:])
    prev = slope(ns[:first + 1], lk[:first + 1]) if first >= 2 else None
    alpha = lk[-1] / lo[-1] if lo[-1] > 0 else None
    if class_rate is not None and class_rate <= 0.02:
        label = "slow"
    elif class_rate is not None and class_rate <= 0.5:
        label = "near"
    else:
        label = "exponential"
    out.update(label=label, class_rate=class_rate,
               class_rate_prev=prev, alpha_g=alpha, order_rate=order_rate)
    return out


def parse(path):
    rows = []
    if not os.path.exists(path):
        return rows
    for line in open(path):
        p = line.rstrip("\n").split("\t")
        if len(p) < 10:
            continue
        try:
            rows.append(dict(
                n=int(p[1]), order=int(p[2]), classes=int(p[3]),
                abelian=p[4],
                derived2=(int(p[5]) if p[5] not in ("-", "") else None),
                center=(int(p[6]) if p[6] not in ("-", "") else None),
                spectrum=p[7], seconds=float(p[8]) / 1000.0,
                status=p[9]))
        except ValueError:
            pass
    return rows


def collect(results, elapsed):
    presentations = {}
    source_of = {}
    for fname, source in SOURCES:
        path = os.path.join(HERE, fname)
        if not os.path.exists(path):
            continue
        data = json.load(open(path))
        reps = data.get("representatives", {})
        states = data.get("states")
        alph = data.get("alphabet")
        if states is None or alph is None:
            states, alph = {"automata3": (3, 2),
                            "automata2t": (2, 3),
                            "automata4b": (4, 2)}[source]
        names = set()
        if "near_misses" in data:
            names.update(x["name"] for x in data["near_misses"])
        if source == "automata4b":
            names.update(data["presentations"].keys())
        for name in sorted(names):
            base = [dict(r) for r in data["presentations"].get(name, [])]
            last = max((r["n"] for r in base if r["status"] == "OK"),
                       default=0)
            deep = parse(os.path.join(OUT, name + ".tsv"))
            merged = {}
            for r in base + deep:
                merged[r["n"]] = r
            rows = [merged[n] for n in sorted(merged)]
            presentations[name] = rows
            source_of[name] = source
    scored = []
    for name, rows in presentations.items():
        f = features(rows)
        scored.append((f["class_rate"] if f["class_rate"] is not None
                       else 1e9, name, f))
    scored.sort()
    candidates = [dict(name=n, source=source_of[n], **f)
                  for _, n, f in scored if f["label"] == "slow"]
    near = [dict(name=n, source=source_of[n], **f)
            for _, n, f in scored if f["label"] == "near"]
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source="depth", nmax=NMAX, cap=CAP, start=START,
                   elapsed=elapsed, sources=dict(source_of),
                   presentations=presentations,
                   candidates=candidates, near_misses=near,
                   failures={str(k): v for k, v in results.items()})
    with open(os.path.join(HERE, "depth_pass.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote depth_pass.json: %d classes, %d slow, %d near"
          % (len(presentations), len(candidates), len(near)), flush=True)
    for c in candidates[:10]:
        print("  slow %-16s rate=%s alpha_g=%s"
              % (c["name"], None if c["class_rate"] is None
                 else round(c["class_rate"], 3),
                 None if c["alpha_g"] is None else round(c["alpha_g"], 3)),
              flush=True)
    for c in near[:10]:
        print("  near %-16s rate=%s alpha_g=%s"
              % (c["name"], None if c["class_rate"] is None
                 else round(c["class_rate"], 3),
                 None if c["alpha_g"] is None else round(c["alpha_g"], 3)),
              flush=True)


def main():
    tasks = []
    for fname, source in SOURCES:
        path = os.path.join(HERE, fname)
        if not os.path.exists(path):
            continue
        data = json.load(open(path))
        reps = data.get("representatives", {})
        states = data.get("states")
        alph = data.get("alphabet")
        if states is None or alph is None:
            states, alph = {"automata3": (3, 2),
                            "automata2t": (2, 3),
                            "automata4b": (4, 2)}[source]
        names = set()
        if "near_misses" in data:
            names.update(x["name"] for x in data["near_misses"])
        if source == "automata4b":
            names.update(data["presentations"].keys())
        for name in sorted(names):
            base = data["presentations"].get(name, [])
            ok4 = [r for r in base if r["status"] == "OK" and r["n"] == 4]
            if not ok4 or name not in reps:
                continue
            script = make_script(name, reps[name], states, alph)
            tasks.append((name, source, script))
            path_tsv = os.path.join(OUT, name + ".tsv")
            if os.path.exists(path_tsv):
                os.remove(path_tsv)
    t_start = time.time()
    queue = list(tasks)
    running = {}
    results = {}
    mon = open(os.path.join(HERE, "monitor_depth.log"), "a")
    mon.write("# depth start %s tasks %d levels %d..%d cap %d\n"
              % (datetime.now(timezone.utc).isoformat(), len(tasks),
                 START, NMAX, CAP))
    mon.flush()
    while queue or running:
        while queue and len(running) < WORKERS:
            name, source, script = queue.pop(0)
            log = os.path.join(OUT, name + ".log")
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
    mon.write("# depth done %.0f s\n" % (time.time() - t_start))
    mon.close()
    collect(results, time.time() - t_start)


if __name__ == "__main__":
    main()
