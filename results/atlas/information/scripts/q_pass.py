#!/usr/bin/env python3
"""Compute the generating-set Gibbs heat capacity q on Monte Carlo samples.

The atlas q is the heat capacity of the uniform Laplacian on the
generating-set level action. For generator permutations P_i on N
points,

    L = I - (1/2k) sum_i (P_i + P_i^{-1}),
    q = Var(eigenvalues(L)).

This script selects automaton and named self-similar samples from
data/sweep/results.tsv, reconstructs the level action in GAP, computes
q exactly as gibbs_entropy.py does, and adds the distortion margin

    delta = q - alpha + iota.

It writes data/q_pass.tsv, data/q_pass.sqlite and data/Q_PASS.md.

Run now on a snapshot:
  python3 q_pass.py --now --max-samples 40 --workers 4

Wait for the sweep process to exit, then run:
  python3 q_pass.py --wait-pid 709272 --max-samples 800 --workers 8
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import random
import signal
import sqlite3
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED
from pathlib import Path

import numpy as np

import sweep_monte_carlo as mc

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
SWEEP = DATA / "sweep"
RESULTS = SWEEP / "results.tsv"
OUT = DATA / "q_pass.tsv"
OUT_DB = DATA / "q_pass.sqlite"
REPORT = DATA / "Q_PASS.md"
TMP = SWEEP / "tmp_q"
MAX_DEGREE = 256
TIMEOUT = 30

HEADER = [
    "id", "kind", "cell", "style", "name", "d", "s", "n", "status",
    "log2_order", "log2_order_prev", "log2_kernel", "log2_classes",
    "alpha", "iota", "ia", "prime", "seconds", "note",
]
FLOATS = [
    "log2_order", "log2_order_prev", "log2_kernel", "log2_classes",
    "alpha", "iota", "ia", "seconds",
]

FR_GROUPS = {
    "grigorchuk": "GrigorchukGroup",
    "basilica": "BasilicaGroup",
    "hanoi3": "HanoiGroup(3)",
    "fg3": "FabrykowskiGuptaGroups(3)",
    "gs3": "GuptaSidkiGroups(3)",
}

PRELUDE = r"""
LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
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


def read_rows():
    if not RESULTS.exists():
        return []
    rows = []
    with RESULTS.open() as fh:
        reader = csv.reader(fh, delimiter="\t")
        header = next(reader, None)
        if header is None:
            return []
        for parts in reader:
            if len(parts) != len(HEADER):
                continue
            row = dict(zip(HEADER, parts))
            try:
                row["id"] = int(row["id"])
            except ValueError:
                continue
            for key in FLOATS:
                v = row.get(key, "")
                row[key] = float(v) if v not in ("", "None") else None
            for key in ("d", "s", "n", "prime"):
                try:
                    row[key] = int(row.get(key, 0) or 0)
                except ValueError:
                    row[key] = 0
            rows.append(row)
    return rows


def gap_automaton(spec):
    outs = "[" + ",".join(
        "PermList([" + ",".join(str(x) for x in p) + "])"
        for p in spec["outs"]
    ) + "]"
    return PRELUDE + rf"""
name := "{spec['name']}";;
d := {spec['d']};; s := {spec['s']};; n := {spec['n']};;
trans := {spec['trans']};;
outs := {outs};;
gs := List([1..s], i -> MealyElement(trans,outs,i));;
gens := List(gs, g -> ActivityPerm(g,n));;
degree := d^n;;
for i in [1..s] do
  Print("ACT\t",name,"\t",degree,"\t",n,"\t",i,"\t",
        JoinL(List(ListPerm(gens[i],degree),String),","),"\n");
od;
QUIT;
"""


def gap_fr(spec):
    return PRELUDE + rf"""
name := "{spec['name']}";; n := {spec['n']};;
G := {spec['group']};;
e := EpimorphismPermGroup(G,n);; p := Image(e);;
degree := DegreeAction(p);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;
for i in [1..Length(gens)] do
  Print("ACT\t",name,"\t",degree,"\t",n,"\t",i,"\t",
        JoinL(List(ListPerm(gens[i],degree),String),","),"\n");
od;
QUIT;
"""


