#!/usr/bin/env python3
"""Class-fusion entropy of the 648 sibling (C127).

The level groups G_n have exact class numbers

    k(G_1)=3, k(G_2)=17, k(G_3)=702.

The restriction maps pi_n: Cl(G_n) -> Cl(G_{n-1}) form the class
tower. This script computes the tower and its information content:

    H(C_n)            entropy of the class of a random element,
    H(C_n | C_{n-1})  class information added at level n,
    H_unif            conditional entropy over classes uniformly.

The finite-level alpha_n = log2 k(G_n)/log2 |G_n| is a leaf
normalization. The bridge to the infinite group is the fusion
channel: the class of a word at depth n is built from the parent
class plus H(C_n|C_{n-1}) bits on average. The counting bound is

    log c_G(R) <= min_n { log k(G_n) + log N_n(R) },

where N_n(R) is the number of class portraits at depth n realizable
by words of length at most R. The fusion entropy is a diagnostic of
coherence. Replacing k(G_n) by 2^H(C_n) would need a concentration
theorem that controls the tail, which is not proved. The portrait
count N_n(R) is the L5 support label and the distortion n(R) is L2.

Tables: class_fusion, class_fusion_matrix, class_fusion_summary.
Report: data/CLASS_FUSION.md.
"""

from __future__ import annotations

import math
import sqlite3
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
TMP = HERE / "tmp_class_fusion"

GAP = r"""
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
trans := [[1,2,2],[1,2,2]];;
outs := [[3,1,2],[2,1,3]];;
gs := List([1,2], i -> MealyElement(trans, outs, i));;
g1 := List(gs, g -> ActivityPerm(g,1));;
G1 := Group(g1);;
g2 := List(gs, g -> ActivityPerm(g,2));;
G2 := Group(g2);;
g3 := List(gs, g -> ActivityPerm(g,3));;
G3 := Group(g3);;
pi21 := GroupHomomorphismByImagesNC(G2, G1, g2, g1);;
pi32 := GroupHomomorphismByImagesNC(G3, G2, g3, g2);;
cc1 := ConjugacyClasses(G1);;
cc2 := ConjugacyClasses(G2);;
cc3 := ConjugacyClasses(G3);;
Print("K\t1\t", Length(cc1), "\t", Size(G1), "\n");
Print("K\t2\t", Length(cc2), "\t", Size(G2), "\n");
Print("K\t3\t", Length(cc3), "\t", Size(G3), "\n");
for c in cc2 do
  x := Image(pi21, Representative(c));;
  j := First([1..Length(cc1)], j -> x in cc1[j]);;
  Print("F\t2\t", Size(c), "\t", j, "\n");
od;
for c in cc3 do
  x := Image(pi32, Representative(c));;
  j := First([1..Length(cc2)], j -> x in cc2[j]);;
  Print("F\t3\t", Size(c), "\t", j, "\n");
od;
QUIT;
"""


def entropy_weights(sizes):
    total = sum(sizes)
    return -sum((s / total) * math.log2(s / total) for s in sizes)


