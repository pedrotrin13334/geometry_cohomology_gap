#!/usr/bin/env python3
"""Overnight adaptive Monte Carlo sweep of diverse group classes.

The sweep samples groups and levels from several classes:

  automaton     random Mealy automata over d letters with s states,
                at tree level n.  Styles: uniform, single, mixed,
                affine, permutation, constant.
  presentation  random finitely presented groups with r generators
                and m relators of length L, at the p-class c
                quotient of the lower p-central series.
  perm          random permutation groups on m points with g
                generators, at the coset action of a point
                stabilizer.
  fr            named self-similar groups at fixed levels
                (Grigorchuk, Basilica, Hanoi, Gupta-Sidki,
                Fabrykowski-Gupta, Aleshin).
  wreath        exact C_m wr S_n points from the class-number
                formula, used as a theory reference.

The allocator is a Monte Carlo bandit over cells.  Each cell is a
tuple of class parameters.  Cells with a high yield of feasible,
nontrivial groups get more samples.  The frontier expands one step at
a time, from smaller to larger degree, level, state count, relator
count and p-class, only when the parent cell is feasible.  This keeps
the sweep general without wasting time on cells that always exceed the
order cap.

Feasibility caps: degree <= 256, order <= 3000, kernel <= 300,
per-sample wall time <= 25 s.

Results are appended to data/sweep/results.tsv after every sample, so
the sweep is resumable.  The finalizer writes data/sweep.sqlite,
data/SWEEP_REPORT.md, and optionally feeds a curated subset into
campaign_level as tier 15.

Usage:
  python3 sweep_monte_carlo.py --hours 8 --workers 8
  python3 sweep_monte_carlo.py --hours 0.02 --max-samples 40 --workers 4
  python3 sweep_monte_carlo.py --resume --hours 8 --workers 8

Stop early by creating data/sweep/stop.
"""

from __future__ import annotations

import argparse
import csv
import json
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

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
SWEEP = DATA / "sweep"
TMP = SWEEP / "tmp"
RESULTS = SWEEP / "results.tsv"
STATE = SWEEP / "state.json"
PROGRESS = SWEEP / "progress.log"
STOP = SWEEP / "stop"
DB = DATA / "sweep.sqlite"

ORDER_CAP = 3000
KERNEL_CAP = 300
DEGREE_CAP = 256
TIMEOUT = 25


def prime_power(order):
    """Return the prime if order is a prime power, else 0."""
    if order is None or order < 2:
        return 0
    n = int(round(order))
    if n < 2:
        return 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        q = n
        while q % p == 0:
            q //= p
        if q == 1:
            return p
    return 0


GAP_PRELUDE = r"""
LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
SetPrintFormattingStatus("*stdout*", false);;
Log2Bits := x -> Log(1.0*x)/Log(2.0);;
ActionDefects := function(E,N)
    local eltsN,posN,pi,Q,perms,q,r,perm,aimg,i;
    eltsN := Elements(N);
    posN := NewDictionary(eltsN,true);
    for i in [1..Length(eltsN)] do AddDictionary(posN,eltsN[i],i); od;
    pi := NaturalHomomorphismByNormalSubgroup(E,N);
    Q := Image(pi);
    perms := [];
    for q in GeneratorsOfGroup(Q) do
        r := PreImagesRepresentative(pi,q);
        perm := PermList(List(eltsN,n -> LookupDictionary(posN,r*n*r^-1)));
        Add(perms,perm);
    od;
    aimg := Group(perms);
    return Log2Bits(Size(aimg));
end;;
Finish := function(name,ord,ord1,ker,k,ia,status)
    Print("MC\t",name,"\t",ord,"\t",ord1,"\t",ker,"\t",k,"\t",ia,"\t",status,"\n");
end;;
"""


# ---------------------------------------------------------------------------
# random specifications
# ---------------------------------------------------------------------------

def random_perm(rng, d):
    p = list(range(1, d + 1))
    rng.shuffle(p)
    return p