def spectral_stats(perms, N):
    k = len(perms)
    theta = 1.0 / k
    L = np.eye(N, dtype=np.float64)
    idx = np.arange(N)
    for p in perms:
        L[p, idx] -= 0.5 * theta
        L[idx, p] -= 0.5 * theta
    vals = np.linalg.eigvalsh(L)
    q = float(np.var(vals))
    gap = float(vals[1]) if N > 1 else 0.0
    g = (
        -math.log(gap) / math.log(N)
        if gap > 0 and N > 1 else None
    )
    return q, gap, g


def reconstruct(row):
    if row["kind"] == "automaton":
        if row["name"].startswith("aleshin"):
            return mc.aleshin_spec(row["n"])
        return mc.random_automaton(
            row["id"], row["d"], row["s"], row["n"], row["style"]
        )
    if row["kind"] == "fr":
        parts = row["name"].split("_")
        # fr_<group>_n<level>
        group_key = parts[1]
        group = FR_GROUPS.get(group_key)
        if group is None:
            return None
        return {
            "kind": "fr", "group": group, "n": row["n"],
            "name": row["name"],
        }
    return None


def run_one(row):
    spec = reconstruct(row)
    if spec is None:
        return {**row, "q": None, "degree": None, "generators": None,
                "gap": None, "gap_exponent": None, "q_le_g": 0,
                "status_q": "unsupported"}
    if spec["kind"] == "automaton":
        if spec["d"] ** spec["n"] > MAX_DEGREE:
            return {**row, "q": None, "degree": spec["d"] ** spec["n"],
                    "generators": spec["s"], "gap": None,
                    "gap_exponent": None, "q_le_g": 0,
                    "status_q": "degree_cap"}
        text = gap_automaton(spec)
    else:
        text = gap_fr(spec)
    path = TMP / f"{row['name']}.g"
    path.write_text(text)
    try:
        proc = subprocess.run(
            ["timeout", str(TIMEOUT), "gap", "-q", str(path)],
            capture_output=True, text=True, timeout=TIMEOUT + 5,
        )
        perms = {}
        degree = None
        for line in (proc.stdout or "").splitlines():
            if not line.startswith("ACT\t"):
                continue
            parts = line.split("\t")
            if len(parts) < 6:
                continue
            _, name, deg, n, gen, images = parts[:6]
            degree = int(deg)
            perms[int(gen)] = [int(x) - 1 for x in images.split(",")]
        if not perms:
            return {**row, "q": None, "degree": degree,
                    "generators": None, "gap": None,
                    "gap_exponent": None, "q_le_g": 0,
                    "status_q": "timeout" if proc.returncode == 124
                    else "no_act"}
        gens = [perms[i] for i in sorted(perms)]
        if any(len(p) != degree for p in gens):
            return {**row, "q": None, "degree": degree,
                    "generators": len(gens), "gap": None,
                    "gap_exponent": None, "q_le_g": 0,
                    "status_q": "bad_perm"}
        q, gap, g = spectral_stats(gens, degree)
        delta = q - row["alpha"] + row["iota"]
        q_le_g = 1 if (g is not None and q <= g) else 0
        return {**row, "q": q, "degree": degree,
                "generators": len(gens), "delta": delta,
                "gap": gap, "gap_exponent": g,
                "q_le_g": q_le_g, "status_q": "ok"}
    except subprocess.TimeoutExpired:
        return {**row, "q": None, "degree": None, "generators": None,
                "gap": None, "gap_exponent": None, "q_le_g": 0,
                "status_q": "timeout"}
    except Exception as exc:  # noqa: BLE001
        return {**row, "q": None, "degree": None, "generators": None,
                "gap": None, "gap_exponent": None, "q_le_g": 0,
                "status_q": f"error:{type(exc).__name__}"}
    finally:
        try:
            path.unlink()
        except OSError:
            pass


