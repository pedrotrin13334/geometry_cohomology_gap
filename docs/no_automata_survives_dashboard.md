# No-automata-survive proof dashboard

Updated: 2026-12-17. This file is the single-page proof tree/status board.
**Full dependency/status ledger:** `docs/proof_ledger.md` (authoritative
for joining proved results, open gates, assembly recipes, and corrections).
Update it whenever a lemma closes or a branch goal changes. Status labels:
**[CLOSED/PROVED]**, **[CONDITIONAL]**, **[COMPUTATIONAL]**,
**[OPEN GOAL]**, **[RUNNING]**.

## Final targets

- **T (asymptotic).** Every finite-state automaton group of exponential
  word growth has exponential conjugacy growth (no finite-state
  counterexample to Guba-Sapir-type exponential class growth).
- **F8 (finite-window).** Every level quotient in the stage-1
  unsaturated, non-finite window satisfies `E_cl(B_8)>=17`.
- **Important:** F8 does NOT imply T without a scaled promotion (RC1).

## Master proof tree for T

```
T (general no automata survive)
|
+-- Route A: type-rich => exp classes; type-poor => S' (virtually free or solvable)
|   |-- [CLOSED] RA1: bounded ell_n <=> solvable
|   |-- [CLOSED] RA2=L29 / RA6: bounded-exponent Burnside collapse
|   |-- [CLOSED] RA3=Cor28.5: fixed-alphabet simple-section pool
|   |-- [CLOSED] RA7 (audit-corrected divisor-bounded) + RA8: no uniformly bounded level type count
|   |-- [CLOSED] RA9-RA12: section word-length; derived-length/type bound T_*(r,S,d); reduction; wreath class bound
|   |-- [CLOSED] RA13-13.2 wreath cycle formula, multiset collapse/injectivity; ordered support encoding FALSE
|   |-- [CLOSED] RA14/15 conditional depth-marking and multiset multiplication; RA16a-c counterexamples + bounded-activity lemma
|   |-- [CLOSED] RA23-RA28 level-localized moved-point encoding; multiset threshold correction (only t=Ω(R)); section-mass p-group spectrum; LS/pure-swap obstruction; branching localization/local-Cover trade-off
|   |-- [CLOSED] RA17/19 Cover basics/section stability; RA18 branch-cover obstruction (linear Cover fails branch groups)
|   |-- [CLOSED] RA20 delta(k) reformulation; RA21 p-group ell bound; RA21.1 Bellaterra audit (unqualified D' invalid; need D'-NF); RA22 solvable Aut(T_n) bound
|   |-- [CLOSED] RA4: S' + literature (free products, Breuillard-de Cornulier) => T
|   |-- [CONDITIONAL] RA5: (Cover)+(L1')+(D'-NF) => type-poor => solvable; branch groups need ball-local Step-1
|   +-- [OPEN GOAL] A-G1 S'-NF; A-G2 D'-NF delta(k) polynomial; A-G3 effective L1'; A-G4 ball-local Step1/branch Cover; A-G5 p-group/regular-like case
|
+-- Route B1: radius-growth lemma
|   |-- [CLOSED] RB1 transfer; RB7 geometric-radii propagation; RB8 diagonal/shell; RB3 radius-growth => diagonal
|   +-- [OPEN GOAL] B-G1 f_{W_m}(2m+2) >= p f_{W_m}(2m); B-G4 ball-local multiplicity/addressing cost
|
+-- Route B2: typical-fiber lemma T
|   |-- [CLOSED] RB2/RB9 T => exponential classes; cloud residual-loss identity L43/L59 exact
|   |-- [CLOSED] RB10 inverse-fiber identity; RB11 ball-local lifting; RB12 tower sandwich; RB13 exact criterion; RB14 residual-loss; RB15 length-graded
|   |-- [CLOSED] RB16 additive shell increment; RB17 improved Λ_i sandwich; RB18 fiber residual-loss tower; RB19 inverse-expectation/density separation; RB20 product obstructions; RB21 shell radius-growth criterion; RB22 finite-window girth obstruction
|   |-- [CLOSED] RB23 point-fiber/density transfer (N_B/prod N_i); RB24 global lift M/P2_global; RB25 finite-state moving-rate obstruction; RB26 shell split A_new+A_split; RB27 free poly-fiber density; RB28 residual-loss counterexample/P3'
|   |-- [CLOSED] RB29 composite N_glob/P3'' and class-mass bounds; RB30 shell formulas + odometer A_split=0; RB31 free-product poly-fiber + Bellaterra; RB32 W3/W4 long conjugator + point fibers; RB33 moving M bounds
|   +-- [OPEN GOAL] B-G2 inverse-expectation/density bound; B-G3 centralizer/addressing uniform control; B-G4 uniform tower L_i product
|
+-- Route D: corrected structure trichotomy (level-transitive)
|   |-- [CLOSED] D1-D6 finite-index transfer; VF/VS + exp => exp classes; VF∩VS empty; type-rich => exp classes
|   |-- [CLOSED] D7-D9/D11/D12 rigid-stab facts; Z^2 and lamplighter refute finite-rist=>VF
|   |-- [CLOSED-REFUTED] D13/D14 support-pattern injection false; bounded local variety exp(O√R)
|   |-- [DEAD] D-A finite rigid stabilizers => VF (refuted)
|   |-- [CLOSED] D-B virtually solvable + exp => exponential classes (Breuillard-de Cornulier)
|   |-- [CLOSED] D2-1..D2-12: H wr Z impossible (not residually finite); finite rist eventually trivial; H1 subadditivity and failures; H-local criterion; partial intransitive reduction
|   |-- [OPEN GOAL] D-A' finite rigid stabilizers => VF or VS (H wr Z test dead)
|   `-- [OPEN GOAL] D-C infinite rigid stabilizers + not VS => type-rich (needs H-local/H5)
|
+-- Route C: scaled diagonal promotion
    |-- [CLOSED] RC1 fixed-R F8 cannot imply T; RC2 scaled SD => T; RC3 conditional converse under small L_R
    |-- [CLOSED] RC2-1..6: uniform-in-R screens; abelian balls O(R^r); elementary-abelian uniform; nonabelian locus required
    |-- [CLOSED] RC3-1 depth lower bounds; RC3-2 commutator-ball mass; RC3-2a class-2 suffices; RC3-2b lamplighter counterexample; RC3-3 abelian derived fusion; RC3-4 collision/product synthesis; RC3-6 lamplighter SD conditional
    +-- [OPEN GOAL] RC2-MH = C-G1: geometric R_j, levels n_j, E_cl^{G_{n_j}}(B_{R_j}) >= e^{cR_j}
        |-- [OPEN] MH1' depth/access: n>=log_d R (2log_d R cycle-only) + short-word realization
        |-- [OPEN] MH2a ball-local fusion inequality log d_N(L)-log F_N(R) >= cR, F_N=d_N/c_N
        |-- [OPEN] MH2b collision/chief-layer/class-function term >= e^{cR}; MH3 RB7 promotion [CLOSED]
        `-- [NOTE] fixed R=8 F8 supplies only constants, not a rate
```

