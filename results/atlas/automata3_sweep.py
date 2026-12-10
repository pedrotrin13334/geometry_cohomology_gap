#!/usr/bin/env python3
"""Exhaustive sweep of the 3-state binary self-similar groups.

A 3-state binary invertible Mealy automaton is determined, for each
state, by a root permutation in {identity, swap} and a transition into
{1,2,3} for each of the two letters.  That is (2 * 3^2)^3 = 5832
automata, the full universe.  The earlier count of 46656 treated the
output as a separate permutation for each letter, which is not the
Mealy convention: the root permutation of a state is one permutation of
the alphabet.

Each automaton is evaluated at levels 1 to 4 with an order cap.  The
level rows are written per batch of 200 automata, so a crash loses only
one batch.  The collector groups the automata by their full level
fingerprint, runs the growth prefilter on the representatives and
writes automata3_sweep.json.  The database then ingests the unique
fingerprints as the source automata3.

Usage: python3 -u automata3_sweep.py [seconds] [workers] [nmax] [cap]
"""

import hashlib
import json
import math
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

import atlas_run as ar

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shards_a3")
SCRIPTS = os.path.join(HERE, "scripts_a3")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SCRIPTS, exist_ok=True)

SECONDS = int(sys.argv[1]) if len(sys.argv) > 1 else 1800
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 8
NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 4
CAP = int(sys.argv[4]) if len(sys.argv) > 4 else 1000000
BATCH = 200
TIMEOUT = 1800

NSTATES = 3
NALPH = 2
NCODES = 2 * NSTATES ** NALPH          # 18 choices per state
TOTAL = NCODES ** NSTATES              # 5832 automata

BODY = """for a in autos do
  trans := a.trans;;
  outs := a.outs;;
  g1 := MealyElement(trans, outs, 1);;
  g2 := MealyElement(trans, outs, 2);;
  g3 := MealyElement(trans, outs, 3);;
  for n in [1..%(nmax)d] do
    t0 := Runtime();;
    GG := Group(ActivityPerm(g1, n), ActivityPerm(g2, n),
                ActivityPerm(g3, n));;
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
      line := Concatenation(String(a.id), "\\t", String(n), "\\t",
        String(ord), "\\t", String(k), "\\t", abstr, "\\t", String(d2),
        "\\t", String(cen), "\\t", specstr, "\\t", String(t),
        "\\tOK\\n");;
      outstream := OutputTextFile("%(path)s", true);;
      WriteAll(outstream, line);;
      CloseStream(outstream);;
    else
      t := Runtime() - t0;;
      line := Concatenation(String(a.id), "\\t", String(n), "\\t",
        String(ord), "\\t0\\t-\\t-\\t-\\t-\\t", String(t),
        "\\tORDERCAP\\n");;
      outstream := OutputTextFile("%(path)s", true);;
      WriteAll(outstream, line);;
      CloseStream(outstream);;
      break;;
    fi;
  od;
od;
QUIT;
"""


def decode(idx):
    """Decode an automaton index into transition and root-permutation tables."""
    trans = []
    outs = []
    for _ in range(NSTATES):
        code = idx % NCODES
        idx //= NCODES
        root = code % 2
        rest = code // 2
        row = []
        for _ in range(NALPH):
            row.append(rest % NSTATES + 1)
            rest //= NSTATES
        trans.append(row)
        outs.append("(1,2)" if root else "()")
    return trans, outs


def gap_auto(idx, trans, outs):
    tr = "[" + ",".join(
        "[" + ",".join(str(v) for v in row) + "]" for row in trans) + "]"
    ou = "[" + ",".join(outs) + "]"
    return "rec(id := %d, trans := %s, outs := %s)" % (idx, tr, ou)


def make_script(batch_id, autos):
    path = os.path.join(OUT, "batch_%03d.tsv" % batch_id)
    script = os.path.join(SCRIPTS, "batch_%03d.g" % batch_id)
    records = ",\n".join(gap_auto(i, t, o) for i, t, o in autos)
    text = ("LoadPackage(\"fr\");;\n"
            "LoadPackage(\"geometry_cohomology_gap\");;\n"
            + ar.JOIN + "\n"
            + "autos := [\n" + records + "\n];;\n"
            + BODY % dict(nmax=NMAX, cap=CAP, path=path))
    with open(script, "w") as fh:
        fh.write(text)
    return script