def select_rows(rows, max_samples, seed=20261212):
    def degree(row):
        if row["kind"] == "automaton":
            if row["name"].startswith("aleshin"):
                return 2 ** row["n"]
            return row["d"] ** row["n"]
        if row["kind"] == "fr":
            return 2 ** row["n"]  # only a filter, GAP returns the true degree
        return None

    ok = [
        r for r in rows
        if r["status"] == "ok" and r["alpha"] is not None
        and r["iota"] is not None and r["kind"] in ("automaton", "fr")
    ]
    fr = [r for r in ok if r["kind"] == "fr"]
    auto = [r for r in ok if r["kind"] == "automaton"]
    auto = [r for r in auto if (degree(r) or 10 ** 9) <= MAX_DEGREE]
    # stratify by (d,s,n,style) so the q pass is not one cell
    by_cell = defaultdict(list)
    for r in auto:
        by_cell[(r["d"], r["s"], r["n"], r["style"])].append(r)
    rng = random.Random(seed)
    chosen = list(fr)
    cells = sorted(by_cell)
    rng.shuffle(cells)
    while len(chosen) < max_samples and cells:
        progressed = False
        for cell in cells:
            if len(chosen) >= max_samples:
                break
            pool = by_cell[cell]
            if pool:
                chosen.append(pool.pop(rng.randrange(len(pool))))
                progressed = True
        if not progressed:
            break
    return chosen


