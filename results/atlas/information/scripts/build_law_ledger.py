#!/usr/bin/env python3
"""Ledger of provable laws and atlas population directions for Guba-Sapir.

Every entry records a law, its status, what it would give for the
Guba-Sapir conjecture, the proof route, the data needed, the atlas
direction that tests it, and the current progress with the evidence.

Two decision paths are tracked:

  counterexample  a finitely presented group with exponential word
                  growth, positive gap-margin, and a distortion or
                  support label that makes the class-growth rate vanish.
  proof           a theorem that finite presentability and exponential
                  word growth force either a non-positive gap-margin or
                  polynomial distortion, so the class count converts to
                  exponential conjugacy growth.

The progress labels are:

  settled       theorem or known result, no open atlas work
  conditional   theorem with an unproved hypothesis
  empirical     statistically validated, not a theorem
  partial       special cases proved, general case open
  open          no theorem and the decisive data are missing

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
# data_needed, atlas_direction, priority, progress, evidence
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
        "conditional",
        "C103: sandwich 0 violations on 165 pairs. C69/C70: conversion "
        "used for explicit families. C113: class entry distances "
        "measured on 30 connected levels, entry*gap median 0.809. "
        "C121: the finite kernel rank density is 0.17 to 0.33 at level "
        "2, 0.004 to 0.008 at level 3, and 1.9e-9 at level 4, so the "
        "extension-level merging cost decays. Missing: distinctness "
        "(L5) and uniform distortion (L2).",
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
        "open",
        "C113: exact level diameters on 30 connected levels. On the "
        "deepest measured level of Grigorchuk, Basilica, FG3 and GS3 "
        "the diameter exponent is below g (1.15 vs 1.57, 1.00 vs 1.20, "
        "0.91 vs 1.14, 0.75 vs 0.80), so the finite lower bound does "
        "not track N^g. Hanoi3 at level 2 is the exception (1.05 vs "
        "0.66). The infinite distortion remains open. L7 points to "
        "torsion-free coefficients. C121 gives the merging side "
        "(kernel rank density) but the distortion L(n) remains open.",
    ),
    (
        "L3", "Gap exponent and q <= g",
        "Under the mixing-time hypothesis, D >= c N^g with "
        "g = -log(lambda_1)/log N. If q <= g then D >= c N^q and the "
        "q-margin delta = q - alpha + iota is valid. If q > g the "
        "correct margin is delta_g = g - alpha + iota.",
        "conditional, q<=g on 8/8 named levels, 95.8% of 428 connected "
        "sweep actions, and the full-tree levels 2 to 6",
        "validates the q-margin and locates the branch candidate",
        "spectral mixing lower bound, prove the mixing-time hypothesis, "
        "prove q <= g for the branch region",
        "medium",
        "q, gap, g",
        "D1, D3, D8",
        "P0",
        "conditional",
        "C109: 800 samples, 428 connected, q<=g 95.8%, delta_g>0 80.4%. "
        "C112: full-tree levels 2 to 6 satisfy q<=g. C111: channel "
        "levels 3 and 4 satisfy q<=g. C113: D*gap ranges 0.061 to 2.556 "
        "over 30 connected levels, median 0.927, at least 0.1 on 29 of "
        "30. The lower-bound side of the mixing-time hypothesis passes "
        "on the sample, and the margins of the four families with a "
        "level trend shrink with level.",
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
        "conditional",
        "C109 finds only about 18 connected q>g actions among 428, too "
        "few to test delta_g<=0. The safe-side implication is unverified.",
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
        "partial",
        "Special cases: two-class order invariant, field orbit. "
        "C110/C111: the channel class has iota=1 or 0.903. No general "
        "support label is proved.",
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
        "open",
        "C111: Hanoi3 has an L-presentation, the 648 sibling is a "
        "finitely generated index-2 subgroup with finite presentability "
        "open, the dense group is finitely generated with finite "
        "presentability open. C112 does not change this. C114: the "
        "sibling is a constant two-state automaton with root group S3, "
        "full activity, level-2 group 648/17 with abelianization C2 and "
        "a recorded seven-relator seed. The FR contracting test does "
        "not terminate for the sibling in 60s, unlike Grigorchuk and "
        "Hanoi3. The naive section endomorphism collapses to C2, so a "
        "cocycle endomorphism is required. Finite presentability "
        "remains open.",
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
        "settled",
        "Known literature result. No new atlas work needed.",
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
        "conditional",
        "Upper bound checked 156/156. C112 gives exact kernel class "
        "counts for the full tower. C119: the atlas iota is the "
        "normalized action image and is gauge-dependent, while the "
        "outer iota is invariant at 0.25 and 0.2768. C122: the dense "
        "level-3 extension has N=S3^9, alpha(N)=0.6131 and "
        "iota_max=0.3077, so the lower bound is 0.3055, below "
        "alpha(G_3)=0.3364. This is the first exact level-3 check of "
        "the sandwich. The sibling exact kernel class number is "
        "3375, so alpha(N)=0.5783 and iota_max=0.3155, giving a "
        "floor of 0.2628. Its actual alpha(G_3) is unknown, so this "
        "is a prediction; the dense case is verified. C123: the "
        "level-4 kernels are subgroups of S3^27 with index 2 and "
        "512, ranks 26 and 18. The class-number bounds give floors "
        "[0.0498,0.3084] for the dense group, positive from the "
        "rank, and [-0.0314,0.5245] for the sibling, vacuous "
        "without the exact class count. C124: the dense level-4 "
        "kernel is index 2 in S3^27. The index-2 class-number "
        "formula, validated on S3^3, gives k(N4) in "
        "[3.813e12,7.626e12] and a sandwich floor in "
        "[0.2793,0.2939]. The dense level-4 floor improves from "
        "0.0498 to at least 0.2793. C125: the index-2^m kernel "
        "class number has the matroid formula "
        "k(N)=sum_T 2^(|T|+m-2r(T)). The general-position matroid "
        "minimizes k(N), so the sibling m=9 kernel has at least "
        "1.49e10 classes, alpha(N4)>=0.5559 and a level-4 sandwich "
        "floor of at least 0.2284. The exact sibling matroid is "
        "still unidentified, and the upper floor scale is 0.3600.",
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
        "settled",
        "42% of levels and 27% of families. C110/C111 placed the channel "
        "class outside the region with iota=1 or 0.903. C119: that iota "
        "is the normalized action image and is gauge-dependent. With "
        "the invariant outer iota 0.25 and 0.2768, alpha+2iota is 0.931 "
        "and 0.991, inside the maximal-merging region.",
    ),
    (
        "L10", "Wreath-product class number",
        "k(C_m wr S_n) = [x^n] (sum_j p(j) x^j)^m, and for a base with "
        "k classes k(G wr S_3) = 3k + 2k(k-1) + C(k,3).",
        "theorem via Clifford theory, GAP 7/7, S3 recursion validated, "
        "full-tower alpha limit 0.286963",
        "exact non-maximal template, core/exceptional classifier",
        "character theory of the abelian base and the S3 wreath recursion",
        "done",
        "wreath grid and level class counts",
        "D3",
        "P2",
        "settled",
        "Clifford theory, GAP 7/7. C112: S3 recursion validated on "
        "C_k wr S3 for k=1,2,3,4,6, direct GAP check 2530 at level 3, "
        "full-tower alpha limit 0.286963.",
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
        "open",
        "No two-step feasibility derivation. C107 generalized wreath "
        "products and C110/C111/C112 populate towers but do not derive "
        "the region.",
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
        "settled",
        "Theorem. Field-orbit obstruction. No new work needed.",
    ),
    (
        "L13", "L3 order law",
        "log2 log2 |G| is approximately linear in alpha and iota, with "
        "leave-one-out MAE 1.79 bits.",
        "empirical, validated on the clean test",
        "quantitative forecast, not core to Guba-Sapir",
        "fit the three-parameter model",
        "easy",
        "complete family profiles",
        "core expansion",
        "P3",
        "empirical",
        "C103: order LOO MAE 1.807 bits, median 0.458, automata 0.417, "
        "Grigorchuk 0.372, branch 2.765, towers 15.6. Parsimony keeps "
        "three parameters.",
    ),
    (
        "L14", "Level-slope sign law",
        "alpha decreases with level in about 80% of families.",
        "empirical, validated on the clean test",
        "direction of the class information along a tower",
        "sign test on the level rows",
        "easy",
        "level rows",
        "core expansion",
        "P3",
        "empirical",
        "C103: slope MAE 0.045 against persistence 0.072, sign 95.6%. "
        "C112: the full-tree alpha decreases monotonically to 0.286963.",
    ),
    (
        "L15", "q-distortion margin",
        "delta = q - alpha + iota; 21/88 families and 73/269 levels are "
        "positive. Branch groups are positive on every family.",
        "conditional/empirical, branch positive, q pass complete",
        "locates the Guba-Sapir candidate region",
        "combine the q-margin with L3",
        "easy",
        "q, alpha, iota",
        "D1, D3",
        "P1",
        "empirical",
        "C104: 21/88 families and 73/269 levels positive. C109: q pass. "
        "C110/C111: channel class positive. C112: exact level-2 "
        "delta_g=1.1425 and q-alpha is not a law. C113: D*gap positive "
        "on all 30 connected levels, channel rows 1.02 to 2.56. C119: "
        "with the outer iota the level-2 q-margins are 0.2045 and "
        "0.2666, positive but smaller than the gauge-inflated 0.8578 "
        "and 0.9898.",
    ),
    (
        "L16", "Representation growth bridge",
        "alpha_n = log2 r(G_n)/log2 abs(G_n), where r(G_n) is the "
        "number of irreducible representations. The infinite invariant "
        "is the representation zeta function zeta_G(s) = sum r_n n^-s. "
        "For self-similar branched groups it is algebraic with "
        "functional equations.",
        "empirical, degree distributions computed on 24 levels",
        "makes alpha representation-theoretic and supports the "
        "class-growth conversion",
        "Clifford theory, Bartholdi's functional equations, character "
        "degree distributions",
        "medium/hard",
        "character degree distributions at higher levels and the "
        "infinite zeta coefficients",
        "D9",
        "P1",
        "empirical",
        "C115: 24 levels, sum-of-squares check 24/24. Grigorchuk level "
        "4 is 1^8 2^10 4^13 8^20 16^10, matching Bartholdi "
        "coefficients 8 and 10 for degrees 1 and 2. Hanoi3 and the "
        "sibling have different distributions at order 648. Six 1296 "
        "groups share one distribution while q ranges from 0.24 to "
        "0.39, so the distribution is gauge-invariant and q is not.",
    ),
    (
        "L17", "KNS spectral bridge",
        "q is the variance of the level spectral measure. The infinite "
        "invariant is the KNS measure of the Benjamini-Schramm limit. "
        "The free energy F(beta)=log Tr(exp(-beta L)) and the heat "
        "capacity C(beta)=beta^2 Var_beta(L) are the thermodynamic "
        "data. The spectral dimension d_s(t)=2t<L>_t is a candidate "
        "geometric coordinate.",
        "empirical, full spectra on 36 levels, 30 connected",
        "makes q a spectral and thermodynamic invariant and supports "
        "the gap-margin",
        "Benjamini-Schramm convergence, KNS measure, Schur "
        "renormalization, KMS states",
        "medium/hard",
        "full spectra, KNS limit, spectral type, KMS states",
        "D10",
        "P1",
        "empirical",
        "C116 and C118: 58 levels, 52 connected, full eigenvalue "
        "spectra, free energy and heat capacity on a beta grid, "
        "spectral dimension peak 0.557 to 3.139. Six 1296 groups with "
        "the same representation distribution have q 0.243 to 0.389 "
        "and d_s peak 1.207 to 1.690, so the finite-level spectrum is "
        "gauge-dependent. The channel levels 3 and 4 validate the "
        "channel follow-up exactly. The KNS limit and the spectral "
        "type remain open. C129: across Hanoi3, the sibling and the "
        "dense group, the sibling is extreme on q, gap and g at "
        "levels 2, 3 and 4 but middle on alpha3 and fusion share, "
        "so the spectral and mixing axes carry the candidate signal.",
    ),
    (
        "L18", "Composition defect curvature",
        "The shape operator curvature is the second derivative of the "
        "composition defect under extensions. On the full tower, the "
        "exact class defect is delta_n = alpha_{n+1} - "
        "log2(3k_n)/log2|Aut_{n+1}|, and its second difference is the "
        "composition-defect curvature.",
        "empirical/structural, exact class defect on levels 1 to 5",
        "makes the manifold curvature structural and ties alpha and q "
        "to extension data",
        "exact class recursion, spectral sequence, two-parameter "
        "extension families",
        "hard",
        "two-parameter extension families and the shape operator from "
        "the defect",
        "D11",
        "P1",
        "partial",
        "C117: full ternary tower levels 1 to 6. The exact class "
        "defect ranges 0.1247 to 0.1899. The defect second difference "
        "is 0.0058 to 0.0132. The alpha curvature is 0.0072 to "
        "0.0870. The spectral curvature is 0.0053 to 0.0070. The "
        "atlas principal curvatures are 0.034, 0.234 and 0.783. The "
        "tower curvature is the same order as the smallest atlas "
        "curvature, consistent with a real composition effect but not "
        "an identity.",
    ),
    (
        "L19", "Outer iota invariance",
        "The atlas iota is the normalized action image "
        "Ialpha/log2|P| and depends on the generating set and the "
        "lift. The invariant is the outer action IalphaOut, "
        "normalized by log2|P|. In the level-map sample the outer "
        "iota is stable: 0.25 for the 1296 group and 0.2768 for the "
        "648 sibling.",
        "empirical, 90 variants on two level-2 groups",
        "corrects the iota coordinate used in the q-margin, the "
        "source-channel criterion and the maximal-merging feasibility",
        "outer action quotient, cost and L2-Betti defect",
        "medium",
        "cost and L2-Betti of the boundary action",
        "D12",
        "P0",
        "partial",
        "C119: the action iota ranges 0.4434 to 0.9033 (auto_002498) "
        "and 0.7859 to 1.0 (auto_011953), while the outer iota is "
        "invariant at 0.25 and 0.2768. The base generating set "
        "reproduces the atlas. With the outer iota alpha+2iota is "
        "0.931 and 0.991, inside the maximal-merging region, and the "
        "level-2 q-margins are 0.2045 and 0.2666. C120: the naive "
        "fixed-set cost bound equals the number of generators (2 for "
        "the 648 groups, 3 to 5 for the 1296 groups) and is not the "
        "atlas iota, so the cost replacement needs the rank gradient.",
    ),
    (
        "L20", "Class-fusion entropy bridge",
        "The class tower Cl(G_n) with restriction maps is a channel. "
        "The finite-level alpha_n is a leaf normalization. The "
        "counting bound is log c_G(R) <= min_n {log k(G_n) + "
        "log N_n(R)}, where N_n(R) is the number of class portraits "
        "at depth n reachable by words of length R. The fusion "
        "entropy H(C_n|C_{n-1}) measures coherence. Replacing k(G_n) "
        "by 2^H(C_n) needs a concentration theorem that controls the "
        "tail, which is not proved.",
        "partial, exact class numbers k(G_1)=3, k(G_2)=17, "
        "k(G_3)=702 and the level-3 fusion matrix",
        "turns the leaf-count invariants into a channel along the "
        "class tower and isolates the infinite passage as a "
        "concentration and coherence problem",
        "class tower, conditional entropy, support-label count, "
        "section-coherence cocycle",
        "hard",
        "level-4 class number or fusion, max-fiber bounds, the "
        "concentration theorem and the coherence cocycle",
        "D13",
        "P0",
        "partial",
        "C127: k(G_1)=3, k(G_2)=17, k(G_3)=702, alpha 0.6131, "
        "0.4376, 0.3194. Weighted class entropies 1.459, 3.446, "
        "6.872 bits, added 1.987 and 3.426 bits, normalized rates "
        "0.294 and 0.169. The level-3 fusion fibers run from 3 to "
        "196, with one parent taking 196 of 702 classes. The tower "
        "is coherent rather than product-like. C128: Hanoi3, the "
        "sibling and the dense group have added entropy 3.408, "
        "3.426 and 4.309 bits and effective shares 0.269, 0.167 and "
        "0.116. The statistics do not single out the sibling and do "
        "not give a clean q correlation. The portrait count and "
        "concentration bound remain open.",
    ),
]

# id, direction, target, measurement, law_tested, decision, priority,
# progress, evidence
DIRECTIONS = [
    (
        "D1", "Populate the q = g boundary",
        "cells with q - g near zero, automata, named and pro-p levels",
        "q, gap, g, alpha, iota, delta, delta_g",
        "L3",
        "locate where the q-margin switches validity",
        "P0",
        "partial",
        "C109 populates q, g and q<=g on 800 samples, but the q=g "
        "boundary itself is sparse. Most connected actions sit on the "
        "q<=g side.",
    ),
    (
        "D2", "Populate the q > g safe side",
        "finite simple groups, expanders, high-connectivity actions",
        "q, gap, g, iota, alpha",
        "L4",
        "test whether delta_g <= 0 and the region is safe",
        "P1",
        "partial",
        "C109 has about 18 connected q>g actions. The safe-side "
        "implication delta_g<=0 is not tested.",
    ),
    (
        "D3", "Populate the q <= g branch side",
        "more levels of Grigorchuk, Basilica, Hanoi, Gupta-Sidki, "
        "Fabrykowski-Gupta, Aleshin and self-similar p-groups",
        "q, gap, g, alpha, iota, delta_g",
        "L3, L10, L15",
        "test whether the branch gap-margin stays positive with level",
        "P0",
        "strong",
        "C109: 95.8% of connected actions q<=g. C111: channel levels 3 "
        "and 4. C112: full-tree levels 2 to 6 and maximal rigid "
        "stabilizers at levels 3 and 4.",
    ),
    (
        "D4", "Measure distortion and mixing directly",
        "named groups and small automata levels",
        "word length of level classes, mixing time, lambda_1",
        "L1, L2, L3",
        "test the mixing-time hypothesis and the polynomial distortion "
        "route",
        "P0",
        "partial",
        "C113: exact BFS diameters and class entry distances on 36 "
        "levels, 30 connected. D*gap ranges 0.061 to 2.556, median "
        "0.927, at least 0.1 on 29 of 30. The finite lower bound "
        "weakens with level and the infinite distortion is not measured.",
    ),
    (
        "D5", "Compute kernel class counts",
        "the 156 extension rows",
        "k(N), lower sandwich bound, source-channel criterion",
        "L8, L12",
        "tighten the class-information bounds and the maximal-merging "
        "region",
        "P1",
        "partial",
        "C112 gives exact kernel class counts for the full tower. The "
        "general 156 extension rows and the 648 sibling kernel classes "
        "remain open.",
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
        "partial",
        "The sweep includes pro-p and named torsion groups. Torsion-free "
        "self-similar Baumslag, lamplighter, Kochloukova-Sidki and "
        "S-arithmetic are not populated.",
    ),
    (
        "D7", "Populate the iterated extension and tower region",
        "two-step towers, alternating and fiber towers, growing rank",
        "alpha, iota, q, gap, order, classes",
        "L9, L11",
        "test whether iterated extensions reach the non-maximal region",
        "P2",
        "strong",
        "C107 generalized wreath products, C110/C111 channel towers, "
        "C112 full tower. L11 is still not derived.",
    ),
    (
        "D8", "Run the q pass on the Monte Carlo sweep",
        "up to 800 automaton and named samples from the 8-core sweep",
        "q, gap, g, delta, q <= g",
        "L3, L4, L15",
        "measure the q <= g distribution and the margin outside the atlas",
        "P0",
        "done",
        "C109: 800 samples, 428 connected, q<=g 95.8%, delta_g>0 80.4%. "
        "Report Q_PASS.md.",
    ),
    (
        "D9", "Populate the representation degree bridge",
        "Grigorchuk, Basilica, FG3, GS3, Hanoi3 and the channel class "
        "at higher levels",
        "r_n(d), degree entropy, zeta polynomial, first appearance of "
        "each Bartholdi coefficient",
        "L16",
        "test whether the finite-level degree distributions converge "
        "to the infinite representation zeta function",
        "P0",
        "partial",
        "C115 computes 24 levels. The low-degree Grigorchuk "
        "coefficients 8 and 10 match at level 4. The higher "
        "coefficients do not. The next step is higher levels and the "
        "first appearance of each coefficient.",
    ),
    (
        "D10", "Populate the KNS spectral limit",
        "named groups, the channel class and random small automata at "
        "the largest feasible levels",
        "full spectral measures, free energy, heat capacity, spectral "
        "dimension, spectral type",
        "L17",
        "test whether the finite spectra converge to a KNS measure and "
        "whether the spectral type is gauge-invariant",
        "P0",
        "partial",
        "C116 computes 36 levels, 30 connected. The six 1296 groups "
        "have the same representation distribution and different "
        "spectra. The KNS limit and the spectral type are not yet "
        "computed.",
    ),
    (
        "D11", "Composition defect on extension families",
        "full ternary tower, generalized wreath products, metabelian "
        "extensions",
        "class defect, alpha curvature, q curvature, shape operator",
        "L18",
        "test whether the shape operator curvature is the second "
        "derivative of the composition defect",
        "P0",
        "partial",
        "C117 measures the exact class defect and the spectral "
        "curvature on the full tower. The tower is one dimensional. "
        "The next step is a two-parameter family of extensions where "
        "the shape operator can be computed from the defect directly.",
    ),
    (
        "D12", "Iota gauge orbit and cost replacement",
        "channel class, named groups, full tower",
        "Ialpha, IalphaOut, cost, L2-Betti",
        "L19",
        "replace the generator-dependent action image by the outer "
        "action or the cost defect",
        "P0",
        "partial",
        "C119 varies 90 generating set and lift choices on two "
        "level-2 groups. The action iota varies from 0.443 to 0.903 "
        "and from 0.786 to 1.0. The outer iota is invariant at 0.25 "
        "and 0.2768. The cost and L2-Betti computations are the next "
        "step. C120: the fixed-set cost bound is the number of "
        "generators and does not match the atlas iota. The rank "
        "gradient is the next computation.",
    ),
    (
        "D13", "Class-fusion coherence",
        "the 648 sibling at levels 1 to 4, the full tower, the "
        "channel class",
        "class fusion matrices, fiber sizes, conditional entropies, "
        "max fibers, the section-coherence cocycle",
        "L20",
        "test whether the class tower is coherent enough to give a "
        "concentration bound and whether the finite merging sections "
        "extend to the infinite group",
        "P0",
        "partial",
        "C127 computes k(G_1)=3, k(G_2)=17, k(G_3)=702 and the level-3 "
        "fusion. The fibers run from 3 to 196 and one parent takes "
        "196 of 702 classes. The added entropy is 1.987 bits at level "
        "2 and 3.426 at level 3, with normalized rates 0.294 and "
        "0.169. C128 compares Hanoi3, the sibling and the dense "
        "group: added entropy 3.408, 3.426, 4.309 bits, max/mean "
        "fiber 2.95, 4.75, 4.30, effective shares 0.269, 0.167, "
        "0.116. The fusion does not separate the sibling, so the "
        "distortion and the coherence cocycle are the next targets. "
        "The level-4 class number, the max-fiber bound and the "
        "coherence cocycle are open.",
    ),
]


def count_by_progress(items, index):
    counts = {}
    for item in items:
        counts[item[index]] = counts.get(item[index], 0) + 1
    return counts


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS law_ledger")
    con.execute(
        """
        CREATE TABLE law_ledger (
          id TEXT PRIMARY KEY, law TEXT, statement TEXT, status TEXT,
          guba_role TEXT, proof_route TEXT, difficulty TEXT,
          data_needed TEXT, atlas_direction TEXT, priority TEXT,
          progress TEXT, evidence TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO law_ledger VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", LAWS
    )
    con.execute("DROP TABLE IF EXISTS atlas_directions")
    con.execute(
        """
        CREATE TABLE atlas_directions (
          id TEXT PRIMARY KEY, direction TEXT, target TEXT,
          measurement TEXT, law_tested TEXT, decision TEXT,
          priority TEXT, progress TEXT, evidence TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO atlas_directions VALUES (?,?,?,?,?,?,?,?,?)",
        DIRECTIONS,
    )
    con.commit()
    con.close()

    law_counts = count_by_progress(LAWS, 10)
    dir_counts = count_by_progress(DIRECTIONS, 7)

    order = ["settled", "conditional", "empirical", "partial", "open"]
    dorder = ["done", "strong", "partial", "open"]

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
        "## Where we are",
        "",
        "| laws | count |",
        "|---|---|",
    ]
    for key in order:
        lines.append(f"| {key} | {law_counts.get(key, 0)} |")
    lines.append(f"| total | {len(LAWS)} |")

    lines += [
        "",
        "| directions | count |",
        "|---|---|",
    ]
    for key in dorder:
        lines.append(f"| {key} | {dir_counts.get(key, 0)} |")
    lines.append(f"| total | {len(DIRECTIONS)} |")

    lines += [
        "",
        "The critical path is unchanged in form.",
        "",
        "* **Counterexample.** L6, finite presentability of branch",
        "  groups. The 648 sibling is finitely generated, branch at",
        "  levels 3 and 4, and not known finitely presented.",
        "* **Proof.** L2, uniform distortion, and L5, the support",
        "  label. L1 converts once these hold.",
        "* **Measurement.** D4 is now measured on the finite feasible",
        "  sample (C113). The remaining measurement gap is the",
        "  infinite distortion and the general kernel counts.",
        "",
        "C112 moved L10, L3, L15 and D3/D7. C113 moved D4 from open",
        "to partial. C115 to C119 opened the representation and",
        "spectral bridges, found the iota gauge orbit, and added the",
        "exact composition defect. None of them moved L2, L5, or L6.",
        "",
        "## Laws",
        "",
        "| id | law | status | progress | priority |",
        "|---|---|---|---|---|",
    ]
    for law in LAWS:
        lines.append(
            f"| {law[0]} | {law[1]} | {law[3]} | {law[10]} | "
            f"{law[9]} |"
        )

    lines += [
        "",
        "## Law-by-law evidence",
        "",
    ]
    for law in LAWS:
        lines.append(f"* **{law[0]} ({law[10]}).** {law[11]}")

    lines += [
        "",
        "## Atlas directions",
        "",
        "| id | direction | law tested | progress | priority |",
        "|---|---|---|---|---|",
    ]
    for d in DIRECTIONS:
        lines.append(
            f"| {d[0]} | {d[1]} | {d[4]} | {d[7]} | {d[6]} |"
        )
    lines += [
        "",
        "## Direction evidence",
        "",
    ]
    for d in DIRECTIONS:
        lines.append(f"* **{d[0]} ({d[7]}).** {d[8]}")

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
        "5. D4 is measured on the finite feasible sample (C113). The",
        "   remaining measurements are the infinite distortion and D5,",
        "   the general kernel class counts. The missing theorems are",
        "   L2, L5 and L6.",
        "",
        "## What C107 to C129 changed",
        "",
        "* C107, canonical section: generalized wreath products and the",
        "  joint metric. It populates D7 but does not derive L11.",
        "* C109, q pass: 800 samples, 428 connected, q<=g 95.8% and",
        "  delta_g>0 80.4%. It closes D8 and strengthens L3, L15 and D3.",
        "* C110 and C111, channel class: the 648 sibling, Hanoi3 and",
        "  the dense group. The channel class is outside the",
        "  maximal-merging region (L9) and has a positive margin.",
        "* C112, full-tree resolver: exact class-number recursion, alpha",
        "  limit 0.286963, direct GAP check 2530 at level 3, and",
        "  maximal rigid stabilizers at levels 3 and 4. It expands L10",
        "  and D3, and gives exact kernel counts for the full tower",
        "  (D5), but it does not touch L2, L5, L6 or D4.",
        "* C113, direct distortion and mixing: 36 levels, 30 connected,",
        "  exact BFS diameters, D*gap median 0.927 and at least 0.1 on",
        "  29 of 30. It moves D4 from open to partial and strengthens",
        "  L3 and L15. The margins of the four families with a level",
        "  trend shrink with level, so L2 remains open.",
        "* C114, finite-presentation probe: the 648 sibling is a",
        "  constant two-state automaton with root group S3 and full",
        "  activity. The level-2 group is 648/17 with a recorded",
        "  seven-relator seed. The FR contracting test does not",
        "  terminate for the sibling, unlike Grigorchuk and Hanoi3.",
        "  The naive section endomorphism collapses to C2, so a",
        "  cocycle endomorphism is required. Finite presentability",
        "  remains open.",
        "* C115, representation degree bridge: 24 levels computed, all",
        "  sum-of-squares checks pass. Grigorchuk level 4 is",
        "  1^8 2^10 4^13 8^20 16^10, matching Bartholdi's first two",
        "  zeta coefficients. Hanoi3 and the sibling differ at order",
        "  648 by their degree-4 representations. Six 1296 groups",
        "  share one distribution while q ranges from 0.24 to 0.39.",
        "  The degree distribution is gauge-invariant and q is not.",
        "* C116, full spectral measures: 36 levels, 30 connected,",
        "  complete eigenvalue spectra, free energy, heat capacity and",
        "  spectral dimension. The heat capacity peak is 0.017 to",
        "  0.254 per vertex. The six 1296 groups with the same",
        "  representation distribution have q 0.243 to 0.389 and d_s",
        "  peak 1.207 to 1.690, so the finite-level spectrum is",
        "  gauge-dependent. The KNS limit and the spectral type remain",
        "  open.",
        "* C117, composition defect: the full tower gives an exact",
        "  class defect from 0.1247 to 0.1899. The defect second",
        "  difference is 0.0058 to 0.0132, the alpha curvature 0.0072",
        "  to 0.0870, and the spectral curvature 0.0053 to 0.0070. The",
        "  atlas principal curvatures are 0.034, 0.234 and 0.783. The",
        "  tower curvature is the same order as the smallest atlas",
        "  curvature, consistent with a composition effect but not an",
        "  identity.",
        "* C118, extended spectra: 58 levels, 52 connected. The channel",
        "  class now has full spectra at levels 2, 3 and 4, and the",
        "  q and gap values validate the channel follow-up exactly.",
        "* C119, iota gauge test: the atlas iota (normalized action",
        "  image) varies from 0.443 to 0.903 for auto_002498 and from",
        "  0.786 to 1.0 for the sibling. The outer iota is invariant at",
        "  0.25 and 0.2768. With the outer iota alpha+2iota is 0.931",
        "  and 0.991, inside the maximal-merging region, and the",
        "  level-2 q-margins are 0.2045 and 0.2666.",
        "* C120, cost bound: the channel generators have measure-zero",
        "  fixed sets, so the natural cost bound is the number of",
        "  generators, 2 for the 648 groups and 3 to 5 for the 1296",
        "  groups. The 648 match with iota 1.0 is a coincidence. The",
        "  naive fixed-set bound is not the atlas iota. The cost",
        "  replacement needs the rank gradient or a minimal generating",
        "  set of the infinite group.",
        "* C121, finite kernel ranks: the kernels are products of S3",
        "  with abelianization C2^d. The rank is 2 to 3 at level 2, 6",
        "  to 9 at level 3, and 26 at dense level 4. The density",
        "  (d-1)/|G_{n-1}| falls from 0.17-0.33 to 0.004-0.008 to",
        "  1.9e-9. This is the algebraic merging side of the",
        "  orbit-counting lemma. The true rank gradient of the",
        "  infinite level stabilizers remains open.",
        "* C122, sandwich lower bound: the dense level-3 kernel is",
        "  S3^9, so k(N)=19683 and alpha(N)=0.6131. With iota_max",
        "  0.3077 the lower bound is 0.3055, below alpha(G_3)=0.3364.",
        "  This is the first exact level-3 check of L8. The sibling",
        "  exact kernel class number is 3375, alpha(N)=0.5783 and",
        "  floor 0.2628 positive; its alpha(G_3) is unknown, so this",
        "  is a prediction.",
        "* C123, level-4 bounds: NrConjugacyClasses timed out at 300s.",
        "  The kernels are subgroups of S3^27 of index 2 and 512, with",
        "  ranks 26 and 18. The class-number bounds give sandwich",
        "  floors [0.0498,0.3084] for the dense group and",
        "  [-0.0314,0.5245] for the sibling. The dense floor is",
        "  positive from the rank; the sibling needs the exact class",
        "  count.",
        "* C124, index-2 class formula: for an index-2 subgroup of",
        "  S3^n with sign support k, k(H)=(3^k+3)3^{n-k}/2. GAP",
        "  checks on S3^3 give 27, 18, 15 for k=1,2,3. The dense",
        "  level-4 kernel is index 2 in S3^27, so k(N4) is in",
        "  [3.813e12,7.626e12], alpha in [0.6075,0.6221], and the",
        "  sandwich floor in [0.2793,0.2939]. The dense level-4",
        "  floor improves from 0.0498 to at least 0.2793. The",
        "  sibling index-512 kernel remains open.",
        "* C125, matroid class formula: for an index-2^m kernel of",
        "  S3^27, k(N)=sum_T 2^(|T|+m-2r(T)), where r(T) is the rank",
        "  of the sign vectors. For m=1 this recovers C124. For the",
        "  sibling m=9 the general-position matroid minimizes k(N),",
        "  so k(N4)>=1.49e10, alpha(N4)>=0.5559, and the level-4",
        "  sandwich floor is at least 0.2284. The concentrated",
        "  matroid gives the upper scale 3.813e12 and 0.3600 but is",
        "  not a proven upper bound. Both level-4 floors are now",
        "  positive without the exact class numbers.",
        "* C127, class-fusion entropy: exact class numbers k(G_1)=3,",
        "  k(G_2)=17, k(G_3)=702, alpha 0.6131, 0.4376, 0.3194. The",
        "  level-3 fusion has fibers 3 to 196, with one parent taking",
        "  196 of 702 classes. Added entropy 1.987 and 3.426 bits,",
        "  normalized rates 0.294 and 0.169. The tower is coherent",
        "  rather than product-like. This is the first measured term",
        "  of the infinite class-fusion bridge, not a proof of",
        "  subexponential conjugacy growth.",
        "* C128, fusion family: Hanoi3, the sibling and the dense",
        "  group have exact class numbers 14/427, 17/702 and 22/2530.",
        "  Added entropy 3.408, 3.426 and 4.309 bits. Max/mean fiber",
        "  2.95, 4.75 and 4.30. Effective shares 0.269, 0.167 and",
        "  0.116. The fusion does not single out the sibling and does",
        "  not give a clean q law. The bridge needs the distortion",
        "  and the coherence cocycle, not the fusion counts alone.",
        "* C129, axis separation: the sibling is extreme on q, gap",
        "  and g at levels 2, 3 and 4, with q3 0.3747, gap3 0.0256",
        "  and g3 1.112. It is in the middle on alpha3 0.3194 and",
        "  fusion share 0.167. The class axes are shared family",
        "  properties. The spectral and mixing axes carry the",
        "  candidate signal, so the infinite bridge must be built",
        "  on the distortion and mixing side.",
        "",
        "## Immediate priorities",
        "",
        "* L20 and D13: the class-fusion bridge. Compute the level-4",
        "  fusion or a max-fiber bound, then the section-coherence",
        "  cocycle that would let the finite merging schemes pass to",
        "  the infinite group.",
        "* L6: build the cocycle endomorphism for the 648 sibling from",
        "  the level-2 seed, or find an obstruction. This is the",
        "  counterexample barrier.",
        "* L2 and L5: the proof path. L2 needs an infinite distortion",
        "  theorem, since the finite diameter exponent is below g on",
        "  the named families. L5 needs a general support label.",
        "* D4 follow-up: push the BFS to larger levels and to the",
        "  torsion-free families. The finite lower bound weakens with",
        "  level, so the infinite distortion is the remaining question.",
        "* D5: identify the exact sibling matroid for the level-4",
        "  kernel class number, and the infinite rank gradient.",
        "* D6: populate torsion-free self-similar groups. This is the",
        "  known exponential distortion mechanism.",
        "* L11: derive the two-step tower feasibility. This is cheap",
        "  and extends the template.",
        "* L16 and D9: extend the representation degree distributions",
        "  to higher levels and locate the first appearance of each",
        "  Bartholdi coefficient. This is the structural alpha bridge.",
        "* L17 and D10: compute the KNS limit and the spectral type, and",
        "  compare the spectral dimension with the boundary Dirichlet",
        "  form. This is the structural q bridge.",
        "* L18 and D11: build a two-parameter family of extensions and",
        "  compute the shape operator from the composition defect. This",
        "  is the structural curvature test.",
        "* L19 and D12: replace the action-image iota by the outer iota",
        "  or the cost defect, and recompute the q-margin and the",
        "  maximal-merging feasibility on the whole atlas.",
        "",
        "## Caveats",
        "",
        "* The progress column is a reading of the literature and the",
        "  atlas, not a formal proof assistant check.",
        "* The q-margin is conditional on L3. The strong q-bridge is",
        "  false for expanders, and q is not a proxy for alpha.",
        "* The branch candidate is not a counterexample. It is the",
        "  region where the standard bound stops and finite",
        "  presentability is open.",
        "",
        "The tables are `law_ledger` and `atlas_directions`.",
    ]
    (DATA / "LAW_LEDGER.md").write_text("\n".join(lines) + "\n")
    print(
        f"law_ledger: {len(LAWS)} laws {law_counts}, "
        f"{len(DIRECTIONS)} directions {dir_counts}"
    )


if __name__ == "__main__":
    main()
