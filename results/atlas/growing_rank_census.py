#!/usr/bin/env python3
"""Growing-rank census of the level groups.

A growing-rank wreath product A wr S_n contains the alternating factor
A_n, whose degree grows with the rank.  The census computes the
composition factors of the level groups of the small-universe
representatives and looks for an alternating/symmetric factor whose
degree grows with the level.

For a factor of order o the nonabelian simple alternating/symmetric
degree is the k >= 5 with o = k!/2 (A_k) or o = k! (S_k).  (Cyclic
factors of order 2 and 3 also match S_2 and A_3 by order and carry no
rank information.)  The level groups are the exact Mealy level
actions; composition factors are computed by GAP, with an order cap so
the census stays cheap.

Usage: python3 -u growing_rank_census.py [workers] [cap]
"""

import itertools
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "growing_rank")
os.makedirs(WORK, exist_ok=True)

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 8
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 1000000
COLLECT_ONLY = len(sys.argv) > 3 and sys.argv[3] == "collect"
TIMEOUT = 900
OUT = os.path.join(HERE, "growing_rank_census.json")

SOURCES = [
    ("a3", "automata3_sweep.json", 3, 2),
    ("a2t", "automata2t_sweep.json", 2, 3),
    ("a3t", "automata_3_3_enriched.json", 3, 3),
    ("a4b", "automata4b_enriched.json", 4, 2),
]

FACT = [1]
for i in range(1, 13):
    FACT.append(FACT[-1] * i)


def alt_degree(o):
    """Nonabelian simple alternating/symmetric factor degree.

    Only k >= 5 counts: A_k is simple and nonabelian there, and its
    degree is the growing-rank signal.  Cyclic factors of order 2 and 3
    also match S_2 and A_3 by order but carry no rank information.
    """
    best = None
    for k in range(5, len(FACT)):
        if o == FACT[k] or 2 * o == FACT[k]:
            best = k
    return best


def read_joined(path):
    """Join GAP line wraps, which split a printed list mid-bracket.

    Print to stdout wraps with a plain newline and leading spaces, while
    AppendTo writes a backslash.  Both leave the bracketed orders list
    unbalanced, so continuation lines are merged until the brackets
    close.
    """
    out = []
    for raw in open(path):
        line = raw.rstrip("\n")
        if (out and out[-1].startswith("RANK")
                and out[-1].count("[") > out[-1].count("]")):
            out[-1] = out[-1] + " " + line.strip()
        else:
            out.append(line)
    return out


def rep_text(rep):
    trans = rep["trans"]
    outs = rep["outs"]
    if isinstance(trans, str):
        tr = trans
    else:
        tr = str(trans)
    if isinstance(outs, str):
        ou = outs
    else:
        ou = "[" + ",".join(outs) + "]"
    return tr, ou


def make_script(name, trans, outs, states, maxn):
    path = os.path.join(WORK, name + ".tsv")
    gs = "\n".join("  g%d := ActivityPerm(g%d, n);;" % (s, s)
                   for s in range(1, states + 1))
    gens = ",".join("G%d" % s for s in range(1, states + 1))
    gdecl = "\n".join("  G%d := ActivityPerm(g%d, n);;" % (s, s)
                      for s in range(1, states + 1))
    elements = "\n".join(
        "g%d := MealyElement(trans, outs, %d);;" % (s, s)
        for s in range(1, states + 1))
    body = """LoadPackage("fr");;
trans := %s;;
outs := %s;;
%s
for n in [1..%d] do
%s
  P := Group(%s);;
  sz := Size(P);;
  if sz <= %d then
    s := CompositionSeries(P);;
    orders := List([1..Length(s)-1],
                   i -> Size(s[i]) / Size(s[i+1]));;
    Print("RANK\\t%s\\t", String(n), "\\t", String(sz), "\\t", orders,
          "\\n");;
  else
    Print("RANK\\t%s\\t", String(n), "\\t", String(sz), "\\tCAP\\n");;
    break;;
  fi;;
od;;
QUIT;
""" % (trans, outs, elements, maxn, gdecl, gens, CAP, name, name)
    script = os.path.join(WORK, name + ".g")
    with open(script, "w") as fh:
        fh.write(body)
    return script


def load_tasks():
    tasks = []
    for prefix, fname, states, alph in SOURCES:
        with open(os.path.join(HERE, fname)) as fh:
            payload = json.load(fh)
        reps = payload.get("representatives", {})
        pres = payload.get("presentations", {})
        for name, rep in reps.items():
            rows = pres.get(name, [])
            maxn = max((r["n"] for r in rows), default=payload.get("nmax", 2))
            tr, ou = rep_text(rep)
            script = make_script(name, tr, ou, states, maxn)
            tasks.append((prefix, name, script, maxn))
    return tasks