def batches():
    result = []
    for start in range(0, TOTAL, BATCH):
        autos = []
        for idx in range(start, min(start + BATCH, TOTAL)):
            trans, outs = decode(idx)
            autos.append((idx, trans, outs))
        result.append((start // BATCH, autos))
    return result


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def abelian_order(ab):
    if ab in ("", "-", None):
        return 1
    prod = 1
    for part in ab.split(","):
        part = part.strip()
        if part:
            try:
                prod *= int(part)
            except ValueError:
                return 1
    return prod


def log_int(x):
    if x <= 0:
        return 0.0
    try:
        return math.log(x)
    except OverflowError:
        return (x.bit_length() - 1) * math.log(2)


def slope(ns, ys):
    if len(ns) < 2:
        return None
    mx = sum(ns) / len(ns)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(ns, ys))
    den = sum((x - mx) ** 2 for x in ns)
    return num / den if den else None


def features(rows):
    """The prefilter's decision on one fingerprint, for the collector report."""
    ok = sorted((r for r in rows if r["status"] == "OK"),
                key=lambda r: r["n"])
    out = dict(label="insufficient", class_rate=None, order_rate=None,
               metabelian=None, finite=False, orbit_ratio=None,
               reason=None)
    if len(ok) < 2:
        return out
    ns = [r["n"] for r in ok]
    orders = [r["order"] for r in ok]
    ks = [r["classes"] for r in ok]
    abors = [abelian_order(r["abelian"]) for r in ok]
    lk = [log_int(k) for k in ks]
    lo = [log_int(o) for o in orders]
    la = [log_int(a) for a in abors]
    w = min(4, len(ok))
    first = len(ok) - w
    order_rate = slope(ns[first:], lo[first:])
    abelian_rate = slope(ns[first:], la[first:])
    class_rate = slope(ns[first:], lk[first:])
    prev = None
    if first >= 2:
        prev = slope(ns[:first + 1], lk[:first + 1])
    metabelian = all(r["derived2"] == 1 for r in ok)
    finite = (orders[-1] == orders[-2] and ks[-1] == ks[-2])
    orbit_ratio = None
    if orders[-1] > 0 and abors[-1] > 0:
        lr = lk[-1] + 2 * la[-1] - lo[-1]
        orbit_ratio = math.exp(min(lr, 700))
    excluded = None
    if finite:
        excluded = "finite"
    elif metabelian and order_rate is not None and order_rate > 0.02 \
            and (abelian_rate is None or order_rate - abelian_rate > 0.02):
        excluded = "orbit_bound"
    elif class_rate is not None and class_rate > 0.02 \
            and (prev is None or class_rate >= 0.8 * prev):
        excluded = "heuristic_rate"
    out.update(label=excluded or "candidate", class_rate=class_rate,
               order_rate=order_rate, metabelian=metabelian, finite=finite,
               orbit_ratio=orbit_ratio, reason=excluded)
    return out


def collect(elapsed, results):
    rows_by_id = {}
    for batch_id, _ in batches():
        path = os.path.join(OUT, "batch_%03d.tsv" % batch_id)
        if not os.path.exists(path):
            continue
        for line in open(path):
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 10:
                continue
            try:
                autoid = int(parts[0])
                n = int(parts[1])
                order_ = int(parts[2])
                classes = int(parts[3])
                ab = parts[4]
                d2 = int(parts[5]) if parts[5] not in ("-", "") else None
                cen = int(parts[6]) if parts[6] not in ("-", "") else None
                spec = parts[7]
                ms = float(parts[8])
                status = parts[9]
            except ValueError:
                continue
            rows_by_id.setdefault(autoid, []).append(dict(
                n=n, order=order_, classes=classes, abelian=ab,
                derived2=d2, center=cen, spectrum=spec,
                seconds=ms / 1000.0, status=status))
    groups = {}
    for autoid, rows in rows_by_id.items():
        rows.sort(key=lambda r: r["n"])
        key = tuple((r["n"], r["order"], r["classes"], r["abelian"],
                     r["derived2"], r["center"], r["spectrum"],
                     r["status"]) for r in rows)
        groups.setdefault(key, []).append(autoid)
    presentations = {}
    fingerprint_groups = []
    representatives = {}
    for key, ids in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        digest = hashlib.sha1(repr(key).encode()).hexdigest()[:10]
        name = "a3_" + digest
        rep_id = min(ids)
        trans, outs = decode(rep_id)
        rows = rows_by_id[rep_id]
        presentations[name] = [dict(r) for r in rows]
        representatives[name] = dict(autoid=rep_id, trans=trans, outs=outs)
        fingerprint_groups.append(dict(name=name, automata=sorted(ids),
                                       size=len(ids),
                                       levels=[dict(r) for r in rows]))
    scored = []
    for name, rows in presentations.items():
        f = features(rows)
        scored.append((f["class_rate"] if f["class_rate"] is not None
                       else 1e9, name, f))
    scored.sort()
    candidates = [dict(name=n, **f) for _, n, f in scored
                  if f["label"] == "candidate"]
    near = [dict(name=n, **f) for _, n, f in scored
            if f["label"] == "heuristic_rate"][:20]
    complete = 0
    for autoid, rows in rows_by_id.items():
        last = max(r["n"] for r in rows)
        if last >= NMAX:
            complete += 1
    missing = [bid for bid, _ in batches()
               if not os.path.exists(
                   os.path.join(OUT, "batch_%03d.tsv" % bid))]
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source="automata3",
                   seconds=SECONDS, workers=WORKERS, nmax=NMAX, cap=CAP,
                   elapsed=elapsed, total_automata=TOTAL,
                   covered_automata=len(rows_by_id),
                   complete_automata=complete,
                   unique_fingerprints=len(presentations),
                   failures=results,
                   missing_batches=missing,
                   presentations=presentations,
                   fingerprint_groups=fingerprint_groups,
                   representatives=representatives,
                   candidates=candidates,
                   near_misses=near)
    path = os.path.join(HERE, "automata3_sweep.json")
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s: %d/%d automata, %d unique fingerprints, %d candidates"
          % (path, len(rows_by_id), TOTAL, len(presentations),
             len(candidates)), flush=True)
    for c in candidates[:10]:
        print("  candidate %-14s rate=%s order_rate=%s ratio=%s"
              % (c["name"], c["class_rate"], c["order_rate"],
                 c["orbit_ratio"]), flush=True)
    for c in near[:5]:
        print("  near %-17s rate=%.3f" % (c["name"], c["class_rate"]),
              flush=True)


