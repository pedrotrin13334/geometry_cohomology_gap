"""Tower-guided embedding step for the evolutionary champion.

Instead of the zero-fill lift, choose the new column of the m+1
machine by the tower rule: minimize the class increment at the next
level, k16 - k15.  The level-15 data come from the C core, the
level-16 data from the fast GAP profile.  The winner is the
tower-guided m=5 seed.

Usage: python3 tower_embedding.py
"""

import itertools
import json
import os
import re
import subprocess
import sys

import large_search as ls

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

GEN = os.path.join(HERE, "gap_fast_profile.py")
WORK = os.path.join(HERE, "tower_m5")
GAP_FLAGS = os.environ.get("GAP_WORKSPACE_FLAGS",
                           "-o 26g -K 28g").split()


def parse_level(log_path, level):
    order = classes = None
    try:
        text = open(log_path).read()
    except OSError:
        return None, None
    m = re.search(r"^level %d order (\d+)" % level, text, re.M)
    if m:
        order = int(m.group(1))
    m = re.search(r"^level %d classes (\d+)" % level, text, re.M)
    if m:
        classes = int(m.group(1))
    return order, classes


def main():
    os.makedirs(WORK, exist_ok=True)
    with open("seed_constrained_m4.json") as fh:
        p = json.load(fh)["best"]["best_params"]
    rows = []
    for ax0, ax1, bx0, bx1, om in itertools.product([0, 1], repeat=5):
        q = {"a": [list(p["a"][0]) + [ax0], list(p["a"][1]) + [ax1]],
             "b": [list(p["b"][0]) + [bx0], list(p["b"][1]) + [bx1]],
             "omask": list(p["omask"]) + [om]}
        tag = "c%d%d%d%d%d" % (ax0, ax1, bx0, bx1, om)
        res = ls.evaluate_params([q], 5, 15, threads=0,
                                 cap=100000, kcap=5000)[0]
        if not res["ns"] or res["ns"][-1] < 15:
            rows.append(dict(tag=tag, bits=(ax0, ax1, bx0, bx1, om),
                             note="C core stopped at %s"
                             % (res["ns"][-1] if res["ns"] else None)))
            continue
        o15 = res["orders"][-1]
        k15 = res["classes"][-1]
        src = os.path.join(WORK, tag + ".json")
        with open(src, "w") as fh:
            json.dump({"best": {"best_params": q}}, fh)
        out = os.path.join(WORK, tag + ".g")
        log = os.path.join(WORK, tag + ".log")
        subprocess.run([sys.executable, GEN, "--source", src, "--m", "5",
                        "--levels", "16", "--prev-order", str(o15),
                        "--prev-classes", str(k15), "--out", out],
                       check=True, cwd=HERE)
        with open(log, "w") as fh:
            subprocess.run(["timeout", "600", "gap"] + GAP_FLAGS
                           + ["-q", "-b", out],
                           stdout=fh, stderr=subprocess.STDOUT, cwd=HERE)
        o16, k16 = parse_level(log, 16)
        inc = None if (k16 is None or k15 is None) else k16 - k15
        rows.append(dict(tag=tag, bits=(ax0, ax1, bx0, bx1, om),
                         order15=o15, k15=k15, order16=o16, k16=k16,
                         increment=inc,
                         kernel=(o16 // o15 if o16 and o15 else None)))
        print("%s  k15 %s k16 %s inc %s kernel %s"
              % (tag, k15, k16, inc, rows[-1].get("kernel")), flush=True)
    good = [r for r in rows if r.get("increment") is not None]
    good.sort(key=lambda r: (r["increment"], r["k16"]))
    print("\ntower order (smallest increment first):")
    for r in good[:8]:
        print(r["bits"], "k15", r["k15"], "k16", r["k16"],
              "inc", r["increment"], "kernel", r.get("kernel"))
    if good:
        best = good[0]
        with open(os.path.join(WORK, best["tag"] + ".json")) as fh:
            q = json.load(fh)["best"]["best_params"]
        with open("seed_tower_m5.json", "w") as fh:
            json.dump({"m": 5, "source": "tower-guided embedding step, "
                       "minimum k16 - k15", "best": {"best_params": q},
                       "tower_increment": best["increment"],
                       "bits": best["bits"]}, fh)
        print("\nwrote seed_tower_m5.json from", best["tag"],
              "increment", best["increment"])
    with open(os.path.join(WORK, "summary.json"), "w") as fh:
        json.dump(rows, fh, indent=1)


if __name__ == "__main__":
    main()