def random_automaton(sid, d, s, n, style):
    rng = random.Random(202612120003 + sid)
    if style == "affine" and s >= 2:
        a = rng.randint(1, s - 1)
        while math.gcd(a, s) != 1:
            a = rng.randint(1, s - 1)
        b = rng.randint(0, s - 1)
        trans = [
            [((a * x + b) % s) + 1 for x in range(s)]
            for _ in range(d)
        ]
        trans = [[trans[j][i] for j in range(d)] for i in range(s)]
    elif style == "permutation":
        perms = [random_perm(rng, s) for _ in range(d)]
        trans = [[perms[j][i] for j in range(d)] for i in range(s)]
    elif style == "constant":
        anchors = [rng.randint(1, s) for _ in range(d)]
        trans = [[anchors[j] for j in range(d)] for _ in range(s)]
    else:
        trans = [
            [rng.randint(1, s) for _ in range(d)] for _ in range(s)
        ]

    if style == "uniform":
        outs = [random_perm(rng, d) for _ in range(s)]
    elif style == "single":
        outs = [list(range(1, d + 1)) for _ in range(s)]
        idx = rng.randrange(s)
        outs[idx] = random_perm(rng, d)
    elif style == "mixed":
        outs = []
        for _ in range(s):
            if rng.random() < 0.5:
                outs.append(random_perm(rng, d))
            else:
                outs.append(list(range(1, d + 1)))
    elif style == "constant":
        outs = [random_perm(rng, d) for _ in range(s)]
    else:
        outs = [random_perm(rng, d) for _ in range(s)]

    return {
        "kind": "automaton",
        "style": style,
        "d": d, "s": s, "n": n,
        "trans": trans, "outs": outs,
        "name": f"auto_{sid:06d}",
        "cell": f"auto_d{d}_s{s}_n{n}_{style}",
    }


def random_presentation(sid, r, m, L, p, c):
    rng = random.Random(202612120007 + sid)
    rels = []
    for _ in range(m):
        toks = []
        for _ in range(L):
            g = rng.randint(1, r)
            inv = "^-1" if rng.random() < 0.5 else ""
            toks.append(f"F.{g}{inv}")
        rels.append("*".join(toks))
    return {
        "kind": "presentation",
        "style": "pquot",
        "r": r, "m": m, "L": L, "p": p, "c": c,
        "d": 0, "s": 0, "n": c,
        "rels": rels,
        "name": f"pres_{sid:06d}",
        "cell": f"pres_r{r}_m{m}_L{L}_p{p}_c{c}",
    }


def random_permgroup(sid, m, g):
    rng = random.Random(202612120011 + sid)
    gens = [random_perm(rng, m) for _ in range(g)]
    return {
        "kind": "perm",
        "style": "coset",
        "perm_m": m, "perm_g": g,
        "d": m, "s": g, "n": 0,
        "gens": gens,
        "name": f"perm_{sid:06d}",
        "cell": f"perm_m{m}_g{g}",
    }


def fr_spec(name, group, n):
    return {
        "kind": "fr",
        "style": "named",
        "group": group,
        "n": n,
        "name": f"fr_{name}_n{n}",
        "cell": f"fr_{name}_n{n}",
        "d": 0, "s": 0,
    }


def aleshin_spec(n):
    return {
        "kind": "automaton",
        "style": "aleshin",
        "d": 2, "s": 3, "n": n,
        "trans": [[3, 2], [2, 3], [1, 1]],
        "outs": [[2, 1], [2, 1], [1, 2]],
        "name": f"aleshin_n{n}",
        "cell": f"aleshin_n{n}",
    }


def wreath_rows(mmax=20, nmax=15):
    from sympy import partition
    rows = []
    for m in range(2, mmax + 1):
        p = [int(partition(j)) for j in range(nmax + 1)]
        poly = [0] * (nmax + 1)
        poly[0] = 1
        for _ in range(m):
            new = [0] * (nmax + 1)
            for i in range(nmax + 1):
                if poly[i] == 0:
                    continue
                for j in range(nmax + 1 - i):
                    new[i + j] += poly[i] * p[j]
            poly = new
        for n in range(2, nmax + 1):
            k = poly[n]
            log_order = n * math.log2(m) + math.lgamma(n + 1) / math.log(2)
            alpha = math.log2(k) / log_order
            iota = (math.lgamma(n + 1) / math.log(2)) / log_order
            rows.append({
                "kind": "wreath",
                "style": "exact",
                "d": m, "s": n, "n": 0,
                "name": f"wreath_m{m}_n{n}",
                "cell": f"wreath_m{m}_n{n}",
                "status": "ok",
                "log2_order": log_order,
                "log2_order_prev": None,
                "log2_kernel": None,
                "log2_classes": math.log2(k),
                "alpha": alpha,
                "iota": iota,
                "ia": None,
                "prime": 0,
                "seconds": 0.0,
                "note": "",
            })
    return rows


