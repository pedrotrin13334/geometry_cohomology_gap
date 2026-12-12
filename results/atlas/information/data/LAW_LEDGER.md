# Ledger of provable laws and atlas directions for Guba-Sapir

Two paths are tracked.

* **Counterexample path.** A finitely presented group with
  exponential word growth, positive gap-margin, and a
  distortion or support label that makes the class-growth rate
  vanish. The branch region is the target. Finite
  presentability is the barrier.
* **Proof path.** A theorem that finite presentability and
  exponential word growth force either a non-positive
  gap-margin or polynomial distortion, so the class count
  converts to exponential conjugacy growth. The contracting
  route uses Nekrashevych's question. The non-contracting route
  uses the torsion obstruction.

## Where we are

| laws | count |
|---|---|
| settled | 4 |
| conditional | 4 |
| empirical | 5 |
| partial | 4 |
| open | 3 |
| total | 20 |

| directions | count |
|---|---|
| done | 1 |
| strong | 2 |
| partial | 10 |
| open | 0 |
| total | 13 |

The critical path is unchanged in form.

* **Counterexample.** L6, finite presentability of branch
  groups. The 648 sibling is finitely generated, branch at
  levels 3 and 4, and not known finitely presented.
* **Proof.** L2, uniform distortion, and L5, the support
  label. L1 converts once these hold.
* **Measurement.** D4 is now measured on the finite feasible
  sample (C113). The remaining measurement gap is the
  infinite distortion and the general kernel counts.

C112 moved L10, L3, L15 and D3/D7. C113 moved D4 from open
to partial. C115 to C119 opened the representation and
spectral bridges, found the iota gauge orbit, and added the
exact composition defect. None of them moved L2, L5, or L6.

## Laws

| id | law | status | progress | priority |
|---|---|---|---|---|
| L1 | Class-growth conversion | theorem under distinctness and uniform distortion | conditional | P0 |
| L2 | Uniform distortion bound | known for torsion-free Baumslag and torsion lamplighters, open for general self-similar towers | open | P0 |
| L3 | Gap exponent and q <= g | conditional, q<=g on 8/8 named levels, 95.8% of 428 connected sweep actions, and the full-tree levels 2 to 6 | conditional | P0 |
| L4 | Expander safe-side lemma | conditional on L1 and the mixing-time hypothesis | conditional | P1 |
| L5 | Support-label theorem | proved in special cases (two-class order invariant, field orbit), open in general | partial | P1 |
| L6 | Finite presentability of branch groups | open | open | P0 |
| L7 | Torsion obstruction | known (Cleary, Kochloukova-Sidki, Dantas-Sidki, Bartholdi-Sunic) | settled | P1 |
| L8 | Class-information sandwich | theorem, upper bound checked 156/156, lower bound unchecked | conditional | P1 |
| L9 | Maximal-merging feasibility | theorem, 42% of levels and 27% of families | settled | P2 |
| L10 | Wreath-product class number | theorem via Clifford theory, GAP 7/7, S3 recursion validated, full-tower alpha limit 0.286963 | settled | P2 |
| L11 | Two-step iterated feasibility | derivable | open | P2 |
| L12 | Source-channel criterion | theorem | settled | P2 |
| L13 | L3 order law | empirical, validated on the clean test | empirical | P3 |
| L14 | Level-slope sign law | empirical, validated on the clean test | empirical | P3 |
| L15 | q-distortion margin | conditional/empirical, branch positive, q pass complete | empirical | P1 |
| L16 | Representation growth bridge | empirical, degree distributions computed on 24 levels | empirical | P1 |
| L17 | KNS spectral bridge | empirical, full spectra on 36 levels, 30 connected | empirical | P1 |
| L18 | Composition defect curvature | empirical/structural, exact class defect on levels 1 to 5 | partial | P1 |
| L19 | Outer iota invariance | empirical, 90 variants on two level-2 groups | partial | P0 |
| L20 | Class-fusion entropy bridge | partial, exact class numbers k(G_1)=3, k(G_2)=17, k(G_3)=702 and the level-3 fusion matrix | partial | P0 |

## Law-by-law evidence

