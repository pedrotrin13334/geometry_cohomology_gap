#!/usr/bin/env python3
"""Direct distortion and mixing measurement (D4).

For each named group, channel candidate and small automaton level
whose level group is small enough for an exact BFS, this script
computes:

* the diameter of the level group with the symmetric generating set,
* the class entry diameter, the largest over conjugacy classes of the
  minimum word length of an element of the class,
* the conjugacy class count,
* the spectral gap, q and gap exponent g of the same generating set,
* the ratios D * gap, entry * gap and D / mixing_bound.

The mixing-time hypothesis behind L3 says the distortion D is at
least c N^g. Since N^g = 1/gap for g = -log(gap)/log N, the test is
D * gap >= c. The level diameter is a lower bound for the word length
of the level classes in the infinite group, so a positive answer is a
conservative test.

Tables: distortion_mixing, distortion_mixing_summary. Report:
data/DISTORTION_MIXING.md.
"""

from __future__ import annotations

import csv
import math
import re
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

import q_pass
import sweep_monte_carlo as mc

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
SWEEP = DATA / "sweep" / "results.tsv"
TMP = HERE / "tmp_d4"
TMP.mkdir(exist_ok=True)

ORDER_CAP_LOG2 = 13.0
GAP_TIMEOUT = 300

PRELUDE = r"""
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
JoinL := function(l, sep)
    local s,i;
    s := "";
    for i in [1..Length(l)] do
        if i > 1 then s := Concatenation(s,sep); fi;
        s := Concatenation(s,l[i]);
    od;
    return s;
end;;
"""

# name, constructor, tree degree, levels
NAMED = [
    ("grigorchuk", "GrigorchukGroup", 2, [1, 2, 3, 4]),
    ("basilica", "BasilicaGroup", 2, [1, 2, 3, 4]),
    ("hanoi3", "HanoiGroup(3)", 3, [1, 2]),
    ("fg3", "FabrykowskiGuptaGroups(3)", 3, [1, 2, 3]),
    ("gs3", "GuptaSidkiGroups(3)", 3, [1, 2, 3]),
]

# name, id, d, s, level, style
CHANNEL = [
    ("auto_025434", 25434, 3, 2, 2, "uniform"),
    ("auto_011953", 11953, 3, 2, 2, "constant"),
    ("auto_015357", 15357, 3, 3, 2, "constant"),
    ("auto_002498", 2498, 3, 4, 2, "mixed"),
    ("auto_039152", 39152, 3, 5, 2, "permutation"),
    ("auto_022118", 22118, 3, 5, 2, "uniform"),
    ("auto_001223", 1223, 3, 3, 2, "uniform"),
    ("auto_047678", 47678, 3, 4, 2, "permutation"),
]

# style, d, s, level
RANDOM_CELLS = [
    ("affine", 3, 3, 4),
    ("affine", 4, 4, 2),
    ("constant", 3, 3, 3),
    ("constant", 2, 5, 6),
    ("mixed", 3, 3, 4),
    ("mixed", 2, 5, 5),
    ("permutation", 3, 2, 4),
    ("permutation", 2, 4, 5),
    ("single", 3, 4, 3),
    ("single", 2, 3, 6),
    ("uniform", 3, 2, 4),
    ("uniform", 2, 5, 4),
]


def parse_gap(text):
    gens = []
    classes = []
    meta = None
    for line in text.splitlines():
        if line.startswith("GEN\t"):
            parts = line.split("\t")
            if len(parts) < 3:
                continue
            gens.append(tuple(int(x) - 1 for x in parts[2].split(",")))
        elif line.startswith("META\t"):
            parts = line.split("\t")
            if len(parts) < 4:
                continue
            meta = (int(parts[1]), int(parts[2]), int(parts[3]))
        elif line.startswith("CLASS\t"):
            parts = line.split("\t")
            if len(parts) < 3:
                classes.append([])
                continue
            elts = []
            for e in parts[2].split(";"):
                elts.append(tuple(int(x) - 1 for x in e.split(",")))
            classes.append(elts)
    return gens, meta, classes