# ---------------------------------------------------------------------------
# GAP scripts
# ---------------------------------------------------------------------------

def gap_automaton(spec):
    outs = "[" + ",".join(
        "PermList([" + ",".join(str(x) for x in p) + "])"
        for p in spec["outs"]
    ) + "]"
    return GAP_PRELUDE + f"""
Run := function()
    local name,d,s,n,trans,outs,gs,gensn,gensn1,pn,pn1,ord,pi,N,ker,ia,k;
    name := "{spec['name']}";
    d := {spec['d']}; s := {spec['s']}; n := {spec['n']};
    trans := {spec['trans']};
    outs := {outs};
    gs := List([1..s], i -> MealyElement(trans,outs,i));
    gensn := List(gs, g -> ActivityPerm(g,n));
    gensn1 := List(gs, g -> ActivityPerm(g,n-1));
    pn := Group(gensn); pn1 := Group(gensn1); ord := Size(pn);
    if ord < 2 then Finish(name,ord,0,0,0,0,"trivial"); return; fi;
    if ord > {ORDER_CAP} then Finish(name,ord,0,0,0,0,"order_cap"); return; fi;
    pi := GroupHomomorphismByImagesNC(pn,pn1,gensn,gensn1); N := Kernel(pi);
    ker := Size(N);
    if ker > {KERNEL_CAP} then Finish(name,ord,Size(pn1),ker,0,0,"kernel_cap"); return; fi;
    ia := ActionDefects(pn,N); k := NrConjugacyClasses(pn);
    Finish(name,ord,Size(pn1),ker,k,ia,"ok");
end;;
Run();;
QUIT;
"""


def gap_fr(spec):
    return GAP_PRELUDE + f"""
Run := function()
    local name,n,G,e,pn,ord,e1,pn1,gensn,gensn1,pi,N,ker,ia,k;
    name := "{spec['name']}"; n := {spec['n']};
    G := {spec['group']};
    e := EpimorphismPermGroup(G,n); pn := Image(e); ord := Size(pn);
    if ord < 2 then Finish(name,ord,0,0,0,0,"trivial"); return; fi;
    if ord > {ORDER_CAP} then Finish(name,ord,0,0,0,0,"order_cap"); return; fi;
    e1 := EpimorphismPermGroup(G,n-1); pn1 := Image(e1);
    gensn := List(GeneratorsOfGroup(G), g -> Image(e,g));
    gensn1 := List(GeneratorsOfGroup(G), g -> Image(e1,g));
    pi := GroupHomomorphismByImagesNC(pn,pn1,gensn,gensn1);
    N := Kernel(pi); ker := Size(N);
    if ker > {KERNEL_CAP} then Finish(name,ord,Size(pn1),ker,0,0,"kernel_cap"); return; fi;
    ia := ActionDefects(pn,N); k := NrConjugacyClasses(pn);
    Finish(name,ord,Size(pn1),ker,k,ia,"ok");
end;;
Run();;
QUIT;
"""