* **L1 (conditional).** C103: sandwich 0 violations on 165 pairs. C69/C70: conversion used for explicit families. C113: class entry distances measured on 30 connected levels, entry*gap median 0.809. C121: the finite kernel rank density is 0.17 to 0.33 at level 2, 0.004 to 0.008 at level 3, and 1.9e-9 at level 4, so the extension-level merging cost decays. Missing: distinctness (L5) and uniform distortion (L2).
* **L2 (open).** C113: exact level diameters on 30 connected levels. On the deepest measured level of Grigorchuk, Basilica, FG3 and GS3 the diameter exponent is below g (1.15 vs 1.57, 1.00 vs 1.20, 0.91 vs 1.14, 0.75 vs 0.80), so the finite lower bound does not track N^g. Hanoi3 at level 2 is the exception (1.05 vs 0.66). The infinite distortion remains open. L7 points to torsion-free coefficients. C121 gives the merging side (kernel rank density) but the distortion L(n) remains open.
* **L3 (conditional).** C109: 800 samples, 428 connected, q<=g 95.8%, delta_g>0 80.4%. C112: full-tree levels 2 to 6 satisfy q<=g. C111: channel levels 3 and 4 satisfy q<=g. C113: D*gap ranges 0.061 to 2.556 over 30 connected levels, median 0.927, at least 0.1 on 29 of 30. The lower-bound side of the mixing-time hypothesis passes on the sample, and the margins of the four families with a level trend shrink with level.
* **L4 (conditional).** C109 finds only about 18 connected q>g actions among 428, too few to test delta_g<=0. The safe-side implication is unverified.
* **L5 (partial).** Special cases: two-class order invariant, field orbit. C110/C111: the channel class has iota=1 or 0.903. No general support label is proved.
* **L6 (open).** C111: Hanoi3 has an L-presentation, the 648 sibling is a finitely generated index-2 subgroup with finite presentability open, the dense group is finitely generated with finite presentability open. C112 does not change this. C114: the sibling is a constant two-state automaton with root group S3, full activity, level-2 group 648/17 with abelianization C2 and a recorded seven-relator seed. The FR contracting test does not terminate for the sibling in 60s, unlike Grigorchuk and Hanoi3. The naive section endomorphism collapses to C2, so a cocycle endomorphism is required. Finite presentability remains open.
* **L7 (settled).** Known literature result. No new atlas work needed.
* **L8 (conditional).** Upper bound checked 156/156. C112 gives exact kernel class counts for the full tower. C119: the atlas iota is the normalized action image and is gauge-dependent, while the outer iota is invariant at 0.25 and 0.2768. C122: the dense level-3 extension has N=S3^9, alpha(N)=0.6131 and iota_max=0.3077, so the lower bound is 0.3055, below alpha(G_3)=0.3364. This is the first exact level-3 check of the sandwich. The sibling exact kernel class number is 3375, so alpha(N)=0.5783 and iota_max=0.3155, giving a floor of 0.2628. Its actual alpha(G_3) is unknown, so this is a prediction; the dense case is verified. C123: the level-4 kernels are subgroups of S3^27 with index 2 and 512, ranks 26 and 18. The class-number bounds give floors [0.0498,0.3084] for the dense group, positive from the rank, and [-0.0314,0.5245] for the sibling, vacuous without the exact class count. C124: the dense level-4 kernel is index 2 in S3^27. The index-2 class-number formula, validated on S3^3, gives k(N4) in [3.813e12,7.626e12] and a sandwich floor in [0.2793,0.2939]. The dense level-4 floor improves from 0.0498 to at least 0.2793. C125: the index-2^m kernel class number has the matroid formula k(N)=sum_T 2^(|T|+m-2r(T)). The general-position matroid minimizes k(N), so the sibling m=9 kernel has at least 1.49e10 classes, alpha(N4)>=0.5559 and a level-4 sandwich floor of at least 0.2284. The exact sibling matroid is still unidentified, and the upper floor scale is 0.3600.
* **L9 (settled).** 42% of levels and 27% of families. C110/C111 placed the channel class outside the region with iota=1 or 0.903. C119: that iota is the normalized action image and is gauge-dependent. With the invariant outer iota 0.25 and 0.2768, alpha+2iota is 0.931 and 0.991, inside the maximal-merging region.
* **L10 (settled).** Clifford theory, GAP 7/7. C112: S3 recursion validated on C_k wr S3 for k=1,2,3,4,6, direct GAP check 2530 at level 3, full-tower alpha limit 0.286963.
* **L11 (open).** No two-step feasibility derivation. C107 generalized wreath products and C110/C111/C112 populate towers but do not derive the region.
* **L12 (settled).** Theorem. Field-orbit obstruction. No new work needed.
* **L13 (empirical).** C103: order LOO MAE 1.807 bits, median 0.458, automata 0.417, Grigorchuk 0.372, branch 2.765, towers 15.6. Parsimony keeps three parameters.
* **L14 (empirical).** C103: slope MAE 0.045 against persistence 0.072, sign 95.6%. C112: the full-tree alpha decreases monotonically to 0.286963.
* **L15 (empirical).** C104: 21/88 families and 73/269 levels positive. C109: q pass. C110/C111: channel class positive. C112: exact level-2 delta_g=1.1425 and q-alpha is not a law. C113: D*gap positive on all 30 connected levels, channel rows 1.02 to 2.56. C119: with the outer iota the level-2 q-margins are 0.2045 and 0.2666, positive but smaller than the gauge-inflated 0.8578 and 0.9898.
* **L16 (empirical).** C115: 24 levels, sum-of-squares check 24/24. Grigorchuk level 4 is 1^8 2^10 4^13 8^20 16^10, matching Bartholdi coefficients 8 and 10 for degrees 1 and 2. Hanoi3 and the sibling have different distributions at order 648. Six 1296 groups share one distribution while q ranges from 0.24 to 0.39, so the distribution is gauge-invariant and q is not.
* **L17 (empirical).** C116 and C118: 58 levels, 52 connected, full eigenvalue spectra, free energy and heat capacity on a beta grid, spectral dimension peak 0.557 to 3.139. Six 1296 groups with the same representation distribution have q 0.243 to 0.389 and d_s peak 1.207 to 1.690, so the finite-level spectrum is gauge-dependent. The channel levels 3 and 4 validate the channel follow-up exactly. The KNS limit and the spectral type remain open. C129: across Hanoi3, the sibling and the dense group, the sibling is extreme on q, gap and g at levels 2, 3 and 4 but middle on alpha3 and fusion share, so the spectral and mixing axes carry the candidate signal.
* **L18 (partial).** C117: full ternary tower levels 1 to 6. The exact class defect ranges 0.1247 to 0.1899. The defect second difference is 0.0058 to 0.0132. The alpha curvature is 0.0072 to 0.0870. The spectral curvature is 0.0053 to 0.0070. The atlas principal curvatures are 0.034, 0.234 and 0.783. The tower curvature is the same order as the smallest atlas curvature, consistent with a real composition effect but not an identity.
* **L19 (partial).** C119: the action iota ranges 0.4434 to 0.9033 (auto_002498) and 0.7859 to 1.0 (auto_011953), while the outer iota is invariant at 0.25 and 0.2768. The base generating set reproduces the atlas. With the outer iota alpha+2iota is 0.931 and 0.991, inside the maximal-merging region, and the level-2 q-margins are 0.2045 and 0.2666. C120: the naive fixed-set cost bound equals the number of generators (2 for the 648 groups, 3 to 5 for the 1296 groups) and is not the atlas iota, so the cost replacement needs the rank gradient.
* **L20 (partial).** C127: k(G_1)=3, k(G_2)=17, k(G_3)=702, alpha 0.6131, 0.4376, 0.3194. Weighted class entropies 1.459, 3.446, 6.872 bits, added 1.987 and 3.426 bits, normalized rates 0.294 and 0.169. The level-3 fusion fibers run from 3 to 196, with one parent taking 196 of 702 classes. The tower is coherent rather than product-like. C128: Hanoi3, the sibling and the dense group have added entropy 3.408, 3.426 and 4.309 bits and effective shares 0.269, 0.167 and 0.116. The statistics do not single out the sibling and do not give a clean q correlation. The portrait count and concentration bound remain open.

