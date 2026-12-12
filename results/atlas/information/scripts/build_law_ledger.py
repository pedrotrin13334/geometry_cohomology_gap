#!/usr/bin/env python3
"""Ledger of provable laws and atlas population directions for Guba-Sapir.

Every entry records a law, its status, what it would give for the
Guba-Sapir conjecture, the proof route, the data needed and the atlas
direction that tests it.

Two decision paths are tracked:

  counterexample  a finitely presented group with exponential word
                  growth, positive gap-margin, and a distortion or
                  support label that makes the class-growth rate vanish.
  proof           a theorem that finite presentability and exponential
                  word growth force either a non-positive gap-margin or
                  polynomial distortion, so the class count converts to
                  exponential conjugacy growth.

The script writes law_ledger and atlas_directions tables and the report
data/LAW_LEDGER.md.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

# id, law, statement, status, guba_role, proof_route, difficulty,
# data_needed, atlas_direction, priority
LAWS = [
    (
        "L1", "Class-growth conversion",
        "If the level classes are distinct in G and every element of a "
        "class has word length at most D_n, then the ball of radius D_n "
        "contains at least k(G_n) conjugacy classes.",
        "theorem under distinctness and uniform distortion",
        "final step from class count to exponential conjugacy growth",
        "injectivity of the level classes, uniform distortion, count "
        "classes in the ball",
        "medium",
        "level class counts and distortion lengths",
        "D3, D4",
        "P0",
    ),
    (
        "L2", "Uniform distortion bound",
        "For a self-similar tower with finite local groups, the level "
        "class distortion is polynomial, or at least subexponential.",
        "known for torsion-free Baumslag and torsion lamplighters, open "
        "for general self-similar towers",
        "polynomial distortion plus exponential k(G_n) gives exponential "
        "conjugacy growth, the proof path",
        "coefficient growth in the wreath recursion, torsion versus "
        "torsion-free coefficients",
        "hard/open",
        "distortion of the level stabilizers",
        "D4, D6",
        "P0",
    ),
    (
        "L3", "Gap exponent and q <= g",
        "Under the mixing-time hypothesis, D >= c N^g with "
        "g = -log(lambda_1)/log N. If q <= g then D >= c N^q and the "
        "q-margin delta = q - alpha + iota is valid. If q > g the "
        "correct margin is delta_g = g - alpha + iota.",
        "conditional, verified q <= g on 8/8 named levels",
        "validates the q-margin and locates the branch candidate",
        "spectral mixing lower bound, prove the mixing-time hypothesis, "
        "prove q <= g for the branch region",
        "medium",
        "q, gap, g",
        "D1, D3, D8",
        "P0",
    ),
    (
        "L4", "Expander safe-side lemma",
        "If q > g and iota <= alpha then delta_g = g - alpha + iota <= 0, "
        "so the class-growth bound still forces exponential conjugacy "
        "growth.",
        "conditional on L1 and the mixing-time hypothesis",
        "proof path for the expander and finite-simple region",
        "combine the gap bound with the non-positive margin",
        "easy/medium",
        "q, g, iota, alpha for finite simple groups and expanders",
        "D2",
        "P1",
    ),
    (
        "L5", "Support-label theorem",
        "The channel cannot change a conserved label, so the surviving "
        "classes are distinct.",
        "proved in special cases (two-class order invariant, field "
        "orbit), open in general",
        "makes the source-channel-distortion inequality a theorem, "
        "counterexample path",
        "identify a label preserved by the twist and injective on the "
        "surviving classes",
        "hard",
        "labels of the level classes",
        "D3, D6",
        "P1",
    ),
    (
        "L6", "Finite presentability of branch groups",
        "Kourovka 15.13: is every finitely presented branch group "
        "virtually nilpotent, or do finitely presented branch groups "
        "exist?",
        "open",
        "the branch counterexample needs a finitely presented "
        "representative, the proof path needs finite presentability to "
        "force polynomial growth or distortion",
        "contracting case via Nekrashevych's question, non-contracting "
        "case via the torsion obstruction",
        "very hard",
        "none, this is theoretical",
        "D6",
        "P0",
    ),
    (
        "L7", "Torsion obstruction",
        "Finite local groups give bounded coefficients and polynomial "
        "distortion. The exponential distortion mechanism needs "
        "unbounded torsion-free coefficients.",
        "known (Cleary, Kochloukova-Sidki, Dantas-Sidki, "
        "Bartholdi-Sunic)",
        "rules out the hybrid tower with finite local groups, points the "
        "counterexample path to torsion-free self-similar groups",
        "coefficient growth of (1+x)^n modulo p versus over Z",
        "known",
        "distortion check",
        "D6",
        "P1",
    ),
    (
        "L8", "Class-information sandwich",
        "alpha(N) - iota <= alpha(G) <= log|N|/log|G| + "
        "alpha(Q) log|Q|/log|G|.",
        "theorem, upper bound checked 156/156, lower bound unchecked",
        "bounds class richness and underpins the maximal-merging line",
        "orbit bound and counting bound",
        "easy for the lower-bound verification",
        "kernel class counts k(N)",
        "D5",
        "P1",
    ),
    (
        "L9", "Maximal-merging feasibility",
        "alpha + 2 iota <= 1 for a single maximal-merging extension.",
        "theorem, 42% of levels and 27% of families",
        "classifies where the maximal-merging template works and where "
        "non-maximal actions are needed",
        "x + y <= n from k(N) <= |N| and |A| <= |Q|",
        "easy",
        "level rows",
        "D7",
        "P2",
    ),
    (
        "L10", "Wreath-product class number",
        "k(C_m wr S_n) = [x^n] (sum_j p(j) x^j)^m.",
        "theorem via Clifford theory, GAP 7/7",
        "exact non-maximal template, core/exceptional classifier",
        "character theory of the abelian base",
        "done",
        "wreath grid",
        "D3",
        "P2",
    ),
    (
        "L11", "Two-step iterated feasibility",
        "Derive the exact feasible region of a two-step tower and the "
        "class-information composition.",
        "derivable",
        "extends the template beyond one extension, tower region",
        "compose the two extensions and apply the sandwich at each step",
        "medium",
        "tower level rows",
        "D7",
        "P2",
    ),
    (
        "L12", "Source-channel criterion",
        "If alpha(N) > iota then k(G) >= 2^((alpha(N)-iota) log|G|).",
        "theorem",
        "forces class survival, the field-orbit obstruction",
        "orbit bound",
        "easy",
        "k(N)",
        "D5",
        "P2",
    ),
    (
        "L13", "L3 order law",
        "log2 log2 |G| is approximately linear in alpha and iota, with "
        "leave-one-out MAE 1.79 bits.",
        "empirical",
        "quantitative forecast, not core to Guba-Sapir",
        "fit the three-parameter model",
        "easy",
        "complete family profiles",
        "core expansion",
        "P3",
    ),
    (
        "L14", "Level-slope sign law",
        "alpha decreases with level in about 80% of families.",
        "empirical",
        "direction of the class information along a tower",
        "sign test on the level rows",
        "easy",
        "level rows",
        "core expansion",
        "P3",
    ),
    (
        "L15", "q-distortion margin",
        "delta = q - alpha + iota; 21/88 families and 73/269 levels are "
        "positive. Branch groups are positive on every family.",
        "conditional/empirical",
        "locates the Guba-Sapir candidate region",
        "combine the q-margin with L3",
        "easy",
        "q, alpha, iota",
        "D1, D3",
        "P1",
    ),
]

# id, direction, target, measurement, law_tested, decision, priority
DIRECTIONS = [
    (
        "D1", "Populate the q = g boundary",
        "cells with q - g near zero, automata, named and pro-p levels",
        "q, gap, g, alpha, iota, delta, delta_g",
        "L3",
        "locate where the q-margin switches validity",
        "P0",
    ),
    (
        "D2", "Populate the q > g safe side",
        "finite simple groups, expanders, high-connectivity actions",
        "q, gap, g, iota, alpha",
        "L4",
        "test whether delta_g <= 0 and the region is safe",
        "P1",
    ),
    (
        "D3", "Populate the q <= g branch side",
        "more levels of Grigorchuk, Basilica, Hanoi, Gupta-Sidki, "
        "Fabrykowski-Gupta, Aleshin and self-similar p-groups",
        "q, gap, g, alpha, iota, delta_g",
        "L3, L10, L15",
        "test whether the branch gap-margin stays positive with level",
        "P0",
    ),
    (
        "D4", "Measure distortion and mixing directly",
        "named groups and small automata levels",
        "word length of level classes, mixing time, lambda_1",
        "L1, L2, L3",
        "test the mixing-time hypothesis and the polynomial distortion "
        "route",
        "P0",
    ),
    (
        "D5", "Compute kernel class counts",
        "the 156 extension rows",
        "k(N), lower sandwich bound, source-channel criterion",
        "L8, L12",
        "tighten the class-information bounds and the maximal-merging "
        "region",
        "P1",
    ),
    (
        "D6", "Populate torsion-free self-similar groups",
        "lamplighter, Baumslag, Kochloukova-Sidki, S-arithmetic, "
        "torsion-free automata",
        "distortion, q, gap, alpha, iota",
        "L2, L6, L7",
        "test whether exponential distortion coexists with "
        "self-similarity and finite presentability",
        "P0",
    ),
    (
        "D7", "Populate the iterated extension and tower region",
        "two-step towers, alternating and fiber towers, growing rank",
        "alpha, iota, q, gap, order, classes",
        "L9, L11",
        "test whether iterated extensions reach the non-maximal region",
        "P2",
    ),
    (
        "D8", "Run the q pass on the Monte Carlo sweep",
        "up to 800 automaton and named samples from the 8-core sweep",
        "q, gap, g, delta, q <= g",
        "L3, L4, L15",
        "measure the q <= g distribution and the margin outside the atlas",
        "P0",
    ),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS law_ledger")
    con.execute(
        """
        CREATE TABLE law_ledger (
          id TEXT PRIMARY KEY, law TEXT, statement TEXT, status TEXT,
          guba_role TEXT, proof_route TEXT, difficulty TEXT,
          data_needed TEXT, atlas_direction TEXT, priority TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO law_ledger VALUES (?,?,?,?,?,?,?,?,?,?)", LAWS
    )
    con.execute("DROP TABLE IF EXISTS atlas_directions")
    con.execute(
        """
        CREATE TABLE atlas_directions (
          id TEXT PRIMARY KEY, direction TEXT, target TEXT,
          measurement TEXT, law_tested TEXT, decision TEXT,
          priority TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO atlas_directions VALUES (?,?,?,?,?,?,?)",
        DIRECTIONS,
    )
    con.commit()
    con.close()

    lines = [
        "# Ledger of provable laws and atlas directions for Guba-Sapir",
        "",
        "Two paths are tracked.",
        "",
        "* **Counterexample path.** A finitely presented group with",
        "  exponential word growth, positive gap-margin, and a",
        "  distortion or support label that makes the class-growth rate",
        "  vanish. The branch region is the target. Finite",
        "  presentability is the barrier.",
        "* **Proof path.** A theorem that finite presentability and",
        "  exponential word growth force either a non-positive",
        "  gap-margin or polynomial distortion, so the class count",
        "  converts to exponential conjugacy growth. The contracting",
        "  route uses Nekrashevych's question. The non-contracting route",
        "  uses the torsion obstruction.",
        "",
        "## Laws",
        "",
        "| id | law | status | Guba-Sapir role | difficulty | priority |",
        "|---|---|---|---|---|---|",
    ]
    for law in LAWS:
        lines.append(
            f"| {law[0]} | {law[1]} | {law[3]} | {law[4]} | "
            f"{law[6]} | {law[9]} |"
        )

    lines += [
        "",
        "## Atlas directions",
        "",
        "| id | direction | measurement | law tested | decision | priority |",
        "|---|---|---|---|---|---|",
    ]
    for d in DIRECTIONS:
        lines.append(
            f"| {d[0]} | {d[1]} | {d[3]} | {d[4]} | {d[5]} | {d[6]} |"
        )

    lines += [
        "",
        "## The decision tree",
        "",
        "1. Measure q, gap, g, alpha, iota on the branch and self-similar",
        "   levels. The q pass does this for the named groups and the",
        "   Monte Carlo sample.",
        "2. If the branch region stays on `q <= g` with positive",
        "   gap-margin as the level grows, the counterexample path",
        "   requires a finitely presented branch group. That is L6,",
        "   Kourovka 15.13, open.",
        "3. If the branch region crosses to `q > g`, the safe-side lemma",
        "   L4 applies and the class-growth bound survives. The proof",
        "   path then needs polynomial distortion, L2.",
        "4. If the distortion of the level classes is polynomial and",
        "   the level classes are distinct, L1 converts the exponential",
        "   class count into exponential conjugacy growth. That proves",
        "   Guba-Sapir for the family.",
        "5. The missing measurements are D4, direct distortion and",
        "   mixing, and D5, the kernel class counts. The missing",
        "   theorems are L2, L5 and L6.",
        "",
        "## Immediate priorities",
        "",
        "* D4: measure the distortion and mixing time on the named",
        "  groups and small automata levels. This is the central",
        "  Guba-Sapir input.",
        "* D6: find torsion-free self-similar groups with exponential",
        "  distortion. This is the known counterexample mechanism.",
        "* D3 and D8: keep populating the branch side and the q pass.",
        "* L8 and L12: compute the kernel class counts and close the",
        "  sandwich lower bound. This is cheap and provable.",
        "* L11: derive the two-step tower feasibility. This extends the",
        "  template to the tower region.",
        "",
        "## Caveats",
        "",
        "* The status column is a reading of the literature and the",
        "  atlas, not a formal proof assistant check.",
        "* The q-margin is conditional on L3. The strong q-bridge is",
        "  false for expanders.",
        "* The branch candidate is not a counterexample. It is the",
        "  region where the standard bound stops and finite",
        "  presentability is open.",
        "",
        "The tables are `law_ledger` and `atlas_directions`.",
    ]
    (DATA / "LAW_LEDGER.md").write_text("\n".join(lines) + "\n")
    print(f"law_ledger: {len(LAWS)} laws, {len(DIRECTIONS)} directions")


if __name__ == "__main__":
    main()
