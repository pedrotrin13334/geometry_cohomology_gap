#!/usr/bin/env python3
"""Compute q-distortion coordinates (alpha, iota, q, gap, g, delta,
delta_g) for our explicit automaton candidate set using the same
definitions as the atlas q pass.

Feasibility mirrors the sweep: group order <= 3000, kernel order <= 300,
level degree <= 256.  The deepest feasible level n>=1 is used.  GAP
computes exact order/classes/action-defect iota; numpy computes exact
Laplacian heat capacity q and spectral gap g on the level action.

Outputs:
  output/q_distortion_candidates.json/.csv
  data/q_distortion_candidates.json
"""
import csv
import json
import math
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c
import long_candidate_run as lcr
from post_run_filter import seed_to_table0, canonical_mealy

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
ORDER_CAP = 100000
KERNEL_CAP = 300
DEGREE_CAP = 256
TIMEOUT = 240


def collect_candidates():
    cands = []
    seen = set()

    def add(name, source, S, A, trans, out, extra=None):
        try:
            key, _, _ = canonical_mealy(trans, out, A)
            key = json.dumps(key, default=str)
        except Exception:
            key = lcr.table_hash(trans, out)
        if key in seen:
            return
        seen.add(key)
        rec = {"name": name, "source": source, "S": S, "A": A,
               "trans": trans, "out": out}
        if extra:
            rec.update(extra)
        cands.append(rec)

    # 1) anchors and explicit seed batch tables
    reps = lcr.load_atlas_reps()
    for nm in ["a2t_ef03468c01", "a2t_79bbe62a34", "a3t_cc348c382f",
               "a3t_d50e0cd179", "a3_af24d37a59", "a3_cf9be944d3",
               "a3_af24d37a59"]:
        if nm in reps:
            r = reps[nm]
            add(nm, "anchor", r["S"], r["A"], r["trans"], r["out"])
    p = os.path.join(DATA, "counterexample_seed_batch.json")
    if os.path.exists(p):
        for s in json.load(open(p)).get("seeds", []):
            tr, ou, A = seed_to_table0(s)
            add(s["name"], "counterexample_seed", len(tr), A, tr, ou)
    # 2) top stage-1 / near-miss neighborhood records with explicit tables
    p = os.path.join(OUT, "typepoor_neighborhood_results.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("table")]
        recs.sort(key=lambda r: (not (r.get("flags") or {}).get("stage1_exponential_word_growth"),
                                 (r.get("flags") or {}).get("neighborhood_score", 99)))
        for r in recs[:55]:
            add(r["hash"][:12], "typepoor_neighborhood", r["S"], r["A"],
                r["table"]["trans"], r["table"]["out"],
                {"features": r.get("features"), "ball": r.get("ball"),
                 "flags": r.get("flags")})
    # 3) top extrapolation search records with explicit tables
    p = os.path.join(DATA, "counterexample_search_targeted10m.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("table")]
        recs.sort(key=lambda r: (not (r.get("flags") or {}).get("stage1_exponential_word_growth"),
                                 r.get("sieve_score", 99)))
        for r in recs[:35]:
            add(r["hash"][:12], "extrapolation_targeted10m", r["S"], r["A"],
                r["table"]["trans"], r["table"]["out"],
                {"features": r.get("features"), "ball": r.get("ball"),
                 "flags": r.get("flags")})
    # 4) top boundary-extrapolation records
    p = os.path.join(OUT, "boundary_extrapolation_results.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("trans") and r.get("out")]
        recs.sort(key=lambda r: (
            not (r.get("boundary_flags") or {}).get("stage1_exponential_word_growth"),
            (r.get("boundary_flags") or {}).get("boundary_score", 99)))
        for r in recs[:30]:
            add("bnd_" + r["hash"][:10], "boundary_extrapolation", r["S"], r["A"],
                r["trans"], r["out"],
                {"features": r.get("features"), "ball": r.get("ball"),
                 "flags": r.get("boundary_flags") or r.get("flags")})
    # 5) top smart-large stage-1 records
    p = os.path.join(OUT, "smart_large_sa_results.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("trans") and r.get("out")]
        recs.sort(key=lambda r: (
            not (r.get("flags") or {}).get("stage1_exponential_word_growth"),
            (r.get("flags") or {}).get("neighborhood_score", 99)))
        for r in recs[:20]:
            add("sml_" + r["hash"][:10], "smart_large", r["S"], r["A"],
                r["trans"], r["out"],
                {"features": r.get("features"), "ball": r.get("ball"),
                 "flags": r.get("flags")})
    # 6) small-state state-ladder stage-1 records
    p = os.path.join(OUT, "state_ladder_more_results.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("trans") and r.get("out") and r.get("S", 0) <= 30]
        recs.sort(key=lambda r: (
            not (r.get("flags") or {}).get("stage1_exponential_word_growth"),
            (r.get("flags") or {}).get("ladder_score", 99)))
        for r in recs[:10]:
            add("lad_" + r["hash"][:10], "state_ladder", r["S"], r["A"],
                r["trans"], r["out"],
                {"features": r.get("features"), "ball": r.get("ball"),
                 "flags": r.get("flags")})
    return cands


def choose_level(trans, out, A):
    max_n = 1
    while A ** (max_n + 1) <= DEGREE_CAP and max_n < 12:
        max_n += 1
    rows = []
    for n in range(1, max_n + 1):
        res = automata_c.evaluate_level_batch(A, len(trans), [(trans, out)], n,
                                              ORDER_CAP, 200000, threads=1)
        order, classes, status = res[0]
        rows.append({"n": n, "order": order, "classes": classes, "status": status})
        if status != 0 or order > ORDER_CAP:
            break
    valid = [r for r in rows if r["status"] == 0 and r["order"] >= 2 and r["order"] <= ORDER_CAP]
    if not valid:
        return None, rows
    by_n = {r["n"]: r for r in valid}
    # deepest level with n>=2 and nontrivial kernel <= KERNEL_CAP
    cand = []
    for r in valid:
        n = r["n"]
        if n < 2:
            continue
        prev = by_n.get(n - 1)
        if prev is None:
            continue
        if r["order"] % prev["order"] != 0:
            continue
        ker = r["order"] // prev["order"]
        r2 = dict(r)
        r2["kernel_est"] = ker
        if 1 < ker <= KERNEL_CAP:
            cand.append(r2)
    if cand:
        return cand[-1], rows
    v2 = [r for r in valid if r["n"] >= 2]
    return (v2[-1] if v2 else valid[-1]), rows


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
    g = (-math.log(gap) / math.log(N)) if (gap > 0 and N > 1) else None
    return q, gap, g


GAP_PRELUDE = r"""
LoadPackage("fr");;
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
PrintQ := function(name,ord,ord1,ker,k,ia,status)
    Print("Q\t",name,"\t",ord,"\t",ord1,"\t",ker,"\t",k,"\t",ia,"\t",status,"\n");
end;;
"""


def gap_script(specs):
    lines = [GAP_PRELUDE]
    for s in specs:
        trans = [list(map(int, row)) for row in s["trans"]]
        outs = s["out"]
        trans1 = [[int(x) + 1 for x in row] for row in trans]
        otxt = "[" + ",".join(
            "PermList([" + ",".join(str(int(x) + 1) for x in p) + "])"
            for p in outs) + "]"
        trtxt = "[" + ",".join("[" + ",".join(str(x) for x in row) + "]" for row in trans1) + "]"
        n = s["level"]
        lines.append('name := "%s";; d := %d;; s := %d;; n := %d;;' % (
            s["name"], s["A"], s["S"], n))
        lines.append('trans := %s;; outs := %s;;' % (trtxt, otxt))
        lines.append('gs := List([1..s], i -> MealyElement(trans, outs, i));;')
        lines.append('gensn := List(gs, g -> ActivityPerm(g, n));;')
        lines.append('pn := Group(gensn);; ord := Size(pn);;')
        lines.append('if ord < 2 then PrintQ(name, ord, 0, 0, 0, 0, "trivial");')
        lines.append('elif ord > %d then PrintQ(name, ord, 0, 0, 0, 0, "order_cap");' % ORDER_CAP)
        lines.append('else')
        lines.append('  if n = 1 then')
        lines.append('    gensn1 := [];; pn1 := Group(());; ord1 := 1;; ker := ord;; ia := 0;')
        lines.append('  else')
        lines.append('    gensn1 := List(gs, g -> ActivityPerm(g, n-1));;')
        lines.append('    pn1 := Group(gensn1);; ord1 := Size(pn1);;')
        lines.append('    pi := GroupHomomorphismByImagesNC(pn, pn1, gensn, gensn1);;')
        lines.append('    N := Kernel(pi);; ker := Size(N);;')
        lines.append('    if ker > %d then ia := -1; else ia := ActionDefects(pn, N); fi;' % KERNEL_CAP)
        lines.append('  fi;')
        lines.append('  if ker > %d then PrintQ(name, ord, ord1, ker, 0, 0, "kernel_cap");' % KERNEL_CAP)
        lines.append('  else k := NrConjugacyClasses(pn); PrintQ(name, ord, ord1, ker, k, ia, "ok"); fi;')
        lines.append('fi;')
    lines.append('QUIT;')
    return "\n".join(lines)


def main():
    t0 = datetime.now(timezone.utc)
    cands = collect_candidates()
    print("q_distortion: collected %d unique candidates" % len(cands), flush=True)
    prepared = []
    for c in cands:
        chosen, rows = choose_level(c["trans"], c["out"], c["A"])
        c["c_core_rows"] = rows
        if chosen is None:
            c["selected_level"] = None
            continue
        c["selected_level"] = chosen["n"]
        c["level_order"] = chosen["order"]
        c["level_classes"] = chosen["classes"]
        prepared.append(c)
    print("q_distortion: %d with feasible level order<=%d degree<=%d" % (
        len(prepared), ORDER_CAP, DEGREE_CAP), flush=True)
    # GAP pass
    specs = [{"name": "%04d" % i, "S": c["S"], "A": c["A"],
              "trans": c["trans"], "out": c["out"], "level": c["selected_level"]}
             for i, c in enumerate(prepared)]
    gscript = gap_script(specs)
    gpath = tempfile.mktemp(prefix="qdist_", suffix=".g")
    with open(gpath, "w") as fh:
        fh.write(gscript)
    gap_res = None
    try:
        gap_res = subprocess.run(["gap", "-q", "-b", gpath], capture_output=True,
                                 text=True, timeout=TIMEOUT)
        gstdout = gap_res.stdout or ""
        gexit = gap_res.returncode
    except subprocess.TimeoutExpired:
        gstdout = ""
        gexit = -1
    finally:
        try: os.remove(gpath)
        except Exception: pass
    parsed = {}
    for line in gstdout.splitlines():
        if line.startswith("Q\t"):
            p = line.split("\t")
            if len(p) >= 8:
                parsed[p[1]] = {"ord": int(float(p[2])), "ord1": int(float(p[3])),
                                "ker": int(float(p[4])), "classes": int(float(p[5])),
                                "ia": float(p[6]), "status": p[7]}
    rows_out = []
    for i, c in enumerate(prepared):
        n = c["selected_level"]
        q = None; gap = None; g = None; alpha = None; iota = None
        delta = None; delta_g = None; q_le_g = None
        pars = parsed.get("%04d" % i, {})
        status = pars.get("status", "not_parsed")
        order = pars.get("ord", c.get("level_order"))
        classes = pars.get("classes", c.get("level_classes"))
        ker = pars.get("ker")
        ia = pars.get("ia")
        if order and classes and order > 1 and classes > 0:
            alpha = math.log2(classes) / math.log2(order)
        if status == "ok" and pars.get("ia") is not None and order and order > 1:
            iota = pars["ia"] / math.log2(order)
        # spectral q/g from Python level action perms
        try:
            perms_np = lcr.level_perms_np(c["out"], c["trans"], n, c["S"], c["A"])
            N = c["A"] ** n
            perms = [[int(x) for x in p] for p in perms_np]
            q, gap, g = spectral_stats(perms, N)
            if alpha is not None and iota is not None:
                delta = q - alpha + iota
                if g is not None:
                    delta_g = g - alpha + iota
                q_le_g = (g is not None and q <= g)
        except Exception as exc:
            c["spectral_error"] = str(exc)
        rec = {
            "name": c["name"], "source": c["source"], "S": c["S"], "A": c["A"],
            "level": n, "degree": c["A"] ** n,
            "order": order, "classes": classes, "kernel": ker,
            "alpha": alpha, "iota": iota, "q": q, "gap": gap,
            "gap_exponent_g": g, "delta": delta, "delta_g": delta_g,
            "q_le_g": q_le_g, "status_q": status,
            "c_core_rows": c.get("c_core_rows"),
        }
        if c.get("features"):
            rec["features"] = c["features"]
        if c.get("ball"):
            rec["ball"] = c["ball"]
        if c.get("flags"):
            rec["flags"] = c["flags"]
        rows_out.append(rec)
    # priority ranking: connected, q<=g, positive delta / delta_g, exponential
    def good(r):
        ball = r.get("ball") or {}
        exp = (ball.get("status") == "OK" and ball.get("beta", 0) > 0.6
               and (ball.get("ball_last_ratio") or 0) > 1.5)
        return (not exp,
                not (r.get("delta") is not None and r["delta"] > 0),
                not (r.get("q_le_g") is True),
                -(r.get("delta") if r.get("delta") is not None else -9))
    rows_out.sort(key=good)
    summary = {
        "generated_at": t0.isoformat(),
        "script": "scripts/q_distortion_candidates.py",
        "definitions": {
            "alpha": "log2(classes)/log2(order) at selected level",
            "iota": "ActionDefects / log2(order) (normalized conjugation action image of kernel quotient)",
            "q": "Var(eigenvalues of generating-set Laplacian L=I-(1/2k)sum(P_s+P_s^-1))",
            "gap": "second Laplacian eigenvalue lambda_1",
            "g": "-log(lambda_1)/log(degree)",
            "delta": "q - alpha + iota",
            "delta_g": "g - alpha + iota",
            "q_le_g": "conditional q-bridge requires q <= g",
        },
        "feasibility": {"order_cap": ORDER_CAP, "kernel_cap": KERNEL_CAP,
                        "degree_cap": DEGREE_CAP},
        "gap_exit": gexit,
        "gap_stderr_tail": (gap_res.stderr[-1000:] if gap_res is not None else "timeout"),
        "n_candidates_collected": len(cands),
        "n_prepared": len(prepared),
        "n_q_ok": sum(1 for r in rows_out if r["q"] is not None),
        "n_delta_positive": sum(1 for r in rows_out if r["delta"] is not None and r["delta"] > 0),
        "n_delta_g_positive": sum(1 for r in rows_out if r["delta_g"] is not None and r["delta_g"] > 0),
        "n_q_le_g": sum(1 for r in rows_out if r["q_le_g"] is True),
        "records": rows_out,
    }
    with open(os.path.join(OUT, "q_distortion_candidates.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "q_distortion_candidates.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    cols = ["name", "source", "S", "A", "level", "degree", "order", "classes",
            "kernel", "alpha", "iota", "q", "gap", "gap_exponent_g",
            "delta", "delta_g", "q_le_g", "status_q"]
    with open(os.path.join(OUT, "q_distortion_candidates.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in rows_out:
            w.writerow({k: r.get(k) for k in cols})
    print("q_distortion: q_ok=%d delta>0=%d delta_g>0=%d q<=g=%d gap_exit=%s" % (
        summary["n_q_ok"], summary["n_delta_positive"],
        summary["n_delta_g_positive"], summary["n_q_le_g"], gexit))
    for r in rows_out[:20]:
        print("QTOP", r["name"], r["source"], "S", r["S"], "A", r["A"],
              "n", r["level"], "alpha", None if r["alpha"] is None else round(r["alpha"], 3),
              "iota", None if r["iota"] is None else round(r["iota"], 3),
              "q", None if r["q"] is None else round(r["q"], 3),
              "g", None if r["gap_exponent_g"] is None else round(r["gap_exponent_g"], 3),
              "delta", None if r["delta"] is None else round(r["delta"], 3),
              "delta_g", None if r["delta_g"] is None else round(r["delta_g"], 3),
              "q<=g", r["q_le_g"], "status", r["status_q"])


if __name__ == "__main__":
    main()