## Atlas directions

| id | direction | law tested | progress | priority |
|---|---|---|---|---|
| D1 | Populate the q = g boundary | L3 | partial | P0 |
| D2 | Populate the q > g safe side | L4 | partial | P1 |
| D3 | Populate the q <= g branch side | L3, L10, L15 | strong | P0 |
| D4 | Measure distortion and mixing directly | L1, L2, L3 | partial | P0 |
| D5 | Compute kernel class counts | L8, L12 | partial | P1 |
| D6 | Populate torsion-free self-similar groups | L2, L6, L7 | partial | P0 |
| D7 | Populate the iterated extension and tower region | L9, L11 | strong | P2 |
| D8 | Run the q pass on the Monte Carlo sweep | L3, L4, L15 | done | P0 |
| D9 | Populate the representation degree bridge | L16 | partial | P0 |
| D10 | Populate the KNS spectral limit | L17 | partial | P0 |
| D11 | Composition defect on extension families | L18 | partial | P0 |
| D12 | Iota gauge orbit and cost replacement | L19 | partial | P0 |
| D13 | Class-fusion coherence | L20 | partial | P0 |

## Direction evidence

* **D1 (partial).** C109 populates q, g and q<=g on 800 samples, but the q=g boundary itself is sparse. Most connected actions sit on the q<=g side.
* **D2 (partial).** C109 has about 18 connected q>g actions. The safe-side implication delta_g<=0 is not tested.
* **D3 (strong).** C109: 95.8% of connected actions q<=g. C111: channel levels 3 and 4. C112: full-tree levels 2 to 6 and maximal rigid stabilizers at levels 3 and 4.
* **D4 (partial).** C113: exact BFS diameters and class entry distances on 36 levels, 30 connected. D*gap ranges 0.061 to 2.556, median 0.927, at least 0.1 on 29 of 30. The finite lower bound weakens with level and the infinite distortion is not measured.
* **D5 (partial).** C112 gives exact kernel class counts for the full tower. The general 156 extension rows and the 648 sibling kernel classes remain open.
* **D6 (partial).** The sweep includes pro-p and named torsion groups. Torsion-free self-similar Baumslag, lamplighter, Kochloukova-Sidki and S-arithmetic are not populated.
* **D7 (strong).** C107 generalized wreath products, C110/C111 channel towers, C112 full tower. L11 is still not derived.
* **D8 (done).** C109: 800 samples, 428 connected, q<=g 95.8%, delta_g>0 80.4%. Report Q_PASS.md.
* **D9 (partial).** C115 computes 24 levels. The low-degree Grigorchuk coefficients 8 and 10 match at level 4. The higher coefficients do not. The next step is higher levels and the first appearance of each coefficient.
* **D10 (partial).** C116 computes 36 levels, 30 connected. The six 1296 groups have the same representation distribution and different spectra. The KNS limit and the spectral type are not yet computed.
* **D11 (partial).** C117 measures the exact class defect and the spectral curvature on the full tower. The tower is one dimensional. The next step is a two-parameter family of extensions where the shape operator can be computed from the defect directly.
* **D12 (partial).** C119 varies 90 generating set and lift choices on two level-2 groups. The action iota varies from 0.443 to 0.903 and from 0.786 to 1.0. The outer iota is invariant at 0.25 and 0.2768. The cost and L2-Betti computations are the next step. C120: the fixed-set cost bound is the number of generators and does not match the atlas iota. The rank gradient is the next computation.
* **D13 (partial).** C127 computes k(G_1)=3, k(G_2)=17, k(G_3)=702 and the level-3 fusion. The fibers run from 3 to 196 and one parent takes 196 of 702 classes. The added entropy is 1.987 bits at level 2 and 3.426 at level 3, with normalized rates 0.294 and 0.169. C128 compares Hanoi3, the sibling and the dense group: added entropy 3.408, 3.426, 4.309 bits, max/mean fiber 2.95, 4.75, 4.30, effective shares 0.269, 0.167, 0.116. The fusion does not separate the sibling, so the distortion and the coherence cocycle are the next targets. The level-4 class number, the max-fiber bound and the coherence cocycle are open.

