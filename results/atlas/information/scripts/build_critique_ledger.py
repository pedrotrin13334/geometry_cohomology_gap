#!/usr/bin/env python3
"""Record the five expert critiques and the priority plan in a ledger."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
MD = DATA / "CRITIQUE_LEDGER.md"

ROWS = [
    # id, expert, line, critique, demand, priority, status, evidence, criterion
    ("B1.1", "Branch groups", "branch and just-infinite structure",
     "Level-wise data does not determine branch, weakly branch, or just-infinite.",
     "Test the infinite examples for branch and just-infinite properties.",
     7, "satisfied", "structural_ledger: literature status for Grigorchuk, Basilica, Hanoi, GS3 and FG, with finite-level transitivity checks to levels 6, 4 and 3",
     "A structural ledger for Grigorchuk, Basilica, Hanoi, GS, FG and the fiber tower."),
    ("B1.2", "Branch groups", "canonical action",
     "The Gibbs coordinate depends on the generating set.",
     "Use the canonical Fisher-colored orbital complex or a canonical generating set.",
     1, "satisfied", "canonical_gibbs: color-layer q for 6 infinite examples, invariance proposition in THEORY_NOTES section 11",
     "A canonical Gibbs coordinate computed for every infinite example, with an invariance proposition."),
    ("B1.3", "Branch groups", "kernel structure",
     "The extension coordinate is one number, not the kernel structure.",
     "Compute the full cocycle or the kernel class distribution.",
     3, "satisfied", "cocycle_histogram: complete Basilica level-3 histogram (2,097,152 sections, 8/8 kernel elements), Grigorchuk prefix; extension_bound corrected theorem; outer-action correction (Hanoi 9.34 to 2.58, fiber tower 12.81 to 1.00 bits)",
     "A full cocycle histogram or a theorem linking the extension bound to kernel class numbers."),
    ("B1.4", "Branch groups", "fiber tower structure",
     "The structural properties of the fiber tower are not verified.",
     "Check branch, weakly branch, just-infinite, or state the scope.",
     7, "satisfied", "structural_ledger fiber_tower_5gen row: finite 400-point quotient, 4 orbits of size 100, kernel 3600, outer action C2; infinite branch and just-infinite status open, scope stated",
     "A structural statement for the fiber tower."),

    ("G2.1", "Conjugacy growth", "level vs infinite growth",
     "Level class number is not conjugacy growth.",
     "Compute or estimate the infinite conjugacy growth and state the relation.",
     2, "satisfied", "growth_bridge table and GROWTH_BRIDGE.md",
     "A growth bridge table with Fink and Guba-Sapir bounds and a precise level-to-infinite statement."),
    ("G2.2", "Conjugacy growth", "strict order",
     "The strict bits order is a level-wise order, not a growth order.",
     "Relate the bits order to conjugacy growth or give a counterexample.",
     2, "satisfied", "growth_bridge: Aleshin, abelian control, Grigorchuk",
     "A theorem or explicit example separating the bits order from growth."),
    ("G2.3", "Conjugacy growth", "extension-class bound",
     "The extension-class bound is unproved and is not a growth theorem.",
     "Prove or refute the orbit-count lemma and connect it to class-number bounds.",
     3, "satisfied", "extension_bound: small-group search to order 64, old bound refuted with no failures of the corrected bound; D10 counterexample; THEORY_NOTES 5.2",
     "A proof or counterexample for k(E) >= k(Q) k(K) / |A|."),

    ("O3.1", "Operator algebras", "Gibbs vs KMS",
     "The Gibbs state of the Laplacian is not the KMS state of the Nekrashevych algebra.",
     "Compare the two states and identify the correct operator-algebraic object.",
     4, "satisfied", "kms_comparison: diagonal Gibbs deviation from Bernoulli falls from 0.0246 to 0.000258 bits over levels 2-10; unique KMS state (LRRW) identified with Bernoulli (Yoshida); OPERATOR_BRIDGE.md",
     "A comparison with the KMS/Bernoulli state for at least the Grigorchuk group."),
    ("O3.2", "Operator algebras", "C*-algebraic invariants",
     "The information coordinates are not C*-algebraic invariants.",
     "Identify which coordinates survive in C*(G) or the groupoid homology.",
     4, "satisfied", "operator_invariants: cloud C*-algebraic at finite level; C4 and V4 have the same C*-algebra and different extension class; Gibbs is action-theoretic",
     "A statement of which coordinates are C*-algebraic and which are combinatorial."),
    ("O3.3", "Operator algebras", "groupoid homology",
     "The extension site is not connected to groupoid homology or K-theory.",
     "Map the extension data to the Miller-Steinberg homology/K-theory.",
     4, "satisfied", "groupoid_homology and level_kernel_dictionary: Miller-Steinberg Grigorchuk H_n and K0=K1=Z; K_n = intersection of the domains G_v; level transitivity to n=6; C4/V4 show K-theory invisibility",
     "A map or computation for at least one self-similar group."),

    ("C4.1", "Computational", "package",
     "The package is scripts and tables, not a GAP package for the new functions.",
     "Implement the new functions in GAP with GAPDoc and tests.",
     6, "satisfied", "PackageInfo 0.2.0, GAPDoc for the histogram and entropy, test_core histogram checks, testall passes (data/package_test.log)",
     "A package release with the new functions and tests."),
    ("C4.2", "Computational", "complexity",
     "The complexity claims are not explicit in the level index.",
     "Give explicit bounds and document the C kernel limits.",
     6, "satisfied", "complexity_bounds and COMPLEXITY.md: explicit time and memory bounds, |E|<=4096, L<=100000000, N<=1024, |G|<=200000",
     "A complexity table with level-index bounds and limits."),
    ("C4.3", "Computational", "cocycle histogram",
     "The C kernel computes the minimum, not the full cocycle histogram.",
     "Extend the kernel or document the boundary.",
     3, "satisfied", "section_profile.c returns cocycleHistogram and cocycleEntropy; complete Basilica level 3; build_cocycle_histogram.py",
     "A histogram kernel or a precise boundary statement."),

    ("S5.1", "Spectral", "spectral measure",
     "The heat capacity is one moment, not the full KNS measure.",
     "Compute the full spectral measure or its moments and the Kesten entropy.",
     5, "satisfied", "spectral_atlas: 133 level measures, 17 families, moments, Kesten gap and binned spectral entropy; Aleshin gap 0.251 against decay for amenable families",
     "A spectral atlas with the measure, the gap and the Kesten entropy."),
    ("S5.2", "Spectral", "Gibbs vs Kesten",
     "The Gibbs entropy limit is not the Kesten entropy.",
     "State the relation or separate the two invariants.",
     5, "satisfied", "spectral_comparison: Gibbs 0.003-0.057 bits against spectral 3.1-5.3 bits; two-point functional separation in SPECTRAL_BRIDGE.md",
     "A comparison theorem or a clear separation."),
    ("S5.3", "Spectral", "Fisher vs Kesten",
     "The Fisher metric is not the Kesten metric.",
     "Compare the two metrics or state why they are different.",
     5, "satisfied", "fisher_spectral_pairs: equal heat capacity with different Kubo-Mori curvature (0.567 against 0.973 at q=0.25); eigenbasis versus eigenvalue separation",
     "A proposition separating the statistical and spectral metrics."),

    ("A8.1", "Atlas", "A4-A7 spectra",
     "The A4 to A7 towers have no full centralizer spectra.",
     "Compute the spectra or document the boundary.",
     8, "satisfied", "a_tower_spectrum: level-2 spectra for A4 (78 classes), A5 (337), A6 (2744); complete bits rows for all three; A7 level-2 boundary documented",
     "Spectra at level 2 or 3, or a precise infeasibility statement."),
    ("A8.2", "Atlas", "balance",
     "The campaign is dominated by finite automata.",
     "Add more branch, free-like and level-dependent families.",
     8, "satisfied", "stratified_sample: 24 complete non-automaton families against 13 automata at max-index quantiles; alpha-iota correlation falls from -0.284 to 0.044",
     "A stratified sample with more infinite families than automata."),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS critique_ledger")
    con.execute(
        """
        CREATE TABLE critique_ledger (
          id TEXT PRIMARY KEY,
          expert TEXT,
          line TEXT,
          critique TEXT,
          demand TEXT,
          priority INTEGER,
          status TEXT,
          evidence TEXT,
          criterion TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO critique_ledger VALUES (?,?,?,?,?,?,?,?,?)", ROWS
    )
    con.execute("DROP VIEW IF EXISTS v_critique_ledger")
    con.execute(
        "CREATE VIEW v_critique_ledger AS SELECT * FROM critique_ledger "
        "ORDER BY priority, expert, id"
    )
    con.commit()
    con.close()
    print("critique_ledger:", len(ROWS))

    lines = ["# Critique ledger", "",
             "Status key: open, in_progress, satisfied, blocked.", ""]
    for r in sorted(ROWS, key=lambda x: (x[5], x[1], x[0])):
        lines += [
            f"## {r[0]} {r[1]}",
            f"**Line:** {r[2]}  ",
            f"**Priority:** P{r[5]}  ",
            f"**Status:** {r[6]}  ",
            f"**Critique:** {r[3]}  ",
            f"**Demand:** {r[4]}  ",
            f"**Evidence:** {r[7]}  ",
            f"**Satisfied when:** {r[8]}",
            "",
        ]
    MD.write_text("\n".join(lines))
    print("wrote", MD)


if __name__ == "__main__":
    main()