def gap_presentation(spec):
    rels = "[" + ",".join(spec["rels"]) + "]"
    return GAP_PRELUDE + f"""
Run := function()
    local name,r,p,c,F,G,epi,Q,ord,epi1,Q1,gensQ,imgs,pi,N,ker,ia,k;
    name := "{spec['name']}"; r := {spec['r']}; p := {spec['p']}; c := {spec['c']};
    F := FreeGroup(r);
    G := F / {rels};
    epi := EpimorphismPGroup(G,p,c);
    if epi = fail then Finish(name,0,0,0,0,0,"pquot_fail"); return; fi;
    Q := Image(epi); ord := Size(Q);
    if ord < 2 then Finish(name,ord,0,0,0,0,"trivial"); return; fi;
    if ord > {ORDER_CAP} then Finish(name,ord,0,0,0,0,"order_cap"); return; fi;
    epi1 := EpimorphismPGroup(G,p,c-1); Q1 := Image(epi1);
    gensQ := GeneratorsOfGroup(Q);
    imgs := List(gensQ, q -> Image(epi1, PreImagesRepresentative(epi,q)));
    pi := GroupHomomorphismByImagesNC(Q,Q1,gensQ,imgs);
    N := Kernel(pi); ker := Size(N);
    if ker > {KERNEL_CAP} then Finish(name,ord,Size(Q1),ker,0,0,"kernel_cap"); return; fi;
    ia := ActionDefects(Q,N); k := NrConjugacyClasses(Q);
    Finish(name,ord,Size(Q1),ker,k,ia,"ok");
end;;
Run();;
QUIT;
"""


def gap_perm(spec):
    gstr = "[" + ",".join(
        "PermList([" + ",".join(str(x) for x in p) + "])"
        for p in spec["gens"]
    ) + "]"
    return GAP_PRELUDE + f"""
Run := function()
    local name,m,gens,P,ord,H,N,ker,ia,k;
    name := "{spec['name']}"; m := {spec['perm_m']};
    gens := {gstr};
    P := Group(gens); ord := Size(P);
    if ord < 2 then Finish(name,ord,0,0,0,0,"trivial"); return; fi;
    if ord > {ORDER_CAP} then Finish(name,ord,0,0,0,0,"order_cap"); return; fi;
    H := Stabilizer(P,1); N := Core(P,H); ker := Size(N);
    if ker > {KERNEL_CAP} then Finish(name,ord,ord,ker,0,0,"kernel_cap"); return; fi;
    ia := ActionDefects(P,N); k := NrConjugacyClasses(P);
    Finish(name,ord,ord,ker,k,ia,"ok");
end;;
Run();;
QUIT;
"""


def gap_script(spec):
    if spec["kind"] in ("automaton",):
        return gap_automaton(spec)
    if spec["kind"] == "fr":
        return gap_fr(spec)
    if spec["kind"] == "presentation":
        return gap_presentation(spec)
    if spec["kind"] == "perm":
        return gap_perm(spec)
    raise ValueError(spec["kind"])


# ---------------------------------------------------------------------------
# worker
# ---------------------------------------------------------------------------

def run_sample(spec, order_cap=ORDER_CAP, kernel_cap=KERNEL_CAP,
               timeout=TIMEOUT):
    if spec["kind"] == "wreath":
        return spec
    t0 = time.time()
    text = gap_script(spec)
    path = TMP / f"{spec['name']}.g"
    path.write_text(text)
    try:
        proc = subprocess.run(
            ["timeout", str(timeout), "gap", "-q", str(path)],
            capture_output=True, text=True, timeout=timeout + 5,
        )
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
        parsed = None
        for line in stdout.splitlines():
            if line.startswith("MC\t"):
                parts = line.split("\t")
                if len(parts) >= 8:
                    parsed = parts
                    break
        if parsed is None:
            status = "timeout" if proc.returncode == 124 else "error"
            note = (stderr or stdout)[-300:].replace("\n", " ")
            return {
                **spec, "status": status, "log2_order": None,
                "log2_order_prev": None, "log2_kernel": None,
                "log2_classes": None, "alpha": None, "iota": None,
                "ia": None, "prime": 0,
                "seconds": time.time() - t0, "note": note,
            }
        _, name, ord_s, ord1_s, ker_s, k_s, ia_s, status = parsed[:8]
        order = float(ord_s)
        order1 = float(ord1_s)
        kernel = float(ker_s)
        classes = float(k_s)
        ia = float(ia_s) if ia_s not in ("0", "") else None
        log2_order = math.log2(order) if order > 0 else None
        log2_order_prev = math.log2(order1) if order1 > 0 else None
        log2_kernel = math.log2(kernel) if kernel > 0 else None
        log2_classes = math.log2(classes) if classes > 0 else None
        alpha = None
        iota = None
        if status == "ok" and log2_order and log2_classes is not None:
            alpha = log2_classes / log2_order
        if status == "ok" and log2_order and ia is not None:
            iota = ia / log2_order
        return {
            **spec, "status": status,
            "log2_order": log2_order,
            "log2_order_prev": log2_order_prev,
            "log2_kernel": log2_kernel,
            "log2_classes": log2_classes,
            "alpha": alpha, "iota": iota, "ia": ia,
            "prime": prime_power(order) if status == "ok" else 0,
            "seconds": time.time() - t0, "note": "",
        }
    except subprocess.TimeoutExpired:
        return {
            **spec, "status": "timeout", "log2_order": None,
            "log2_order_prev": None, "log2_kernel": None,
            "log2_classes": None, "alpha": None, "iota": None,
            "ia": None, "prime": 0,
            "seconds": time.time() - t0, "note": "wall timeout",
        }
    except Exception as exc:  # noqa: BLE001
        return {
            **spec, "status": "error", "log2_order": None,
            "log2_order_prev": None, "log2_kernel": None,
            "log2_classes": None, "alpha": None, "iota": None,
            "ia": None, "prime": 0,
            "seconds": time.time() - t0,
            "note": f"{type(exc).__name__}: {exc}"[:300],
        }
    finally:
        try:
            path.unlink()
        except OSError:
            pass


