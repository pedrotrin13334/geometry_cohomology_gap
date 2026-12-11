#!/usr/bin/env python3
"""Census of class-poor simple-group wreath products A wr B.

For a top group B of degree d, the weighted centralizer-class profile
collects, for every conjugacy class of B and every conjugacy class of
its centralizer C, the class size and the number of cycles induced by a
representative on the cycles of the B-class representative.  Then

    k(A wr B) = sum over classes [g] of B
                  (1/|C_B(g)|) * sum_{[c] in Cl(C_B(g))}
                      |c^C| * c_A^{n_g(c)},

and the order is |A|^d |B|.  The profile of B is reused for every base
A, so one expensive scan gives a whole row of the pair census.

The driver runs one niced GAP process per top, checkpoints the profile
under profiles_census/, then evaluates the exact class numbers in
Python and writes simple_wreath_census.json.

Usage: python3 -u simple_wreath_census.py [workers] [timeout_s]
"""

import json
import math
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILES = os.path.join(HERE, "profiles_census")
SCRIPTS = os.path.join(HERE, "scripts_census_pairs")
os.makedirs(PROFILES, exist_ok=True)
os.makedirs(SCRIPTS, exist_ok=True)

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 2
TIMEOUT = int(sys.argv[2]) if len(sys.argv) > 2 else 3600
OUT = os.path.join(HERE, "simple_wreath_census.json")

# name, GAP construction, permutation degree
TOPS = [
    ("S3", "SymmetricGroup(3)", 3),
    ("S4", "SymmetricGroup(4)", 4),
    ("S5", "SymmetricGroup(5)", 5),
    ("S6", "SymmetricGroup(6)", 6),
    ("S7", "SymmetricGroup(7)", 7),
    ("A4", "AlternatingGroup(4)", 4),
    ("A5", "AlternatingGroup(5)", 5),
    ("PSL27", "TransitiveGroup(7,5)", 7),
    ("A6", "AlternatingGroup(6)", 6),
    ("A7", "AlternatingGroup(7)", 7),
    ("A8", "AlternatingGroup(8)", 8),
    ("M11", "MathieuGroup(11)", 11),
    ("M12", "MathieuGroup(12)", 12),
    ("M22", "MathieuGroup(22)", 22),
    ("A9", "AlternatingGroup(9)", 9),
    ("A10", "AlternatingGroup(10)", 10),
    ("M23", "MathieuGroup(23)", 23),
    ("M24", "MathieuGroup(24)", 24),
]

# base name, order |A|, number of conjugacy classes c_A
BASES = [
    ("A4", 12, 4),
    ("A5", 60, 5),
    ("PSL27", 168, 6),
    ("A6", 360, 7),
    ("A7", 2520, 9),
    ("A8", 20160, 14),
    ("M11", 7920, 10),
    ("M12", 95040, 15),
    ("A9", 181440, 18),
    ("A10", 1814400, 24),
]

# known small validations: (base, top) -> expected class number
VALID = {
    ("A4", "S4"): 105,
    ("A4", "S5"): 252,
    ("A5", "S5"): 506,
    ("PSL27", "S7"): 6372,
    ("A6", "S6"): 4522,
}


def profile_path(name):
    return os.path.join(PROFILES, name + ".tsv")


def make_script(name, construction):
    path = profile_path(name)
    body = """B := %(construction)s;;
AppendTo("%(path)s", "TOP\\t%(name)s\\t", String(Size(B)), "\\t",
         String(LargestMovedPoint(B)), "\\n");;
t0 := Runtime();;
cls := ConjugacyClasses(B);;
i := 0;;
for cl in cls do
  i := i + 1;;
  g := Representative(cl);;
  C := Centralizer(B, g);;
  cyc := Cycles(g, [1 .. LargestMovedPoint(B)]);;
  cycSets := List(cyc, Set);;
  ncyc := Length(cyc);;
  hist := 0 * [1 .. ncyc];;
  for clc in ConjugacyClasses(C) do
    c := Representative(clc);;
    img := List(cycSets, x -> OnSets(x, c));;
    perm := List([1 .. ncyc], j -> Position(cycSets, img[j]));;
    n := Length(Cycles(PermList(perm), [1 .. ncyc]));;
    hist[n] := hist[n] + Size(clc);;
  od;;
  AppendTo("%(path)s", "PROF\\t%(name)s\\t", String(i), "\\t",
           String(Size(C)), "\\t", String(ncyc), "\\t",
           JoinStringsWithSeparator(List(hist, String), ","), "\\t",
           String(Runtime() - t0), "\\n");;
od;;
AppendTo("%(path)s", "PROFDONE\\t%(name)s\\t", String(Length(cls)), "\\n");;
QUIT;
""" % dict(construction=construction, path=path, name=name)
    script = os.path.join(SCRIPTS, name + ".g")
    with open(script, "w") as fh:
        fh.write(body)
    return script


