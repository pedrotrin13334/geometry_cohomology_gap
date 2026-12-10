"""Tower-guided search: minimize the next-level class increment.

Every mutant at m=5 is scored by k16 - k15, the class increment of the
level extension, with trivial kernels rejected.  The C core pre-filters
blow-ups at level 15, then a single GAP process evaluates all surviving
machines at levels 15 and 16.  The elitist archive updates a Bernoulli
distribution, the same scheme as the long-window search, so the old
columns are mutated as well.

Usage: python3 tower_search.py [generations] [samples]
"""

import json
import os
import random
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import large_search as ls

GAP_FLAGS = os.environ.get("GAP_WORKSPACE_FLAGS",
                           "-o 26g -K 28g").split()
M = 5
NQ = 15
NE = 16
ORDER15_MAX = 20000
ORDER15_MIN = 512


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
    return """LoadPackage("fr");;
machines := {machines};;
for i in [1 .. Length(machines)] do
  trans := machines[i][1];;
  outs := machines[i][2];;
  g1 := MealyElement(trans, outs, 1);;
  g2 := MealyElement(trans, outs, 2);;
  p1 := ActivityPerm(g1, {nq});;
  p2 := ActivityPerm(g2, {nq});;
  G := Group(p1, p2);;
  o15 := Size(G);;
  iso := IsomorphismPcGroup(G);;
  P := Image(iso);;
  k15 := Length(ConjugacyClasses(P));;
  p1 := ActivityPerm(g1, {ne});;
  p2 := ActivityPerm(g2, {ne});;
  H := Group(p1, p2);;
  o16 := Size(H);;
  iso := IsomorphismPcGroup(H);;
  Q := Image(iso);;
  k16 := Length(ConjugacyClasses(Q));;
  Print("sample ", i, " o15 ", o15, " k15 ", k15,
        " o16 ", o16, " k16 ", k16, "\\n");
od;
QUIT;
""".format(machines=machines, nq=NQ, ne=NE)


def evaluate(params_list):
    if not params_list:
        return []
    script = batch_script(params_list)
    gfile = os.path.join(HERE, "tower_search_batch.g")
    with open(gfile, "w") as fh:
        fh.write(script)
    log = os.path.join(HERE, "tower_search_batch.log")
    with open(log, "w") as fh:
        subprocess.run(["timeout", "1800", "gap"] + GAP_FLAGS
                       + ["-q", "-b", gfile],
                       stdout=fh, stderr=subprocess.STDOUT, cwd=HERE)
    data = {}
    try:
        text = open(log).read()
    except OSError:
        return [(None, None, None)] * len(params_list)
    for m in re.finditer(r"^sample (\d+) o15 (\d+) k15 (\d+) "
                         r"o16 (\d+) k16 (\d+)", text, re.M):
        i, o15, k15, o16, k16 = (int(x) for x in m.groups())
        data[i] = (o15, k15, o16, k16)
    out = []
    for idx in range(len(params_list)):
        if (idx + 1) not in data:
            out.append((None, None, None, None, None))
            continue
        o15, k15, o16, k16 = data[idx + 1]
        fit = None
        if o16 > o15 and o15 >= ORDER15_MIN:
            fit = k16 - k15
        out.append((fit, o15, k15, o16, k16))
    return out


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    rng = random.Random(0)
    with open("seed_constrained_m4.json") as fh:
        base = json.load(fh)["best"]["best_params"]
    seed = ls.embed_params(base, M)
    dist = ls.BitDistribution(M, seed_params=seed, alpha=0.3)
    archive = []
    best = None
    hist = []
    # The seed is evaluated explicitly, so the archive starts from the
    # known tower step of the champion lift.
    seed_fit = evaluate([seed])[0]
    if seed_fit[0] is not None:
        fit, o15, k15, o16, k16 = seed_fit
        best = (fit, seed, (o15, k15, o16, k16))
        archive.append((fit, seed))
        print("seed tower increment %s %s" % (fit, best[2]), flush=True)
    for gen in range(generations):
        params = [dist.sample(rng, 0.2) for _ in range(samples)]
        # C-core pre-filter at level 15
        pre = ls.evaluate_params(params, M, NQ, threads=0,
                                 cap=100000, kcap=5000)
        keep = []
        for p, r in zip(params, pre):
            if (r["ns"] and r["ns"][-1] == NQ
                    and ORDER15_MIN <= r["orders"][-1] <= ORDER15_MAX):
                keep.append(p)
        fits = evaluate(keep)
        scored = []
        for p, (fit, o15, k15, o16, k16) in zip(keep, fits):
            if fit is None:
                continue
            scored.append((fit, p, (o15, k15, o16, k16)))
        scored.sort(key=lambda t: t[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            archive.extend((fit, p) for fit, p, _ in scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(4, int(0.3 * samples))]
            dist.update([p for _, p in archive],
                        smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, kept=len(keep),
                             best=best[0],
                             data=best[2],
                             params=best[1]))
            print("gen %d: kept %d of %d, best increment %s %s"
                  % (gen, len(keep), samples, best[0], best[2]),
                  flush=True)
        else:
            hist.append(dict(gen=gen, kept=0, best=None))
            print("gen %d: no valid tower step" % gen, flush=True)
    if best is not None:
        with open("tower_search_best.json", "w") as fh:
            json.dump(dict(m=M, generations=generations, samples=samples,
                           best_increment=best[0], data=best[2],
                           params=best[1], history=hist), fh, indent=1)
        print("wrote tower_search_best.json increment", best[0])


if __name__ == "__main__":
    main()
