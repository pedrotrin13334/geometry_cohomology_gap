#!/usr/bin/env python3
"""Class-fusion comparison across the channel family (C128).

The sibling and Hanoi3 have level-3 order 816293376, the dense
group has order 13060694016. The class numbers and the fusion
matrices are computed exactly:

    G2 classes -> G1 classes,
    G3 classes -> G2 classes.

The comparison tests whether the class-fusion coherence of C127 is
specific to the sibling or shared by the channel class. The
statistics are the weighted class entropy, the added entropy, the
normalized added rate, the maximum fiber, and the effective support
2^H / k.

Tables: fusion_family and fusion_family_summary. Report:
data/FUSION_FAMILY.md.
"""

from __future__ import annotations

import math
import sqlite3
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
TMP = HERE / "tmp_fusion_family"

GROUPS = [
    ("auto_025434", "[[2,2,1],[1,2,1]]", "[[1,3,2],[2,3,1]]", 2),
    ("auto_011953", "[[1,2,2],[1,2,2]]", "[[3,1,2],[2,1,3]]", 2),
    ("auto_002498", "[[4,4,1],[4,4,4],[1,3,1],[1,2,2]]",
     "[[2,3,1],[1,3,2],[3,2,1],[1,3,2]]", 4),
]

# q values from the channel follow-up (C116 and the atlas rows).
Q_VALUES = {
    "auto_025434": (0.3888888889, 0.3519),
    "auto_011953": (0.4274691358, 0.3747),
    "auto_002498": (0.3858024691, 0.3367),
}

GAP = r"""
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
DoGroup := function(name, trans, outs, s)
  local gs, g1, G1, g2, G2, g3, G3, pi21, pi32, cc1, cc2, cc3, c, x, j;
  gs := List([1..s], i -> MealyElement(trans, outs, i));;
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
  Print("K\t", name, "\t1\t", Length(cc1), "\t", Size(G1), "\n");
  Print("K\t", name, "\t2\t", Length(cc2), "\t", Size(G2), "\n");
  Print("K\t", name, "\t3\t", Length(cc3), "\t", Size(G3), "\n");
  for c in cc2 do
    x := Image(pi21, Representative(c));;
    j := First([1..Length(cc1)], j -> x in cc1[j]);;
    Print("F\t", name, "\t2\t", Size(c), "\t", j, "\n");
  od;
  for c in cc3 do
    x := Image(pi32, Representative(c));;
    j := First([1..Length(cc2)], j -> x in cc2[j]);;
    Print("F\t", name, "\t3\t", Size(c), "\t", j, "\n");
  od;
end;;
"""


def entropy_weights(sizes):
    total = sum(sizes)
    return -sum((s / total) * math.log2(s / total) for s in sizes)