### Route closure rules (Theorem 72)
T is proved once **any one** of these is proved:
- Route A package (S' + Cover/L1'/D'), or
- Route B1 radius-growth lemma, or
- Route B2 typical-fiber T, or
- Route C scaled diagonal SD, or
- Route D structure-trichotomy package.

## Finite-window branch F8

```
F8: E_cl(B_8) >= 17 in stage-1 unsaturated non-finite window
|
+-- [CLOSED] Layer 1/2 universal & Mealy lemmas L1-71, Theorem D residual normal form
+-- [CLOSED] Quotient screens: Thm58 master, Thm62 collision layer, Thm64 solvable recursive,
|            Thm66 radical decomposition, Thm67 chief series, Cor69/70 abelian/nilpotent bounds,
|            Thm64/67, G3-D/E/G3d collapse, Cor69.2, Lemma71 central screens
+-- [CLOSED] G1 sparse-orbit partial results:
|            G1.1-3, G1d-A/B/C/D, G1e-A/B/C/D/E, G1d/singleton & low-case GAP certificates
+-- [CLOSED] G2 partial results:
|            G2-P1/P2, G2b-1/2/3, G2c-1/2, G2d-1/2/3, G2e-1..6: root-class tariff, exp(J2)|2q sharpened small-order lists, q11 extra-root 386 candidates, q9 Z/9 module/mod-3 witness and H-section split, q5 order-10 finite edge
+-- [CLOSED] G3 partial results:
|            G3-A/B/C, G3b-D/E/F/G, G3c-1/2/3 (incl D29 obstruction), G3d-1/2/3/4/5,
|            Cor69/70/71/71.1/71.2
|
+-- [OPEN GOAL] G1 residual: analytic monomial sparse family (d>=4); small-prime/composite extensions. G1-D′ is CLOSED.
+-- [OPEN GOAL] G2: class-budget theorem for general extra state roots (r<=16); exhaustive q=9/q=11 sections; exact q=11 classes; long-relator kernel elements
+-- [OPEN GOAL] G3: stage-1 unsaturated non-finite g3 threshold (constrained g3<=|P|/2, diameter>=3, girth>8);
|                conjugate-generator bound excluding self-conjugator cases (G3d-5 avoiding form; S3 caveat); decorated-orbit splitting
|            G3e-1..5: tight g3=g1; |B1(P)|<=|P|/2; ball factorization |B8|<=|B4(P)|^2; slack injection modulo M; level-m twin compression + P-independent orbit bound
|            G3f-1/A1/A2/3/4/5/7/8: delayed-kernel equivalence, non-finite & p-group corrections, rank elimination, class-2 reduction, M cap, truncated presentation; q11 pure-V finite-stabilizing tight example
+-- [CLOSURE RULE] G1-D' [CLOSED] + G2 class-budget + G3 stage-1 threshold => F8
+-- [CLOSURE RULE] F8 alone => T only after Route C scaled SD (or Route A/B) is proved
```

## Currently running parallel work (2026-12-17 loop)
- [CLOSED] G1f (G1-D′ proved + exhaustive m=11,13 clear): audited and integrated 2026-12-17.
- [CLOSED] G2d (G2d-1..3) and Route B2 (RB10-RB15): audited and integrated 2026-12-17.
- [CLOSED] G3e (G3e-1..5 + audit corrections): audited and integrated 2026-12-17.
- [CLOSED] G2e (G2e-1..6): audited and integrated 2026-12-17.
- [CLOSED] G3f (G3f-1..8 + corrections): audited and integrated 2026-12-17.
- [CLOSED] Route A3 (RA13-RA22 + corrections): audited and integrated 2026-12-17.
- [CLOSED] Route A4 (A4-1..11 + scope correction): audited and integrated 2026-12-17.
- [CLOSED] Route A5 (RA23-RA28 + RA15 correction): audited and integrated 2026-12-17.
- [CLOSED] Route A6 (RA29-RA35): audited and integrated 2026-12-17.
- [CLOSED] Route B4 (RB23-RB28): audited and integrated 2026-12-17.
- [RUNNING] Route C4: fusion defect F_N(R), metric access, nonabelian exponential terms.
- [CLOSED] Route B3 (RB16-RB22): audited and integrated 2026-12-17.
- [CLOSED] Route C3 (RC3-1..6): audited and integrated 2026-12-17.
- [CLOSED] Route D (D1-D14 + corrected trichotomy S''): audited and integrated 2026-12-17.
- [CLOSED] Route D2 (D2-1..D2-12): audited and integrated 2026-12-17.
- [CLOSED] Route A2 (RA9-RA12) and Route C2 (RC2-1..6): audited and integrated 2026-12-17.
(Update statuses to CLOSED/OPEN when each reports and is audited.)
- **Concurrency cap (desktop responsiveness):** active forks limited to 4 heavy agents and instructed to keep CPU light. Suspended 2026-12-17: A7, A8 (resumable). A6, B5, D2 completed; G3g, G2f, G1g resumed when load allowed; active now: C4, G3g, G2f, G1g.

## Latest closed milestones
- Lemmas 1-71 + Theorems A-D, 58, 62, 64, 66, 67, 72; Cor 69/69.2/70/71.1/71.2.
- G1: G1-D′ fully closed by G1f-C for all odd primes m>=17 and all
  proper T; m=11,13 exhaustive census with all 503 low cases cleared by
  GAP abelianization certificates; cyclic/affine rank-one sparse templates
  proved for large primes.
- G2: kappa homomorphism both-state sets; q=11 two-state relation-module
  generation certificate; derived-invisible H^q examples die by class
  screens; G2d adds arbitrary-state odd-kernel rank cap, q11 tight
  rigidity, and exhaustive q=5 H-section theorem (exact E=29 for 112 derived).
- G3: elementary-abelian/nilpotent/abelian quotient bounds (Cor69/70),
  tight-budget collapse/delay tariffs, D29 obstruction characterization;
  G3e tight state count/symmetric-ball/ball factorization/slack injection/
  twin compression; D_m boundary sharpness; G3 still open O1..O8.
- Routes: RA1-RA28 (A2/A3/A5 add RA9-28), RB1-RB28 (B2/B3/B4 add RB10-28), RC1-RC3 + RC2-1..6 + RC3-1..6 + RC3-2', Route D D1-D14, Thm72.

## How to use this board
1. Pick an OPEN GOAL branch (or a RUNNING result when it lands).
2. Audit any new lemma immediately; mark it [CLOSED/PROVED] only if proof
   is complete (or [CONDITIONAL] with hypotheses listed).
3. Move the closed item into the appropriate branch above and update
   "Latest closed milestones"; if a branch closes, check whether a
   CLOSURE RULE triggers F8 or T.
4. Keep `docs/analytic_proof_worklog.md`, `docs/lemma_audit_2026-12-16.md`,
   and `docs/proof_programme_status.md` in sync with this board.