## The decision tree

1. Measure q, gap, g, alpha, iota on the branch and self-similar
   levels. The q pass does this for the named groups and the
   Monte Carlo sample.
2. If the branch region stays on `q <= g` with positive
   gap-margin as the level grows, the counterexample path
   requires a finitely presented branch group. That is L6,
   Kourovka 15.13, open.
3. If the branch region crosses to `q > g`, the safe-side lemma
   L4 applies and the class-growth bound survives. The proof
   path then needs polynomial distortion, L2.
4. If the distortion of the level classes is polynomial and
   the level classes are distinct, L1 converts the exponential
   class count into exponential conjugacy growth. That proves
   Guba-Sapir for the family.
5. D4 is measured on the finite feasible sample (C113). The
   remaining measurements are the infinite distortion and D5,
   the general kernel class counts. The missing theorems are
   L2, L5 and L6.

## What C107 to C129 changed

* C107, canonical section: generalized wreath products and the
  joint metric. It populates D7 but does not derive L11.
* C109, q pass: 800 samples, 428 connected, q<=g 95.8% and
  delta_g>0 80.4%. It closes D8 and strengthens L3, L15 and D3.
* C110 and C111, channel class: the 648 sibling, Hanoi3 and
  the dense group. The channel class is outside the
  maximal-merging region (L9) and has a positive margin.