# ---------------------------------------------------------------------------
# adaptive allocator
# ---------------------------------------------------------------------------

AUTO_STYLES = ["single", "uniform", "mixed", "affine",
               "permutation", "constant"]
AUTO_SEED = [
    (2, 2, 2, "single"), (2, 3, 2, "single"),
    (2, 3, 3, "single"), (2, 4, 3, "single"),
    (2, 2, 2, "uniform"), (2, 3, 2, "uniform"),
    (3, 2, 2, "single"), (3, 2, 2, "uniform"),
    (2, 3, 2, "mixed"), (2, 2, 3, "affine"),
    (2, 3, 3, "permutation"), (3, 2, 2, "mixed"),
    (2, 5, 2, "single"), (3, 3, 2, "single"),
    (4, 2, 2, "single"), (2, 4, 4, "single"),
]
PRES_SEED = [
    (2, 2, 4, 2, 2), (2, 2, 4, 2, 3),
    (2, 3, 5, 2, 3), (3, 2, 5, 2, 2),
    (2, 2, 4, 3, 2), (2, 2, 5, 5, 2),
    (2, 2, 4, 7, 2), (3, 2, 6, 7, 3),
    (2, 3, 5, 2, 5),
]
PERM_SEED = [(5, 2), (6, 2), (7, 2), (6, 3)]


def auto_next(cell):
    d, s, n, style = cell
    out = []
    if d ** (n + 1) <= DEGREE_CAP:
        out.append((d, s, n + 1, style))
    if s < 5:
        out.append((d, s + 1, n, style))
    if d < 5 and (d + 1) ** n <= DEGREE_CAP:
        out.append((d + 1, s, n, style))
    for other in AUTO_STYLES:
        if other != style:
            out.append((d, s, n, other))
    return out


def pres_next(cell):
    r, m, L, p, c = cell
    out = []
    if c < 6:
        out.append((r, m, L, p, c + 1))
    if m < 4:
        out.append((r, m + 1, L, p, c))
    if L < 8:
        out.append((r, m, L + 1, p, c))
    if r < 4:
        out.append((r + 1, m, L, p, c))
    for pp in (2, 3, 5):
        if pp != p:
            out.append((r, m, L, pp, c))
    return out


def perm_next(cell):
    m, g = cell
    out = []
    if m < 8:
        out.append((m + 1, g))
    if g < 4:
        out.append((m, g + 1))
    return out


