#!/usr/bin/env python3
"""Second expert critique round: literature, usefulness, objectives.

The same six expert panels as the first critique ledger return. Each
panel covers its line in self-similar group theory:

  B  branch groups
  G  conjugacy growth
  O  operator algebras
  C  computational
  S  spectral
  A  atlas

For every sub-line of the first ledger, the panel states the literature
status, what the current theory adds, what it misses, and a usefulness
verdict. The output is a new objectives ledger with priorities tied to
the counterexample and proof paths for Guba-Sapir.

The script writes expert_literature_v2, expert_critique_v2,
objectives_v2 and data/EXPERT_LITERATURE_CRITIQUE.md.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

# id, panel, subtopic, literature, established, open, theory_adds,
# theory_misses
LIT = [
    (
        "B1.1", "Branch groups", "branch and just-infinite structure",
        "Grigorchuk 1980 and 2000; Bartholdi-Grigorchuk-Sunic 2003; "
        "Gupta-Sidki 1983; Nekrashevych 2005; Kourovka 15.13.",
        "Branch and just-infinite examples, intermediate growth, and "
        "amenability in many cases are established.",
        "Finitely presented branch groups are open (Kourovka 15.13). "
        "The contracting finite-presentation question and the FP_n "
        "groups of Kochloukova-Sidki 2020 are open directions.",
        "The q/gap margin locates the branch region. Every branch "
        "family in the atlas has positive margin.",
        "The theory has no infinite branch structure beyond level "
        "data and no finite-presentation theorem.",
    ),
    (
        "B1.2", "Branch groups", "canonical action",
        "Nekrashevych 2005; the orbital complex; the project "
        "canonical_gibbs; the KMS/Bernoulli comparison.",
        "The self-similar action is canonical up to the tree. The "
        "generating set and the weights are not.",
        "A canonical potential or measure for q is open. The "
        "invariance of q under the action is not settled.",
        "The weight family and the q<=g condition make the "
        "generating-set dependence explicit.",
        "q is still not canonical. The atlas q depends on the "
        "generating set and the Fisher coloring.",
    ),
    (
        "B1.3", "Branch groups", "kernel structure",
        "Extension theory; cocycle histograms; Kochloukova-Sidki; "
        "the project extension_bound and cocycle_histogram.",
        "The kernel class distribution and the outer action matter. "
        "The corrected orbit bound holds on the small-group search.",
        "The lower sandwich bound is unchecked because k(N) is not "
        "stored. The general support-label theorem is open.",
        "The iota axis, the class-information sandwich and the "
        "q-margin.",
        "The full kernel structure is not in the axes, and the lower "
        "bound is not verified.",
    ),
    (
        "B1.4", "Branch groups", "fiber tower structure",
        "Iterated wreath products; Hanoi towers; "
        "Fabrykowski-Gupta; Bartholdi-Sunic.",
        "Finite levels, kernels and orbits are computed. The "
        "infinite branch and just-infinite status is open.",
        "The infinite structure and the finite presentability of the "
        "fiber tower are open.",
        "The level data and the exceptional gap are quantified.",
        "The non-abelian iterated family is missing. The abelian-base "
        "canonical section cannot reach the fiber tower.",
    ),
    (
        "G2.1", "Conjugacy growth", "level versus infinite growth",
        "Guba-Sapir 2010; Fink 2011; growth series; the known "
        "examples include lamplighters, Baumslag and Thompson F.",
        "Guba-Sapir is open. It is known in several classes, and "
        "branch groups have exponential word growth.",
        "The level-to-infinite bridge, a counterexample, and a proof "
        "for branch groups are open.",
        "The class counts, alpha, q, and the conditional laws L1 and "
        "L2.",
        "There is no growth theorem. Level class counts are not "
        "conjugacy growth.",
    ),
    (
        "G2.2", "Conjugacy growth", "strict order",
        "Growth orders; Fink 2011; the bits order; the project "
        "growth_bridge.",
        "The bits order is level-wise, not a growth order. The D10 "
        "counterexample separates the old bound from growth.",
        "A theorem separating the bits order from growth in general "
        "is open.",
        "The growth bridge and the q/gap margin.",
        "There is no general order theorem.",
    ),
    (
        "G2.3", "Conjugacy growth", "extension-class bound",
        "The orbit-count lemma; the class-information sandwich; the "
        "small-group search; Kochloukova-Sidki.",
        "The corrected extension bound holds; the upper sandwich "
        "bound is checked on 156 of 156 rows.",
        "The lower bound, the kernel class counts and the general "
        "support label are open.",
        "The sandwich, alpha and iota.",
        "The lower bound is unchecked and the support-label theorem "
        "is only known in special cases.",
    ),
    (
        "O3.1", "Operator algebras", "Gibbs versus KMS",
        "Nekrashevych 2009; KMS states; Laca-Raeburn-Ramagge-"
        "Whittaker; Yoshida.",
        "The Gibbs state of the Laplacian is not the KMS state. The "
        "KMS state is Bernoulli for Grigorchuk, and the deviation "
        "falls over the levels.",
        "The KMS state for general branch groups and its relation to "
        "q are open.",
        "The q coordinate and the KMS comparison.",
        "q is not the KMS invariant. The operator meaning of q is "
        "unsettled.",
    ),
    (
        "O3.2", "Operator algebras", "C*-algebraic invariants",
        "Nekrashevych C*-algebras; the cloud algebra; the C4/V4 "
        "example.",
        "Some coordinates are C*-algebraic at finite level. C4 and "
        "V4 have the same C*-algebra and different extension class.",
        "Which coordinates survive in C*(G) or the groupoid homology "
        "is open.",
        "The operator invariants table and the separation.",
        "There is no general C*-algebraic classification of the "
        "axes.",
    ),
    (
        "O3.3", "Operator algebras", "groupoid homology",
        "Miller-Steinberg homology; K-theory; Nekrashevych; "
        "Brown-Ozawa.",
        "The Grigorchuk H_n and K0=K1=Z are computed. K_n is the "
        "intersection of the domains. C4/V4 are invisible to K-theory.",
        "The homology of the branch groups and a map from "
        "alpha/iota/q to K-theory are open.",
        "The level-kernel dictionary.",
        "There is no general map from the axes to K-theory.",
    ),
    (
        "C4.1", "Computational", "package",
        "GAP; the FR package; AutomGrp; the project package; GAPDoc.",
        "Package 0.2.0 with tests is released.",
        "The new q/gap/canonical-section functions are not packaged.",
        "The package and the Monte Carlo sweep.",
        "The inverse and gap functions are scripts, not package "
        "functions.",
    ),
    (
        "C4.2", "Computational", "complexity",
        "Permutation group algorithms; class-number complexity; the "
        "project order caps.",
        "The caps |E|<=4096, N<=1024 and |G|<=200000 are documented.",
        "Branch levels beyond the caps and scalable class-number "
        "algorithms are open.",
        "Explicit caps and the sweep.",
        "The branch high levels and the class-number cost remain "
        "blocked.",
    ),
    (
        "C4.3", "Computational", "cocycle histogram",
        "Cocycle histograms; section profiles; the C kernel.",
        "The complete Basilica level-3 histogram and the entropy "
        "kernel are done.",
        "The full kernel distribution for the branch towers is open.",
        "The histogram kernel and the q pass.",
        "The branch high levels are not covered.",
    ),
    (
        "S5.1", "Spectral", "spectral measure",
        "Kesten 1959; the KNS measure; the spectral atlas; "
        "Grigorchuk's gap.",
        "The atlas has 133 level measures and 17 families with the "
        "Kesten gap and entropy.",
        "The full KNS measure for the branch groups and its relation "
        "to q are open.",
        "The spectral atlas and the q/gap pair.",
        "q is one moment. The full measure is not used in the "
        "margin.",
    ),
    (
        "S5.2", "Spectral", "Gibbs versus Kesten",
        "Kesten entropy; Gibbs entropy; the spectral comparison.",
        "The Gibbs entropy 0.003-0.057 bits is separated from the "
        "spectral 3.1-5.3 bits.",
        "A comparison theorem is open.",
        "The separation and the q/gap margin.",
        "There is no general relation.",
    ),
    (
        "S5.3", "Spectral", "Fisher versus Kesten",
        "Fisher information; the Kesten metric; Kubo-Mori; the "
        "equal-q different-Kubo example.",
        "The metrics differ. Equal heat capacity can have different "
        "Kubo-Mori curvature.",
        "A proposition separating the metrics and a canonical metric "
        "are open.",
        "The separation and the shape operator.",
        "The theory still lacks a canonical metric.",
    ),
    (
        "A8.1", "Atlas", "A4-A7 spectra",
        "A4, A5 and A6 towers; centralizer spectra; the a_tower "
        "tables.",
        "Level-2 spectra are complete for A4, A5 and A6. A7 is a "
        "documented boundary.",
        "Higher levels and the infinite conjugacy growth are open.",
        "The spectra and the exceptional gap.",
        "A7 and higher, and the infinite growth.",
    ),
    (
        "A8.2", "Atlas", "balance",
        "Finite simple groups; branch groups; the atlas balance; "
        "group atlas projects.",
        "The campaign is automata-dominated. The stratified sample "
        "and the alpha-iota correlation are documented.",
        "More infinite families, the exceptional tiers, and the "
        "finite-simple q/gap are open.",
        "The landscape and the canonical section.",
        "The balance, the exceptional family and the finite-simple "
        "q/gap.",
    ),
]

# id, panel, usefulness, keep, drop, verdict, new_demand
CRIT = [
    (
        "B1.1", "Branch groups",
        "Useful as a map of the branch region. Not yet useful for the "
        "branch problem itself.",
        "Keep the q/gap margin, the branch 100% positive result, and "
        "the finite-presentation barrier statement.",
        "Drop the claim that the branch region is a counterexample. "
        "It is a candidate region.",
        "useful as a locator, not as a resolution",
        "Prove or disprove a finitely presented branch group with "
        "positive gap-margin.",
    ),
    (
        "B1.2", "Branch groups",
        "The weight family is useful. The q axis is not canonical.",
        "Keep the q range, the q<=g test and the weight split.",
        "Drop the thermodynamic language unless the measure is "
        "derived from the action.",
        "limited by the missing canonical measure",
        "Derive a canonical measure or replace q by the gap g.",
    ),
    (
        "B1.3", "Branch groups",
        "The sandwich is useful. The kernel structure is underused.",
        "Keep the corrected extension bound and the iota axis.",
        "Drop the overclaim that iota captures the kernel.",
        "useful but incomplete",
        "Compute k(N) and prove the lower sandwich bound.",
    ),
    (
        "B1.4", "Branch groups",
        "The fiber data is useful. The infinite tower is absent.",
        "Keep the fiber levels and the exceptional gap.",
        "Drop the implication that the abelian family covers the "
        "fiber tower.",
        "limited",
        "Build a non-abelian iterated family for the exceptional "
        "tiers.",
    ),
    (
        "G2.1", "Conjugacy growth",
        "The class-count machinery is useful. The growth conclusion "
        "is not there.",
        "Keep alpha, the level counts and the conditional L1/L2.",
        "Drop any phrasing that presents the atlas as a growth "
        "theory.",
        "useful as input, not as a growth theorem",
        "Prove L1 and L2 for at least one branch tower.",
    ),
    (
        "G2.2", "Conjugacy growth",
        "The growth bridge is useful. The strict order is a warning.",
        "Keep the D10 separation and the bridge.",
        "Drop the strict bits order as a growth order.",
        "useful as a counterexample check",
        "State the level-to-infinite relation precisely for the "
        "named groups.",
    ),
    (
        "G2.3", "Conjugacy growth",
        "The sandwich is one of the strongest pieces.",
        "Keep the upper bound and the corrected orbit lemma.",
        "Drop the lower-bound claim until k(N) is computed.",
        "useful and provable",
        "Compute the kernel class counts and prove the lower bound.",
    ),
    (
        "O3.1", "Operator algebras",
        "The KMS comparison is useful. q is not the KMS state.",
        "Keep the comparison and the q/gap separation.",
        "Drop q as an operator-algebraic invariant.",
        "useful as a warning",
        "Identify the operator-algebraic invariant that matches the "
        "gap exponent.",
    ),
    (
        "O3.2", "Operator algebras",
        "The C*-algebraic separation is useful.",
        "Keep the C4/V4 example and the operator invariants table.",
        "Drop the implication that the axes are C*-algebraic.",
        "limited",
        "Map the gap exponent to the cloud algebra or the groupoid "
        "homology.",
    ),
    (
        "O3.3", "Operator algebras",
        "The level-kernel dictionary is useful.",
        "Keep the Grigorchuk H_n and K-theory computation.",
        "Drop the claim that the atlas axes are K-theoretic.",
        "useful for one family",
        "Compute the homology for a second branch family and map the "
        "gap.",
    ),
    (
        "C4.1", "Computational",
        "The package and sweep are useful. The inverse functions are "
        "not packaged.",
        "Keep the package, tests and sweep.",
        "Drop the claim that the theory is reproducible end to end.",
        "useful, incomplete packaging",
        "Package q, gap and the canonical section.",
    ),
    (
        "C4.2", "Computational",
        "The caps are honest. They also block the branch levels.",
        "Keep the explicit caps.",
        "Drop the implication that the branch data is complete.",
        "blocked at the branch levels",
        "Scalable class-number and gap algorithms beyond the caps.",
    ),
    (
        "C4.3", "Computational",
        "The histogram is useful for one family.",
        "Keep the histogram and entropy kernel.",
        "Drop the implication that the kernel distribution is known "
        "for the branch towers.",
        "limited",
        "Compute the full histogram for a second branch tower.",
    ),
    (
        "S5.1", "Spectral",
        "The spectral atlas is useful. q is one moment.",
        "Keep the measures, the gap and the Kesten entropy.",
        "Drop q as a substitute for the full spectral measure.",
        "useful, but q is not the measure",
        "Use the gap exponent g in the margin and compute the KNS "
        "measure.",
    ),
    (
        "S5.2", "Spectral",
        "The Gibbs/Kesten separation is useful.",
        "Keep the separation and the two-point example.",
        "Drop the implication that the two entropies are the same.",
        "useful as a separation",
        "State the relation or keep the separation explicit.",
    ),
    (
        "S5.3", "Spectral",
        "The Fisher/Kesten separation is useful. The canonical metric "
        "is missing.",
        "Keep the separation and the shape operator as a diagnostic.",
        "Drop the claim that the Fisher metric is canonical.",
        "limited by the missing canonical metric",
        "Derive a canonical metric or use the gap as the invariant.",
    ),
    (
        "A8.1", "Atlas",
        "The tower spectra are useful. The infinite growth is not.",
        "Keep the A4-A6 level-2 spectra and the A7 boundary.",
        "Drop the implication that the tower growth is known.",
        "useful as level data",
        "Compute the next level or the infinite growth for A4-A6.",
    ),
    (
        "A8.2", "Atlas",
        "The landscape is useful. The balance is still poor.",
        "Keep the stratified sample and the landscape.",
        "Drop the claim that the atlas is a representative sample.",
        "useful but unbalanced",
        "Add the finite-simple q/gap, the exceptional family and "
        "pre-registered tests.",
    ),
]

# id, panel, objective, motivation, guba_path, priority, criterion
OBJ = [
    (
        "B2.1", "Branch groups",
        "Prove or disprove a finitely presented branch group with "
        "positive gap-margin.",
        "Kourovka 15.13 is the barrier between the candidate region "
        "and a counterexample.",
        "counterexample",
        0,
        "A finitely presented branch group with exponential word "
        "growth and delta_g>0, or a theorem that none exists.",
    ),
    (
        "B2.2", "Branch groups",
        "Compute the gap exponent g and the margin at the highest "
        "feasible branch levels.",
        "The q<=g condition is verified only at low levels.",
        "support",
        0,
        "g(n) and delta_g(n) for Grigorchuk, Gupta-Sidki and Hanoi "
        "over the widest feasible range.",
    ),
    (
        "B2.3", "Branch groups",
        "Construct a non-abelian iterated family covering the "
        "alternating, fiber and growing-rank tiers.",
        "The abelian-base canonical section misses them by 0.21 to "
        "0.30.",
        "support",
        1,
        "A family with exact class numbers and q covering the "
        "exceptional points within 0.10.",
    ),
    (
        "B2.4", "Branch groups",
        "Test the Kochloukova-Sidki FP_n groups and the torsion-free "
        "self-similar examples for the gap and margin.",
        "They are the known finitely presented or FP_n "
        "self-similar candidates.",
        "counterexample/support",
        1,
        "A q, gap and margin table for the FP_n and torsion-free "
        "examples.",
    ),
    (
        "G3.1", "Conjugacy growth",
        "Prove L1: distinct level classes and uniform distortion "
        "for a branch tower.",
        "It is the final step from class counts to conjugacy growth.",
        "proof",
        0,
        "A theorem for at least one of Grigorchuk, Gupta-Sidki or "
        "Hanoi.",
    ),
    (
        "G3.2", "Conjugacy growth",
        "Prove or refute L2: uniform polynomial or subexponential "
        "distortion for finite local groups.",
        "The torsion obstruction suggests polynomial distortion but "
        "does not prove it.",
        "proof",
        0,
        "A theorem or a counterexample for a finite-local-group "
        "tower.",
    ),
    (
        "G3.3", "Conjugacy growth",
        "Compute or bound the infinite conjugacy growth of the named "
        "groups.",
        "Level data is not conjugacy growth.",
        "support",
        1,
        "Growth type and bounds for at least two named groups.",
    ),
    (
        "G3.4", "Conjugacy growth",
        "Find a finitely presented group with positive gap-margin "
        "and subexponential conjugacy growth, or prove none exists.",
        "This is the Guba-Sapir decision.",
        "counterexample/proof",
        0,
        "A counterexample or a theorem covering the positive-margin "
        "region.",
    ),
    (
        "G3.5", "Conjugacy growth",
        "Test the level-to-infinite bridge on the A4-A6 towers.",
        "The towers are the only complete non-automata spectra.",
        "support",
        1,
        "A growth bridge with explicit distortion and class counts "
        "for A4-A6.",
    ),
    (
        "O4.1", "Operator algebras",
        "Identify the operator-algebraic invariant that matches the "
        "gap exponent g.",
        "q is not the KMS state, but the gap may have an operator "
        "meaning.",
        "support",
        1,
        "A proposition or computation linking g to the KMS or "
        "groupoid data.",
    ),
    (
        "O4.2", "Operator algebras",
        "Compute the KNS measure and the groupoid homology for a "
        "second branch family.",
        "The current comparison is Grigorchuk-specific.",
        "support",
        1,
        "KNS and homology for Gupta-Sidki or Hanoi.",
    ),
    (
        "O4.3", "Operator algebras",
        "Determine which of alpha, iota and g survive in C*(G) or "
        "the groupoid homology.",
        "The C4/V4 example shows the axes are not all C*-algebraic.",
        "support",
        2,
        "A table of coordinates against the C*-algebraic invariants.",
    ),
    (
        "C5.1", "Computational",
        "Package q, the gap and the canonical section in the GAP "
        "package.",
        "The inverse functions are scripts, not package functions.",
        "support",
        1,
        "A package release with the new functions and tests.",
    ),
    (
        "C5.2", "Computational",
        "Scalable class-number and gap computation beyond the "
        "1000-level caps.",
        "The branch levels are blocked by class-number cost.",
        "support",
        0,
        "A new algorithm or a pc-group pipeline for the branch "
        "levels.",
    ),
    (
        "C5.3", "Computational",
        "Implement the generalized wreath family and the non-abelian "
        "fibers.",
        "The canonical section is limited to the abelian base.",
        "support",
        1,
        "A GAP implementation with the non-abelian fiber family.",
    ),
    (
        "S6.1", "Spectral",
        "Replace the q-margin by the gap-margin in the theory.",
        "The strong q-bridge fails for expanders; the gap form is "
        "the correct one.",
        "proof",
        0,
        "A revised margin table and a decision tree using delta_g.",
    ),
    (
        "S6.2", "Spectral",
        "Compute the full KNS measure for a branch family and "
        "relate its gap to the distortion.",
        "q is one moment of the measure.",
        "support",
        1,
        "The KNS measure and the gap-distortion relation for "
        "Gupta-Sidki or Hanoi.",
    ),
    (
        "S6.3", "Spectral",
        "Test the mixing-time hypothesis directly.",
        "The gap bound D>=cN^g is conditional on it.",
        "proof",
        0,
        "A comparison of the distortion and 1/lambda_1 on the named "
        "groups and small automata.",
    ),
    (
        "A9.1", "Atlas",
        "Populate the q=g boundary and the q>g finite-simple and "
        "expander side.",
        "The theorem changes form at the boundary and on the safe "
        "side.",
        "support",
        0,
        "q, gap and g for the boundary cells and the finite simple "
        "groups.",
    ),
    (
        "A9.2", "Atlas",
        "Add the exceptional non-abelian family and the "
        "finite-simple q/gap.",
        "The exceptional tiers are 0.21 to 0.30 away and the finite "
        "simple side is alpha-only.",
        "support",
        1,
        "The exceptional family within 0.10 and a complete q/gap "
        "table for the finite simple groups.",
    ),
    (
        "A9.3", "Atlas",
        "Balance the sample and pre-register out-of-sample tests.",
        "The atlas is a convenience sample dominated by automata.",
        "support",
        1,
        "A pre-registered test set with pass and fail criteria.",
    ),
    (
        "A9.4", "Atlas",
        "Classify the fibers and replace the single-weight section "
        "by a Pareto front.",
        "The inverse map is many-to-one and the weight is a modeling "
        "choice.",
        "support",
        2,
        "A fiber classification or a Pareto section for the 88 "
        "families.",
    ),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS expert_literature_v2")
    con.execute(
        """
        CREATE TABLE expert_literature_v2 (
          id TEXT PRIMARY KEY, panel TEXT, subtopic TEXT,
          literature TEXT, established TEXT, open TEXT,
          theory_adds TEXT, theory_misses TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO expert_literature_v2 VALUES (?,?,?,?,?,?,?,?)",
        LIT,
    )
    con.execute("DROP TABLE IF EXISTS expert_critique_v2")
    con.execute(
        """
        CREATE TABLE expert_critique_v2 (
          id TEXT PRIMARY KEY, panel TEXT, usefulness TEXT,
          keep TEXT, drop_claim TEXT, verdict TEXT, new_demand TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO expert_critique_v2 VALUES (?,?,?,?,?,?,?)",
        CRIT,
    )
    con.execute("DROP TABLE IF EXISTS objectives_v2")
    con.execute(
        """
        CREATE TABLE objectives_v2 (
          id TEXT PRIMARY KEY, panel TEXT, objective TEXT,
          motivation TEXT, guba_path TEXT, priority INTEGER,
          criterion TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO objectives_v2 VALUES (?,?,?,?,?,?,?)",
        OBJ,
    )
    con.commit()
    con.close()

    panels = ["Branch groups", "Conjugacy growth", "Operator algebras",
              "Computational", "Spectral", "Atlas"]
    lines = [
        "# Second expert critique: literature, usefulness, objectives",
        "",
        "The six panels of the first critique ledger return. Each",
        "sub-line now has a literature analysis, a usefulness verdict",
        "for the current theory, and a new objective. The theory under",
        "review is the three-axis atlas, the q-distortion margin, the",
        "gap exponent, the wreath template, the canonical section and",
        "the law ledger.",
        "",
        "The first ledger asked whether the data and the methods were",
        "sound. This ledger asks whether the theory is useful. The",
        "verdict is that it is a strong locator and a weak resolver: it",
        "maps the candidate region, validates the non-maximal template",
        "and proves several constraints, but it does not yet reach",
        "conjugacy growth, canonical q, finite presentability or the",
        "exceptional tiers.",
        "",
        "## Verdicts by panel",
        "",
        "| panel | useful | limited | not yet |",
        "|---|---|---|---|",
    ]
    for panel in panels:
        crit = [c for c in CRIT if c[1] == panel]
        useful = sum(1 for c in crit if c[5].startswith("useful"))
        limited = sum(1 for c in crit if c[5].startswith("limited"))
        notyet = len(crit) - useful - limited
        lines.append(f"| {panel} | {useful} | {limited} | {notyet} |")

    lines += ["", "## Literature and usefulness", ""]
    for panel in panels:
        lines += [f"### {panel}", ""]
        for lit in [x for x in LIT if x[1] == panel]:
            c = next(x for x in CRIT if x[0] == lit[0])
            lines += [
                f"**{lit[0]} {lit[2]}**",
                "",
                f"* Literature: {lit[3]}",
                f"* Established: {lit[4]}",
                f"* Open: {lit[5]}",
                f"* Theory adds: {lit[6]}",
                f"* Theory misses: {lit[7]}",
                f"* Usefulness: {c[2]}",
                f"* Keep: {c[3]}",
                f"* Drop: {c[4]}",
                f"* Verdict: {c[5]}",
                "",
            ]

    lines += [
        "## New objectives and priorities",
        "",
        "Priority P0 is the Guba-Sapir decision path. P1 is the",
        "supporting theory and data. P2 is the longer unification.",
        "",
        "| id | panel | objective | path | priority | criterion |",
        "|---|---|---|---|---|---|",
    ]
    for obj in sorted(OBJ, key=lambda x: (x[5], x[0])):
        lines.append(
            f"| {obj[0]} | {obj[1]} | {obj[2]} | {obj[4]} | "
            f"P{obj[5]} | {obj[6]} |"
        )

    lines += [
        "",
        "## The P0 path",
        "",
        "* B2.1, finite presentability of a branch group with positive",
        "  gap-margin. This is the counterexample gate.",
        "* B2.2, the gap exponent at the highest feasible branch",
        "  levels. This tests whether the branch region stays on the",
        "  q<=g side.",
        "* G3.1 and G3.2, the class-growth conversion and the uniform",
        "  distortion. These are the proof gate.",
        "* G3.4, the decision: a counterexample or a theorem covering",
        "  the positive-margin region.",
        "* C5.2, scalable class-number and gap computation. The branch",
        "  levels are blocked by cost.",
        "* S6.1 and S6.3, the gap-margin and the mixing-time",
        "  hypothesis. The q-margin is conditional on them.",
        "* A9.1, the q=g boundary and the q>g safe side. The theorem",
        "  changes form there.",
        "",
        "## What changed from the first ledger",
        "",
        "* The first ledger demanded data for each sub-line. Most of",
        "  those demands are satisfied. The second ledger demands a",
        "  decision for the theory: which branch of the q=g boundary,",
        "  which proof of L1/L2, and which finite-presentation result.",
        "* The first ledger treated q as a coordinate. The second",
        "  ledger treats q as a conditional proxy for the gap g.",
        "* The first ledger was internal. The second ledger is",
        "  external: it compares the theory with the literature and",
        "  asks whether the theory changes any open problem.",
        "",
        "## Caveats",
        "",
        "* The literature analysis is a synthesis against the project",
        "  notes, not a systematic review.",
        "* The usefulness verdicts are judgments of the six panels,",
        "  not formal proofs.",
        "* The objectives are ranked for Guba-Sapir, not for the",
        "  general theory of self-similar groups.",
        "",
        "Tables: `expert_literature_v2`, `expert_critique_v2` and",
        "`objectives_v2`.",
    ]
    (DATA / "EXPERT_LITERATURE_CRITIQUE.md").write_text(
        "\n".join(lines) + "\n"
    )
    print(f"expert critique v2: {len(LIT)} literature rows, "
          f"{len(CRIT)} critique rows, {len(OBJ)} objectives")


if __name__ == "__main__":
    main()