* C112, full-tree resolver: exact class-number recursion, alpha
  limit 0.286963, direct GAP check 2530 at level 3, and
  maximal rigid stabilizers at levels 3 and 4. It expands L10
  and D3, and gives exact kernel counts for the full tower
  (D5), but it does not touch L2, L5, L6 or D4.
* C113, direct distortion and mixing: 36 levels, 30 connected,
  exact BFS diameters, D*gap median 0.927 and at least 0.1 on
  29 of 30. It moves D4 from open to partial and strengthens
  L3 and L15. The margins of the four families with a level
  trend shrink with level, so L2 remains open.
* C114, finite-presentation probe: the 648 sibling is a
  constant two-state automaton with root group S3 and full
  activity. The level-2 group is 648/17 with a recorded
  seven-relator seed. The FR contracting test does not
  terminate for the sibling, unlike Grigorchuk and Hanoi3.
  The naive section endomorphism collapses to C2, so a
  cocycle endomorphism is required. Finite presentability
  remains open.
* C115, representation degree bridge: 24 levels computed, all
  sum-of-squares checks pass. Grigorchuk level 4 is
  1^8 2^10 4^13 8^20 16^10, matching Bartholdi's first two
  zeta coefficients. Hanoi3 and the sibling differ at order
  648 by their degree-4 representations. Six 1296 groups
  share one distribution while q ranges from 0.24 to 0.39.
  The degree distribution is gauge-invariant and q is not.
* C116, full spectral measures: 36 levels, 30 connected,
  complete eigenvalue spectra, free energy, heat capacity and
  spectral dimension. The heat capacity peak is 0.017 to
  0.254 per vertex. The six 1296 groups with the same
  representation distribution have q 0.243 to 0.389 and d_s
  peak 1.207 to 1.690, so the finite-level spectrum is
  gauge-dependent. The KNS limit and the spectral type remain
  open.
* C117, composition defect: the full tower gives an exact
  class defect from 0.1247 to 0.1899. The defect second
  difference is 0.0058 to 0.0132, the alpha curvature 0.0072
  to 0.0870, and the spectral curvature 0.0053 to 0.0070. The
  atlas principal curvatures are 0.034, 0.234 and 0.783. The
  tower curvature is the same order as the smallest atlas
  curvature, consistent with a composition effect but not an
  identity.
* C118, extended spectra: 58 levels, 52 connected. The channel
  class now has full spectra at levels 2, 3 and 4, and the
  q and gap values validate the channel follow-up exactly.
* C119, iota gauge test: the atlas iota (normalized action
  image) varies from 0.443 to 0.903 for auto_002498 and from
  0.786 to 1.0 for the sibling. The outer iota is invariant at
  0.25 and 0.2768. With the outer iota alpha+2iota is 0.931
  and 0.991, inside the maximal-merging region, and the
  level-2 q-margins are 0.2045 and 0.2666.
* C120, cost bound: the channel generators have measure-zero
  fixed sets, so the natural cost bound is the number of
  generators, 2 for the 648 groups and 3 to 5 for the 1296
  groups. The 648 match with iota 1.0 is a coincidence. The
  naive fixed-set bound is not the atlas iota. The cost
  replacement needs the rank gradient or a minimal generating
  set of the infinite group.
* C121, finite kernel ranks: the kernels are products of S3
  with abelianization C2^d. The rank is 2 to 3 at level 2, 6
  to 9 at level 3, and 26 at dense level 4. The density
  (d-1)/|G_{n-1}| falls from 0.17-0.33 to 0.004-0.008 to
  1.9e-9. This is the algebraic merging side of the
  orbit-counting lemma. The true rank gradient of the
  infinite level stabilizers remains open.
* C122, sandwich lower bound: the dense level-3 kernel is
  S3^9, so k(N)=19683 and alpha(N)=0.6131. With iota_max
  0.3077 the lower bound is 0.3055, below alpha(G_3)=0.3364.
  This is the first exact level-3 check of L8. The sibling
  exact kernel class number is 3375, alpha(N)=0.5783 and
  floor 0.2628 positive; its alpha(G_3) is unknown, so this
  is a prediction.
* C123, level-4 bounds: NrConjugacyClasses timed out at 300s.
  The kernels are subgroups of S3^27 of index 2 and 512, with
  ranks 26 and 18. The class-number bounds give sandwich
  floors [0.0498,0.3084] for the dense group and
  [-0.0314,0.5245] for the sibling. The dense floor is
  positive from the rank; the sibling needs the exact class
  count.