class Allocator:
    def __init__(self, seed=12345):
        self.rng = random.Random(seed)
        self.stats = defaultdict(lambda: {
            "n": 0, "ok": 0, "trivial": 0, "order_cap": 0,
            "kernel_cap": 0, "timeout": 0, "error": 0,
            "sum_alpha": 0.0, "sum_iota": 0.0,
        })
        self.class_totals = defaultdict(int)
        self.active = set()
        for cell in AUTO_SEED:
            self.active.add(("automaton",) + cell)
        for cell in PRES_SEED:
            self.active.add(("presentation",) + cell)
        for cell in PERM_SEED:
            self.active.add(("perm",) + cell)
        self.expansion_threshold = 20

    def update(self, cell, result):
        st = self.stats[cell]
        st["n"] += 1
        status = result.get("status", "error")
        if status in st:
            st[status] += 1
        else:
            st["error"] += 1
        if status == "ok":
            if result.get("alpha") is not None:
                st["sum_alpha"] += result["alpha"]
            if result.get("iota") is not None:
                st["sum_iota"] += result["iota"]
        kind = cell[0]
        self.class_totals[kind] += 1

    def score(self, cell):
        st = self.stats[cell]
        if st["n"] == 0:
            return 2.0
        success = st["ok"] / st["n"]
        total = max(sum(self.class_totals.values()), 2)
        return success + 0.55 * math.sqrt(math.log(total) / st["n"])

    def choose(self):
        total = max(sum(self.class_totals.values()), 1)
        shares = {"automaton": 0.50, "presentation": 0.35, "perm": 0.05}
        for kind, share in shares.items():
            cells = [c for c in self.active if c[0] == kind]
            if not cells:
                continue
            if self.class_totals[kind] / total < share:
                return self.rng.choice(cells)
        if self.rng.random() < 0.12:
            return self.rng.choice(list(self.active))
        return max(self.active, key=self.score)

    def expand(self):
        added = 0
        for cell in list(self.active):
            st = self.stats[cell]
            if st["n"] < self.expansion_threshold:
                continue
            if st["ok"] / st["n"] < 0.10:
                continue
            if st["order_cap"] / st["n"] > 0.45:
                continue
            kind = cell[0]
            if kind == "automaton":
                nxt = auto_next(cell[1:])
            elif kind == "presentation":
                nxt = pres_next(cell[1:])
            elif kind == "perm":
                nxt = perm_next(cell[1:])
            else:
                nxt = []
            for c in nxt:
                full = (kind,) + c
                if full not in self.active:
                    self.active.add(full)
                    added += 1
        return added


def make_spec(cell, sid):
    kind = cell[0]
    if kind == "automaton":
        d, s, n, style = cell[1:]
        return random_automaton(sid, d, s, n, style)
    if kind == "presentation":
        r, m, L, p, c = cell[1:]
        return random_presentation(sid, r, m, L, p, c)
    if kind == "perm":
        m, g = cell[1:]
        return random_permgroup(sid, m, g)
    raise ValueError(cell)


# ---------------------------------------------------------------------------
# fixed tasks
# ---------------------------------------------------------------------------

def fixed_specs():
    specs = []
    named = [
        ("grigorchuk", "GrigorchukGroup", range(2, 9)),
        ("basilica", "BasilicaGroup", range(2, 8)),
        ("hanoi3", "HanoiGroup(3)", range(2, 7)),
        ("fg3", "FabrykowskiGuptaGroups(3)", range(2, 7)),
        ("gs3", "GuptaSidkiGroups(3)", range(2, 6)),
    ]
    for name, group, levels in named:
        for n in levels:
            specs.append(fr_spec(name, group, n))
    for n in range(2, 9):
        specs.append(aleshin_spec(n))
    rng = random.Random(202612120099)
    for m in (5, 6, 7):
        for g in (2, 3):
            specs.append({
                "kind": "perm", "style": "seed",
                "perm_m": m, "perm_g": g,
                "d": m, "s": g, "n": 0,
                "gens": [random_perm(rng, m) for _ in range(g)],
                "name": f"perm_seed_m{m}_g{g}",
                "cell": f"perm_m{m}_g{g}",
            })
    return specs


# ---------------------------------------------------------------------------
# state and resume
# ---------------------------------------------------------------------------

HEADER = [
    "id", "kind", "cell", "style", "name", "d", "s", "n", "status",
    "log2_order", "log2_order_prev", "log2_kernel", "log2_classes",
    "alpha", "iota", "ia", "prime", "seconds", "note",
]