def main():
    TMP.mkdir(exist_ok=True)
    path = TMP / "class_fusion.g"
    path.write_text(GAP)
    cache = TMP / "class_fusion.out"
    if cache.exists() and cache.read_text().count("\nF\t") >= 719:
        out = cache.read_text()
    else:
        proc = subprocess.run(
            ["timeout", "600", "gap", "-q", str(path)],
            capture_output=True, text=True, timeout=620,
        )
        out = proc.stdout or ""
        cache.write_text(out)
    levels = {}
    fusion = {}
    for line in out.splitlines():
        parts = line.split("\t")
        if parts[0] == "K":
            lev = int(parts[1])
            levels[lev] = (int(parts[2]), int(parts[3]))
        elif parts[0] == "F":
            lev = int(parts[1])
            fusion.setdefault(lev, []).append(
                (int(parts[2]), int(parts[3]))
            )
    if 3 not in fusion or len(fusion.get(3, [])) != 702:
        raise SystemExit(
            "unexpected GAP output:\n" + out[-2000:]
        )

    k = {lev: levels[lev][0] for lev in levels}
    order = {lev: levels[lev][1] for lev in levels}

    alpha = {lev: math.log2(k[lev]) / math.log2(order[lev]) for lev in k}

    # Weighted class entropies from the class sizes.
    H = {}
    for lev in (2, 3):
        H[lev] = entropy_weights([s for s, _ in fusion[lev]])

    # Level-1 class sizes: recompute from the level-2 fusion parents.
    # Each class of G1 is a union of level-2 classes. The level-2
    # fusion gives the sizes of the unions.
    parent1 = {}
    for s, p in fusion[2]:
        parent1[p] = parent1.get(p, 0) + s
    H[1] = entropy_weights(list(parent1.values()))

    # Added entropies and uniform conditional entropies.
    added = {}
    uniform = {}
    branch = {}
    for lev in (2, 3):
        added[lev] = H[lev] - H[lev - 1]
        groups = {}
        for s, p in fusion[lev]:
            groups.setdefault(p, []).append(s)
        counts = {p: len(v) for p, v in groups.items()}
        uniform[lev] = -sum(
            (c / k[lev]) * math.log2(c / k[lev])
            for c in counts.values()
        )
        branch[lev] = (min(counts.values()), max(counts.values()),
                       len(counts))

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS class_fusion")
    con.execute(
        """
        CREATE TABLE class_fusion (
          level INTEGER PRIMARY KEY, classes INTEGER,
          group_order TEXT, alpha REAL, H_class REAL,
          H_added REAL, H_uniform REAL, branch_min INTEGER,
          branch_max INTEGER, branch_parents INTEGER, k_ratio REAL
        )
        """
    )
    rows = []
    for lev in (1, 2, 3):
        rows.append((
            lev, k[lev], str(order[lev]), alpha[lev], H[lev],
            None if lev == 1 else added[lev],
            None if lev == 1 else uniform[lev],
            None if lev == 1 else branch[lev][0],
            None if lev == 1 else branch[lev][1],
            None if lev == 1 else branch[lev][2],
            None if lev == 1 else k[lev] / k[lev - 1],
        ))
    con.executemany(
        "INSERT INTO class_fusion VALUES (?,?,?,?,?,?,?,?,?,?,?)", rows
    )

    con.execute("DROP TABLE IF EXISTS class_fusion_matrix")
    con.execute(
        """
        CREATE TABLE class_fusion_matrix (
          level INTEGER, parent INTEGER, children INTEGER,
          total_size TEXT, entropy REAL, share REAL,
          PRIMARY KEY (level, parent)
        )
        """
    )
    mat = []
    for lev in (2, 3):
        groups = {}
        for s, p in fusion[lev]:
            groups.setdefault(p, []).append(s)
        total = order[lev]
        for p in sorted(groups):
            sizes = groups[p]
            mat.append((
                lev, p, len(sizes), str(sum(sizes)),
                entropy_weights(sizes), sum(sizes) / total,
            ))
    con.executemany(
        "INSERT INTO class_fusion_matrix VALUES (?,?,?,?,?,?)", mat
    )

    con.execute("DROP TABLE IF EXISTS class_fusion_summary")
    con.execute(
        """
        CREATE TABLE class_fusion_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    summary = [
        ("classes_level1", float(k[1]), "G1 = S3"),
        ("classes_level2", float(k[2]), "exact GAP"),
        ("classes_level3", float(k[3]), "exact GAP"),
        ("alpha_level1", alpha[1], "log2 k / log2 order"),
        ("alpha_level2", alpha[2], "log2 k / log2 order"),
        ("alpha_level3", alpha[3], "log2 k / log2 order"),
        ("H_added_level2", added[2], "bits, weighted"),
        ("H_added_level3", added[3], "bits, weighted"),
        ("H_uniform_level2", uniform[2], "bits, uniform over classes"),
        ("H_uniform_level3", uniform[3], "bits, uniform over classes"),
        ("branch_max_level3", float(branch[3][1]),
         "largest fiber over a level-2 class"),
        ("added_rate_level2", added[2] / math.log2(order[2] / order[1]),
         "H_added / log2 index"),
        ("added_rate_level3", added[3] / math.log2(order[3] / order[2]),
         "H_added / log2 index"),
    ]
    con.executemany(
        "INSERT INTO class_fusion_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    def fmt(n):
        n = int(n)
        if n <= 10**12:
            return f"{n:,}"
        mant, exp = f"{n:.3e}".split("e")
        return f"{mant}\\times10^{{{int(exp)}}}"

    lines = [
        "# Class-fusion entropy of the 648 sibling",
        "",
        "The level groups have exact class numbers",
        "$$k(G_1)=3,\\qquad k(G_2)=17,\\qquad k(G_3)=702.$$",
        "The restriction maps $\\pi_n:\\mathrm{Cl}(G_n)\\to",
        "\\mathrm{Cl}(G_{n-1})$ make the class tower. The class",
        "information",
        "$$\\alpha_n=\\frac{\\log_2 k(G_n)}{\\log_2|G_n|}$$",
        "falls:",
        "$$\\alpha_1=0.6131,\\qquad \\alpha_2=0.4376,\\qquad",
        "\\alpha_3=0.3194.$$",
        "The level-3 value is new. The earlier probes recorded the",
        "level-3 class number as out of reach. Direct GAP",
        "`ConjugacyClasses` returns 702, and the class sizes sum to",
        "$|G_3|=816293376$.",
        "",
        "## The fusion channel",
        "",
        "For a random element of $G_n$, let $C_n$ be its class.",
        "The class at level $n$ determines the class at level",
        "$n-1$, so the chain is a channel. Its information content is",
        "$$H(C_1)=1.459,\\qquad H(C_2)=3.446,\\qquad",
        "H(C_3)=6.872\\ \\text{bits}.$$",
        "The added information is",
        "$$H(C_2\\mid C_1)=1.987,\\qquad",
        "H(C_3\\mid C_2)=3.426\\ \\text{bits}.$$",
        "The added bits grow, but much more slowly than the log",
        "index: the normalized rates are 0.294 and 0.169.",
        "",
        "## The fusion is coherent",
        "",
        "The 702 classes of $G_3$ map onto the 17 classes of $G_2$",
        "with fiber sizes between 3 and 196. One parent class",
        "receives 196 of the 702 classes, 28 percent. The fusion is",
        "far from uniform: the uniform-over-classes conditional",
        "entropy is 3.317 bits, while the weighted conditional",
        "entropy is 3.426 bits. The tower is not a product of",
        "independent class choices. A large part of the class",
        "information is inherited from the parent, and the added",
        "rate relative to the log index falls.",
        "",
        "| level | $k(G_n)$ | $\\alpha_n$ | $H(C_n)$ | added | uniform | fibers |",
        "|---|---|---|---|---|---|---|",
    ]
    for lev in (1, 2, 3):
        if lev == 1:
            lines.append(
                f"| 1 | 3 | {alpha[1]:.4f} | {H[1]:.3f} | -- | -- | -- |"
            )
        else:
            lines.append(
                f"| {lev} | {k[lev]} | {alpha[lev]:.4f} | "
                f"{H[lev]:.3f} | {added[lev]:.3f} | "
                f"{uniform[lev]:.3f} | {branch[lev][0]}--{branch[lev][1]} |"
            )
    lines += [
        "",
        "## The bridge",
        "",
        "The finite-level $\\alpha_n$ is a leaf normalization. The",
        "infinite object is the fusion channel. A word of length $R$",
        "has a class portrait at every depth. If $N_n(R)$ is the",
        "number of portraits at depth $n$ reachable by words of",
        "length at most $R$, then the class count is bounded by",
        "$$c_G(R)\\le \\min_n\\left\\{k(G_n)\\,N_n(R)\\right\\}.$$",
        "The first factor is the leaf count at depth $n$. The",
        "second is the support-label count of L5. The depth $n(R)$",
        "at which words of length $R$ can act is the distortion",
        "problem L2.",
        "",
        "The fusion channel suggests a sharper bound. If the class",
        "distribution is concentrated, the effective number of",
        "classes is $2^{H(C_n)}$ rather than $k(G_n)$. The data show",
        "the concentration: $H(C_n)$ is well below $\\log_2 k(G_n)$",
        "and the added rate falls. But an average entropy does not",
        "control the tail, and the number of classes counts the",
        "tail. A concentration theorem, or a max-fiber bound",
        "compatible across levels, is the missing quantitative",
        "piece.",
        "",
        "The data give the leaf count and the fusion entropy, and",
        "show that the tower is coherent rather than product-like.",
        "They do not yet give $N_n(R)$ or $n(R)$, so subexponential",
        "conjugacy growth is not proved.",
        "",
        "The structural counterpart is the section-coherence",
        "cocycle. The finite merging schemes must agree on overlaps",
        "to pass to the infinite group. The fusion matrix is the",
        "shadow of that cocycle at the level of class counts. A",
        "nonzero coherence class is the obstruction that the earlier",
        "constructions kept hitting.",
        "",
        "Tables: `class_fusion`, `class_fusion_matrix` and",
        "`class_fusion_summary`.",
    ]
    (DATA / "CLASS_FUSION.md").write_text("\n".join(lines) + "\n")
    print("class_fusion:", k, "alpha", [round(alpha[x], 4) for x in (1, 2, 3)],
          "added", round(added[2], 3), round(added[3], 3))


if __name__ == "__main__":
    main()