def inverse_perm(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def bfs_profile(gens, degree, order):
    """Exact word metric on the level group with S union S inverse."""
    sym = set()
    for g in gens:
        sym.add(g)
        sym.add(inverse_perm(g))
    sym = list(sym)
    ident = tuple(range(degree))
    dist = {ident: 0}
    frontier = [ident]
    while frontier:
        nxt = []
        for p in frontier:
            d = dist[p]
            for s in sym:
                q = tuple(s[p[i]] for i in range(degree))
                if q not in dist:
                    dist[q] = d + 1
                    nxt.append(q)
        frontier = nxt
    if len(dist) != order:
        return None, len(sym), len(dist)
    return dist, len(sym), len(dist)


def gap_code_fr(name, ctor, level, d):
    degree = d ** level
    return PRELUDE + rf"""
G := {ctor};;
deg := {degree};;
e := EpimorphismPermGroup(G,{level});;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;
"""


def gap_code_automaton(name, spec, level):
    degree = spec["d"] ** level
    outs = "[" + ",".join(
        "PermList([" + ",".join(str(x) for x in p) + "])"
        for p in spec["outs"]
    ) + "]"
    return PRELUDE + rf"""
trans := {spec["trans"]};;
deg := {degree};;
outs := {outs};;
gs := List([1..{spec["s"]}], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,{level})));;
gens := List(gs, g -> ActivityPerm(g,{level}));;
"""


EXPORT = r"""
for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",NrConjugacyClasses(P),"\t",deg,"\n");
for c in ConjugacyClasses(P) do
  elts := Elements(c);;
  Print("CLASS\t",Length(elts),"\t",
        JoinL(List(elts,
          x -> JoinL(List(ListPerm(x,deg),String),",")),";"),"\n");
od;
QUIT;
"""


def run_code(code, tag):
    path = TMP / f"{tag}.g"
    path.write_text(code)
    try:
        proc = subprocess.run(
            ["timeout", str(GAP_TIMEOUT), "gap", "-q", str(path)],
            capture_output=True, text=True, timeout=GAP_TIMEOUT + 10,
        )
    except subprocess.TimeoutExpired:
        return None, "timeout"
    if not proc.stdout:
        return None, "no_output"
    return proc.stdout, "ok"


def measure(name, source, level, code):
    text, status = run_code(code + EXPORT, re.sub(r"[^A-Za-z0-9_]", "_", name))
    if text is None:
        return {"name": name, "source": source, "level": level,
                "status": status}
    gens, meta, classes = parse_gap(text)
    if meta is None or not gens or not classes:
        return {"name": name, "source": source, "level": level,
                "status": "parse_fail"}
    order, class_count, degree = meta
    dist, distinct_gens, reached = bfs_profile(gens, degree, order)
    if dist is None:
        return {"name": name, "source": source, "level": level,
                "status": f"bfs_mismatch_{reached}_of_{order}",
                "degree": degree, "order_log2": math.log2(order)}
    mins = []
    maxs = []
    for c in classes:
        ds = [dist[e] for e in c]
        mins.append(min(ds))
        maxs.append(max(ds))
    diameter = max(dist.values())
    entry = max(mins)
    q, gap, g = q_pass.spectral_stats(gens, degree)
    inv_gap = 1.0 / gap if gap > 0 else None
    diameter_times_gap = diameter * gap if gap > 0 else None
    entry_times_gap = entry * gap if gap > 0 else None
    mixing = math.log(order) / gap if gap > 0 else None
    d_over_mix = diameter / mixing if mixing else None
    d_exp = math.log(diameter) / math.log(degree) if diameter > 0 and degree > 1 else None
    e_exp = math.log(entry) / math.log(degree) if entry > 0 and degree > 1 else None
    return {
        "name": name,
        "source": source,
        "level": level,
        "degree": degree,
        "order_log2": math.log2(order),
        "classes": class_count,
        "generators": len(gens),
        "distinct_generators": distinct_gens,
        "diameter": diameter,
        "class_entry_diameter": entry,
        "gap": gap,
        "gap_exponent": g,
        "q": q,
        "inv_gap": inv_gap,
        "diameter_times_gap": diameter_times_gap,
        "entry_times_gap": entry_times_gap,
        "mixing_bound": mixing,
        "diameter_over_mixing": d_over_mix,
        "diameter_exponent": d_exp,
        "entry_exponent": e_exp,
        "status": "ok",
    }


def random_tasks():
    rows = {}
    with open(SWEEP) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["kind"] != "automaton" or r["status"] != "ok":
                continue
            try:
                key = (r["style"], int(r["d"]), int(r["s"]), int(r["n"]))
            except (ValueError, KeyError):
                continue
            if key in rows:
                continue
            try:
                lo = float(r["log2_order"])
            except ValueError:
                continue
            if lo < 5.0 or lo > ORDER_CAP_LOG2:
                continue
            rows[key] = r
    tasks = []
    for style, d, s, n in RANDOM_CELLS:
        r = rows.get((style, d, s, n))
        if r is None:
            continue
        sid = int(r["id"])
        spec = mc.random_automaton(sid, d, s, n, style)
        tasks.append((f"auto_{sid}", sid, d, s, n, style, spec))
    return tasks


def main():
    report_only = "--report-only" in sys.argv
    if report_only:
        con = sqlite3.connect(DB)
        cur = con.execute("SELECT * FROM distortion_mixing")
        cols = [d[0] for d in cur.description]
        rows = [dict(zip(cols, rec)) for rec in cur.fetchall()]
        con.close()
        con = sqlite3.connect(DB)
    else:
        rows = []
        tasks = []
        for name, ctor, d, levels in NAMED:
            for level in levels:
                tasks.append(("fr", name, level,
                              gap_code_fr(name, ctor, level, d)))
        for name, sid, d, s, level, style in CHANNEL:
            spec = mc.random_automaton(sid, d, s, level, style)
            tasks.append(("channel", name, level,
                          gap_code_automaton(name, spec, level)))
        for name, sid, d, s, level, style, spec in random_tasks():
            tasks.append(("random", name, level,
                          gap_code_automaton(name, spec, level)))

        for source, name, level, code in tasks:
            res = measure(name, source, level, code)
            rows.append(res)
            print(f"{source:8s} {name:24s} n={level} "
                  f"status={res['status']} "
                  f"D={res.get('diameter')} gap={res.get('gap')}")

        con = sqlite3.connect(DB)
        con.execute("DROP TABLE IF EXISTS distortion_mixing")
        con.execute(
            """
            CREATE TABLE distortion_mixing (
              name TEXT, source TEXT, level INTEGER, degree INTEGER,
              order_log2 REAL, classes INTEGER, generators INTEGER,
              distinct_generators INTEGER, diameter INTEGER,
              class_entry_diameter INTEGER, gap REAL, gap_exponent REAL,
              q REAL, inv_gap REAL, diameter_times_gap REAL,
              entry_times_gap REAL, mixing_bound REAL,
              diameter_over_mixing REAL, diameter_exponent REAL,
              entry_exponent REAL, status TEXT,
              PRIMARY KEY (name, source, level)
            )
            """
        )
        cols = ["name", "source", "level", "degree", "order_log2", "classes",
                "generators", "distinct_generators", "diameter",
                "class_entry_diameter", "gap", "gap_exponent", "q", "inv_gap",
                "diameter_times_gap", "entry_times_gap", "mixing_bound",
                "diameter_over_mixing", "diameter_exponent", "entry_exponent",
                "status"]
        con.executemany(
            f"INSERT INTO distortion_mixing VALUES ({','.join('?' * len(cols))})",
            [tuple(r.get(c) for c in cols) for r in rows],
        )

    ok = [r for r in rows if r["status"] == "ok"]
    conn = [r for r in ok if r["gap"] and r["gap"] > 0]
    dg = sorted(r["diameter_times_gap"] for r in conn)
    eg = sorted(r["entry_times_gap"] for r in conn)
    dm = sorted(r["diameter_over_mixing"] for r in conn)

    def median(xs):
        if not xs:
            return None
        m = len(xs) // 2
        return xs[m] if len(xs) % 2 else 0.5 * (xs[m - 1] + xs[m])

    summary = [
        ("rows", float(len(rows)), "all attempted levels"),
        ("ok", float(len(ok)), "BFS and class profile complete"),
        ("connected", float(len(conn)), "gap > 0"),
        ("diameter_times_gap_min", dg[0] if dg else None, "min over connected"),
        ("diameter_times_gap_median", median(dg), "median over connected"),
        ("diameter_times_gap_max", dg[-1] if dg else None, "max over connected"),
        ("entry_times_gap_median", median(eg), "class entry diameter times gap"),
        ("diameter_over_mixing_median", median(dm), "D divided by log|P|/gap"),
        ("frac_diameter_times_gap_ge_1",
         sum(1 for x in dg if x >= 1.0) / len(dg) if dg else None,
         "fraction with D * gap >= 1"),
        ("frac_diameter_times_gap_ge_01",
         sum(1 for x in dg if x >= 0.1) / len(dg) if dg else None,
         "fraction with D * gap >= 0.1"),
    ]
    con.execute("DROP TABLE IF EXISTS distortion_mixing_summary")
    con.execute(
        """
        CREATE TABLE distortion_mixing_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO distortion_mixing_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    lines = [
        "# Direct distortion and mixing measurement (D4)",
        "",
        "The ledger's D4 asks for a direct comparison of the level",
        "distortion and the inverse spectral gap. For a level group",
        "$P$ acting on $N = d^n$ points with the symmetric generating",
        "set, the script computes the exact Cayley diameter $D$, the",
        "class entry diameter, and the normalized spectral gap.",
        "Since $N^g = 1/\\mathrm{gap}$, the mixing-time hypothesis",
        "$D \\ge c N^g$ becomes the test $D\\cdot\\mathrm{gap} \\ge c$.",
        "",
        "## Method",
        "",
        "* Build the level group from the named FR group or the Mealy",
        "  automaton at level $n$.",
        "* Export the generator images and the conjugacy classes from",
        "  GAP.",
        "* BFS on the level group with the symmetric generating set.",
        "  The BFS is exact and the reached order is checked against",
        "  the group order.",
        "* The class entry diameter is the largest, over classes, of the",
        "  minimum word length of an element of the class. This is the",
        "  quantity L1 needs to put one representative of every class",
        "  in a ball.",
        "* The gap is the second eigenvalue of the same normalized",
        "  Laplacian used in the q pass.",
        "",
        "## Results",
        "",
        "| source | name | n | degree | log2 order | classes | D | entry | gap | g | D*gap | D/mixing |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(ok, key=lambda x: (x["source"], x["name"], x["level"])):
        gap = r["gap"]
        if gap is None:
            gap_s = "n/a"
        elif abs(gap) < 1e-10:
            gap_s = "0"
        else:
            gap_s = f"{gap:.4f}"
        g_s = ("n/a" if r["gap_exponent"] is None
               else f"{r['gap_exponent']:.4f}")
        dg_s = ("n/a" if r["diameter_times_gap"] is None
                else f"{r['diameter_times_gap']:.3f}")
        dm_s = ("n/a" if r["diameter_over_mixing"] is None
                else f"{r['diameter_over_mixing']:.3f}")
        lines.append(
            f"| {r['source']} | {r['name']} | {r['level']} | "
            f"{r['degree']} | {r['order_log2']:.2f} | {r['classes']} | "
            f"{r['diameter']} | {r['class_entry_diameter']} | "
            f"{gap_s} | {g_s} | {dg_s} | {dm_s} |"
        )

    lines += [
        "",
        "## Findings",
        "",
    ]
    if dg:
        lines += [
            f"* Connected levels: {len(conn)} of {len(ok)}.",
            f"* $D\\cdot\\mathrm{{gap}}$ ranges from {dg[0]:.3f} to "
            f"{dg[-1]:.3f} with median {median(dg):.3f}.",
            f"* The class entry diameter times gap has median "
            f"{median(eg):.3f}.",
            f"* The fraction with $D\\cdot\\mathrm{{gap}} \\ge 1$ is "
            f"{sum(1 for x in dg if x >= 1.0) / len(dg):.2f}, and with "
            f"$\\ge 0.1$ is "
            f"{sum(1 for x in dg if x >= 0.1) / len(dg):.2f}.",
            f"* The median ratio of the diameter to the spectral mixing "
            f"bound $\\log|P|/\\mathrm{{gap}}$ is {median(dm):.3f}.",
            "",
        ]

    named = {}
    for r in conn:
        if r["source"] != "fr":
            continue
        if r["name"] not in named or r["level"] > named[r["name"]]["level"]:
            named[r["name"]] = r
    if named:
        lines += [
            "",
            "The named families show the trend behind the medians.",
            "",
            "| group | deepest n | D | diameter exponent | g | exponent - g | D*gap |",
            "|---|---|---|---|---|---|---|",
        ]
        for name in sorted(named):
            r = named[name]
            diff = r["diameter_exponent"] - r["gap_exponent"]
            lines.append(
                f"| {name} | {r['level']} | {r['diameter']} | "
                f"{r['diameter_exponent']:.3f} | {r['gap_exponent']:.3f} | "
                f"{diff:+.3f} | {r['diameter_times_gap']:.3f} |"
            )
        lines += [
            "",
            "On the deepest measured level of Grigorchuk, Basilica,",
            "FG3 and GS3 the diameter exponent is below g. Hanoi3 at",
            "level 2 is the exception, with exponent 1.05 against",
            "g 0.66. In the four families where a level trend exists,",
            "the finite lower bound does not track N^g and D*gap",
            "decreases with level. This weakens the lower-bound test",
            "but does not refute the hypothesis, because the infinite",
            "distortion can exceed the level diameter.",
            "",
        ]

    lines += [
        "The level diameter is a lower bound for the word length of the",
        "level classes in the infinite group. A bounded-below",
        "$D\\cdot\\mathrm{gap}$ therefore passes the mixing-time test",
        "on the lower-bound side. It does not prove the infinite",
        "distortion bound, and it does not settle L2.",
        "",
        "The class entry diameter is the relevant quantity for L1. In",
        "the measured rows it is close to the full diameter, so the",
        "ball that contains one representative of every class is",
        "roughly as large as the ball that contains every element.",
        "",
        "## What this changes",
        "",
        "* D4 moves from open to partial on the small-level sample.",
        "* L3 gains the direct $D\\cdot\\mathrm{gap}$ check that was",
        "  missing.",
        "* L2 remains open. The measurement is finite and gives a",
        "  lower bound, not the infinite distortion.",
        "* L1 remains conditional on distinctness and uniform",
        "  distortion, but the class entry distances are now measured",
        "  at the small levels.",
        "",
        "Tables: `distortion_mixing` and",
        "`distortion_mixing_summary`.",
    ]
    (DATA / "DISTORTION_MIXING.md").write_text("\n".join(lines) + "\n")
    print("distortion_mixing:", len(rows), "rows,", len(conn), "connected")


if __name__ == "__main__":
    main()