def parse_orders(text):
    return [int(x) for x in re.findall(r"\d+", text)]


def main():
    start = time.time()
    tasks = load_tasks()
    print("tasks", len(tasks), flush=True)
    queue = list(tasks)
    running = {}
    results = {}
    mon = open(os.path.join(WORK, "monitor.log"), "a")
    mon.write("# growing rank start %s tasks %d\n"
              % (datetime.now(timezone.utc).isoformat(), len(tasks)))
    mon.flush()
    if COLLECT_ONLY:
        queue = []
    while queue or running:
        while queue and len(running) < WORKERS:
            prefix, name, script, maxn = queue.pop(0)
            log = os.path.join(WORK, name + ".log")
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", script],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[name] = (proc, fh, time.time())
            results[name] = "running"
        mon.write("%s load %.2f running %d queue %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0], len(running), len(queue)))
        mon.flush()
        time.sleep(2)
        for name in [n for n, (p, _, _) in running.items()
                     if p.poll() is not None]:
            proc, fh, t0 = running.pop(name)
            fh.close()
            results[name] = "exit %d in %.0f s" % (
                proc.returncode, time.time() - t0)
    mon.write("# growing rank done %.0f s\n" % (time.time() - start))
    mon.close()

    by_source = {}
    rows = []
    for prefix, name, script, maxn in tasks:
        path = os.path.join(WORK, name + ".log")
        if not os.path.exists(path):
            continue
        for line in read_joined(path):
            if not line.startswith("RANK"):
                continue
            parts = line.split("\t")
            if len(parts) < 5:
                continue
            level = int(parts[2])
            size = int(parts[3])
            if parts[4].strip() == "CAP":
                rows.append(dict(source=prefix, name=name, n=level,
                                 order=size, factors=None,
                                 max_alt=None, status="CAP"))
                continue
            orders = parse_orders("\t".join(parts[4:]))
            alts = [alt_degree(o) for o in orders]
            alts = [a for a in alts if a is not None]
            rows.append(dict(source=prefix, name=name, n=level,
                             order=size, factors=orders,
                             max_alt=max(alts) if alts else None,
                             status="OK"))
            by_source.setdefault(prefix, []).append(max(alts) if alts else 0)
    growth = []
    for (prefix, name, _, _) in tasks:
        seq = [r for r in rows if r["name"] == name and r["status"] == "OK"]
        seq.sort(key=lambda r: r["n"])
        if len(seq) >= 2:
            vals = [r["max_alt"] or 0 for r in seq]
            if vals[-1] > vals[0]:
                growth.append(dict(source=prefix, name=name,
                                   levels=[r["n"] for r in seq],
                                   max_alt=vals))
    elapsed = time.time() - start
    if COLLECT_ONLY and os.path.exists(OUT):
        try:
            with open(OUT) as fh:
                elapsed = json.load(fh).get("elapsed", elapsed)
        except Exception:
            pass
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="growing_rank_census",
        method="composition factors of the exact Mealy level groups",
        cap=CAP, workers=WORKERS, elapsed=elapsed,
        tasks=len(tasks), rows=len(rows),
        max_alt_by_source={k: max(v) if v else None
                           for k, v in by_source.items()},
        tower_controls=[
            dict(tower="A4", max_alt=None,
                 note="level groups solvable, factors C2 and C3"),
            dict(tower="A5", max_alt=5, note="constant A5 factor"),
            dict(tower="A6", max_alt=6, note="constant A6 factor"),
            dict(tower="A7", max_alt=7, note="constant A7 factor"),
        ],
        growth=growth, results=rows,
        failures={k: v for k, v in results.items()
                  if not str(v).startswith("exit 0")})
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    tsv = os.path.join(HERE, "growing_rank_census.tsv")
    with open(tsv, "w") as fh:
        fh.write("source\tname\tn\torder\tstatus\tfactors\tmax_alt\n")
        for r in rows:
            factors = "" if r["factors"] is None else \
                ",".join(str(o) for o in r["factors"])
            fh.write("%s\t%s\t%d\t%d\t%s\t%s\t%s\n"
                     % (r["source"], r["name"], r["n"], r["order"],
                        r["status"], factors,
                        "" if r["max_alt"] is None else r["max_alt"]))
    print("wrote", OUT, "and", tsv)
    print("max alternating degree by source:",
          payload["max_alt_by_source"])
    print("presentations with a growing alternating degree:",
          len(growth))
    for g in growth[:10]:
        print(" ", g)


if __name__ == "__main__":
    main()
