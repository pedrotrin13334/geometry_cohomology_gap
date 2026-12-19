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
  **Status: universal F8 REFUTED (G1p, 2026-12-17); repaired F8-H8
  (add: π injective on B_4 / no root-kernel word length ≤8) proposed
  by G1q, excludes all 8 D3 counterexamples and |P|≤11; proof under
  F8-H8 remains GOAL.**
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
|   |-- [CLOSED] A7-RA29..32 depth-marker obstruction; no A=1 localization (A≥2); p-group partition cap/window Ω(√log R); LTS/LTS-mult/WS exact conjectures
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
|   |-- [CLOSED] RB34 free/free-product shell theorem under FC; RB35 actual W3/W4 FC failure at R1 + massive merge; RB36 M≤N_glob F_max and exponential max fibers obstruction
|   |-- [CLOSED] RB37 M1/M2/M3 shell mechanisms; RB38 ball-size sandwich for N_glob; RB39 centralizer-orbit max-fiber obstruction; RB40 moving-M lower anchor
|   +-- [OPEN GOAL] B-G2 inverse-expectation/density bound; B-G3 centralizer/addressing uniform control; B-G4 uniform tower L_i product
|
+-- Route D: corrected structure trichotomy (level-transitive)
|   |-- [CLOSED] D1-D6 finite-index transfer; VF/VS + exp => exp classes; VF∩VS empty; type-rich => exp classes
|   |-- [CLOSED] D7-D9/D11/D12 rigid-stab facts; Z^2 and lamplighter refute finite-rist=>VF
|   |-- [CLOSED-REFUTED] D13/D14 support-pattern injection false; bounded local variety exp(O√R)
|   |-- [DEAD] D-A finite rigid stabilizers => VF (refuted)
|   |-- [CLOSED] D-B virtually solvable + exp => exponential classes (Breuillard-de Cornulier)
|   |-- [CLOSED] D2-1..D2-12: H wr Z impossible (not residually finite); finite rist eventually trivial; H1 subadditivity and failures; H-local criterion; partial intransitive reduction
|   |-- [CLOSED] D3-1..D3-9: general nonabelian wreath obstruction; diagonal subdirect normal form; tame D-A'; depth1 regular-branch localization; multiset wall type-poor exp(o(R)); section-closure partial
|   |-- [CLOSED] D4-1..D4-7: section/cycle-product budget KR; multiset wall for cycle products; binary Goursat rigidity; fake finite kernels; pro-2 section quotient obstruction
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
|            G2-P1/P2, G2b-1/2/3, G2c-1/2, G2d-1/2/3, G2e-1..6, G2f, G2g: root-class tariff, exp(J2)|2q, q11 386 roots /72 2-kernel, q9 binary family CLOSED universally (pair-sum + size-9 scan + 800 pair cert), q5 acyclic finite-tower theorem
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
|            G3g-1..10: section-descent/girth monotone/new-short-depth bounds, tight inflation depth, O6 old-lift correction, section-state g=1,2 dichotomy, root-multiplicity M bound, inert no-splitting; class-2 33-group census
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
- [CLOSED] Route C4 (C4-1..C4-6): audited and integrated 2026-12-17.
- [CLOSED] Route C5 (C5-1..C5-6): audited and integrated 2026-12-17.
- [CLOSED] Route A9 (A9-RA33/36 + tame classification): audited and integrated 2026-12-17.
- [CLOSED] Route B3 (RB16-RB22): audited and integrated 2026-12-17.
- [CLOSED] Route C3 (RC3-1..6): audited and integrated 2026-12-17.
- [CLOSED] Route D (D1-D14 + corrected trichotomy S''): audited and integrated 2026-12-17.
- [CLOSED] Route D2 (D2-1..D2-12): audited and integrated 2026-12-17.
- [CLOSED] Route A2 (RA9-RA12) and Route C2 (RC2-1..6): audited and integrated 2026-12-17.
(Update statuses to CLOSED/OPEN when each reports and is audited.)
- [CLOSED] G1g (G1g-A/B + certificates): audited and integrated 2026-12-17.
- [CLOSED] G1h (G1h-A/B/C + monomial screens): audited and integrated 2026-12-17.
- [CLOSED] G1i (even dihedral d2 closed, standard dihedral all m>=4 closed; monomial d4,5 obstructions): audited and integrated 2026-12-17.
- [CLOSED] G2g (universal q9 binary closed, q11 2-kernel/multi probes, q5 acyclic finiteness): audited and integrated 2026-12-17.
- [CLOSED] G2h (q11 structure/q5 cyclic probes/q9 discrete samples): audited and integrated 2026-12-17.
- [CLOSED] Route A10 (A10-RA37 conditional infinity mechanism, A10-RA34 infinite-abelianization CSP obstruction, slow-order survey): audited and integrated 2026-12-17.
- [CLOSED] Route B8 (RB41 two-level M2 bound, RB42 centralizer balls/Fmax lower bounds, RB43 moving-bottom rate gaps, RB44 centralizer-explosion condition): audited and integrated 2026-12-17.
- [CLOSED] Route D5 (D5-1 sphere-type equivalence, D5-4/5 just-infinite & diagonal subdirect, D5-7 a2t_0a03 closure loop; Grigorchuk/FG growth correction): audited and integrated 2026-12-17.
- [CLOSED] Route D6 (D6-2 assignment negative audit, D6-4/5 just-infinite reduction, D6-6 local transitivity, D6-7 ternary spine lemma): audited and integrated 2026-12-17.
- [CLOSED] Route A11 (a2t_a15 SLP to k24, a3t_22a finite, a3t_d50e solvable len3, a3_cafed quotient VF, CSP lower bounds): audited and integrated 2026-12-17.
- [CLOSED] Route A12 (a2t_a15 portrait collision, a3_cafed relator search, CSP order checks, Basilica data): audited and integrated 2026-12-17.
- [CLOSED] Route A13 (a2t_a15 parity law, a3_cafed length≤10 search, GS3 r=3 level4 test): audited and integrated 2026-12-17.
- [CLOSED] Route A14 (a3_cafed non-injectivity via (ABC)^4, Q_fixed 3-state formula, CSP/Basilica data): audited and integrated 2026-12-17.
- [CLOSED] Route A15 (P amalgam D8 *_C2 (C2×C2) virtually free, G strict quotient via length-20 relator): audited and integrated 2026-12-17.
- [CLOSED] Route A16 (reduced-P search to syllable10, transducer hierarchy obstruction): audited and integrated 2026-12-17.
- [CLOSED] Route D9 (D9-1 witnesses, D9-2 Basilica, D9-3 abstract D-A' counterexample, D9-4/5 parity audit): audited and integrated 2026-12-17.
- [CLOSED] Route D10 (a3_cafed D-A' candidate data, aggregate profile non-closure): audited and integrated 2026-12-17.
- [CLOSED] Route A17 (syllable12 search, level9 data, parity k≤10): audited and integrated 2026-12-17.
- [CLOSED] Route A18 (level11 ell3, syllable13 search, descriptor conflict): audited and integrated 2026-12-17.
- [CLOSED] Route D11 (D11-1 a3_cafed recursions, D11-2 kernels, D11-4 descriptor conflict): audited and integrated 2026-12-17.
- [CLOSED] Route B9 (RB45 centralizer rate form, RB46 injective collapse with RB46.2 correction, RB47 exact W4 absorption U): audited and integrated 2026-12-17.
- [CLOSED] Route B10 (corrected composite sandwich, five-token TI reduction, exact shell recurrence RB50): audited and integrated 2026-12-17.
- [CLOSED] Route B11 (RB51 all-D [X,W]=1 proved, RB52 successive commuters, RB53 cumulative clarification): audited and integrated 2026-12-17.
- [CLOSED] Route B12 (RB54 V,Z all-D commutation, RB55 free-deficit fiber bound, RB56 restatement): audited and integrated 2026-12-17.
- [CLOSED] Route B13 (RB57 exact W2 centralizer, RB58 free-deficit stabilization, RB59 class monotonicity): audited and integrated 2026-12-17.
- [CLOSED] Route B14 (RB60 length13 commuters/index3, RB61 kernel-girth equivalence, RB62 diagonal class criterion): audited and integrated 2026-12-17.
- [CLOSED] Route B15 (RB63 R14 census/index3, RB64 relator/kernel girth bounds, RB65): audited and integrated 2026-12-17.
- [CLOSED] Route B16 (RB66 all-D R13 commutation, RB67 girth sandwich, RB68 restatement): audited and integrated 2026-12-17.
- [CLOSED] Route B17 (RB69 universal product growth + rate criterion γ<β/2, R14 lifting census): audited and integrated 2026-12-17.
- [CLOSED] Route B18 (RB71 centralizer upper bounds + D_δ bounded ⇒γ=0, W2/W3 full orders): audited and integrated 2026-12-17.
- [CLOSED] Route B19 (RB74 exact girtths, RB75 lift obstruction/cost census): audited and integrated 2026-12-17.
- [CLOSED] Route B20 (RB77 commutator image/fixed kernel/cycle recurrence, short-ball kernel bound): audited and integrated 2026-12-17.
- [CLOSED] Route B21 (corrected commutator image formula, D4 surjectivity, K2^α ball sparse): audited and integrated 2026-12-17.
- [CLOSED] Route B22 (RB82 sparse K balls/bound45, RB83 D5 kernel-power lifts): audited and integrated 2026-12-17.
- [CLOSED] Route B23 (RB85 D5 surjectivity, RB86 K4-6 trivial≤R20): audited and integrated 2026-12-17.
- [CLOSED] Route B24 (RB88 D6 power lifts, RB89 h_j intervals): audited and integrated 2026-12-17.
- [CLOSED] Route B25 (PROVED all-D centralizer surjectivity RB91 and exact order recursion): audited and integrated 2026-12-17.
- [CLOSED] Route B26 (RB94 section localization, RB95 lamplighter probe): audited and integrated 2026-12-17.
- [CLOSED] Route B27 (RB97 segment dichotomy, RB98 cycle spectra): audited and integrated 2026-12-17.
- [CLOSED] Route B28 (RB100 counting obstruction, RB101 lamplighter girths): audited and integrated 2026-12-17.
- [CLOSED] Route B29 (RB103 support localization, RB105 rate correction, RB104/106): audited and integrated 2026-12-17.
- [CLOSED] Route B30 (RB107 D_δ≥1+floor(log_3(2R)) proves bounded D_δ impossible; RB108 relator-split nonbase K_5^α length72<81, h_5≤72): audited and integrated 2026-12-17.
- [CLOSED] G1j (metabelian conjugacy criterion, regular/alt/decorated exact E_cl, monomial d4,5 screens): audited and integrated 2026-12-17.
- [CLOSED] G1k (odd-m two-orbit decorated closure, odd D_m action classification, regular Rsub proof, monomial screens): audited and integrated 2026-12-17.
- [CLOSED] G1l (even-m two-orbit closure, multi-orbit projection/O4, regular Phi_2 scope, monomial screens): audited and integrated 2026-12-17.
- [CLOSED] G1m (regular exception certificates, D5 two-reflection exhaustive, G1m-A orbit preservation/O4, G1m-B monomial kernel reduction): audited and integrated 2026-12-17.
- [CLOSED] G1n (G1n-A/B kernel-branch and level-truncation lifting, D5 decorated table closed, random regular certificates): audited and integrated 2026-12-17.
- [CLOSED] G1o (kernel-branch audit/hypothesis K, m4 regular d2 mod8 exhaustive, decorated D5 level2 closures): audited and integrated 2026-12-17.
- [CLOSED] Route C8 (ball domination/diameter obstruction, H1-H4 hierarchy, abelian/nonabelian layer bounds, wreath obstruction, chief-layer criterion, collision correction): audited and integrated 2026-12-17.
- [CLOSED] Route C9 (C9-1 H2/H3/H4 obstructions, C9-2 lamplighter H3/H4, C9-3 just-infinite G'' obstruction, C9-4 refined chief bound, C9-5 supercritical correction): audited and integrated 2026-12-17.
- [CLOSED] Route C10 (C10-1 entropy dilution, C10-2 H2-o criterion, C10-3 ball-local inner bound, Basilica L5 data): audited and integrated 2026-12-17.
- [CLOSED] Route C11 (C11-1 approximate-kernel H2-o, C11-2 solvable o_N>1, C11-3 Basilica G'' recurrence): audited and integrated 2026-12-17.
- [CLOSED] Route C12 (C12-1 lower-central stratification, C12-2 second-moment H2-o, C12-3 o_N=2 family, C12-4 unconditional Basilica weak branch): audited and integrated 2026-12-17.
- [CLOSED] Route C13 (C13-1 fixed-stratum obstruction, C13-2 masses, C13-3 Basilica test, C13-4 p-group scan): audited and integrated 2026-12-17.
- [CLOSED] Route C14 (C14-1 o_{Q'}≥p², C14-2 single-stratum reduction): audited and integrated 2026-12-17.
- [CLOSED] Route C15 (C15-1 p=2 o=4 reduction, C15-2 shallow-stratum obstruction): audited and integrated 2026-12-17.
- [CLOSED] Route C16 (C16-1 p=2 o=4 module/scan, C16-2 exponential factor requirement): audited and integrated 2026-12-17.
- [CLOSED] Route D12 (D12-1 conditional H_N VS, D12-3 alternating GS3, D12-4 cycle-type period failure): audited and integrated 2026-12-17.
- [CLOSED] Route D13 (PROVED a3_cafed normalization of XOR T and G'''=1; D-A′ candidate resolved): audited and integrated 2026-12-17.
- [CLOSED] Route D14 (D14-1 infinite rigid candidates removed, D14-2 GS3 rigid element, D14-3 a2t transient kernels): audited and integrated 2026-12-17.
- [CLOSED] Route C19 (C19-1 centralizer-of-subgroup class bound; small abelian-subgroup enumeration; all-n mass/index open): audited and integrated 2026-12-17.
- [CLOSED] Route D15 (D15-1 GS3 h∈G′ deep rigid copies; D15-4 a2t two-level drop via T_a²=id; D15-3 new candidate a3_094aa47880; D15-5 transient kernels levels4-8): audited and integrated 2026-12-17.
- [CLOSED] G1p (**REFUTED F8 as stated** via 8 D3 two-reflection counterexamples; monomial K/K' refuted; regular orbit exhaustion): audited and integrated 2026-12-17.
- [CLOSED] G1q (diagnosed D3 counterexamples, proposed F8-H8 repair excluding |P|≤11): audited and integrated 2026-12-17.
- [CLOSED] Route A20 (a3_cafed derived structure, G_n'' elementary abelian through n9, ell3 n≤11): audited and integrated 2026-12-17.
- [CLOSED] Route A21 (G''≤St3, finite diagonal depth-3 sections, conditional DIAG3): audited and integrated 2026-12-17.
- [CLOSED] Route A22 (exact partial diagonal sections/commutators, finite structural pattern, AB order evidence): audited and integrated 2026-12-17.
- [CLOSED] Route A23 (PROVED D_m=H_m theorem: a3_cafed infinite solvable length3, G'' abelian, DIAG3 all n): audited and integrated 2026-12-17.
- [CLOSED] Route A24 (PROVED all-k Q_fixed=0 and a2t_a15 infinite): audited and integrated 2026-12-17.
- [CLOSED] Route A25 (a2t_a15 proved ell(G)≥5 and finite structure n≤8): audited and integrated 2026-12-17.
- [CLOSED] Route A26 (GS3 quotient reduction |G/G''|≤729⇒St(3)≤G''; Basilica WB-R weak branch monotone only; binary a3 candidates level7 linear-ell pattern): audited and integrated 2026-12-17.
- [CLOSED] Route A27 (PROVED GS3 CSP St(3)≤G″ and FG r=3 CSP St(3)≤G″=K′ via Fox SNF order81 certificates; Grig 128≤|G/G″|≤256; binary level8 data): audited and integrated 2026-12-17.
- [CLOSED] Route A28 (PROVED Grigorchuk |G/G″|=128 & St(4)≤G″ via Lyndon SNF16; PROVED St(5)≤K′ via RS SNF64 optimal r5; binary a3_b AB/AC infinite order all-n; a3_cc no all-n full cycle): audited and integrated 2026-12-17.
- [CLOSED] Route A29 (PROVED both binary candidates infinite order, Z² subgroup, NOT virtually free, level-transitive all n; exact order recurrences; Basilica ell8=6 and projection reduction): audited and integrated 2026-12-17.
- [RUNNING] Route A30: binary solvability/all-n ell/branching via derived support copies, Basilica ell(P_n) bound/WB-R, D′-NF.
- [CLOSED] Route B31 (RB109 prime-power girth caps g_j≤L_j~e^j; RB110 exact support/orbit counts incl j7 K7^α length632<729; RB111 RB108 templates o(R); RB112 D_δ,D_f lower bounds and coefficient obstruction): audited and integrated 2026-12-17.
- [CLOSED] Route B32 (PROVED RB113 universal length-18 relator in every W_j, R_def≤18; RB114 first-failure packing/test; RB115 Θ(√R) class increment; RB116 negative search): audited and integrated 2026-12-17.
- [CLOSED] Route B33 (PROVED RB117 first-failure bound J(w)≤4|w|+4, law decidability, g_j≥ceil((j-4)/4), D_δ≤8R+5=O(R); RB118 conjugate fixed-point families; RB119 lamplighter shell ratio1): audited and integrated 2026-12-17.
- [CLOSED] Route B34 (PROVED RB120 RB118 product-sum expression o(R); RB121 sharper stability m>l+5 & h=2 local-identity lemma; RB122 small-X sector global exp(o(R)) partial): audited and integrated 2026-12-17.
- [RUNNING] Route B35: arbitrary large-X K_j^α upper/product count, D_f(R) upper/shell, superlinear girth/exact g4-6.
- [CLOSED] Route C20 (PROVED C20-1 maximal abelian index ≥exp(cR) in Basilica unconditional / Grig+GS3 conditional; C20-2 centralizer-rate criterion; C20-3 o_{Q'}≠4 ⇒ o_{Q'}≥8 for finite 2-groups): audited and integrated 2026-12-17.
- [CLOSED] Route C21 (conditional Basilica S1-S3 sharp rates and ball-fraction threshold; M5=8192 correction; nonabelian A→center reduction; free lift excess; conditional depth10 separation): audited and integrated 2026-12-17.
- [CLOSED] Route C22 (PROVED all-n Basilica S1-S3 and bounded center |Z(N_n)|=4; all C21 rates unconditional; exact G5 BFS all A5≤32 excess max8; conditional E_k≤9 positive rate): audited and integrated 2026-12-17.
- [RUNNING] Route C23: all-n lift-excess E_k / strict ball-access threshold, H2/H2-o and λ_n, proper-subgroup centers/deep strata/C12-3.
- [CLOSED] Route D16 (PROVED a2t_a15 trivial rigid stabilizers all-n + z involution; a3_094aa47880 all-n pro-2 + TgT=g^{-1}; GS3/Basilica infinite rigid stabilizers; corrected D15 reversed-word orders): audited and integrated 2026-12-17.
- [CLOSED] Route D17 (PROVED a2t_a15 [z,y] order3 + virtually free HNN quotient, injectivity open; corrected a3 g order16/u order128; q_n rigid elements all n, finite certs n≤6; D-C obstructions): audited and integrated 2026-12-17.
- [CLOSED] Route D18 (PROVED a2t_a15 u²=1, HNN not injective, amalgam A=S3 *_<z> V4 injectivity open; PROVED all-n a3 support depth q_n=2n+9 ⇒ infinite torsion rist(0) and G infinite): audited and integrated 2026-12-17.
- [RUNNING] Route D19: a2t_a15 A→G injectivity/classification, a3_094aa47880 unbounded order/solvability/VF, D-C exponential family/localization.
- **Concurrency cap (desktop responsiveness):** paused parallel forks by user request; hourly single-target loop active (job 9a4bd0d4). Completed through A29, B34, C23, D18; C24/C29/C30/C32 GOAL, C25/C26/C29/C30/C31/C32/C33/C34/C35/C36/C37/C38 (C33 value+C36-2 limit corrected), D27/D28/D29/D30/D31/D32/D33/D34/D35/D36/D37/D38 (D29 localization+D-C/A-O4 refuted), A31-A37, B36-B43, G1r/G1s audited; D28 a2t VF; A31 WB-R; A36 binary non-solvability ell_n≥1+floor(n/2); A37 Basilica exact ell=ceil(2n/3) T-A dead; C31 exact |B8|=7545; A33/A34 binary; A35 Burnside/Cover; D29/D31 D-C; D30-1 binary VF⇒VS; D32 Goursat/Euler/Bellaterra; D33 Basilica B' 3-gen bilipschitz; D34 Fink/multiset wall; D35 partition-like type lead; D36 positive-subfamily subexp; D37 Φ-height Basilica type-poor REFUTES D-C/A-O4; D38 ≤3-state binary trivial-rigid D-A' lit; C33/C34; C35 λ11∈[26,32]/H2 kernel criterion; C36 tree-wreath/Q_s; C37 C^N_n self-centralizing margin1/6 d_N5≥128; C38 contraction λ11=λ12=32/λ13-16 bounds; B36-B39; B40.2/3 B-G3 filtration/collapse (B40.1 corrected); B41 suffix lemma m(d)≥d-2/J≤2L+3; B42 RB62 free-saturation correction; B43 post-drop suffix/infinite-girth non-translation; G1s cyclic invariant/explicit H8 lifts; B35 full report pending audit; A30/D19 stopped. Active now: none.
- [CLOSED] Route D7 (D7-1 realizability obstruction, D7-2 Basilica B_n' data, D7-3 D-A' reduction, D7-4/5 spine audit): audited and integrated 2026-12-17.
- [CLOSED] Route D8 (D8-1 faithful windows, D8-2 Basilica distortion data, D8-3 scan, D8-4 aggregate parity profile): audited and integrated 2026-12-17.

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
- Route A: RA1-RA37 (A2/A3/A5/A6/A9/A10 add RA9-37); a3_cafed settled infinite solvable length 3 (A23); a2t_a15 infinite (A24), ell≥5 (A25); GS3 quotient reduction n3-4 |G/G″|=729 (A26); binary a3 candidates level7 linear-ell data (A26).
- Route B: RB1-RB108; RB91 all-D centralizer surjectivity; RB103 support localization; RB105 rate correction; RB107 D_δ≥1+floor(log_3(2R)) (bounded D_δ impossible); RB108 relator-split nonbase K_5^α length72<81.
- Route C: RC1-RC3 + RC2-1..6 + RC3-1..6 + RC3-2'; C19-1 subgroup-centralizer class bound; C18 quotient data; H2/H2-o and o_{Q'}=4 open.
- Route D: D1-D15; D13/D14 resolvents; D15-1 GS3 deep rigid copies; D15-4 a2t_a15 two-level drop; D15-3 new candidate a3_094aa47880; transient rigid kernels levels 4-8.
- F8 side: G1-D′ closed; G1p refuted universal F8 and monomial K/K′; G1q proposed F8-H8 repair; q9 binary H-section closed; remaining G2/G3 scope conditional on repair.
- Latest closures (2026-12-17 afternoon): A27/A28 settled all explicit CSPs (GS3/FG Fox SNF81; Grig St4≤G″ Lyndon SNF16, St5≤K′ RS SNF64); A29 proved both binary a3 candidates infinite, Z², not VF, level-transitive all n; C20 proved abelian-index bounds and o_{Q′}≥8; C22 proved all-n Basilica S1-S3 and bounded center; D16-D18 proved a2t_a15 trivial rigid stabilizers, u²=1, corrected amalgam quotient S3 *_<z> V4, a3_094aa47880 exact g16/u128 and infinite torsion rist(0); B31-B34 proved RB107-RB122 including universal relator r0, RB117 first-failure bound/linear girth, RB118 conjugate families, RB120 product-sum o(R).
- Thm72 and assembly recipes in proof_ledger §9 remain the closure rules.

## How to use this board
1. Pick an OPEN GOAL branch (or a RUNNING result when it lands).
2. Audit any new lemma immediately; mark it [CLOSED/PROVED] only if proof
   is complete (or [CONDITIONAL] with hypotheses listed).
3. Move the closed item into the appropriate branch above and update
   "Latest closed milestones"; if a branch closes, check whether a
   CLOSURE RULE triggers F8 or T.
4. Keep `docs/analytic_proof_worklog.md`, `docs/lemma_audit_2026-12-16.md`,
   and `docs/proof_programme_status.md` in sync with this board.