def load_results():
    if not RESULTS.exists():
        return [], 0, set()
    rows = []
    completed_names = set()
    max_id = 0
    with RESULTS.open() as fh:
        reader = csv.reader(fh, delimiter="\t")
        header = next(reader, None)
        for parts in reader:
            if len(parts) != len(HEADER):
                continue
            row = dict(zip(HEADER, parts))
            try:
                row["id"] = int(row["id"])
            except ValueError:
                continue
            for key in ("log2_order", "log2_order_prev", "log2_kernel",
                        "log2_classes", "alpha", "iota", "ia", "seconds"):
                v = row.get(key, "")
                row[key] = float(v) if v not in ("", "None") else None
            try:
                row["prime"] = int(row.get("prime", 0) or 0)
            except ValueError:
                row["prime"] = 0
            rows.append(row)
            completed_names.add(row["name"])
            max_id = max(max_id, row["id"])
    return rows, max_id, completed_names


def row_from_result(sid, result):
    def fmt(x):
        return "" if x is None else f"{x:.10g}"

    return [
        sid, result.get("kind", ""), result.get("cell", ""),
        result.get("style", ""), result.get("name", ""),
        result.get("d", 0), result.get("s", 0), result.get("n", 0),
        result.get("status", ""),
        fmt(result.get("log2_order")),
        fmt(result.get("log2_order_prev")),
        fmt(result.get("log2_kernel")),
        fmt(result.get("log2_classes")),
        fmt(result.get("alpha")),
        fmt(result.get("iota")),
        fmt(result.get("ia")),
        result.get("prime", 0),
        f"{result.get('seconds', 0.0):.3f}",
        (result.get("note", "") or "")[:300].replace("\t", " "),
    ]


def save_state(allocator, started, total_samples, status_counts,
               written_wreath):
    elapsed = time.time() - started
    cells = []
    for cell, st in sorted(allocator.stats.items()):
        if st["n"] == 0:
            continue
        cells.append({
            "cell": "|".join(str(x) for x in cell),
            "attempts": st["n"], "ok": st["ok"],
            "trivial": st["trivial"], "order_cap": st["order_cap"],
            "kernel_cap": st["kernel_cap"],
            "timeout": st["timeout"], "error": st["error"],
            "success_rate": st["ok"] / st["n"],
        })
    state = {
        "elapsed_seconds": elapsed,
        "samples": total_samples,
        "status": dict(status_counts),
        "class_totals": dict(allocator.class_totals),
        "frontier_size": len(allocator.active),
        "cells": cells,
        "results_file": str(RESULTS),
        "wreath_rows": written_wreath,
        "caps": {
            "order": ORDER_CAP, "kernel": KERNEL_CAP,
            "degree": DEGREE_CAP, "timeout": TIMEOUT,
        },
    }
    STATE.write_text(json.dumps(state, indent=2))
    return state


# ---------------------------------------------------------------------------
# finalizer
# ---------------------------------------------------------------------------