def done(name):
    path = profile_path(name)
    if not os.path.exists(path):
        return False
    for line in open(path):
        if line.startswith("PROFDONE"):
            return True
    return False


def free_mb():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return 0.0


def parse_profile(name):
    path = profile_path(name)
    top = None
    rows = []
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
    for line in lines:
        parts = line.split("\t")
        if parts[0] == "TOP":
            top = dict(name=parts[1], order=int(parts[2]),
                       degree=int(parts[3]))
        elif parts[0] == "PROF":
            hist = [int(x) for x in parts[5].split(",")] if parts[5] else []
            rows.append(dict(csize=int(parts[3]), cycles=int(parts[4]),
                             hist=hist, seconds=int(parts[6]) / 1000.0))
    return top, rows


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def wreath_class(cA, rows):
    total = 0
    for row in rows:
        s = 0
        for n, h in enumerate(row["hist"], start=1):
            if h:
                s += h * cA ** n
        if s % row["csize"]:
            raise ArithmeticError("nonintegral Burnside sum")
        total += s // row["csize"]
    return total


def main():
    start = time.time()
    queue = [(n, c, d) for n, c, d in TOPS if not done(n)]
    running = {}
    results = {}
    mon = open(os.path.join(HERE, "monitor_census_pairs.log"), "a")
    mon.write("# census pairs start %s tasks %d workers %d\n"
              % (datetime.now(timezone.utc).isoformat(), len(queue),
                 WORKERS))
    mon.flush()
    while queue or running:
        while queue and len(running) < WORKERS:
            name, construction, deg = queue.pop(0)
            path = profile_path(name)
            if os.path.exists(path):
                os.remove(path)
            script = make_script(name, construction)
            log = os.path.join(PROFILES, name + ".log")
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
    mon.write("# census pairs done %.0f s\n" % (time.time() - start))
    mon.close()

    tops = {}
    profiles = {}
    for name, _, _ in TOPS:
        if not done(name):
            continue
        top, rows = parse_profile(name)
        if top is None or not rows:
            continue
        tops[name] = top
        profiles[name] = rows

    pairs = []
    for bname, border, cA in BASES:
        for tname, top in tops.items():
            k = wreath_class(cA, profiles[tname])
            order = border ** top["degree"] * top["order"]
            pairs.append(dict(base=bname, top=tname, cA=cA,
                              order=str(order), classes=str(k),
                              log10_order=round(
                                  log_int(order) / math.log(10), 2),
                              log10_classes=round(
                                  log_int(k) / math.log(10), 2),
                              alpha=log_int(k) / log_int(order)))
    pairs.sort(key=lambda r: r["alpha"])

    validation = []
    for (b, t), expected in VALID.items():
        if t not in profiles:
            continue
        cA_val = next(c for n, o, c in BASES if n == b)
        got = wreath_class(cA_val, profiles[t])
        validation.append(dict(base=b, top=t, expected=expected, got=got,
                               ok=got == expected))

    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="simple_wreath_census",
        method="weighted centralizer-class profile",
        bases=[dict(name=n, order=o, classes=c) for n, o, c in BASES],
        tops={n: dict(order=tops[n]["order"],
                      degree=tops[n]["degree"],
                      classes=len(profiles[n])) for n in tops},
        profile_times={n: round(sum(r["seconds"] for r in profiles[n]), 1)
                       for n in tops},
        validation=validation,
        pairs=pairs,
        failures={k: v for k, v in results.items()
                  if not str(v).startswith("exit 0")})
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s: %d tops, %d pairs" % (OUT, len(tops), len(pairs)))
    print("validation:", all(v["ok"] for v in validation),
          [(v["base"], v["top"], v["got"], v["ok"]) for v in validation])
    print("lowest alpha pairs:")
    for r in pairs[:20]:
        print("  %-5s wr %-5s c=%2d order 1e%-6.1f k 1e%-5.1f alpha=%.4f"
              % (r["base"], r["top"], r["cA"], r["log10_order"],
                 r["log10_classes"], r["alpha"]))
    bad = payload["failures"]
    if bad:
        print("failures:", bad)


if __name__ == "__main__":
    main()
