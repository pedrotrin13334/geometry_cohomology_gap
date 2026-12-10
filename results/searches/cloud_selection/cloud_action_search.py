"""Cloud-tower action search.

The cloud tower's class numbers at levels 13 to 17, [32, 34, 38, 40,
65], are the reference.  Every mutant at m=4 is scored by the slope of
log(k_n / k_cloud_n) over those levels, the same relative-action
functional used for the natural tower, now with the cloud tower as the
reference.  The seed is the m=4 champion.  The C core pre-filters
level-15 blow-ups, then one GAP process evaluates all kept machines at
levels 13 to 17.

Usage: python3 cloud_action_search.py [generations] [samples]
"""

import json
import os
import random
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import large_search as ls

M = int(os.environ.get("CLOUD_M", "4"))
SEED_FILE = os.environ.get("CLOUD_SEED", "seed_constrained_m4.json")
LEVELS = [13, 14, 15, 16, 17]
KCLOUD = np.array([32.0, 34.0, 38.0, 40.0, 65.0])
ORDER15_MAX = 65536
GAP_FLAGS = os.environ.get("GAP_WORKSPACE_FLAGS",
                           "-o 26g -K 28g").split()


def gap_tables(params, m):
    aut = ls.bitwise_automaton(params, m)
    trans = [[int(y) + 1 for y in row] for row in aut.trans]
    outs = ["(1,2)" if tuple(row) == (1, 0) else "()" for row in aut.out]
    tr = "[" + ",".join("[" + ",".join(str(y) for y in row) + "]"
                        for row in trans) + "]"
    ou = "[" + ",".join(outs) + "]"
    return "[%s,%s]" % (tr, ou)


def batch_script(params_list):
    machines = "[" + ",".join(gap_tables(p, M)
                              for p in params_list) + "]"
    levels = "[" + ",".join(str(n) for n in LEVELS) + "]"
    return """LoadPackage("fr");;
machines := {machines};;
for i in [1 .. Length(machines)] do
  trans := machines[i][1];;
  outs := machines[i][2];;
  g1 := MealyElement(trans, outs, 1);;
  g2 := MealyElement(trans, outs, 2);;
  Print("sample ", i);
  for n in {levels} do
    p1 := ActivityPerm(g1, n);;
    p2 := ActivityPerm(g2, n);;
    G := Group(p1, p2);;
    o := Size(G);;
    iso := IsomorphismPcGroup(G);;
    P := Image(iso);;
    k := Length(ConjugacyClasses(P));;
    Print(" l", n, " ", o, " ", k);
  od;
  Print("\\n");
od;
QUIT;
""".format(machines=machines, levels=levels)


def evaluate(params_list):
    if not params_list:
        return []
    gfile = os.path.join(HERE, "cloud_action_batch.g")
    with open(gfile, "w") as fh:
        fh.write(batch_script(params_list))
    log = os.path.join(HERE, "cloud_action_batch.log")
    with open(log, "w") as fh:
        subprocess.run(["timeout", "1800", "gap"] + GAP_FLAGS
                       + ["-q", "-b", gfile],
                       stdout=fh, stderr=subprocess.STDOUT, cwd=HERE)
    text = ""
    try:
        text = open(log).read()
    except OSError:
        pass
    data = {}
    for m in re.finditer(r"^sample (\d+)((?: l\d+ \d+ \d+)+)", text, re.M):
        i = int(m.group(1))
        pairs = re.findall(r" l(\d+) (\d+) (\d+)", m.group(2))
        data[i] = {int(n): (int(o), int(k)) for n, o, k in pairs}
    out = []
    for idx in range(len(params_list)):
        d = data.get(idx + 1)
        if d is None or any(n not in d for n in LEVELS):
            out.append(None)
            continue
        ks = np.array([float(d[n][1]) for n in LEVELS])
        orders = [int(d[n][0]) for n in LEVELS]
        # The realisation must live in the cloud tower's size class:
        # the final order is at least the base G13 order (512) and the
        # order never shrinks.  This rejects finite order-32 traps.
        if any(ks <= 0) or orders[-1] < 512 or orders[-1] < orders[0]:
            out.append(None)
            continue
        t = np.log(ks / KCLOUD)
        slope = float(np.polyfit(np.array(LEVELS, float), t, 1)[0])
        out.append(dict(slope=slope, ks=[int(x) for x in ks],
                        orders=[int(d[n][0]) for n in LEVELS], t=t.tolist()))
    return out


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    rng = random.Random(0)
    with open(SEED_FILE) as fh:
        seed = json.load(fh)["best"]["best_params"]
    dist = ls.BitDistribution(M, seed_params=seed, alpha=0.3)
    archive = []
    best = None
    hist = []
    seed_fit = evaluate([seed])[0]
    if seed_fit is not None:
        best = (seed_fit["slope"], seed, seed_fit)
        archive.append((seed_fit["slope"], seed))
        print("seed slope %.4f ks %s" % (seed_fit["slope"],
                                         seed_fit["ks"]), flush=True)
    for gen in range(generations):
        params = [dist.sample(rng, 0.2) for _ in range(samples)]
        pre = ls.evaluate_params(params, M, 15, threads=0,
                                 cap=100000, kcap=5000)
        keep = []
        for p, r in zip(params, pre):
            if (r["ns"] and r["ns"][-1] == 15
                    and 8 <= r["orders"][-1] <= ORDER15_MAX):
                keep.append(p)
        fits = evaluate(keep)
        scored = [(f["slope"], p, f) for p, f in zip(keep, fits)
                  if f is not None]
        scored.sort(key=lambda x: x[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            archive.extend((sl, p) for sl, p, _ in scored)
            archive.sort(key=lambda x: x[0])
            archive = archive[:max(4, int(0.3 * samples))]
            dist.update([p for _, p in archive],
                        smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, kept=len(keep), best=best[0],
                             ks=best[2]["ks"]))
            print("gen %d: kept %d, best slope %.4f ks %s"
                  % (gen, len(keep), best[0], best[2]["ks"]),
                  flush=True)
        else:
            hist.append(dict(gen=gen, kept=0, best=None))
            print("gen %d: no valid machine" % gen, flush=True)
    if best is not None:
        with open("cloud_action_best.json", "w") as fh:
            json.dump(dict(m=M, levels=LEVELS, k_cloud=KCLOUD.tolist(),
                           best_slope=best[0], best_ks=best[2]["ks"],
                           best_orders=best[2]["orders"],
                           params=best[1], history=hist), fh, indent=1)
        print("wrote cloud_action_best.json slope %.4f" % best[0])


if __name__ == "__main__":
    main()