* C124, index-2 class formula: for an index-2 subgroup of
  S3^n with sign support k, k(H)=(3^k+3)3^{n-k}/2. GAP
  checks on S3^3 give 27, 18, 15 for k=1,2,3. The dense
  level-4 kernel is index 2 in S3^27, so k(N4) is in
  [3.813e12,7.626e12], alpha in [0.6075,0.6221], and the
  sandwich floor in [0.2793,0.2939]. The dense level-4
  floor improves from 0.0498 to at least 0.2793. The
  sibling index-512 kernel remains open.
* C125, matroid class formula: for an index-2^m kernel of
  S3^27, k(N)=sum_T 2^(|T|+m-2r(T)), where r(T) is the rank
  of the sign vectors. For m=1 this recovers C124. For the
  sibling m=9 the general-position matroid minimizes k(N),
  so k(N4)>=1.49e10, alpha(N4)>=0.5559, and the level-4
  sandwich floor is at least 0.2284. The concentrated
  matroid gives the upper scale 3.813e12 and 0.3600 but is
  not a proven upper bound. Both level-4 floors are now
  positive without the exact class numbers.
* C127, class-fusion entropy: exact class numbers k(G_1)=3,
  k(G_2)=17, k(G_3)=702, alpha 0.6131, 0.4376, 0.3194. The
  level-3 fusion has fibers 3 to 196, with one parent taking
  196 of 702 classes. Added entropy 1.987 and 3.426 bits,
  normalized rates 0.294 and 0.169. The tower is coherent
  rather than product-like. This is the first measured term
  of the infinite class-fusion bridge, not a proof of
  subexponential conjugacy growth.
* C128, fusion family: Hanoi3, the sibling and the dense
  group have exact class numbers 14/427, 17/702 and 22/2530.
  Added entropy 3.408, 3.426 and 4.309 bits. Max/mean fiber
  2.95, 4.75 and 4.30. Effective shares 0.269, 0.167 and
  0.116. The fusion does not single out the sibling and does
  not give a clean q law. The bridge needs the distortion
  and the coherence cocycle, not the fusion counts alone.
* C129, axis separation: the sibling is extreme on q, gap
  and g at levels 2, 3 and 4, with q3 0.3747, gap3 0.0256
  and g3 1.112. It is in the middle on alpha3 0.3194 and
  fusion share 0.167. The class axes are shared family
  properties. The spectral and mixing axes carry the
  candidate signal, so the infinite bridge must be built
  on the distortion and mixing side.

## Immediate priorities

* L20 and D13: the class-fusion bridge. Compute the level-4
  fusion or a max-fiber bound, then the section-coherence
  cocycle that would let the finite merging schemes pass to
  the infinite group.
* L6: build the cocycle endomorphism for the 648 sibling from
  the level-2 seed, or find an obstruction. This is the
  counterexample barrier.
* L2 and L5: the proof path. L2 needs an infinite distortion
  theorem, since the finite diameter exponent is below g on
  the named families. L5 needs a general support label.
* D4 follow-up: push the BFS to larger levels and to the
  torsion-free families. The finite lower bound weakens with
  level, so the infinite distortion is the remaining question.
* D5: identify the exact sibling matroid for the level-4
  kernel class number, and the infinite rank gradient.
* D6: populate torsion-free self-similar groups. This is the
  known exponential distortion mechanism.
* L11: derive the two-step tower feasibility. This is cheap
  and extends the template.
* L16 and D9: extend the representation degree distributions
  to higher levels and locate the first appearance of each
  Bartholdi coefficient. This is the structural alpha bridge.
* L17 and D10: compute the KNS limit and the spectral type, and
  compare the spectral dimension with the boundary Dirichlet
  form. This is the structural q bridge.
* L18 and D11: build a two-parameter family of extensions and
  compute the shape operator from the composition defect. This
  is the structural curvature test.
* L19 and D12: replace the action-image iota by the outer iota
  or the cost defect, and recompute the q-margin and the
  maximal-merging feasibility on the whole atlas.

## Caveats

* The progress column is a reading of the literature and the
  atlas, not a formal proof assistant check.
* The q-margin is conditional on L3. The strong q-bridge is
  false for expanders, and q is not a proxy for alpha.
* The branch candidate is not a counterexample. It is the
  region where the standard bound stops and finite
  presentability is open.

The tables are `law_ledger` and `atlas_directions`.