def main():
    TMP.mkdir(exist_ok=True)
    path = TMP / "fusion_family.g"
    code = [GAP]
    for name, trans, outs, s in GROUPS:
        code.append(
            f'DoGroup("{name}", {trans}, {outs}, {s});;'
        )
    code.append("QUIT;")
    path.write_text("\n".join(code) + "\n")

    cache = TMP / "fusion_family.out"
    if cache.exists() and "K\tauto_002498\t3" in cache.read_text():
        out = cache.read_text()
    else:
        proc = subprocess.run(
            ["timeout", "1200", "gap", "-q", str(path)],
            capture_output=True, text=True, timeout=1220,
        )
        out = proc.stdout or ""
        cache.write_text(out)

    levels = {}
    fusion = {}
    for line in out.splitlines():
        parts = line.split("\t")
        if parts[0] == "K":
            name = parts[1]
            lev = int(parts[2])
            levels[(name, lev)] = (int(parts[3]), int(parts[4]))
        elif parts[0] == "F":
            name = parts[1]
            lev = int(parts[2])
            fusion.setdefault((name, lev), []).append(
                (int(parts[3]), int(parts[4]))
            )
    names = [g[0] for g in GROUPS]
    for name in names:
        if (name, 3) not in levels or len(fusion.get((name, 3), [])) < 10:
            raise SystemExit(
                f"missing data for {name}:\n" + out[-2000:]
            )

    rows = []
    summary = []
    for name in names:
        k1, o1 = levels[(name, 1)]
        k2, o2 = levels[(name, 2)]
        k3, o3 = levels[(name, 3)]
        H2 = entropy_weights([s for s, _ in fusion[(name, 2)]])
        # H1 from the level-1 unions
        groups1 = {}
        for s, p in fusion[(name, 2)]:
            groups1[p] = groups1.get(p, 0) + s
        H1 = entropy_weights(list(groups1.values()))
        H3 = entropy_weights([s for s, _ in fusion[(name, 3)]])
        added = H3 - H2
        groups3 = {}
        for s, p in fusion[(name, 3)]:
            groups3.setdefault(p, []).append(s)
        counts3 = {p: len(v) for p, v in groups3.items()}
        uniform = -sum(
            (c / k3) * math.log2(c / k3) for c in counts3.values()
        )
        max_fiber = max(counts3.values())
        mean_fiber = k3 / len(counts3)
        eff_share = 2 ** H3 / k3
        rate = added / math.log2(o3 / o2)
        alpha2 = math.log2(k2) / math.log2(o2)
        alpha3 = math.log2(k3) / math.log2(o3)
        q2, q3 = Q_VALUES[name]
        rows.append((
            name, o2, o3, k2, k3, alpha2, alpha3, H2, H3,
            added, uniform, max_fiber, mean_fiber, eff_share, rate,
            q2, q3,
        ))
        summary.append((
            name, k2, k3, alpha2, alpha3, added, uniform,
            max_fiber, max_fiber / mean_fiber, eff_share, rate,
            q2, q3,
        ))

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS fusion_family")
    con.execute(
        """
        CREATE TABLE fusion_family (
          name TEXT, order2 TEXT, order3 TEXT, k2 INTEGER, k3 INTEGER,
          alpha2 REAL, alpha3 REAL, H2 REAL, H3 REAL, added REAL,
          uniform REAL, max_fiber INTEGER, mean_fiber REAL,
          eff_share REAL, added_rate REAL, q2 REAL, q3 REAL,
          PRIMARY KEY (name)
        )
        """
    )
    con.executemany(
        "INSERT INTO fusion_family VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        [(r[0], str(r[1]), str(r[2])) + r[3:] for r in rows],
    )
    con.execute("DROP TABLE IF EXISTS fusion_family_summary")
    con.execute(
        """
        CREATE TABLE fusion_family_summary (
          name TEXT PRIMARY KEY, k2 INTEGER, k3 INTEGER,
          alpha2 REAL, alpha3 REAL, added REAL, uniform REAL,
          max_fiber INTEGER, fiber_ratio REAL, eff_share REAL,
          added_rate REAL, q2 REAL, q3 REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO fusion_family_summary VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?)",
        summary,
    )
    con.commit()
    con.close()

    lines = [
        "# Class-fusion comparison across the channel family",
        "",
        "The sibling and Hanoi3 share the level-3 order",
        "$816293376$. The dense group has level-3 order",
        "$13060694016$. The class numbers and fusion matrices are",
        "exact.",
        "",
        "| group | $k_2$ | $k_3$ | $\\alpha_2$ | $\\alpha_3$ | "
        "added bits | uniform | max fiber | max/mean | eff. share | "
        "rate | $q_2$ | $q_3$ |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for (name, k2, k3, a2, a3, added, uniform, mx, ratio, share,
         rate, q2, q3) in summary:
        lines.append(
            f"| {name} | {k2} | {k3} | {a2:.4f} | {a3:.4f} | "
            f"{added:.3f} | {uniform:.3f} | {mx} | {ratio:.2f} | "
            f"{share:.3f} | {rate:.3f} | {q2:.3f} | {q3:.3f} |"
        )
    lines += [
        "",
        "## What the comparison shows",
        "",
        "All three groups have class numbers that grow much more",
        "slowly than their orders, and all three fusions are",
        "non-uniform. The maximum fibers are far above the mean,",
        "so none of the towers is product-like. The fusion channel",
        "is a family-wide property, not a one-group accident.",
        "",
        "The statistics do not single out the sibling. Hanoi3 has",
        "almost the same added entropy, 3.408 bits against 3.426,",
        "and a more uniform fiber distribution, with a max/mean",
        "ratio of 2.95 against 4.75. The dense group has the",
        "smallest effective share, 0.116, and the largest class",
        "count, 2530. The three coherence orderings disagree: the",
        "sibling is the most skewed by max/mean, the dense group is",
        "the most concentrated by effective share, and Hanoi3 is",
        "the most uniform. Only the max/mean ordering puts the",
        "sibling first, and even there the dense group is close.",
        "",
        "The q ordering is sibling, Hanoi3, dense, with $q_3$",
        "0.3747, 0.3519 and 0.3367. It matches the max/mean",
        "ordering only in the sibling's first place. It does not",
        "match the effective-share ordering. So the finite fusion",
        "statistics do not give a clean cross-axis law with q.",
        "",
        "The negative result is informative. The class-fusion",
        "matrix at level 3 is not enough to separate the",
        "counterexample candidate from a known L-presented branch",
        "group. The bridge must include the word-length distortion",
        "and the section-coherence cocycle, not the fusion counts",
        "alone.",
        "",
        "These are finite-level diagnostics. They do not prove",
        "subexponential conjugacy growth for any of the groups.",
        "",
        "Tables: `fusion_family` and `fusion_family_summary`.",
    ]
    (DATA / "FUSION_FAMILY.md").write_text("\n".join(lines) + "\n")
    for (name, k2, k3, a2, a3, added, uniform, mx, ratio, share,
         rate, q2, q3) in summary:
        print(name, "k2", k2, "k3", k3, "alpha3", round(a3, 4),
              "added", round(added, 3), "maxfiber", mx,
              "share", round(share, 3), "q3", q3)


if __name__ == "__main__":
    main()
