#!/usr/bin/env python3
"""Refeed best synthetic/higher-state/round2 Osin near-miss candidates as
novelty-filtered seeds."""
import argparse, json, os, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import long_candidate_run as lcr
from post_run_filter import canonical_mealy
from synthetic_nearmiss_search import gen_tables

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def sig_of(rows):
    return tuple((int(x["n"]), x["order"], x["classes"]) for x in rows if x.get("status") == 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-raw", type=int, default=50)
    ap.add_argument("--max-seeds", type=int, default=20)
    ap.add_argument("--max-per-signature", type=int, default=3)
    ap.add_argument("--no-writeback", action="store_true")
    args = ap.parse_args()
    candidates = []
    seen_canon = set()

    def add(source, hash_, S, A, trans, out, rows, features, ball, flags, extra=None):
        try:
            ck, _, _ = canonical_mealy(trans, out, A)
            ck = json.dumps(ck, default=str)
        except Exception:
            ck = lcr.table_hash(trans, out)
        if ck in seen_canon:
            return
        seen_canon.add(ck)
        rec = {"source": source, "hash": hash_, "S": S, "A": A,
               "trans": trans, "out": out, "rows": rows,
               "features": features, "ball": ball, "flags": flags}
        if extra:
            rec.update(extra)
        candidates.append(rec)

    # 1) A=3 exhaustive synthetic near misses (regenerate tables by hash)
    p = os.path.join(OUT, "synthetic_nearmiss_A3_results.json")
    if os.path.exists(p):
        d = json.load(open(p))
        tmap = {lcr.table_hash(t["trans"], t["out"]): t for t in gen_tables(3)}
        verified = {v["hash"]: v for v in d.get("verified_top", [])}
        top = d.get("top_records", [])
        # prioritize stage1 true and lowest margin/h
        top_sorted = sorted(top, key=lambda r: (
            not (r.get("flags") or {}).get("stage1"),
            (r.get("ball") or {}).get("margin", 99),
            (r.get("ball") or {}).get("h_type", 99)))
        for r in top_sorted[:18]:
            t = tmap.get(r["hash"])
            if t is None:
                continue
            ex = verified.get(r["hash"], {}).get("stage4_level3")
            add("synthetic_A3", r["hash"], 3, 3, t["trans"], t["out"],
                r.get("rows", []), r.get("features"), r.get("ball"), r.get("flags"),
                {"stage4_exact": ex})
        # ensure all verified top included
        for h, v in verified.items():
            t = tmap.get(h)
            if t:
                add("synthetic_A3_verified", h, 3, 3, t["trans"], t["out"],
                    v.get("rows", []), v.get("features"), v.get("first_ball"),
                    v.get("flags_verified"), {"stage4_exact": v.get("stage4_level3")})

    # 2) higher-state synthetic verified top
    p = os.path.join(OUT, "higher_state_synthetic_results.json")
    if os.path.exists(p):
        d = json.load(open(p))
        for v in d.get("verified_top", []):
            if not v.get("trans") or not v.get("out"):
                continue
            fl = v.get("verified_flags") or {}
            flags = {"stage1": fl.get("stage1"), "stage2": fl.get("stage2"),
                     "capped": (v.get("verified_ball") or {}).get("ball_capped")}
            add("higher_state_synthetic", v["hash"], v["S"], v["A"],
                v["trans"], v["out"], v.get("rows", []), v.get("features"),
                v.get("verified_ball"), flags,
                {"stage4_exact": v.get("stage4_level3")})

    # 3) round-2 Osin extrapolation near misses
    p = os.path.join(OUT, "osin_extrapolation_round2_results.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("trans") and r.get("out")]
        recs.sort(key=lambda r: (
            not ((r.get("target_flags") or {}).get("stage1_exponential_word_growth")
                 and (r.get("target_flags") or {}).get("stage2_type_poor_ball")),
            not (r.get("target_flags") or {}).get("stage1_exponential_word_growth"),
            (r.get("ball") or {}).get("margin", 99),
            (r.get("ball") or {}).get("h_type", 99)))
        for r in recs[:20]:
            tf = r.get("target_flags") or {}
            flags = {"stage1": tf.get("stage1_exponential_word_growth"),
                     "stage2": tf.get("stage2_type_poor_ball"),
                     "capped": (r.get("ball") or {}).get("ball_capped")}
            add("osin_round2", r["hash"], r["S"], r["A"], r["trans"], r["out"],
                r.get("rows", []), r.get("features"), r.get("ball"), flags,
                {"stage4_exact": r.get("stage4_exact"), "parent": r.get("parent")})
    print("ingest_synthetic: unique canonical candidates=%d" % len(candidates))
    seeds = []
    for i, r in enumerate(candidates[:args.max_raw], 1):
        A = int(r["A"])
        tr1 = [[int(x) + 1 for x in row] for row in r["trans"]]
        outs = lcr.images_to_cycle_strings(r["out"], A)
        rows = r.get("rows") or [{"n": 3}]
        horizon = max(int(x["n"]) for x in rows)
        name = "synth_%02d_%s" % (i, r["hash"][:8])
        spec = {
            "seed_id": "SYNTH_%02d" % i, "name": name,
            "family": "synthetic_best_%s" % r["source"],
            "kind": "mealy", "degree": A, "states": len(r["trans"]), "alphabet": A,
            "transitions": tr1, "outputs": outs, "horizon": horizon,
            "class_cap": 100000, "chain_order_cap": 5000,
            "notes": ("synthetic/higher-state/round2 near-miss seed; source=%s; hash=%s; "
                      "flags=%s; features=%s; stage4=%s" % (
                          r["source"], r["hash"], json.dumps(r.get("flags"), default=str),
                          json.dumps({k: (r.get("features") or {}).get(k) for k in
                                      ("k1_v2", "alpha_class", "comp_rate", "class_rate", "alpha_trend")},
                                     default=str),
                          json.dumps({k: (r.get("stage4_exact") or {}).get(k) for k in
                                      ("status", "level", "order", "final")}, default=str))),
        }
        if r.get("ball") and r["ball"].get("status") == "OK":
            spec["provided_ball_census"] = r["ball"]
            spec["provided_certificates"] = {"source": r["source"], "flags": r.get("flags"),
                                              "stage4_exact": r.get("stage4_exact")}
        seeds.append(spec)
    raw_path = os.path.join(DATA, "synthetic_best_seed_batch_raw.json")
    batch_path = os.path.join(DATA, "synthetic_best_seed_batch.json")
    with open(raw_path, "w") as fh:
        json.dump({"description": "Raw synthetic/higher-state/round2 near-miss seeds; %d records." % len(seeds),
                   "seeds": seeds}, fh, indent=1, default=str)
    r = subprocess.run([sys.executable, "scripts/post_run_filter.py", raw_path,
                        "--out", batch_path, "--max-seeds", str(args.max_seeds),
                        "--max-per-signature", str(args.max_per_signature),
                        "--no-two-level-k1-match", "--prefix", "synth",
                        "--id-prefix", "SYNTH"], cwd=ROOT, capture_output=True, text=True)
    print(r.stdout.strip(), flush=True)
    if r.returncode != 0:
        print(r.stderr); raise SystemExit(1)
    filtered = json.load(open(batch_path)).get("seeds", [])
    print("ingest_synthetic: filtered kept=%d" % len(filtered))
    logs = []
    if filtered and not args.no_writeback:
        for cmd in ([sys.executable, "scripts/seed_ingest.py", batch_path],
                    [sys.executable, "scripts/candidate_study.py"],
                    [sys.executable, "scripts/writeback_seeds.py"],
                    [sys.executable, "scripts/report_seeds.py"]):
            rr = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            logs.append({"cmd": cmd, "exit": rr.returncode,
                         "tail": (rr.stdout + rr.stderr)[-1500:]})
            print("cmd", " ".join(cmd), "exit", rr.returncode,
                  (rr.stdout.strip().splitlines() or [""])[-1])
            if rr.returncode != 0:
                print(rr.stderr[-1000:]); break
    summary = {"generated_at": datetime.now(timezone.utc).isoformat(),
               "raw_selected": len(seeds), "filtered_kept": len(filtered),
               "filtered_names": [s["name"] for s in filtered],
               "logs": logs,
               "writeback": json.load(open(os.path.join(DATA, "writeback_seeds_summary.json")))
               if os.path.exists(os.path.join(DATA, "writeback_seeds_summary.json")) else None}
    with open(os.path.join(OUT, "synthetic_ingestion_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "synthetic_ingestion_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    print("wrote", os.path.join(OUT, "synthetic_ingestion_summary.json"))


if __name__ == "__main__":
    main()
