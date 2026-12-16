#!/usr/bin/env python3
"""Two-axis + stage-2 numeric ranking over canonical cores.

Reads output/exact_class_rerank_results.json and computes an explicit scalar
score combining:
  - stage-1 sieve survival (binary gate weight),
  - axis-1 composition-length rate score (lower comp_rate better),
  - axis-2 class-poorness score (lower alpha_class better),
  - continuous stage-2 score from h_type and margin,
  - optional exact-class and finite-saturation penalties.
Writes JSON + CSV. No atlas writes.
"""
import argparse
import csv
import json
import math
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")


def slope(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    if den <= 1e-15:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


def omega(n):
    n = int(n)
    if n <= 0:
        return 0
    c = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            c += 1
        d += 1 if d == 2 else 2
        if d == 3:
            pass
    if n > 1:
        c += 1
    return c


def parse_rows(c):
    os_ = c.get("rows_orders") or ""
    cs_ = c.get("rows_classes") or ""
    try:
        ops = [int(x) for x in os_.split(";") if x]
        cls = [int(x) for x in cs_.split(";") if x]
    except Exception:
        return []
    out = []
    for i, (o, k) in enumerate(zip(ops, cls), start=1):
        if o > 0 and k > 0:
            out.append({"n": i, "order": o, "classes": k})
    return out


def comp_rate_from_rows(rows):
    if not rows:
        return None
    pairs = [(r["n"], omega(r["order"])) for r in rows if omega(r["order"]) > 0]
    if not pairs:
        return None
    w = min(4, len(pairs))
    sub = pairs[-w:]
    if len(sub) == 1:
        return 0.0
    return slope([x[0] for x in sub], [math.log2(x[1]) for x in sub])


def clip01(x):
    return max(0.0, min(1.0, x))


def score_core(c, weights):
    rows = parse_rows(c)
    comp = comp_rate_from_rows(rows)
    alpha = c.get("rows_alpha_class")
    if alpha is None:
        alpha = c.get("proxy_alpha_class")
    trend = c.get("rows_alpha_trend")
    b = {
        "ball": c.get("proxy_ball"),
        "types": c.get("proxy_ball_types"),
        "max_fiber": c.get("proxy_ball_max_fiber"),
        "margin": c.get("proxy_ball_margin"),
        "h_type": c.get("proxy_ball_h_type"),
        "beta": c.get("proxy_ball_beta"),
        "capped": c.get("proxy_ball_capped"),
    }
    s1 = bool(c.get("proxy_stage1"))
    h = b.get("h_type")
    margin = b.get("margin")
    beta = b.get("beta")
    capped = bool(b.get("capped"))
    order3 = None
    for r in rows:
        if r["n"] == 3:
            order3 = r["order"]
    sat = None
    if b.get("ball") and order3 and order3 > 1:
        sat = b["ball"] / order3
    # Stage 2 pass & continuous score
    stage2_pass = bool((not capped) and h is not None and margin is not None
                       and h <= 0.35 and margin <= 0.05)
    if h is None or margin is None:
        h_term = 0.0
        m_term = 0.0
    else:
        h_term = clip01((0.60 - h) / 0.60)
        m_term = clip01((0.25 - margin) / 0.25)
    stage2_score = 0.5 * h_term + 0.5 * m_term + (0.5 if stage2_pass else 0.0)
    if capped:
        stage2_score *= 0.5
    # Axis scores: lower is better
    if comp is None:
        axis1_score = 0.0
    else:
        axis1_score = clip01((2.0 - comp) / 2.0)
    if alpha is None:
        axis2_score = 0.0
    else:
        axis2_score = clip01((0.60 - alpha) / 0.60)
    # exact / saturation penalties
    l3 = c.get("exact_l3") if isinstance(c.get("exact_l3"), dict) else {}
    l3_status = l3.get("status") if l3.get("status") is not None else c.get("l3_status")
    l3_h = l3.get("h_exact_final") if l3.get("h_exact_final") is not None else c.get("l3_h_exact")
    l3_order = l3.get("order") if l3.get("order") is not None else c.get("l3_order")
    l3_classes = l3.get("classes_total") if l3.get("classes_total") is not None else c.get("l3_classes_total")
    l3_sat = l3.get("saturation_ball_over_order") if l3.get("saturation_ball_over_order") is not None else c.get("l3_saturation")
    l3_poor = l3.get("exact_class_poor") if l3.get("exact_class_poor") is not None else c.get("l3_exact_class_poor")
    if l3_status == "OK":
        exact_penalty = max(0.0, (l3_h if l3_h is not None else 9.0) - 0.35)
        if l3_sat is not None:
            sat = l3_sat
    else:
        exact_penalty = 0.0
    sat_penalty = max(0.0, (sat if sat is not None else 0.0) - 0.5)
    score_proxy = (weights["s1"] * (1.0 if s1 else 0.0)
                   + weights["axis1"] * axis1_score
                   + weights["axis2"] * axis2_score
                   + weights["stage2"] * stage2_score)
    score_exact_aware = (score_proxy
                         - weights["exact"] * max(0.0, exact_penalty)
                         - weights["saturation"] * sat_penalty)
    return {
        "core_id": c["core_id"],
        "A": c.get("A"),
        "reduced_states": c.get("reduced_states"),
        "k1_nontrivial": c.get("k1_nontrivial"),
        "raw_tables": c.get("raw_tables"),
        "member_records": c.get("member_records"),
        "pools": c.get("pools"),
        "known_plateau": c.get("known_plateau") or "",
        "profile_matches_round3_plateau": c.get("profile_matches_round3_plateau"),
        "proxy_stage1": s1,
        "proxy_stage2_pass": stage2_pass,
        "proxy_stage3": bool(c.get("proxy_stage3")),
        "comp_rate": comp,
        "alpha_class": alpha,
        "alpha_trend": trend,
        "beta": beta,
        "ball": b.get("ball"),
        "ball_types": b.get("types"),
        "max_fiber": b.get("max_fiber"),
        "h_type": h,
        "margin": margin,
        "ball_capped": capped,
        "saturation_order3": sat,
        "axis1_score": axis1_score,
        "axis2_score": axis2_score,
        "stage2_score": stage2_score,
        "s1_score": weights["s1"] if s1 else 0.0,
        "exact_l3_status": l3_status,
        "exact_l3_order": l3_order,
        "exact_l3_classes": l3_classes,
        "exact_l3_h": l3_h,
        "exact_l3_saturation": l3_sat,
        "exact_class_poor": bool(l3_poor) if l3_status == "OK" else None,
        "exact_penalty": exact_penalty,
        "saturation_penalty": sat_penalty,
        "score_proxy": score_proxy,
        "score_exact_aware": score_exact_aware,
        "names": c.get("names"),
        "first_hash": c.get("first_hash"),
        "core_trans": c.get("core_trans"),
        "core_out": c.get("core_out"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=os.path.join(OUT, "exact_class_rerank_results.json"))
    ap.add_argument("--w-s1", type=float, default=4.0)
    ap.add_argument("--w-axis1", type=float, default=1.5)
    ap.add_argument("--w-axis2", type=float, default=2.5)
    ap.add_argument("--w-stage2", type=float, default=2.0)
    ap.add_argument("--w-exact", type=float, default=3.0)
    ap.add_argument("--w-saturation", type=float, default=2.0)
    ap.add_argument("--top", type=int, default=100)
    args = ap.parse_args()
    weights = {"s1": args.w_s1, "axis1": args.w_axis1, "axis2": args.w_axis2,
               "stage2": args.w_stage2, "exact": args.w_exact,
               "saturation": args.w_saturation}
    d = json.load(open(args.input))
    cores = d.get("all_cores_summary", [])
    ranked = [score_core(c, weights) for c in cores]
    ranked = [r for r in ranked if r["core_trans"] is not None or r["alpha_class"] is not None]
    # primary ranked by exact-aware score, and proxy-only ordering
    ranked_proxy = sorted(ranked, key=lambda r: (
        -r["score_proxy"], r["known_plateau"] != "", r["core_id"]))
    ranked_exact = sorted(ranked, key=lambda r: (
        -r["score_exact_aware"], r["known_plateau"] != "", r["core_id"]))
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    summary = {
        "generated_at": now,
        "script": "scripts/two_axis_rank.py",
        "input": args.input,
        "weights": weights,
        "score_definition": {
            "score_proxy": "w_s1*I(stage1) + w_axis1*clip((2-comp_rate)/2) + w_axis2*clip((0.6-alpha_class)/0.6) + w_stage2*(0.5*clip((0.6-h_type)/0.6)+0.5*clip((0.25-margin)/0.25)+0.5*I(stage2_pass))",
            "score_exact_aware": "score_proxy - w_exact*max(0,h_exact_l3-0.35) - w_saturation*max(0,saturation-0.5)",
        },
        "n_scored_cores": len(ranked),
        "n_stage1": sum(1 for r in ranked if r["proxy_stage1"]),
        "n_stage2_pass": sum(1 for r in ranked if r["proxy_stage2_pass"]),
        "top_by_proxy_score": ranked_proxy[:args.top],
        "top_by_exact_aware_score": ranked_exact[:args.top],
        "all_ranked": ranked,
    }
    p = os.path.join(OUT, "two_axis_rank_results.json")
    with open(p + ".tmp", "w") as f:
        json.dump(summary, f, indent=1)
    os.replace(p + ".tmp", p)
    csv_fields = [k for k in ranked_exact[0].keys() if k not in ("core_trans", "core_out")]
    p_csv = os.path.join(OUT, "two_axis_rank_results.csv")
    with open(p_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in ranked_exact:
            row = {k: r.get(k) for k in csv_fields}
            row["names"] = (r.get("names") or "")[:120]
            w.writerow(row)
    print("wrote", p, p_csv, "cores", len(ranked))
    for r in ranked_exact[:20]:
        print("RANK", r["core_id"], "A", r["A"], "r", r["reduced_states"],
              "raw", r["raw_tables"], "s1", r["proxy_stage1"], "s2", r["proxy_stage2_pass"],
              "comp", round(r["comp_rate"], 3) if r["comp_rate"] is not None else None,
              "alpha", round(r["alpha_class"], 3) if r["alpha_class"] is not None else None,
              "h", round(r["h_type"], 3) if r["h_type"] is not None else None,
              "m", round(r["margin"], 3) if r["margin"] is not None else None,
              "score_proxy", round(r["score_proxy"], 3),
              "score_exact", round(r["score_exact_aware"], 3),
              "l3h", round(r["exact_l3_h"], 3) if r["exact_l3_h"] is not None else None,
              "pools", (r["pools"] or "")[:40], "names", (r["names"] or "")[:20])


if __name__ == "__main__":
    main()
