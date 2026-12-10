"""Validation gate for evolutionary search proposals.

The C-core search sees only levels up to 15, and its window can reward
an early deficit that is erased later.  This script takes the top
proposals recorded by the search, extends each one with the order-first
GAP method to a validation depth, and compares it with the seed on
aligned long windows.  A proposal is accepted only if its relative
rate on the aligned window is more negative than the seed's and its
long-window certificate at the validation depth passes.

Usage:
    python3 validate_proposals.py --search search_evolve_m5.json --m 5 \
        --gap-levels 16,17,18,19,20 --seed-record champion_m3.json \
        --out validated_m5.json
"""

import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import large_search as ls
import automaton_action as aa

GEN = os.path.join(HERE, "gap_fast_profile.py")


def parse_gap_log(path):
    orders, classes = {}, {}
    try:
        text = open(path).read()
    except OSError:
        return orders, classes
    for n, o in re.findall(r"^level (\d+) order (\d+)", text, re.M):
        orders[int(n)] = int(o)
    for n, k in re.findall(r"^level (\d+) classes (\d+)", text, re.M):
        classes[int(n)] = int(k)
    return orders, classes


def validate_one(params, m, gap_levels, workdir, tag, timeout=1800):
    res = ls.evaluate_params([params], m, 15, threads=0,
                             cap=100000, kcap=5000)[0]
    ns = list(res["ns"])
    orders = list(res["orders"])
    ks = list(res["classes"])
    if not ns or ns[-1] < 15:
        return None, "C core stopped at level %s" % (ns[-1] if ns else None)
    prev_order, prev_classes = orders[-1], ks[-1]
    src = os.path.join(workdir, "%s.json" % tag)
    with open(src, "w") as fh:
        json.dump({"best": {"best_params": params}}, fh)
    gap_out = os.path.join(workdir, "%s.g" % tag)
    log = os.path.join(workdir, "%s.log" % tag)
    levels = ",".join(str(n) for n in gap_levels)
    subprocess.run([sys.executable, GEN, "--source", src, "--m", str(m),
                    "--levels", levels, "--prev-order", str(prev_order),
                    "--prev-classes", str(prev_classes), "--out", gap_out],
                   check=True, cwd=HERE)
    gap_flags = os.environ.get("GAP_WORKSPACE_FLAGS",
                               "-o 26g -K 28g").split()
    with open(log, "w") as fh:
        subprocess.run(["timeout", str(timeout), "gap"] + gap_flags
                       + ["-q", "-b", gap_out],
                       stdout=fh, stderr=subprocess.STDOUT, cwd=HERE)
    go, gk = parse_gap_log(log)
    for n in gap_levels:
        if n in go:
            ns.append(n)
            orders.append(go[n])
            if n in gk:
                ks.append(gk[n])
    return dict(ns=ns, orders=orders, ks=ks), None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--search", required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--gap-levels", default="16,17,18,19,20")
    ap.add_argument("--seed-record", default="champion_m3.json")
    ap.add_argument("--window-start", type=int, default=10)
    ap.add_argument("--max-proposals", type=int, default=3)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    with open(args.search) as fh:
        d = json.load(fh)
    props = d.get("top") or [dict(key=d["best"]["global_best"],
                                  params=d["best"]["best_params"])]
    props = props[:args.max_proposals]
    with open(args.seed_record) as fh:
        rec = json.load(fh)
    sns = rec["levels"]["ns"]
    sks = rec["levels"]["classes"]
    gap_levels = [int(x) for x in args.gap_levels.split(",")]
    end = max(gap_levels)
    sel = [i for i, n in enumerate(sns)
           if args.window_start <= n <= end]
    seed_act = aa.relative_action([sns[i] for i in sel],
                                  [sks[i] for i in sel])
    print("seed relative rate %d-%d: %.4f"
          % (args.window_start, end, seed_act["rel_rate"]))
    results = []
    workdir = os.path.join(HERE, "validation_m%d" % args.m)
    os.makedirs(workdir, exist_ok=True)
    for idx, prop in enumerate(props):
        tag = "proposal%d" % idx
        print("validating %s key %.4f ..." % (tag, prop["key"]), flush=True)
        data, err = validate_one(prop["params"], args.m, gap_levels,
                                 workdir, tag)
        if data is None:
            print("  skipped:", err)
            results.append(dict(key=prop["key"], error=err))
            continue
        pns, pks, porders = data["ns"], data["ks"], data["orders"]
        common = [i for i, n in enumerate(pns)
                  if args.window_start <= n <= end]
        pact = aa.relative_action([pns[i] for i in common],
                                  [pks[i] for i in common])
        cert = aa.long_window_certificate(pns, pks, porders, window=6)
        accepted = (cert is not None and cert["growing"]
                    and cert["order_tail_plateau"] <= 2
                    and pact["rel_rate"] < seed_act["rel_rate"])
        print("  levels %s" % pns)
        print("  ks %s" % pks)
        print("  orders %s" % porders)
        print("  rate %d-%d %.4f certificate %s tail_plateau %s "
              "accepted %s"
              % (args.window_start, end, pact["rel_rate"],
                 cert["growing"] if cert else None,
                 cert["order_tail_plateau"] if cert else None, accepted))
        results.append(dict(key=prop["key"], params=prop["params"],
                            levels=pns, ks=pks, orders=porders,
                            rel_rate=pact["rel_rate"],
                            certificate=cert, accepted=accepted))
    with open(args.out, "w") as fh:
        json.dump(dict(m=args.m, gap_levels=gap_levels,
                       seed_rate=seed_act["rel_rate"],
                       proposals=results), fh, indent=1)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
