# Critique ledger

Status key: open, in_progress, satisfied, blocked.

## B1.2 Branch groups
**Line:** canonical action  
**Priority:** P1  
**Status:** satisfied  
**Critique:** The Gibbs coordinate depends on the generating set.  
**Demand:** Use the canonical Fisher-colored orbital complex or a canonical generating set.  
**Evidence:** canonical_gibbs: color-layer q for 6 infinite examples, invariance proposition in THEORY_NOTES section 11  
**Satisfied when:** A canonical Gibbs coordinate computed for every infinite example, with an invariance proposition.

## G2.1 Conjugacy growth
**Line:** level vs infinite growth  
**Priority:** P2  
**Status:** satisfied  
**Critique:** Level class number is not conjugacy growth.  
**Demand:** Compute or estimate the infinite conjugacy growth and state the relation.  
**Evidence:** growth_bridge table and GROWTH_BRIDGE.md  
**Satisfied when:** A growth bridge table with Fink and Guba-Sapir bounds and a precise level-to-infinite statement.

## G2.2 Conjugacy growth
**Line:** strict order  
**Priority:** P2  
**Status:** satisfied  
**Critique:** The strict bits order is a level-wise order, not a growth order.  
**Demand:** Relate the bits order to conjugacy growth or give a counterexample.  
**Evidence:** growth_bridge: Aleshin, abelian control, Grigorchuk  
**Satisfied when:** A theorem or explicit example separating the bits order from growth.

## B1.3 Branch groups
**Line:** kernel structure  
**Priority:** P3  
**Status:** satisfied  
**Critique:** The extension coordinate is one number, not the kernel structure.  
**Demand:** Compute the full cocycle or the kernel class distribution.  
**Evidence:** cocycle_histogram: complete Basilica level-3 histogram (2,097,152 sections, 8/8 kernel elements), Grigorchuk prefix; extension_bound corrected theorem; outer-action correction (Hanoi 9.34 to 2.58, fiber tower 12.81 to 1.00 bits)  
**Satisfied when:** A full cocycle histogram or a theorem linking the extension bound to kernel class numbers.

## C4.3 Computational
**Line:** cocycle histogram  
**Priority:** P3  
**Status:** satisfied  
**Critique:** The C kernel computes the minimum, not the full cocycle histogram.  
**Demand:** Extend the kernel or document the boundary.  
**Evidence:** section_profile.c returns cocycleHistogram and cocycleEntropy; complete Basilica level 3; build_cocycle_histogram.py  
**Satisfied when:** A histogram kernel or a precise boundary statement.

## G2.3 Conjugacy growth
**Line:** extension-class bound  
**Priority:** P3  
**Status:** satisfied  
**Critique:** The extension-class bound is unproved and is not a growth theorem.  
**Demand:** Prove or refute the orbit-count lemma and connect it to class-number bounds.  
**Evidence:** extension_bound: small-group search to order 64, old bound refuted with no failures of the corrected bound; D10 counterexample; THEORY_NOTES 5.2  
**Satisfied when:** A proof or counterexample for k(E) >= k(Q) k(K) / |A|.

## O3.1 Operator algebras
**Line:** Gibbs vs KMS  
**Priority:** P4  
**Status:** open  
**Critique:** The Gibbs state of the Laplacian is not the KMS state of the Nekrashevych algebra.  
**Demand:** Compare the two states and identify the correct operator-algebraic object.  
**Evidence:** gibbs_entropy, spectral_eigenvalues  
**Satisfied when:** A comparison with the KMS/Bernoulli state for at least the Grigorchuk group.

## O3.2 Operator algebras
**Line:** C*-algebraic invariants  
**Priority:** P4  
**Status:** open  
**Critique:** The information coordinates are not C*-algebraic invariants.  
**Demand:** Identify which coordinates survive in C*(G) or the groupoid homology.  
**Evidence:** none  
**Satisfied when:** A statement of which coordinates are C*-algebraic and which are combinatorial.

## O3.3 Operator algebras
**Line:** groupoid homology  
**Priority:** P4  
**Status:** open  
**Critique:** The extension site is not connected to groupoid homology or K-theory.  
**Demand:** Map the extension data to the Miller-Steinberg homology/K-theory.  
**Evidence:** extension_level  
**Satisfied when:** A map or computation for at least one self-similar group.

## S5.1 Spectral
**Line:** spectral measure  
**Priority:** P5  
**Status:** open  
**Critique:** The heat capacity is one moment, not the full KNS measure.  
**Demand:** Compute the full spectral measure or its moments and the Kesten entropy.  
**Evidence:** spectral_eigenvalues, exact m2  
**Satisfied when:** A spectral atlas with the measure, the gap and the Kesten entropy.

## S5.2 Spectral
**Line:** Gibbs vs Kesten  
**Priority:** P5  
**Status:** open  
**Critique:** The Gibbs entropy limit is not the Kesten entropy.  
**Demand:** State the relation or separate the two invariants.  
**Evidence:** gibbs_entropy  
**Satisfied when:** A comparison theorem or a clear separation.

## S5.3 Spectral
**Line:** Fisher vs Kesten  
**Priority:** P5  
**Status:** open  
**Critique:** The Fisher metric is not the Kesten metric.  
**Demand:** Compare the two metrics or state why they are different.  
**Evidence:** submersion_path  
**Satisfied when:** A proposition separating the statistical and spectral metrics.

## C4.1 Computational
**Line:** package  
**Priority:** P6  
**Status:** open  
**Critique:** The package is scripts and tables, not a GAP package for the new functions.  
**Demand:** Implement the new functions in GAP with GAPDoc and tests.  
**Evidence:** scripts/ and results/atlas/information  
**Satisfied when:** A package release with the new functions and tests.

## C4.2 Computational
**Line:** complexity  
**Priority:** P6  
**Status:** open  
**Critique:** The complexity claims are not explicit in the level index.  
**Demand:** Give explicit bounds and document the C kernel limits.  
**Evidence:** THEORY_NOTES and README  
**Satisfied when:** A complexity table with level-index bounds and limits.

## B1.1 Branch groups
**Line:** branch and just-infinite structure  
**Priority:** P7  
**Status:** open  
**Critique:** Level-wise data does not determine branch, weakly branch, or just-infinite.  
**Demand:** Test the infinite examples for branch and just-infinite properties.  
**Evidence:** campaign_level has the examples but no structural tests  
**Satisfied when:** A structural ledger for Grigorchuk, Basilica, Hanoi, GS, FG and the fiber tower.

## B1.4 Branch groups
**Line:** fiber tower structure  
**Priority:** P7  
**Status:** open  
**Critique:** The structural properties of the fiber tower are not verified.  
**Demand:** Check branch, weakly branch, just-infinite, or state the scope.  
**Evidence:** fiber_tower_5gen class spectrum computed  
**Satisfied when:** A structural statement for the fiber tower.

## A8.1 Atlas
**Line:** A4-A7 spectra  
**Priority:** P8  
**Status:** in_progress  
**Critique:** The A4 to A7 towers have no full centralizer spectra.  
**Demand:** Compute the spectra or document the boundary.  
**Evidence:** campaign_bits partial rows  
**Satisfied when:** Spectra at level 2 or 3, or a precise infeasibility statement.

## A8.2 Atlas
**Line:** balance  
**Priority:** P8  
**Status:** in_progress  
**Critique:** The campaign is dominated by finite automata.  
**Demand:** Add more branch, free-like and level-dependent families.  
**Evidence:** campaign_level, campaign_bits  
**Satisfied when:** A stratified sample with more infinite families than automata.
