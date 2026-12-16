#!/usr/bin/env python3
"""Osin-layer analysis tied to the q-distortion candidates.

Part A: identify q-distortion/Osin-eligible base candidates from the
expanded q-distortion pass.  The Osin quotient over a prescribed profinite
completion preserves finite level quotients (so finite-level four-axis
coordinates remain unchanged) and aims to collapse infinite conjugacy
classes; the missing conditions (conjugacy depth lemma, stationary Osin
limit, mixing-time bridge) are recorded explicitly rather than assumed.

Part B: small GAP probe extrapolating the fixed-target Osin ansatz
representative 128 to longer words / nontrivial stable-letter actions.
Stage 2 relations are [r1, r2, psi(r1), psi(r2)] with
F=<x,a,t>, r1=t^-1 a t x^-1, r2=t w(x,a).  Each probe records
abelianization, low-index-subgroup count up to index 6, and Size if it
finishes within the per-candidate timeout.

Outputs:
  output/osin_layer_candidates.json/.csv
  output/osin_ansatz_extrapolation.json
  docs/osin_layer_analysis.md
"""
import csv
import json
import os
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")

# Part B candidate parameterizations: (name, description, w_expr, a_image, t_image)
ANSATZ_CANDIDATES = [
    ("rep128", "prior fixed-target representative 128",
     "a*x^2*a^4*x*a^2", "a*x", "t*a*t^-1"),
    ("ext_long_w1", "longer extrapolated word x4/x8",
     "a*x^4*a^8*x*a^4", "a*x", "t*a*t^-1"),
    ("ext_long_w2", "longer tail word",
     "a*x^2*a^4*x*a^2*x*a^2", "a*x", "t*a*t^-1"),
    ("ext_long_w3", "alternate longer word",
     "x*a^4*x^2*a^8", "a*x", "t*a*t^-1"),
    ("ext_a_conj", "conjugated image of a",
     "a*x^2*a^4*x*a^2", "a*x*a^-1", "t*a*t^-1"),
    ("ext_t2", "extrapolated stable-letter action t -> t a^2 t^-1",
     "a*x^2*a^4*x*a^2", "a*x", "t*a^2*t^-1"),
]


