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
**Status:** satisfied  
**Critique:** The Gibbs state of the Laplacian is not the KMS state of the Nekrashevych algebra.  
**Demand:** Compare the two states and identify the correct operator-algebraic object.  
**Evidence:** kms_comparison: diagonal Gibbs deviation from Bernoulli falls from 0.0246 to 0.000258 bits over levels 2-10; unique KMS state (LRRW) identified with Bernoulli (Yoshida); OPERATOR_BRIDGE.md  
**Satisfied when:** A comparison with the KMS/Bernoulli state for at least the Grigorchuk group.

## O3.2 Operator algebras
**Line:** C*-algebraic invariants  
**Priority:** P4  
**Status:** satisfied  
**Critique:** The information coordinates are not C*-algebraic invariants.  
**Demand:** Identify which coordinates survive in C*(G) or the groupoid homology.  
**Evidence:** operator_invariants: cloud C*-algebraic at finite level; C4 and V4 have the same C*-algebra and different extension class; Gibbs is action-theoretic  
**Satisfied when:** A statement of which coordinates are C*-algebraic and which are combinatorial.

## O3.3 Operator algebras
**Line:** groupoid homology  
**Priority:** P4  
**Status:** satisfied  
**Critique:** The extension site is not connected to groupoid homology or K-theory.  
**Demand:** Map the extension data to the Miller-Steinberg homology/K-theory.  
**Evidence:** groupoid_homology and level_kernel_dictionary: Miller-Steinberg Grigorchuk H_n and K0=K1=Z; K_n = intersection of the domains G_v; level transitivity to n=6; C4/V4 show K-theory invisibility  
**Satisfied when:** A map or computation for at least one self-similar group.

## S5.1 Spectral
**Line:** spectral measure  
**Priority:** P5  
**Status:** satisfied  
**Critique:** The heat capacity is one moment, not the full KNS measure.  
**Demand:** Compute the full spectral measure or its moments and the Kesten entropy.  
**Evidence:** spectral_atlas: 133 level measures, 17 families, moments, Kesten gap and binned spectral entropy; Aleshin gap 0.251 against decay for amenable families  
**Satisfied when:** A spectral atlas with the measure, the gap and the Kesten entropy.

## S5.2 Spectral
**Line:** Gibbs vs Kesten  
**Priority:** P5  
**Status:** satisfied  
**Critique:** The Gibbs entropy limit is not the Kesten entropy.  
**Demand:** State the relation or separate the two invariants.  
**Evidence:** spectral_comparison: Gibbs 0.003-0.057 bits against spectral 3.1-5.3 bits; two-point functional separation in SPECTRAL_BRIDGE.md  
**Satisfied when:** A comparison theorem or a clear separation.

## S5.3 Spectral
**Line:** Fisher vs Kesten  
**Priority:** P5  
**Status:** satisfied  
**Critique:** The Fisher metric is not the Kesten metric.  
**Demand:** Compare the two metrics or state why they are different.  
**Evidence:** fisher_spectral_pairs: equal heat capacity with different Kubo-Mori curvature (0.567 against 0.973 at q=0.25); eigenbasis versus eigenvalue separation  
**Satisfied when:** A proposition separating the statistical and spectral metrics.

## C4.1 Computational
**Line:** package  
**Priority:** P6  
**Status:** satisfied  
**Critique:** The package is scripts and tables, not a GAP package for the new functions.  
**Demand:** Implement the new functions in GAP with GAPDoc and tests.  
**Evidence:** PackageInfo 0.2.0, GAPDoc for the histogram and entropy, test_core histogram checks, testall passes (data/package_test.log)  
**Satisfied when:** A package release with the new functions and tests.

## C4.2 Computational
**Line:** complexity  
**Priority:** P6  
**Status:** satisfied  
**Critique:** The complexity claims are not explicit in the level index.  
**Demand:** Give explicit bounds and document the C kernel limits.  
**Evidence:** complexity_bounds and COMPLEXITY.md: explicit time and memory bounds, |E|<=4096, L<=100000000, N<=1024, |G|<=200000  
**Satisfied when:** A complexity table with level-index bounds and limits.

## B1.1 Branch groups
**Line:** branch and just-infinite structure  
**Priority:** P7  
**Status:** satisfied  
**Critique:** Level-wise data does not determine branch, weakly branch, or just-infinite.  
**Demand:** Test the infinite examples for branch and just-infinite properties.  
**Evidence:** structural_ledger: literature status for Grigorchuk, Basilica, Hanoi, GS3 and FG, with finite-level transitivity checks to levels 6, 4 and 3  
**Satisfied when:** A structural ledger for Grigorchuk, Basilica, Hanoi, GS, FG and the fiber tower.

## B1.4 Branch groups
**Line:** fiber tower structure  
**Priority:** P7  
**Status:** satisfied  
**Critique:** The structural properties of the fiber tower are not verified.  
**Demand:** Check branch, weakly branch, just-infinite, or state the scope.  
**Evidence:** structural_ledger fiber_tower_5gen row: finite 400-point quotient, 4 orbits of size 100, kernel 3600, outer action C2; infinite branch and just-infinite status open, scope stated  
**Satisfied when:** A structural statement for the fiber tower.

## A8.1 Atlas
**Line:** A4-A7 spectra  
**Priority:** P8  
**Status:** satisfied  
**Critique:** The A4 to A7 towers have no full centralizer spectra.  
**Demand:** Compute the spectra or document the boundary.  
**Evidence:** a_tower_spectrum: level-2 spectra for A4 (78 classes), A5 (337), A6 (2744); complete bits rows for all three; A7 level-2 boundary documented  
**Satisfied when:** Spectra at level 2 or 3, or a precise infeasibility statement.

## A8.2 Atlas
**Line:** balance  
**Priority:** P8  
**Status:** satisfied  
**Critique:** The campaign is dominated by finite automata.  
**Demand:** Add more branch, free-like and level-dependent families.  
**Evidence:** stratified_sample: 24 complete non-automaton families against 13 automata at max-index quantiles; alpha-iota correlation falls from -0.284 to 0.044  
**Satisfied when:** A stratified sample with more infinite families than automata.