def finalize(feed=True):
    import build_sweep_report
    build_sweep_report.main(feed=feed)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=8.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--max-samples", type=int, default=500000)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--no-finalize", action="store_true")
    ap.add_argument("--no-feed", action="store_true")
    args = ap.parse_args()

    SWEEP.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    if STOP.exists():
        STOP.unlink()

    existing_rows, max_id, completed_names = (
        load_results() if args.resume else ([], 0, set())
    )
    allocator = Allocator()
    if args.resume:
        for row in existing_rows:
            if row["kind"] in ("automaton", "presentation", "perm"):
                cell = tuple(row["cell"].split("_"))
                # reconstruct from kind and parameters
                if row["kind"] == "automaton":
                    try:
                        d = int(row["d"]); s = int(row["s"])
                        n = int(row["n"]); style = row["style"]
                        cell = ("automaton", d, s, n, style)
                    except (ValueError, TypeError):
                        continue
                elif row["kind"] == "presentation":
                    cell = tuple(row["cell"].split("_"))
                    # cell stored as pres_r2_m2_L4_p2_c2
                    try:
                        parts = row["cell"].split("_")
                        r = int(parts[1][1:]); m = int(parts[2][1:])
                        L = int(parts[3][1:]); p = int(parts[4][1:])
                        c = int(parts[5][1:])
                        cell = ("presentation", r, m, L, p, c)
                    except (ValueError, IndexError):
                        continue
                elif row["kind"] == "perm":
                    try:
                        parts = row["cell"].split("_")
                        pm = int(parts[1][1:]); pg = int(parts[2][1:])
                        cell = ("perm", pm, pg)
                    except (ValueError, IndexError):
                        continue
                allocator.update(cell, {
                    "status": row["status"], "alpha": row["alpha"],
                    "iota": row["iota"],
                })
        print(f"resume: {len(existing_rows)} rows, next id {max_id + 1}")

    mode = "a" if args.resume and RESULTS.exists() else "w"
    results_fh = RESULTS.open(mode, newline="")
    writer = csv.writer(results_fh, delimiter="\t")
    if mode == "w":
        writer.writerow(HEADER)

    # exact wreath reference rows
    written_wreath = 0
    if mode == "w":
        for row in wreath_rows():
            writer.writerow(row_from_result(-1, row))
            written_wreath += 1
        results_fh.flush()

    fixed = fixed_specs()
    fixed = [s for s in fixed if s["name"] not in completed_names]
    print(f"fixed tasks: {len(fixed)}; frontier {len(allocator.active)}")

    started = time.time()
    deadline = started + args.hours * 3600.0
    samples = len(existing_rows) if args.resume else 0
    sid = max_id + 1
    status_counts = defaultdict(int)
    last_progress = 0.0
    stopping = False

    def handle_stop(signum, frame):  # noqa: ARG001
        nonlocal stopping
        stopping = True

    signal.signal(signal.SIGINT, handle_stop)
    signal.signal(signal.SIGTERM, handle_stop)

    fixed_iter = iter(fixed)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        inflight = {}

        def submit_one():
            nonlocal sid
            try:
                spec = next(fixed_iter)
            except StopIteration:
                cell = allocator.choose()
                spec = make_spec(cell, sid)
                spec["_cell"] = cell
            spec["id"] = sid
            fut = pool.submit(
                run_sample, spec, ORDER_CAP, KERNEL_CAP, TIMEOUT
            )
            inflight[fut] = spec
            sid += 1

        for _ in range(args.workers * 2):
            submit_one()

        while inflight:
            done, _ = wait(
                list(inflight), timeout=2.0,
                return_when=FIRST_COMPLETED,
            )
            for fut in done:
                spec = inflight.pop(fut)
                try:
                    result = fut.result()
                except Exception as exc:  # noqa: BLE001
                    result = {
                        **spec, "status": "error",
                        "log2_order": None, "log2_order_prev": None,
                        "log2_kernel": None, "log2_classes": None,
                        "alpha": None, "iota": None, "ia": None,
                        "seconds": 0.0,
                        "note": f"{type(exc).__name__}: {exc}"[:300],
                    }
                cell = spec.get("_cell")
                if cell is not None:
                    allocator.update(cell, result)
                writer.writerow(row_from_result(spec["id"], result))
                results_fh.flush()
                samples += 1
                status_counts[result.get("status", "error")] += 1

            now = time.time()
            if now >= deadline or samples >= args.max_samples:
                stopping = True
            if STOP.exists():
                stopping = True
            if stopping:
                continue

            while len(inflight) < args.workers * 2:
                submit_one()

            if now - last_progress > 60:
                last_progress = now
                added = allocator.expand()
                state = save_state(
                    allocator, started, samples, status_counts,
                    written_wreath,
                )
                ok_rate = (
                    status_counts.get("ok", 0) / max(samples, 1)
                )
                line = (
                    f"[{time.strftime('%H:%M:%S')}] samples={samples} "
                    f"ok={status_counts.get('ok', 0)} "
                    f"rate={ok_rate:.2f} "
                    f"frontier={len(allocator.active)} (+{added}) "
                    f"elapsed={now - started:.0f}s "
                    f"classes={dict(allocator.class_totals)}"
                )
                print(line, flush=True)
                with PROGRESS.open("a") as ph:
                    ph.write(line + "\n")

    results_fh.close()
    state = save_state(
        allocator, started, samples, status_counts, written_wreath
    )
    print(f"done: {samples} samples, status {dict(status_counts)}",
          flush=True)

    if not args.no_finalize:
        try:
            finalize(feed=not args.no_feed)
        except Exception as exc:  # noqa: BLE001
            print(f"finalize failed: {type(exc).__name__}: {exc}",
                  flush=True)


if __name__ == "__main__":
    main()