def part_a():
    p = os.path.join(OUT, "q_distortion_candidates.json")
    data = json.load(open(p))
    recs = data.get("records", [])
    rows = []
    for r in recs:
        flags = r.get("flags") or {}
        ball = r.get("ball") or {}
        feat = r.get("features") or {}
        s1 = bool(flags.get("stage1_exponential_word_growth"))
        if not flags and ball.get("status") == "OK":
            s1 = (ball.get("beta", 0) > 0.6 and (ball.get("ball_last_ratio") or 0) > 1.5
                  and not ball.get("ball_capped") and not feat.get("finite"))
        q_ok = r.get("q") is not None
        delta = r.get("delta"); delta_g = r.get("delta_g"); q_le_g = r.get("q_le_g")
        pos_q = (delta is not None and delta > 0)
        pos_g = (delta_g is not None and delta_g > 0)
        gauge_caution = bool((r.get("level") or 0) <= 2 and (r.get("iota") or 0) >= 0.99)
        osin_eligible = bool(q_ok and s1 and q_le_g and (pos_q or pos_g) and not gauge_caution)
        direction = "positive_q_g_margin" if (pos_q or pos_g) else "nonpositive_margin"
        rows.append({
            "name": r["name"], "source": r.get("source"), "S": r.get("S"),
            "A": r.get("A"), "level": r.get("level"), "degree": r.get("degree"),
            "order": r.get("order"), "classes": r.get("classes"),
            "alpha": r.get("alpha"), "iota": r.get("iota"), "q": r.get("q"),
            "gap": r.get("gap"), "g": r.get("gap_exponent_g"),
            "delta": delta, "delta_g": delta_g, "q_le_g": q_le_g,
            "stage1": s1,
            "stage2": flags.get("stage2_type_poor_ball"),
            "stage3": flags.get("stage3_class_budget"),
            "ball_h_type": ball.get("h_type"), "ball_margin": ball.get("margin"),
            "ball_beta": ball.get("beta"), "ball_ratio": ball.get("ball_last_ratio"),
            "gauge_caution_iota1_shallow": gauge_caution,
            "osin_eligible_base": osin_eligible,
            "preserved_layer": "finite-level quotients / four-axis finite profile",
            "target_changed_layer": "infinite conjugacy growth (level-quotient-preserving Osin collapse)",
            "missing_conditions": "; ".join([
                "conjugacy depth lemma (not proved)",
                "stationary Osin limit (open)",
                "mixing-time bridge H1 and q<=g conditional theorem",
                "finite presentability of the base not established",
            ]),
            "direction": direction,
            "priority_score": (
                0 if osin_eligible else 1,
                0 if (r.get("level") or 0) >= 3 else 1,
                -(delta if delta is not None else -9.0),
                -(delta_g if delta_g is not None else -9.0),
            ),
        })
    rows.sort(key=lambda x: x["priority_score"])
    for x in rows:
        x["priority_score"] = round(x["priority_score"][2] + 0.2 * x["priority_score"][3], 4)
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "q_distortion_input_records": len(recs),
        "n_osin_eligible_base": sum(1 for x in rows if x["osin_eligible_base"]),
        "n_positive_delta": sum(1 for x in rows if x["delta"] is not None and x["delta"] > 0),
        "n_positive_delta_g": sum(1 for x in rows if x["delta_g"] is not None and x["delta_g"] > 0),
        "n_q_le_g": sum(1 for x in rows if x["q_le_g"] is True),
        "n_gauge_caution": sum(1 for x in rows if x["gauge_caution_iota1_shallow"]),
        "n_stage1": sum(1 for x in rows if x["stage1"]),
        "n_stage2": sum(1 for x in rows if x["stage2"]),
        "note": ("Osin eligibility is an effective base-candidate flag only: "
                 "the finite-level q-distortion/profile coordinates are preserved "
                 "by an Osin quotient over a prescribed profinite completion, but "
                 "the collapse itself requires open conditions (depth lemma / "
                 "stationary Osin limit / mixing bridge). No finite-state computation "
                 "proves the infinite conjugacy growth collapse."),
        "records": rows,
    }
    with open(os.path.join(OUT, "osin_layer_candidates.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "osin_layer_candidates.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    cols = ["name", "source", "S", "A", "level", "degree", "order", "classes",
            "alpha", "iota", "q", "gap", "g", "delta", "delta_g", "q_le_g",
            "stage1", "stage2", "stage3", "ball_h_type", "ball_margin", "ball_beta",
            "ball_ratio", "gauge_caution_iota1_shallow", "osin_eligible_base",
            "direction", "priority_score"]
    with open(os.path.join(OUT, "osin_layer_candidates.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for x in rows:
            w.writerow({k: x.get(k) for k in cols})
    print("osin_layer Part A: records=%d eligible=%d delta>0=%d delta_g>0=%d q<=g=%d stage1=%d stage2=%d gauge_caution=%d" % (
        len(rows), summary["n_osin_eligible_base"], summary["n_positive_delta"],
        summary["n_positive_delta_g"], summary["n_q_le_g"], summary["n_stage1"],
        summary["n_stage2"], summary["n_gauge_caution"]))
    for x in rows[:12]:
        print("OSINTOP", x["name"], x["source"], "S", x["S"], "A", x["A"],
              "n", x["level"], "alpha", None if x["alpha"] is None else round(x["alpha"], 3),
              "iota", None if x["iota"] is None else round(x["iota"], 3),
              "q", None if x["q"] is None else round(x["q"], 3),
              "g", None if x["g"] is None else round(x["g"], 3),
              "delta", None if x["delta"] is None else round(x["delta"], 3),
              "delta_g", None if x["delta_g"] is None else round(x["delta_g"], 3),
              "s1", x["stage1"], "gauge", x["gauge_caution_iota1_shallow"],
              "eligible", x["osin_eligible_base"])
    return summary


def gap_probe(name, desc, w_expr, a_img, t_img, timeout=8):
    script = f"""
F := FreeGroup("x","a","t");;
x := F.1;; a := F.2;; t := F.3;;
w := {w_expr};;
r1 := t^-1*a*t*x^-1;;
r2 := t*w;;
imgs := [x, {a_img}, {t_img}];;
psi := function(word) return MappedWord(word, [x,a,t], imgs); end;;
rels := [r1, r2, psi(r1), psi(r2)];;
G := F/rels;;
Print("ABEL\\t", AbelianInvariants(G), "\\n");
Print("LOW_START\\n");
lis := LowIndexSubgroupsFpGroup(G, 6);;
Print("LOW_COUNT\\t", Length(lis), "\\n");
Print("SIZE_START\\n");
Print("SIZE\\t", Size(G), "\\n");
QUIT;
"""
    path = tempfile.mktemp(prefix="osin_", suffix=".g")
    with open(path, "w") as fh:
        fh.write(script)
    t0 = time.time()
    out = ""
    rc = None
    timed_out = False
    try:
        p = subprocess.run(["gap", "-q", path], capture_output=True, text=True,
                           timeout=timeout)
        out = (p.stdout or "")
        rc = p.returncode
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        out = exc.stdout or ""
        if isinstance(out, bytes):
            out = out.decode(errors="replace")
    except Exception as exc:
        out = "ERROR " + str(exc)
    try:
        os.remove(path)
    except Exception:
        pass
    abelian = None; low_count = None; size = None
    for line in out.splitlines():
        if line.startswith("ABEL\t"):
            abelian = line.split("\t", 1)[1].strip()
        elif line.startswith("LOW_COUNT\t"):
            try: low_count = int(line.split("\t", 1)[1])
            except Exception: pass
        elif line.startswith("SIZE\t"):
            try: size = int(line.split("\t", 1)[1])
            except Exception: pass
    abelian_trivial = abelian is not None and abelian.replace(" ", "") in ("[]", "[ ]")
    status = "resolved_size" if size is not None else ("timeout" if timed_out else "no_size")
    return {
        "name": name, "description": desc, "w": w_expr,
        "psi_a": a_img, "psi_t": t_img,
        "abelian": abelian, "abelian_trivial": abelian_trivial,
        "low_index_count_le6": low_count,
        "size": size, "status": status,
        "seconds": round(time.time() - t0, 2),
        "note": ("trivial abelianization plus no low-index subgroups is "
                 "consistent with an infinite simple group but not a proof"
                 if abelian_trivial and low_count == 1 and size is None else
                 "probe status recorded; unresolved does not imply infinite"),
    }


def part_b():
    results = []
    for name, desc, w, a_img, t_img in ANSATZ_CANDIDATES:
        r = gap_probe(name, desc, w, a_img, t_img, timeout=8)
        results.append(r)
        print("OSINPROBE", name, "abel", r["abelian"], "trivial", r["abelian_trivial"],
              "low", r["low_index_count_le6"], "size", r["size"], r["status"],
              "%.1fs" % r["seconds"], flush=True)
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "ansatz": "F=<x,a,t>, r1=t^-1 a t x^-1, r2=t w(x,a), stage2 rels [r1,r2,psi(r1),psi(r2)]",
        "timeout_seconds_per_candidate": 8,
        "n_candidates": len(results),
        "n_abelian_trivial": sum(1 for r in results if r["abelian_trivial"]),
        "n_low_index_no_proper_le6": sum(1 for r in results if r["low_index_count_le6"] == 1),
        "n_size_resolved": sum(1 for r in results if r["size"] is not None),
        "n_timeout_unresolved": sum(1 for r in results if r["status"] == "timeout"),
        "note": ("Small GAP probe only; a timeout or absence of small quotients "
                 "does not prove infinitude or the stationary Osin limit; no "
                 "counterexample claim is made."),
        "records": results,
    }
    with open(os.path.join(OUT, "osin_ansatz_extrapolation.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "osin_ansatz_extrapolation.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    return summary


def main():
    a = part_a()
    b = part_b()
    # write doc
    top = a["records"][:12]
    lines = [
        "# q-distortion / Osin layer analysis", "",
        "- Generated (UTC): `%s`" % datetime.now(timezone.utc).isoformat(),
        "- q-distortion input records: %d" % a["q_distortion_input_records"],
        "- Osin-eligible base candidates (q≤g, positive delta/delta_g, stage1, non-gauge-caution): **%d**" % a["n_osin_eligible_base"],
        "- positive delta: %d; positive delta_g: %d; q≤g: %d; stage1: %d; stage2: %d; shallow iota=1 caution: %d" % (
            a["n_positive_delta"], a["n_positive_delta_g"], a["n_q_le_g"],
            a["n_stage1"], a["n_stage2"], a["n_gauge_caution"]),
        "", "## Osin-eligible base candidates (effective layer)", "",
        "| name | source | S,A | level | alpha | iota | q | g | delta | delta_g | h_type | margin | eligible |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for x in top:
        fmt = lambda v: "" if v is None else ("%.3f" % v if isinstance(v, (int, float)) else str(v))
        lines.append("| `%s` | %s | %s,%s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            x["name"], x["source"], x["S"], x["A"], x["level"], fmt(x["alpha"]),
            fmt(x["iota"]), fmt(x["q"]), fmt(x["g"]), fmt(x["delta"]),
            fmt(x["delta_g"]), fmt(x["ball_h_type"]), fmt(x["ball_margin"]),
            x["osin_eligible_base"]))
    lines += [
        "", "The Osin quotient over a prescribed profinite completion preserves",
        "finite level quotients, so finite-level profile/q-distortion coordinates",
        "do not change; the infinite conjugacy-growth collapse requires open",
        "conditions (conjugacy depth lemma, stationary Osin limit, mixing-time",
        "bridge H1, finite presentability of the base). These flags identify",
        "base candidates only, not a proved counterexample.",
        "", "## Fixed-target Osin ansatz extrapolation probe (GAP)", "",
        "- candidates: %d; trivial abelianization: %d; no proper low-index subgroup ≤6: %d; size resolved: %d; timeout/unresolved: %d" % (
            b["n_candidates"], b["n_abelian_trivial"], b["n_low_index_no_proper_le6"],
            b["n_size_resolved"], b["n_timeout_unresolved"]),
        "", "| name | w | psi(a) | psi(t) | abelian | low≤6 | size | status |",
        "|---|---|---|---|---|---:|---:|---|",
    ]
    for r in b["records"]:
        lines.append("| `%s` | `%s` | `%s` | `%s` | `%s` | %s | %s | %s |" % (
            r["name"], r["w"], r["psi_a"], r["psi_t"], r["abelian"],
            r["low_index_count_le6"], r["size"], r["status"]))
    lines += ["", "Caveat: " + b["note"],
              "", "Files: `output/osin_layer_candidates.json/.csv`,",
              "`output/osin_ansatz_extrapolation.json`, `data/` copies."]
    with open(os.path.join(ROOT, "docs", "osin_layer_analysis.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("osin_layer: wrote docs/osin_layer_analysis.md")


if __name__ == "__main__":
    main()