def main():
    start = time.time()
    deadline = start + SECONDS
    tasks = batches()
    scripts = {bid: make_script(bid, autos) for bid, autos in tasks}
    for bid, _ in tasks:
        path = os.path.join(OUT, "batch_%03d.tsv" % bid)
        if os.path.exists(path):
            os.remove(path)
    queue = [bid for bid, _ in tasks]
    running = {}
    results = {}
    mon = open(os.path.join(HERE, "monitor_a3.log"), "a")
    mon.write("# automata3 start %s total %d batches %d\n"
              % (datetime.now(timezone.utc).isoformat(), TOTAL,
                 len(tasks)))
    mon.flush()
    while time.time() < deadline and (queue or running):
        while queue and len(running) < WORKERS and time.time() < deadline:
            bid = queue.pop(0)
            log = os.path.join(OUT, "batch_%03d.log" % bid)
            fh = open(log, "w")
            proc = subprocess.Popen(
                ["nice", "-n", "10", "timeout", str(TIMEOUT), "gap",
                 "-q", "-b", scripts[bid]],
                stdout=fh, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL)
            running[bid] = (proc, fh, time.time())
            results[bid] = "running"
        mon.write("%s load %.2f mem %.0f MB running %d queue %d done %d\n"
                  % (datetime.now(timezone.utc).isoformat(),
                     os.getloadavg()[0], free_mb(), len(running),
                     len(queue), len(results) - len(running)))
        mon.flush()
        time.sleep(2)
        for bid in [b for b, (p, _, _) in running.items()
                    if p.poll() is not None]:
            proc, fh, t0 = running.pop(bid)
            fh.close()
            results[bid] = "exit %d in %.0f s" % (proc.returncode,
                                                  time.time() - t0)
    for bid, (proc, fh, t0) in list(running.items()):
        proc.terminate()
        try:
            proc.wait(timeout=30)
        except Exception:
            proc.kill()
        fh.close()
        results[bid] = "terminated at deadline"
        running.pop(bid)
    mon.write("# automata3 done %.0f s\n" % (time.time() - start))
    mon.close()
    collect(time.time() - start, results)


if __name__ == "__main__":
    main()