def write_outputs(results):
    ok = [r for r in results if r.get("status_q") == "ok"]
    with OUT.open("w", newline="") as fh:
        writer = csv.writer(fh, delimiter="\t")
        writer.writerow([
            "name", "kind", "style", "d", "s", "n", "prime",
            "log2_order", "log2_classes", "alpha", "iota", "q",
            "gap", "gap_exponent", "q_le_g",
            "degree", "generators", "delta", "status_q",
        ])
        for r in results:
            writer.writerow([
                r["name"], r["kind"], r["style"], r["d"], r["s"],
                r["n"], r["prime"], r.get("log2_order"),
                r.get("log2_classes"), r.get("alpha"), r.get("iota"),
                r.get("q"), r.get("gap"), r.get("gap_exponent"),
                r.get("q_le_g"), r.get("degree"), r.get("generators"),
                r.get("delta"), r.get("status_q"),
            ])

    con = sqlite3.connect(OUT_DB)
    con.execute("DROP TABLE IF EXISTS q_pass")
    con.execute(
        """
        CREATE TABLE q_pass (
          name TEXT PRIMARY KEY, kind TEXT, style TEXT,
          d INTEGER, s INTEGER, n INTEGER, prime INTEGER,
          log2_order REAL, log2_classes REAL, alpha REAL, iota REAL,
          q REAL, gap REAL, gap_exponent REAL, q_le_g INTEGER,
          degree INTEGER, generators INTEGER, delta REAL,
          status_q TEXT
        )
        """
    )
    con.executemany(
        "INSERT OR REPLACE INTO q_pass VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        [(
            r["name"], r["kind"], r["style"], r["d"], r["s"], r["n"],
            r["prime"], r.get("log2_order"), r.get("log2_classes"),
            r.get("alpha"), r.get("iota"), r.get("q"),
            r.get("gap"), r.get("gap_exponent"), r.get("q_le_g"),
            r.get("degree"), r.get("generators"), r.get("delta"),
            r.get("status_q"),
        ) for r in results],
    )
    con.execute("DROP TABLE IF EXISTS q_pass_summary")
    con.execute(
        "CREATE TABLE q_pass_summary (item TEXT PRIMARY KEY, value TEXT)"
    )
    summary = [
        ("attempts", str(len(results))),
        ("ok", str(len(ok))),
        ("ok_fraction", f"{len(ok) / max(len(results), 1):.6f}"),
    ]
    if ok:
        deltas = np.array([r["delta"] for r in ok])
        qs = np.array([r["q"] for r in ok])
        summary += [
            ("q_mean", f"{float(qs.mean()):.6f}"),
            ("q_median", f"{float(np.median(qs)):.6f}"),
            ("delta_mean", f"{float(deltas.mean()):.6f}"),
            ("delta_positive_fraction",
             f"{float(np.mean(deltas > 0)):.6f}"),
        ]
        gaps = [r["gap"] for r in ok if r.get("gap") is not None]
        gs = [r["gap_exponent"] for r in ok
              if r.get("gap_exponent") is not None]
        qle = [r["q_le_g"] for r in ok]
        summary += [
            ("gap_mean", f"{float(np.mean(gaps)):.6f}" if gaps else "-"),
            ("gap_exponent_mean",
             f"{float(np.mean(gs)):.6f}" if gs else "-"),
            ("q_le_g_fraction",
             f"{float(np.mean(qle)):.6f}" if qle else "-"),
        ]
    con.executemany("INSERT INTO q_pass_summary VALUES (?,?)", summary)
    con.commit()
    con.close()

    by_kind = defaultdict(list)
    for r in ok:
        by_kind[r["kind"]].append(r)
    lines = [
        "# The q pass on the Monte Carlo sweep",
        "",
        "The generating-set heat capacity `q` is computed exactly as in",
        "`gibbs_entropy.py`: the uniform Laplacian of the level action,",
        "`q = Var(eigenvalues(L))`. The distortion margin is",
        "`delta = q - alpha + iota`.",
        "",
        f"* {len(results)} samples attempted, {len(ok)} with q.",
    ]
    if ok:
        qs = np.array([r["q"] for r in ok])
        deltas = np.array([r["delta"] for r in ok])
        lines += [
            f"* q mean {qs.mean():.3f}, median {np.median(qs):.3f}.",
            f"* delta mean {deltas.mean():+.3f}, positive at "
            f"{np.mean(deltas > 0):.0%}.",
            f"* gap exponent g mean "
            f"{np.mean([r['gap_exponent'] for r in ok if r.get('gap_exponent') is not None]):.3f}, "
            f"q <= g at {np.mean([r['q_le_g'] for r in ok]):.0%}.",
            "",
            "| kind | samples | mean q | mean gap | mean g | q<=g | mean delta | positive |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for kind in sorted(by_kind):
            rs = by_kind[kind]
            gs = [r["gap_exponent"] for r in rs
                  if r.get("gap_exponent") is not None]
            lines.append(
                f"| {kind} | {len(rs)} | "
                f"{np.mean([r['q'] for r in rs]):.3f} | "
                f"{np.mean([r['gap'] for r in rs]):.3f} | "
                f"{np.mean(gs) if gs else float('nan'):.3f} | "
                f"{np.mean([r['q_le_g'] for r in rs]):.0%} | "
                f"{np.mean([r['delta'] for r in rs]):+.3f} | "
                f"{np.mean([r['delta'] > 0 for r in rs]):.0%} |"
            )
        lines += [
            "",
            "Top positive margins:",
            "",
            "| name | kind | alpha | iota | q | gap | g | delta | degree |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for r in sorted(ok, key=lambda x: x["delta"],
                        reverse=True)[:15]:
            g = r.get("gap_exponent")
            lines.append(
                f"| {r['name']} | {r['kind']} | {r['alpha']:.3f} | "
                f"{r['iota']:.3f} | {r['q']:.3f} | "
                f"{r.get('gap', float('nan')):.3f} | "
                f"{g if g is not None else float('nan'):.3f} | "
                f"{r['delta']:+.3f} | {r['degree']} |"
            )
    lines += [
        "",
        "The atlas reference values are branch q 0.299, automata q 0.282,",
        "Grigorchuk q 0.285, towers q 0.043. The pass checks whether the",
        "new self-similar and pro-p levels land in the same margin regions.",
        "",
        "Tables: `q_pass`, `q_pass_summary` in `data/q_pass.sqlite`.",
    ]
    REPORT.write_text("\n".join(lines) + "\n")
    print(f"q_pass: {len(results)} samples, {len(ok)} with q")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--now", action="store_true")
    ap.add_argument("--wait-pid", type=int, default=None)
    ap.add_argument("--max-samples", type=int, default=400)
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    if args.wait_pid is not None:
        print(f"waiting for pid {args.wait_pid}", flush=True)
        while True:
            try:
                os.kill(args.wait_pid, 0)
            except OSError:
                break
            time.sleep(30)
        print("sweep process gone, starting q pass", flush=True)
    elif not args.now:
        print("use --now or --wait-pid", flush=True)

    SWEEP.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    rows = read_rows()
    selected = select_rows(rows, args.max_samples)
    print(f"selected {len(selected)} samples", flush=True)
    if not selected:
        return
    results = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        inflight = {}
        for row in selected:
            fut = pool.submit(run_one, row)
            inflight[fut] = row
        done_count = 0
        while inflight:
            done, _ = wait(
                list(inflight), timeout=5,
                return_when=FIRST_COMPLETED,
            )
            for fut in done:
                inflight.pop(fut)
                try:
                    results.append(fut.result())
                except Exception as exc:  # noqa: BLE001
                    results.append({"q": None, "status_q": str(exc)})
                done_count += 1
                if done_count % 25 == 0:
                    print(f"  {done_count}/{len(selected)}", flush=True)
    write_outputs(results)


if __name__ == "__main__":
    main()
