#!/usr/bin/env python3
"""Select best Osin-extrapolation candidates, novelty-filter, and ingest
them as new seeds."""
import argparse, csv, json, os, subprocess, sys
from collections import defaultdict
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import long_candidate_run as lcr
from post_run_filter import canonical_mealy

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-raw", type=int, default=44)
    ap.add_argument("--max-seeds", type=int, default=20)
    ap.add_argument("--max-per-signature", type=int, default=3)
    ap.add_argument("--no-writeback", action="store_true")
    args = ap.parse_args()
    src = os.path.join(OUT, "osin_extrapolation_results.json")
    data = json.load(open(src))
    recs = [r for r in data["records"] if r.get("trans") and r.get("out")]
    # group by level signature, canonical-dedupe
    by_sig = defaultdict(list)
    seen_canon = {}
    for r in recs:
        sig = tuple((int(x["n"]), x["order"], x["classes"]) for x in r.get("rows", [])
                    if x.get("status") == 0)
        try:
            ck, _, _ = canonical_mealy(r["trans"], r["out"], int(r["A"]))
            ck = json.dumps(ck, default=str)
        except Exception:
            ck = r["hash"]
        if ck in seen_canon:
            continue
        seen_canon[ck] = r["hash"]
        by_sig[sig].append(r)
    for sig in by_sig:
        by_sig[sig].sort(key=lambda r: (
            not (r.get("target_flags") or {}).get("stage1_exponential_word_growth", False),
            (r.get("target_flags") or {}).get("target_distance", 99.0),
            (r.get("target_flags") or {}).get("osin_search_score", 99.0)))
    # round-robin per signature, prioritizing closest target / best score
    chosen = []
    seen_h = set()
    max_layer = max(3, args.max_per_signature + 1)
    for layer in range(max_layer):
        sigs = sorted(by_sig.keys(), key=lambda s: (
            not (by_sig[s][0].get("target_flags") or {}).get("stage1_exponential_word_growth", False),
            (by_sig[s][0].get("target_flags") or {}).get("osin_search_score", 99.0),
            (by_sig[s][0].get("target_flags") or {}).get("target_distance", 99.0)))
        for sig in sigs:
            if len(chosen) >= args.max_raw:
                break
            if layer < len(by_sig[sig]):
                r = by_sig[sig][layer]
                if r["hash"] not in seen_h:
                    seen_h.add(r["hash"]); chosen.append(r)
        if len(chosen) >= args.max_raw:
            break
    # ensure best overall near-margin entries are present
    best_margin = sorted(recs, key=lambda r: (r.get("ball") or {}).get("margin", 99.0))
    for r in best_margin[:10]:
        if len(chosen) >= args.max_raw:
            break
        if r["hash"] not in seen_h:
            seen_h.add(r["hash"]); chosen.append(r)
    seeds = []
    for i, r in enumerate(chosen, 1):
        A = int(r["A"])
        tr1 = [[int(x) + 1 for x in row] for row in r["trans"]]
        outs = lcr.images_to_cycle_strings(r["out"], A)
        horizon = max(int(x["n"]) for x in r.get("rows", [{"n": 4}]))
        name = "osin_%02d_%s" % (i, r["hash"][:8])
        seed = {
            "seed_id": "OSIN_%02d" % i, "name": name,
            "family": "osin_extrapolation_%s" % str(r.get("parent", "unknown")),
            "kind": "mealy", "degree": A, "states": len(r["trans"]), "alphabet": A,
            "transitions": tr1, "outputs": outs, "horizon": horizon,
            "class_cap": 100000, "chain_order_cap": 5000,
            "notes": ("Osin-layer extrapolation best candidate; hash=%s; parent=%s; "
                      "target_flags=%s; four_axis_features=%s; stage4_exact=%s" % (
                          r["hash"], r.get("parent"),
                          json.dumps(r.get("target_flags"), default=str),
                          json.dumps({k: (r.get("features") or {}).get(k) for k in
                                      ("k1_v2", "comp_rate", "alpha_class", "alpha_trend", "class_rate")},
                                     default=str),
                          json.dumps({k: (r.get("stage4_exact") or {}).get(k) for k in
                                      ("status", "level", "order", "final")}, default=str))),
        }
        if r.get("ball") and r["ball"].get("status") == "OK":
            seed["provided_ball_census"] = r["ball"]
            seed["provided_certificates"] = {
                "ball_census_from_osin_extrapolation": True,
                "target_flags": r.get("target_flags"),
                "stage4_exact": r.get("stage4_exact"),
                "axis4_gap_rows": r.get("axis4_gap_rows"),
            }
        seeds.append(seed)
    raw_path = os.path.join(DATA, "osin_seed_batch_raw.json")
    batch_path = os.path.join(DATA, "osin_seed_batch.json")
    with open(raw_path, "w") as fh:
        json.dump({"description": "Raw selected Osin-extrapolation seeds; source=%s; %d records." % (
            os.path.relpath(src, ROOT), len(seeds)), "seeds": seeds}, fh, indent=1, default=str)
    print("ingest_osin: selected raw=%d sigs=%d" % (len(seeds), len(by_sig)))
    r = subprocess.run([sys.executable, "scripts/post_run_filter.py", raw_path,
                        "--out", batch_path, "--max-seeds", str(args.max_seeds),
                        "--max-per-signature", str(args.max_per_signature),
                        "--no-two-level-k1-match", "--prefix", "osin",
                        "--id-prefix", "OSIN"], cwd=ROOT, capture_output=True, text=True)
    print(r.stdout.strip(), flush=True)
    if r.returncode != 0:
        print(r.stderr); raise SystemExit(1)
    filtered = json.load(open(batch_path)).get("seeds", [])
    print("ingest_osin: filtered kept=%d" % len(filtered))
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
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": os.path.relpath(src, ROOT),
        "raw_selected": len(seeds), "filtered_kept": len(filtered),
        "filtered_names": [s["name"] for s in filtered],
        "logs": logs,
        "writeback": json.load(open(os.path.join(DATA, "writeback_seeds_summary.json")))
        if os.path.exists(os.path.join(DATA, "writeback_seeds_summary.json")) else None,
    }
    with open(os.path.join(OUT, "osin_ingestion_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "osin_ingestion_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    print("wrote", os.path.join(OUT, "osin_ingestion_summary.json"))


if __name__ == "__main__":
    main()
