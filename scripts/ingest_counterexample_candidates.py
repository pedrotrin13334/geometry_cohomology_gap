#!/usr/bin/env python3
"""Select extrapolated counterexample-search candidates, novelty-filter them,
and ingest the kept new seeds into the atlas via the standard pipeline.

Usage:
  python3 scripts/ingest_counterexample_candidates.py --tag targeted10m \
      [--max-raw 60] [--max-seeds 20] [--max-per-signature 3]
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import long_candidate_run as lcr
from post_run_filter import canonical_mealy

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="targeted10m")
    ap.add_argument("--max-raw", type=int, default=60)
    ap.add_argument("--max-seeds", type=int, default=20)
    ap.add_argument("--max-per-signature", type=int, default=3)
    ap.add_argument("--no-writeback", action="store_true")
    args = ap.parse_args()
    src = os.path.join(DATA, "counterexample_search_%s.json" % args.tag)
    if not os.path.exists(src):
        raise SystemExit("source search result not found: %s" % src)
    data = json.load(open(src))
    recs = data.get("records", [])
    # rank categories for selection
    def cat(r):
        fl = r.get("flags", {})
        s1 = fl.get("stage1_exponential_word_growth")
        s2 = fl.get("stage2_type_poor_ball")
        s3 = fl.get("stage3_class_budget")
        if s1 and s2:
            return 0
        if s2:
            return 1
        if s1 and s3:
            return 2
        if s1:
            return 3
        return 4
    # Group unique canonical realizations by level signature so raw
    # selection is diverse across profiles, not dominated by one signature.
    by_sig = {}
    seen_canon = {}
    for r in recs:
        sig = tuple((int(x["n"]), x["order"], x["classes"]) for x in r.get("rows", [])
                    if x.get("status") == 0)
        try:
            ck, _, _ = canonical_mealy(r["table"]["trans"], r["table"]["out"], int(r["A"]))
            ck = json.dumps(ck, default=str)
        except Exception:
            ck = r["hash"]
        if ck in seen_canon:
            continue
        seen_canon[ck] = r["hash"]
        by_sig.setdefault(sig, []).append(r)
    for sig in by_sig:
        by_sig[sig].sort(key=lambda r: (cat(r), r.get("target_distance", 9.0),
                                        r.get("sieve_score", 9.0)))
    # round-robin: best of every signature first, then second/third/fourth...
    chosen = []
    seen_h = set()
    per_sig_raw = max(2, args.max_per_signature + 1)
    for layer in range(per_sig_raw):
        sigs = sorted(by_sig.keys(), key=lambda s: (
            cat(by_sig[s][0]), by_sig[s][0].get("target_distance", 9.0),
            by_sig[s][0].get("sieve_score", 9.0)))
        for sig in sigs:
            if len(chosen) >= args.max_raw:
                break
            if layer < len(by_sig[sig]):
                r = by_sig[sig][layer]
                if r["hash"] not in seen_h:
                    seen_h.add(r["hash"])
                    chosen.append(r)
        if len(chosen) >= args.max_raw:
            break
    # ensure closest-profile realizations (best per target) are present
    for tid in ("TARGET_K1_2", "TARGET_K1_3"):
        sub = sorted([r for r in recs if r.get("target_id") == tid],
                     key=lambda r: r.get("target_distance", 9.0))
        added = 0
        for r in sub:
            if added >= 2 or len(chosen) >= args.max_raw:
                break
            if r["hash"] not in seen_h:
                seen_h.add(r["hash"])
                chosen.append(r)
                added += 1
    seeds = []
    for i, r in enumerate(chosen, 1):
        A = int(r["A"])
        trans0 = r["table"]["trans"]
        out0 = r["table"]["out"]
        tr1 = [[int(x) + 1 for x in row] for row in trans0]
        outs = lcr.images_to_cycle_strings(out0, A)
        horizon = max(int(x["n"]) for x in r.get("rows", [{"n": 4}]))
        name = "counterex_%02d_%s" % (i, r["hash"][:8])
        seed = {
            "seed_id": "CEXTRAP_%02d" % i,
            "name": name,
            "family": "counterexample_extrapolation_%s" % r.get("config", args.tag),
            "kind": "mealy",
            "degree": A, "states": len(trans0), "alphabet": A,
            "transitions": tr1, "outputs": outs,
            "horizon": horizon,
            "class_cap": 100000, "chain_order_cap": 5000,
            "notes": ("extrapolated counterexample-search candidate; source=%s; hash=%s; "
                      "config=%s; shard=%s; target_id=%s; target_distance=%.6f; "
                      "sieve_score=%.6f; stage_flags=%s; four_axis_estimate=%s; "
                      "stage4_exact=%s" % (
                          os.path.relpath(src, ROOT), r["hash"], r.get("config"),
                          r.get("shard"), r.get("target_id"), r.get("target_distance", -1),
                          r.get("sieve_score", -1),
                          json.dumps(r.get("flags", {})),
                          json.dumps(r.get("four_axis_estimate", {}), default=str),
                          json.dumps({k: r.get("stage4_exact", {}).get(k) for k in
                                      ("status", "level", "order", "final")}, default=str))),
        }
        if r.get("ball") and r["ball"].get("status") == "OK":
            seed["provided_ball_census"] = r["ball"]
            seed["provided_certificates"] = {
                "ball_census_from_counterexample_extrapolation": True,
                "target_id": r.get("target_id"),
                "stage_flags": r.get("flags"),
                "stage4_exact": r.get("stage4_exact"),
                "axis4_gap_rows": r.get("axis4_gap_rows"),
            }
        seeds.append(seed)
    raw_path = os.path.join(DATA, "counterexample_seed_batch_raw.json")
    batch_path = os.path.join(DATA, "counterexample_seed_batch.json")
    with open(raw_path, "w") as fh:
        json.dump({
            "description": ("Raw candidate seeds selected from %s; %d records; "
                            "category-prioritized (stage1&2, stage2, stage1&3, then closest-profile)." % (
                                os.path.relpath(src, ROOT), len(seeds))),
            "seeds": seeds,
        }, fh, indent=1, default=str)
    print("ingest_counterexample: selected raw candidates=%d -> %s" % (len(seeds), raw_path))
    # novelty filter allowing up to max-per-signature distinct canonical tables
    fcmd = [sys.executable, "scripts/post_run_filter.py", raw_path,
            "--out", batch_path, "--max-seeds", str(args.max_seeds),
            "--max-per-signature", str(args.max_per_signature),
            "--no-two-level-k1-match",
            "--prefix", "counterex", "--id-prefix", "CEXTRAP"]
    print("run", " ".join(fcmd), flush=True)
    r = subprocess.run(fcmd, cwd=ROOT, capture_output=True, text=True)
    print(r.stdout.strip()); print(r.stderr.strip(), file=sys.stderr)
    if r.returncode != 0:
        raise SystemExit("post_run_filter failed exit=%d" % r.returncode)
    filtered = json.load(open(batch_path)).get("seeds", [])
    print("filtered kept seeds=%d" % len(filtered))
    logs = []
    if filtered and not args.no_writeback:
        for cmd in ([sys.executable, "scripts/seed_ingest.py", batch_path],
                    [sys.executable, "scripts/candidate_study.py"],
                    [sys.executable, "scripts/writeback_seeds.py"],
                    [sys.executable, "scripts/report_seeds.py"]):
            print("run", " ".join(cmd), flush=True)
            rr = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            logs.append({"cmd": cmd, "exit": rr.returncode,
                         "stdout_tail": rr.stdout[-2000:], "stderr_tail": rr.stderr[-1000:]})
            print("exit=%d %s" % (rr.returncode, (rr.stdout.strip().splitlines() or [""])[-1]))
            if rr.returncode != 0:
                print(rr.stderr[-2000:], file=sys.stderr)
                break
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": os.path.relpath(src, ROOT),
        "tag": args.tag,
        "raw_selected": len(seeds),
        "filtered_kept": len(filtered),
        "max_per_signature": args.max_per_signature,
        "max_seeds": args.max_seeds,
        "filtered_names": [s["name"] for s in filtered],
        "logs": logs,
        "writeback": json.load(open(os.path.join(DATA, "writeback_seeds_summary.json")))
        if os.path.exists(os.path.join(DATA, "writeback_seeds_summary.json")) else None,
    }
    with open(os.path.join(OUT, "counterexample_ingestion_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "counterexample_ingestion_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    print("summary:", os.path.join(OUT, "counterexample_ingestion_summary.json"))


if __name__ == "__main__":
    main()
