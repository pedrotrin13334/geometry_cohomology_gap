# Full proof ledger: no-automaton-survives theorem

Updated: 2026-12-17. This is the authoritative ledger joining every proved
result, conditional result, computational certificate, open gate, and
withdrawn/corrected claim into the two target theorems.

Source of truth for individual proofs: `docs/analytic_proof_worklog.md`
and the audited reports under `docs/agent_*_report.md`. Audit discipline:
`docs/lemma_audit_2026-12-16.md`. Visual dashboard:
`docs/no_automata_survives_dashboard.md`.

## 0. Status taxonomy

| Label | Meaning |
|---|---|
| **PROVED** | Complete deterministic proof in the worklog/report; audited. |
| **PROVED UNDER HYPOTHESES** | Proof is complete conditional on listed hypotheses; hypotheses must appear as open gates unless independently closed. |
| **COMPUTATIONAL CERTIFICATE** | Exact finite exhaustive computation over a finite specified family (e.g. all masks at a prime, GAP abelianization of all low cases). Scope is exactly that family. |
| **COMPUTATIONAL** | Exact finite diagnostics/data, not a proof over an infinite family. |
| **GOAL / OPEN** | Unproved statement still needed for closure. |
| **CORRECTED / WITHDRAWN** | Earlier claim found invalid or overclaimed; use the replacement stated in §7 only. |

Rules: never use COMPUTATIONAL, GOAL, heuristic, or withdrawn statements as
proved premises. Every row below has an explicit status.

## 1. Targets and closure equations

- **T (asymptotic).** Every finite-state automaton group of exponential word
  growth has exponential conjugacy growth. Equivalently, no finite-state
  automaton group of exponential growth has subexponential conjugacy growth.
- **F8 (finite-window).** In the stage-1 unsaturated, non-finite window
  (`beta>0.6`, `|B_8|/|B_7|>1.5`, saturation `<1/2`, non-finite level
  growth), every finite-state Mealy automaton satisfies
  `E_cl^{G_m}(B_8) >= 17` (equivalently `h_exact > log(17)/8 > 0.35`).
- **Warning.** F8 alone does not imply T; a scaled radius/level theorem
  (Route C, or Route B/A) is required.

### Closure equations

```
T  <=  Route A package
   OR  Route B1 radius-growth package
   OR  Route B2 typical-fiber/rate-preservation package
   OR  Route C scaled diagonal SD
   OR  Route D corrected structure-trichotomy package (level-transitive; open)

F8 <=  G1-D′  [CLOSED 2026-12-17]
   AND G2 remaining class-budget/extra-root gates
   AND G3 remaining state/alphabet/stage gates
```

Theorem 72 records the precise Route A/B/C disjunction; RC3-A clarifies
Route C's status.

## 2. Core universal ledger (shared by F8 and all asymptotic routes)

### 2.1 Ball, quotient, and mass lemmas (Lemmas 1–14, 18–20)

| ID | Status | Content / role |
|---|---|---|
| L1 | PROVED | Quotient monotonicity `E_cl^{G}(B) >= E_cl^{Q}(πB)`; transfer from level quotients to `G`. |
| L2–L6 | PROVED | Basic ball/class-function/centralizer/coset counting inequalities; upstream of almost every screen. |
| L7 | PROVED | Abelian generator-order threshold: if `|B_8(A)|<=16` in abelian `A`, generator images have order `<=16`. |
| L8–L14 | PROVED | Word-ball, group-order, class-size, and collision bounds; foundation of quotient screens. |
| L18 | PROVED | `π_m(B_R(G_m)) = B_R(P)` (ball image equals root ball). |
| L19 | PROVED | Tight-budget exclusion: nonidentity kernel classes in `B_8` force excess over `E_P`. |
| L20 | PROVED | Word-lifting/splitting identities used in tight-budget reductions. |

### 2.2 Mealy/stage structural lemmas (Lemmas 15–32, Theorem D)

| ID | Status | Content / role |
|---|---|---|
| L15–L17 | PROVED | Mealy section/activity/root-state reduction facts. |
| L22, L23, L27 | PROVED | Level quotient / stabilization / reduced state-set bounds. |
| L24 | PROVED | Stage-1/tight-budget constraints on effective states. |
| L25 / Cor 25.3 | PROVED with withdrawal | Section-subgroup stabilization criterion; the false direct `D13` corollary was withdrawn (see §7). |
| L26 / Thm D | PROVED | Zero-budget word lifting and residual normal form; gives root-state injection and short-kernel exclusion under tightness. |
| L28 | PROVED | Fixed-alphabet bound on simple composition-factor degrees. |
| L29 | PROVED | Bounded-exponent Burnside collapse for f.g. branch/residually finite towers (regular-like bounded-exponent case excluded). |
| L30, L31, L32 | PROVED | Generator-order, effective-state and state-alphabet bounds; used by G2/G3. |
| Theorem D | PROVED | Residual normal-form reduction for F8; leaves only G1/G2/G3 branches. |

### 2.3 Quotient-family screen toolkit (Lemmas 33–71, Theorems 58–72)

| ID | Status | Content / role |
|---|---|---|
| L33, Cor 33.2, Cor 33.3 | PROVED | Central-series, lower-central-series and lower-exponent-`p` (Jennings) ball bounds for nilpotent/`p`-group quotients. |
| L34, Cor 34.1 | PROVED | Upper-central reduction and Frattini-quotient screen. |
| L35, Cor 35.4 | PROVED | Normal-kernel additive lift and normal-series bound; abelian-quotient lift screen. |
| L36, L37, L48, L53, Cor 53.3 | PROVED (with hypotheses where stated) | Fixed-free/split/cyclic-by-abelian/metabelian exact affine-orbit formulas and screens. |
| L38, Cor 38.2 | PROVED | General abelian-kernel ball bound and per-coset refinement. |
| L39, L54 | PROVED | Joint-quotient/direct-product and Sylow-product class-tuple screens. |
| L40, L49 | PROVED | Class-function tuple / character / power-map separation screens. |
| L41, L42, L44, L45, L51, L57 | PROVED | Kernel-orbit, centralizer-sharpened, class-fusion, stratified-lift, internal and wreath-base class screens. |
| L43, Cor 43.1, Cor 43.2 | PROVED | Residual-loss / class-fiber identity; coset-fiber and central-kernel formulas. |
| L46, L50, L52, Cor 52.1 | PROVED | Normal-series layer class-function; kernel-plus-quotient lifts; stratified class-size bounds. |
| L47, Cor 47.1, Cor 47.2 | PROVED | Class-size screen `E_cl^Q >= ceil(|B_Q|/|Q′|)` for all finite groups; extraspecial/small-derived class-2 `p`-group screen. |
| L55, L56 | PROVED | Abelian-root commutator and lifted root-normal-subgroup screens. |
| L59 | PROVED | Level-tower class-fiber factorization. |
| L60, Cor 60.1, L61 | PROVED | Stratified Cauchy–Schwarz collision, kernel-plus-quotient collision, internal collision-fusion screens. |
| L63 | PROVED | Short kernel-word class tariff. |
| L65, L68 | PROVED | Center-saturation, prime-index lift and abelian-root ball-image screens. |
| L71, Cor 71.1, 71.2 | PROVED | Central state-generator order bound and central ball/direct-factor screens. |
| Theorem 58 | PROVED (synthesis) | Master quotient-family screen: max of ten independent proved lower bounds. |
| Theorem 62 | PROVED | Normal-series collision-layer bound. |
| Theorem 64 | PROVED | Recursive derived-series screen for solvable quotients. |
| Theorem 66 | PROVED | Radical–semisimple decomposition screen (with quotient-safe simple-section pool hypothesis). |
| Theorem 67 | PROVED | Chief-series recursive screen; layers elementary abelian or `S^k` with `S` in finite pool. |
| Cor 69, Cor 69.2 | PROVED | Surviving abelian quotients: generator images order `<=16`; `|A| <= 26,568,622,080 = 2^16 3^4 5 7 11 13`; exponent divides `720720`; `d(A)<=4`. |
| Cor 70 | PROVED | Nilpotent quotient Frattini/rank bounds: `|Q_p/Φ(Q_p)|<=16`, `|Q/Φ(Q)|<=720720`, `d(Q)<=4`. |
| Theorem 72 | PROVED | Precise gap disjunction for T and F8. |

## 3. F8 ledger (finite-window theorem)

### 3.1 G1: sparse/root-support branch — **CLOSED**

| ID | Status | Content |
|---|---|---|
| G1.1–G1.3, G1d-A..E, G1e-A..E | PROVED / COMPUTATIONAL | Sparse-orbit reductions, singleton/cosingleton and low-case scans, shift estimates. |
| G1f-A | PROVED | Exact depth-3 algebra / arbitrary-word cycle-type formula. |
| G1f-B | PROVED | Root-identity geometric witness lemma (three distinct root-id types for `m>=11`). |
| **Theorem G1f-C = G1-D′** | **PROVED** | For every odd prime `m>=17` and every nonempty proper `T⊂Z/m`, `E_cl^{G_3}(B_8)>=17`, via homomorphism `φ_T=Φ∘τ:G_3→Z/m`, `φ_T(R)=|T|`, and the 17 powers `R^j` (`-8<=j<=8`). |
| G1f-D, G1f-E | PROVED | Cyclic `m>=17` and affine rank-one `AGL(1,p)`, `p>=17`, root-class bounds. |
| G1f-F | COMPUTATIONAL CERTIFICATE | All 503 low cases at `m=11,13` (273+230) cleared by exact GAP `MaximalAbelianQuotient` outputs (`ord R=121/169`). `m=17` exhaustive census has no LB<17 cases. |
| G1 monomial family | COMPUTATIONAL / GOAL | `d=3..8` checks; general analytic monomial family remains open but is not needed for G1-D′ at odd prime `m>=17`. |

### 3.2 G2: delayed-kernel / relation-module branch — **PARTIAL**

| ID | Status | Content |
|---|---|---|
| G2-P1, G2-P2 | PROVED | Kernel transfer homomorphism `Φ` and short-relator normal-generation reduction. |
| G2b-1 | PROVED (two-state q=11 tight) | q=11 two-state relation-module generation certificate. |
| G2b-2 | PROVED (corrected) | 17-power abelianization tariff: image order `>=17` clears; do not overclaim from non-abelian `H^q` alone. |
| G2b-3 | PROVED | `κ:J_2→(Z/q)^A` homomorphism for arbitrary state sets; `ker κ` elementary abelian 2. |
| G2c-1, G2c-2 | PROVED / COMPUTATIONAL | Odd-kernel abelianness / 2-kernel; small-order abelian exception lists (old supersets; sharpened by G2e-2). |
| G2d-1 | PROVED | Any odd-order subgroup of `J_2` injects into `(Z/q)^{2q}` for `q=5,9,11`, independent of number `r` of extra effective states. |
| G2d-2 | PROVED (counts by enumeration) | `E_cl^{G_2}(B_8)>=E_P(B_8)=8,13,16`; for `q=11`, `E<=16` forces tight `E=16` and `ker(ρ)∩B_8={1}` (delayed kernel starts length `>=9`). |
| G2d-3 | PROVED BY EXHAUSTIVE FINITE COMPUTATION | Full `q=5` H-section family: all 510 short-valid masks have `E_cl>=17`; 112 derived-invisible masks exact `E_cl=29`. |
| G2e-1, G2e-2 | PROVED + finite enum | Root-class tariff `16-E_P` (q5 (8,8), q9 (13,3), q11 (16,0)); `exp(P_q)=2q`, `exp(J_2)|2q`; sharpened small-order lists q5 {2,10}, q9 {2,6}, q11 {2}. |
| G2e-3 | PROVED + exhaustive P11 enum | q11 tight extra-root absorption: 615 admissible roots, 229 forced short-redundant, 386 candidates (348 rot, 38 trans). |
| G2e-4 | PROVED exact Z/9 algebra + permutation audit | q9 module ranks 16/18/19, no Z/3 torsion, mod-3 primitive direction from comm3/comm6/module products; binary g2c `[M,M^{H^3}]` nonidentity order9 with kappa (5,4). |
| G2e-5 | PROVED + COMPUTATIONAL | q9 binary H-section split: sections in C9, `H^9=1` iff even/odd counts in {0,9}; empty/full finite P9 saturated, all-even/odd LB26, visible H9 gives ord 27/81 cleared; derived-invisible sector open. |
| G2e-6 + q11 scan | COMPUTATIONAL | q5 order-10 edge `|G2|=160`, E_cl=16, saturated finite; q11 386-root linear/module scan: 72 vanishing tested long rows, 38 module failures (naive two-state extension fails linearly). |
| G2 q=9/q=11 samples | COMPUTATIONAL | q=9 sample incl. LB16 pattern exact `E_cl=24`; q=11 sample LB20. Not proofs for all masks. |
| **G2 open gates** | **GOAL** | Full extra-state class budget for `r<=16` (G2e-3 reduces q11 to 386 roots but not eliminates); q9 derived-invisible `H^9!=1` sector structural bound; q11 exact classes/long relators; unsaturated non-finite q5 order-2/10 edge. |

### 3.3 G3: state/alphabet/stage branch — **PARTIAL**

| ID | Status | Content |
|---|---|---|
| G3-A/B/C, G3b-D..G, G3c-1/2/3, G3d-1..5 | PROVED / corrected | Quotient/state reductions, tight-budget tariffs, D29 obstruction, diameter/short-presentation collapses, avoiding-conjugator form. |
| G3c-3 | PROVED | No unconditional numeric `g_3` bound under tight budget alone (`D_29` root-cover example). |
| G3e-1 | PROVED | Tight zero excess: all levels tight, `g_j=g_1`, no hidden root-identity/duplicate-root states, `g_3<=|P|-1`. |
| G3e-2 | PROVED | Tight + non-finite: `|B_1(P)|<=|P|/2`, hence `g_3<=|P|/2-1`, and `g_3<=(|P|-2)/4` if `R∩R^{-1}=∅`. |
| G3e-3 | PROVED | Tight ball factorization `π_m:B_k(G_m)↔B_k(P)` for `k<=4`; `|B_8|<=|B_4(P)|^2`; `|B_4(P)|>=12`; `g_3>=2`. |
| G3e-4 | PROVED (part 3 conditional on `M`) | Extra effective states inject into at most `16-E_P` kernel classes; per-root `<=1+bM` if kernel-class intersection cap `M`. No numeric `M`. |
| G3e-5 | PROVED (wording patched) | Level-m twin compression; twin-reduced `P`-orbit count `Λ_s(g_m)=(s!)^{g_m}(g_m+1)^{g_m s}` and `P`-independent letter bound; unbounded alphabet at bounded `g_m` forces sparse large `P`-orbit. |
| G3e boundary/GAP checks | COMPUTATIONAL | `D_m` reflection boundary attains G3e-2 equality (`m=29`: `|P|=58`, `g_3=28`, finite, `β=.5076`); short relators length `<=4` present `D_m` for `m=5..29`; 625/625 twin tests. |
| G3f-1 | PROVED | Tight delayed-kernel equivalence: nonidentity kernel word length 9..16 <=> π_m not injective on B8 <=> |B8(G_m)|>|B8(P)|. |
| G3f-A1, G3f-A2 | PROVED corrections | G3e-2 non-finite <=> not≅P is false (only implication); Cor G3-E nonabelian p-group generator-order bound false (D64 gen order32, E_cl=11); retain rank/Frattini/p>=5 cyclic parts. |
| G3f-3/4/5 | PROVED | p=2 d=1,4 and p=3 d=1 eliminated; residual abelianizations C2^2,C4×C2,C2^3,C3^2; class-2 quotient Q=G/γ3 order≤8,16,64,27 and γ3 short/delayed-9..16 dichotomy. |
| G3f-7, G3f-8 | PROVED trivial/observation + COMPT | M_2(C)≤(2g_m+1)^2; central kernel M=1; tight section-column homomorphism via truncated presentation H; tight non-twin examples no splitting. |
| G3f-2, G3f-6 | COMPUTATIONAL | q11 pure-V tight E=16, B8=520, 54 size-2 fibers, g=2, all stage numerical conditions, but finite stabilization via Cor25.1; GAP p-group censuses canonical generating sets. |
| **G3 open gates** | **GOAL** | O1/O7 non-finite structural g3 threshold (pure numerical impossible by q11 pure-V); O2 uniform P-independent M cap; O3 sparse large-orbit splitting (G1g); O4 decorated-orbit splitting; O5 self-conjugator multiplicity; O6 non-finite delayed kernel 9..16 exclusion; O8 full residual class-2/gamma3-delay elimination. |

### 3.4 F8 closure status

```
G1-D′: CLOSED (G1f-C + G1f-F)
G1 residual templates/small-prime/composite cases: see F8-G1res open gate
G2:    OPEN (remaining gates above)
G3:    OPEN (G3e-O1..O8)
F8 = CLOSED once the remaining G1 residual (if in F8 scope), G2, and G3
gates close; no other F8 branch remains after Theorem D.
```

## 4. Route A ledger (type-poor structural route toward T)

| ID | Status | Content / role | Feeds |
|---|---|---|---|
| RA1 | PROVED | Bounded level derived lengths `ell_n<=D` iff `G` solvable (via trivial intersection of level stabilizers). | Solvability endpoint |
| RA2=L29/RA6 | PROVED | Bounded-exponent Burnside collapse for infinite f.g. residually finite faithful towers. | Excludes bounded-exponent p-tower |
| RA3=Cor 28.5 | PROVED | Fixed-alphabet finite simple-section pool. | Composition-factor/chief screens |
| RA4 | PROVED + literature | Virtually free exponential growth => exponential conjugacy growth (free products); solvable non-virtually-nilpotent => exp classes (Breuillard–de Cornulier); Gromov excludes virtually nilpotent under exponential growth. | Route A endpoint |
| RA7/RA8 | PROVED (RA7 corrected) | Divisor-bounded smooth-order universe; no infinite automaton tower has uniformly bounded level cycle-type count; `tau(G_n)->∞`. | Finite-group rate inputs |
| RA9 | PROVED | Section word length `<=R` at every vertex. | Step-1/RA19 |
| RA10, RA10.1, RA11 | PROVED (RA10.1 non-effective) | `ell(H)<=floor(log2|R(r,E_S(T))|)`; `T_*(r,S,d)` type lower bound; reduction under Cover. | Conditional bridge |
| RA12 | PROVED | Full-wreath class lower bound `k(A wr B)>=k(A)^r/|B|`. | Wreath type/class counts |
| RA13, RA13.1, RA13.2 | PROVED | Exact wreath cycle-type formula; base-block multiset collapse; exact multiset injectivity criterion. Ordered support patterns collide. | Step-1 algebra |
| RA14, RA15 | PROVED UNDER HYPOTHESES | Depth-marked ordered encoding; multiset multiplication `tau>=C(t+k-1,k)`. **RA15 threshold corrected by A5:** with `k=R`, exp(cR) needs positive-density `t=Ω(R)`; `R^α` and `R/log R` give only `o(R)` log-count. | Ball-local type-richness |
| RA23 | PROVED | Level-localized moved-point depth encoding: fpf localized words at incomparable distinct depths give subset products with moved count `sum d^{n-j_i}`, injective by base-`d`; weakens RA14. |
| RA24 | PROVED UNDER HYPOTHESES + correction | Localized multiset multiplication; only `t=Ω(R)` positive density suffices for exp(cR) with `k=R`; spectrum collisions documented. |
| RA25 | PROVED | Bounded-activity section-word mass `sum_v |w|_v <= C R`; bounds section words/nontrivial sections, not moved leaves. |
| RA26 | PROVED | `p`-group spectrum cap `t<=r` on depth-`r` subtree; localized family supply small (`t<=3`), global quotient cap not localizeable. |
| RA27 | PROVED UNDER HYPOTHESES / COMPT | Local root-action hypothesis LS kills pure swaps; at depth `n-1` no localized element; pure swaps at small levels are truncation artifacts. |
| RA28 | PROVED UNDER HYPOTHESES (caveat patched) | Branching localization cost `L_X A^m s`; local section-Cover needs `R>=c'' d^r` under BK for finite-index `K`; only shallow window at linear radius; `A=1` open. |
| A4-1..A4-7 | PROVED | Finite p-group toolkit: `|P|≥p^{2dl-1}`; `τ≥1+log_p exp`; W_n Sylow cycle types `b_p(p^n)` with `Θ(n²)` log; embedding bounds; p-group `T_*(r,p,d)` non-effective; universal L1' false via regular W_n. |
| A4-8 | PROVED with scope correction | Infinite f.g. torsion p-group not virtually free; **level quotients p-groups do NOT imply torsion** (Bellaterra VF, odometer Z): p-quotient automaton case must retain VF alternative. |
| A4-9..A4-11 | PROVED / conditional | p-group action on p^n points `dl(G_n)≤n`; conditional linear D' under depth hypothesis; Cover+p-L1'+p-D' closure (non-VF/torsion branch). |
| RA29..RA34 | PROVED | Sharp regular-action reduction `min tau = o(H)`; `o(H)=2` classification/extrema; `Ω(exp H)≤T-1` and `T_*^Ω` refinement of RA7; p-group order bound `p^{max(2d-1,2^{d-1})}`; explicit metabelian and fixed-`d` Schreier bounds. |
| RA35 | PROVED bypass | p-group level quotients + linear Cover `O(n)` => `ℓ(G_n)=O(log n)`; with D′-NF excludes non-solvable non-VF towers without type-poorness/L1′; branch groups fail linear Cover. |
| RA16a–c | PROVED | Counterexamples to universal `|B_R|/R` and literal `O(R)` support bounds; correct bounded-activity support `|supp_k(w)|<=CR`. | Step-1 corrections |
| RA17, RA19 | PROVED (bound patched) | Cover basics (`π_n(B_R)=B_R(G_n)`, Cover iff diameter<=R, `|G_n|<=|B_R|<=(2r+1)^R`); section stability, element non-collision, cycle-type collision persistence. | Cover gate |
| RA18 | PROVED UNDER HYPOTHESES | Linear Cover impossible under superlinear/branch-kernel order growth; branch families need ball-local Step-1. | Excludes Cover-based branch proof |
| RA20 | PROVED | Exact D′ reformulation via derived congruence depth `δ(k)`; rate `n^{1/p}` equivalent to `δ(k)<=C k^p`. | D′ gate |
| RA21, RA22 | PROVED | `p`-group derived length `ell<=1+floor(log2 log_p|H|)`; solvable `H<=Aut(T_n)` has `ell<=nM_d`. | D′/finite-group bounds |
| RA21.1 | PROVED + COMPUTATIONAL | Binary level groups are 2-groups; `O(n)` order bits imply `ell_n=O(log n)`. Bellaterra data (`3n-5` bits, `ell` sequence) show unqualified D′ must be replaced by **D′-NF** (exclude virtually free). | Correction to D′ |
| RA5 + corrected bridge | CONDITIONAL | `type-poor + Cover at R=Cn + L1′ + D′-NF => virtually free or solvable`; branch groups need ball-local Step-1 instead of linear Cover. | Route A closure gate |

**Route A open gates:** A-O1 ball-local type supply (RA14/RA15 realization); A-O2 branch-group replacement for Cover; A-O3 **D′-NF** `δ(k)=O(k^2)` along subsequence for non-virtually-free non-solvable towers; A-O4 **S′-NF** (type-poor non-virtually-free exp-growth group is solvable); A-O5 effective `L1′`/`T_*(r,S,d)` or explicit restricted-Burnside rate; A-G5 unbounded-exponent `p`-group/regular-like case.

**Route A closure recipe:** if type-rich => exponential cycle types => exponential classes (PROVED trivially). If type-poor: under the open gates above, RA1/RA4/Breuillard–de Cornulier give exponential classes. No step uses heuristic as premise.

## 5. Route B ledger (level-ball, lifting, typical-fiber route)

| ID | Status | Content / role |
|---|---|---|
| RB1, RB5, RB9 | PROVED | Transfer `f_G(R)>=f_Q(πB)`; finite two-sided transfer; T⇒exponential classes. |
| RB2, RB6 | PROVED | Ball-local lifting/multiplicity framework and geometric propagation setup. |
| RB3, RB7, RB8 | PROVED | Radius-growth/geometric-radii/diagonal-shell implications: exponential growth along geometric radii promotes to all radii. |
| RB4 | PROVED | Compatibility of level-quotient towers/balls. |
| RB10 | PROVED | Inverse-fiber identity `#Inv(B)=|B| E[1/F]`; cumulative threshold bounds. |
| RB11 | PROVED | Ball-local lifting `t_D<=min(|K|,b_D)`, `f_G(B)<=L_π(B) f_Q(πB)`. |
| RB12 | PROVED but superseded | Tower sandwich with `L_i=max min(|K_i|,b_D)`; audit showed `b_D` is wrong object in max for sharp use; replace by RB17 `Λ_i`. |
| RB13 | PROVED identity | Exact inverse-fiber criterion `(1/R)log f_G = beta_R + (1/R)log E[1/F]`. |
| RB14 | PROVED | Residual-loss class fiber `r_g=[π^{-1}(C_Q(πg)):C_G(g)]=|K||C_Q(πg)|/|C_G(g)|<=|K|`, independent of `q` in class `D`. |
| RB15 | PROVED | Length-graded addressing bound `m_g(R)<=Σ_q min(r_g,n_R(q))<=d_R(g)r_g`. |
| **RB16** | **PROVED** | Additive shell/class-increment `f_H(B′)-f_H(B)>=f_Q(πB′)-f_Q(πB)`; ratio `>=1+(q-1)/Λ(B)`; tower/cycle-type versions. |
| **RB17** | **PROVED (caveat patched)** | Correct tower sandwich with `Λ_i=max_D t_D` (number of source classes over quotient class): `f_{G_s}<=f_{G_0}<=(∏Λ_i) f_{G_s}`, `Λ_i<=L_i(RB12)`. If `f` equal then `Λ_i=1`; injective-projection equality to max fiber needs truncation `b_D<=|K_i|` inactive. |
| RB18 | PROVED | Ball-fiber residual-loss factorization `F_H(g,R)<=r_g F_Q(πg,R)` and tower version. |
| RB19 | PROVED / COMPUTATIONAL | RB13 lower bound with `c>0` is exactly exponential class growth; poly-fiber density `D_P` gives `E>=D_P/P` (strictly stronger), converse false by all-fibers model; universal `E>=1/M_R>=1/|B_R|`. |
| RB20 | PROVED / COMPUTATIONAL | `∏L_i>=∏Λ_i>=f_{G_0}/f_{G_s}`; exponential-top + fixed/subexp quotient forces exponential product; counterexamples `F_2→Z²`, `F_2×F_2→F_2`; RB12 `L_i` can be exponential even when `Λ_i` small. |
| RB21 | PROVED criterion + COMPUTATIONAL | Exact shell radius-growth criterion `f_{W_m}(2m+2)/f_{W_m}(2m)>=1+(q_m-1)/Λ_m`; target pairs computed `W_2:3.44`, `W_3:5.25`, `W_4:6.02`; quotient descent dies at `W_1=A_5` saturation; sparse superlog levels insufficient. |
| RB22 | PROVED / GOAL | Finite-window girth obstruction (`girth>2R0` patched) and exact conditional packages P1–P3. |
| RB23 | PROVED | Ball-point fiber reduction `F_H<=sum min(r_g,n_B(q))<=min(r_g,N_B)F_Q`; density transfer `D_H(N_B P)>=D_Q(P)/N_B`; if `N_B=1` then `F_H<=F_Q`, `D_H(P)>=D_Q(P)`. Tower `prod N_i`; kernel criterion `N_i(R)<=|K_i∩B_{2R}|`. |
| RB24 | PROVED | Global lift `M_{0,s}=max_D N_D`: `fs<=f0<=M fs`, `M<=prod Λ_i`; `P2_global` subexp `M` implies SD/rate preservation (strictly weaker than `prod Λ_i` assumption, stronger than average `f0/fs`). |
| RB25 | COMPUTATIONAL / obstruction | Fixed-degree `d=5` finite-state tower reproduces alternating behavior; finite-state/bounded degree alone does not force subexp `M`/`prod Λ_i`. |
| RB26 | PROVED / COMPUTATIONAL | Exact shell split `Δf=A_new+A_split`, `A_new>=Δ_Q`; positive-density good levels suffice, sparse `m_j=j^2` gives `exp(O(sqrt R))`; no fixed short suffix injects classes. |
| RB27 | PROVED (free group) / CONDITIONAL transfer | Free group has `1-O(1/R)` ball mass in poly (`O(R^3)`) conjugacy fibers; quotient transfer requires free-conjugacy ball hypothesis, girth alone insufficient. |
| RB28 | PROVED / COMPUTATIONAL | Semidirect fixed-point-free example `r_t=2^d` vs `N=2` and class fiber 1 (RB18 loose, RB23 tight); density package P3' using `prod N_i`. |
| RB29 | PROVED | Composite point fiber `N_{0,s}^{glob}` refinement and P3''; `N_glob≤∏N_i`; global class-mass bound `M≤max_D b_D≤max_D|D∩B_s|N_glob`. |
| RB30 | PROVED / COMPUTATIONAL | Shell-split exact formulas `A_split`, `A_new`, `A_split≥Δf-Λ_newΔ_Q`; binary odometer gives `A_split=0`, ratio→1 at positive-density diagonal levels, so finite-state alone cannot force shell growth; fixed d=5 `A_split=194<337`. |
| RB31 | PROVED / COMPUTATIONAL | Free products of finite groups have `1-O(1/R)` ball mass in `O(R^3)` conjugacy fibers; Bellaterra `C2*C2*C2` finite-state realization is positive example; odometer second class-fiber example. |
| RB32 | PROVED / COMPUTATIONAL | `W_3` free radius-8 ball yet `X~X^{-1}` with no conjugator length `≤10` (GAP exact); `W_4` invariant merge no short conjugator; point-fiber data `N_glob`/step at R10. |
| RB33 | PROVED / COMPUTATIONAL / GOAL | Moving `M` grows (alternating 5,62,355,2270); `M=2270>N_glob=2053`; subexp moving `M`/class mass remains B-G4 rate-preservation goal. |

**Route B open gates:**
- **B-G1:** uniform radius growth `f_{W_m}(2m+2)>=p f_{W_m}(2m)` (or positive-density levels satisfying RB21.2).
- **B-G2:** prove the needed inverse-expectation/density lower bound (equivalent to T at rate `c>0`; density is one sufficient mechanism).
- **B-G3:** uniform centralizer/addressing/residual-loss control (RB14/RB15/RB18 factors).
- **B-G4:** moving-level subexponential control of the correct product `∏Λ_i` (RB17), not RB12 `L_i`.

**Route B closure recipes:** prove B-G1 + RB3/RB8 => T; or prove typical-fiber density/rate preservation (RB10/RB13/RB17/RB19) => T; target data alone do not close either.

## 6. Route C ledger (scaled diagonal / commutator mass)

| ID | Status | Content / role |
|---|---|---|
| RC1 | PROVED | Fixed `R=8` F8 cannot imply T without a scaling assumption. |
| RC2 | PROVED | Scaled diagonal criterion SD: geometric radii `R_j` + levels `n_j` with `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}` => T. |
| RC3 | CONDITIONAL | Converse under small local loss `L_R`; not unconditional. |
| RC2-1 | PROVED (wording patched) | Every arbitrary-`B∋1` quotient/Mealy screen holds uniformly for `B_R(G_n)` at all `n,R`; `R=8` threshold forms are slices, not rates. |
| RC2-2 | PROVED | Geometric radii + a screen term `>=e^{cR_j}` => `f_G(R)>=e^{(c/C)R}` for large `R` via transfer+RB7. |
| RC2-3 | PROVED | Scaled elementary-abelian threshold boxes; polynomial/constant statements only. |
| RC2-4 | PROVED | Any abelian quotient ball image `|B_R(A)|<=(2R+1)^r=O(R^r)`; abelian screens never exponential. |
| RC2-5 | PROVED | Elementary abelian `p`-quotients have `dim<=r`, `|V|<=p^r`, `p` in root-prime set; uniformly bounded ball. |
| RC2-6 | CONDITIONAL STRUCTURAL | Exponential promotion must use a nonabelian screen term (class-function/cycle type, chief layer, kernel/fusion/affine orbit, collision, or direct `E_cl` growth). |
| RC2-MH | GOAL | Existence of geometric `R_j` and levels `n_j` with a nonabelian term `>=e^{cR_j}`, equivalently `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}`. |
| RC3-A | PROVED logical audit | Screen term `>=e^{cR}` implies SD; converse through the listed lossy screens is not claimed. |
| RC3-1 | PROVED | Depth bounds: `n>=log_d R-O(1)` for class counts; `n>=2log_d R-O(1)` for cycle-type-only screens. |
| RC3-2 | PROVED | Commutator-ball mass `|B_R(Q)|<=(2R+1)^r |B_{2R}(Q)∩Q′|`; exponential growth forces exponential commutator ball at an `R`-separating level. |
| RC3-2′ | PROVED (main-thread strengthening) | Same inequality directly in the infinite group: for `N◁G` with `G/N` abelian, `|B_R(G)|<=(2R+1)^r |B_{2R}(G)∩N|`; no separating level needed. |
| RC3-2a | PROVED | If separating levels are nilpotency class `<=2`, `Q′<=Z(Q)` gives singleton classes and SD/T immediately. |
| RC3-2b | PROVED counterexample | Nonabelian level kernels/chief factors are not forced (binary lamplighter metabelian quotients, exponential word growth). |
| RC3-3 | PROVED | If `N=Q′` abelian, `E_cl^Q(B_{2R})>=ceil(|B_R|/((2R+1)^r o_N))` with `o_N=[Q:N C_Q(N)]`. |
| RC3-4 | PROVED synthesis | Collision, chief-product and class-function-tuple sufficient exponential criteria. |
| RC3-6 | PROVED UNDER HYPOTHESES | Binary lamplighter satisfies SD (any `c<log2/6`) under its standard quotient normal form (`N_n=C_2^{n-1}`, `o_n<=2(n-1)`); verified computationally only `n=6,8,10`. |

**Route C exact open gates (after C3):**
- **MH1′ depth/access:** choose `n_j`, layer normal subgroup and shortest-word realization within radius `R_j` (depth lower bounds known; metric access open).
- **MH2a ball-local fusion defect:** `F_N(R)=d_N(L_R)/c_N(L_R)`; need `log d_N(L_R)-log F_N(R)>=cR`. Global `o_N` can be exponential and is insufficient.
- **MH2b nonabelian/collision term:** collision inequality or chief-layer product or class-function tuple with outer fusion controlled.
- **MH3 promotion:** already proved (RB7/RC2-2) once a geometric sequence satisfies one inequality.

## 7. Route D ledger (new structure-trichotomy route)

| ID | Status | Content |
|---|---|---|
| D1–D6 | PROVED | Finite-index conjugacy transfer (D1); VF => finite rigid stabilizers (D2); VF + exp growth => exp conjugacy growth (D3); VS + exp growth => exp conjugacy growth (D4); VF∩VS empty under exp growth (D5); type-rich => not subexponential classes (D6). |
| D7–D9, D11, D12 | PROVED (D12 literature+check) | Abelian level-transitive => trivial rigid stabilizers; lamplighter no linear support; Bellaterra trivial rigid stabilizers; Z^2 3-state automaton and lamplighter refute finite rigid stabilizers => virtually free; lamplighter refutes it even with exp growth. |
| D13, D14 | PROVED (REFUTED claims) | Support patterns do NOT inject into cycle types; bounded local type variety gives only `exp(O(Sqrt R))` colored partitions. |
| D10 | PROVED UNDER HYPOTHESES | `S''`: every exp-growth f.g. finite-state self-similar level-transitive automaton group is VF, VS, or type-rich => T for level-transitive groups. |
| D-A | DEAD / REFUTED | Old `finite rigid stabilizers => virtually free` is false (lamplighter, Z^2 automaton). |
| D2-1/D2-2 | PROVED (patch B general) | Nonabelian finite `H`, infinite `B`: restricted `H wr B` not residually finite; no faithful rooted-tree action of `H wr Z`; kills the `A5/d≥5 H wr Z` test. |
| D2-3/D2-4 | PROVED / partial | Finite rigid stabilizers + level-transitivity => eventually trivial; polynomial-growth or bounded-level-derived-length cases satisfy D-A′. |
| D2-5..D2-9 | PROVED / conditional / COMPT | Support subadditivity, bounded automata H1, H1 failures (Bellaterra, combined Grig+lamplighter), Cover/packing obstructions, H-local criterion. |
| D2-10..D2-12 | PROVED partial / COMPT | Counterexamples propagate to finite-index, exponential quotients, section quotients; non-level-transitive examples computed; D-intrans partial. |
| D-A′ | GOAL | Finite rigid stabilizers => virtually free or virtually solvable. H wr Z test dead; remains open. |
| D-B | CLOSED (as D4) | Virtually solvable exponential growth => Breuillard–de Cornulier + finite-index transfer => exponential classes. |
| D-C | GOAL | Infinite rigid stabilizers and not virtually solvable => type-rich. Conditional support route needs H1 linear support, H2 routing/Cover, H3 fractal, H4 effective Grigorchuk lemma, H5 exponential sphere type variety. |
| Route D package | GOAL | D-A′ + D-C give S'', which with D3/D4/D6 gives T for level-transitive finite-state automaton groups; non-level-transitive case remains a separate gap. |

## 8. Open-gate board (one row per unproved premise)

| Gate | Exact missing statement | Closes | Active fork |
|---|---|---|---|
| A-O1 | Ball-local cycle-type supply at radius `R` for non-solvable non-virtually-free towers: corrected target `t=Ω(R)` positive-density localized types or `Ω(R)` markers at `O(R)` cost (RA23–RA28). | Route A | paused: A7 |
| A-O2 | Branch-group replacement for linear Cover: shallow-window positive-density supply or `A=1` localization (RA28). | Route A | paused: A7 |
| A-O3 | **D′-NF:** `δ(k)=O(k^2)` (or polynomial) along a subsequence excluding virtually free groups. | Route A | paused: A8 |
| A-O4 | **S′-NF:** type-poor non-virtually-free exp-growth group is solvable. | Route A | Route A4/A7 |
| A-O5 | Effective `L1′`/restricted-Burnside rate `T_*(r,S,d)`; RA29/RA31 exact reformulations, RA35 bypasses p-group linear-Cover branch; remaining all-actions/multi-prime/branch rates open. | Route A | A6 follow-up (paused) |
| A-G5 | Unbounded-exponent `p`-group / regular-like level actions; A4 closed toolkit, remaining A4-G1..G4 rates/Cover/derived depth. | Route A | A4 follow-up (paused) |
| B-G1 | Radius growth `f_{W_m}(2m+2)>=p f_{W_m}(2m)` or positive-density combined shell split `A_new+A_split`; RB30 odometer shows finite-state alone insufficient. | Route B1 | B5 follow-up (paused) |
| B-G2 | Inverse-expectation/density lower bound; RB23/RB27/RB29/RB31 routes need short-conjugator control or subexp composite `N_glob`; W3 shows girth insufficient. | Route B2 | B5 follow-up (paused) |
| B-G3 | Uniform centralizer/addressing/residual-loss control. | Route B2 | B5 follow-up (paused) |
| B-G4 | Subexponential moving-level worst-case lift `M_{0,s}` or bottom class mass; RB33 shows `N` alone insufficient; average `f0/fs` is exact average SD rate. | Route B1/B2 | B5 follow-up (paused) |
| C-MH1′ | Metric access / saturation-avoiding levels with exp layer-ball mass. | Route C | Route C4 |
| C-MH2a | Ball-local fusion defect inequality `log d_N(L)-log F_N(R)>=cR`. | Route C | Route C4 |
| C-MH2b | Collision/chief-layer/class-function exponential term. | Route C | Route C4 |
| D-A′ | Finite rigid stabilizers => VF or VS. H wr Z test dead (D2-2); remains open. | Route D | D2 follow-up (paused) |
| D-C | Infinite rigid stabilizers + not VS => type-rich; H-local/H5 criterion isolated (D2-9). | Route D | D2 follow-up (paused) |
| D-intrans | Extend structure argument beyond level-transitive groups; section quotient Q_x not necessarily level-transitive/self-similar. | Route D | D2 follow-up (paused) |
| F8-G1res | Analytic monomial sparse templates and small-prime/composite support extensions (G1-D′ itself is closed for odd prime m>=17 plus m=11,13). | F8 (residual G1) / shared G3e-O3 | Route G1g |
| F8-G2 | Full extra-state class budget r<=16 (q11 386 roots), q9 derived-invisible H9!=1 sector, q11 exact classes/long relators, unsaturated q5 edge. | F8 | Route G2f |
| F8-G3 O1..O8 | Stage-1 structural `g_3`/alphabet threshold, slack `M`, decorated orbits, delayed inflation, small-rank p-groups; after G3f: O6 non-finite delayed exclusion, O8 residual class-2/γ3 delay, O1/O7 structural threshold, O2 M, O4 splitting. | F8 | Route G3g |

## 9. Assembly recipes (coherent full theorem)

### Recipe T-A (Route A)
1. If `G` is type-rich, distinct cycle types are distinct conjugacy classes; done.
2. Assume type-poor. If `G` virtually free with exponential growth, RA4 (free products) gives exponential classes; if solvable with exponential growth, Breuillard–de Cornulier + Gromov gives exponential classes.
3. If not virtually free, need open gates A-O1/A-O2/A-O3 + L1′ (A-O5) and S′-NF (A-O4): type-poorness + ball-local type supply + D′-NF forces `ell_n` bounded; trivial intersection of level stabilizers gives `G` solvable (RA1). Done.

### Recipe T-B1 (radius growth)
Prove B-G1: `f_{W_m}(2m+2)>=p f_{W_m}(2m)` for all large `m` (or positive-density levels with RB21.2). RB8/RB3 then gives `f_{W_n}(2n)>=p^{n-m0}`, and RB7/transfer gives exponential conjugacy growth of `G`. Done.

### Recipe T-B2 (typical fiber / tower rate preservation)
Prove B-G2/B-G3 density or inverse-expectation bound along geometric radii, and B-G4 subexponential `∏Λ_i` at moving levels (RB17). RB10/RB13/RB19 + RB7 gives exponential classes of `G`. Done.

### Recipe T-C (scaled diagonal)
Prove C-MH1′ + C-MH2a or C-MH2b: geometric radii `R_j`, levels `n_j`, and one nonabelian screen term `>=e^{cR_j}` (equivalently SD `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}`). RC2-2/RC2/RC3-4 gives exponential classes at all large radii. Done.

### Recipe T-D (structure trichotomy)
Prove corrected D-A′ (finite rigid stabilizers => VF or VS) and D-C (infinite rigid stabilizers + not VS => type-rich), giving S'' so every level-transitive exponential-growth group is VF, VS, or type-rich. VF uses D3, VS uses D4, type-rich uses D6. Non-level-transitive groups need separate handling.

### Recipe F8
F8 requires **G1-D′ [CLOSED] + remaining residual G1 templates/small-prime/composite cases if in scope + G2 gates + G3 gates (G3e-O1..O8)**. The G1f-C proof and G1f-F certificates close G1-D′ and all odd-prime m>=17 plus m=11,13; no F8 conclusion is claimed until all residual open gates close. F8 alone does not yield T; promote via Recipes T-A/B/C.

## 10. Corrections / withdrawn claims ledger (must not be cited as proved)

| Item | Correction |
|---|---|
| Cor 25.3 `D13` | Withdrawn: direct check `ord(Y_2)=4`, criterion fails; costs one class above `E_P=10`. |
| Theorem 58 item 5 | Restored full Cor 43.1 sum over all `D`, not only `D≠1`, for arbitrary normal kernels. |
| Lemma 56 display | Added ceiling in `ceil(t_F^N(B)/o_N)`. |
| Theorem 62 / Lemma 46 wording | Collision screen and class-function tuple bound are distinct; combine by max, do not say "subsumes". |
| Theorem 64 base | Base is computable Cor 53.3 screen, not unknown exact affine orbit count. |
| Theorem 66 step 4 | Requires `Q` a quotient of an `m`-ary level quotient for Cor 28.5 simple-section pool. |
| Cor 44.1, 45.1 | Denominator corrected to `|H_i/K_i|=|G/N_i|`; do not replace `|H_i|` by `o_i` inside centralizer term. |
| Lemma 43 / Cor 43.2 wording | `r=1` means class-size preservation/one point per `K`-coset, not uniqueness of `G`-class over `Q`-class. |
| Cor 47.1 | Holds for all finite groups via `|[x]_Q|<=|Q′|`. |
| G2b-2 | Nonabelian `H^q` alone does not force image order `>=22/18`; only actual image order `>=17` clears. |
| G2c-2 small-order lists | Old lists `{2,4,8,10,16}`, `{2,4,6,8,12,16}`, `{2,4,8,16}` are supersets; G2e-2 sharpens to q5 `{2,10}`, q9 `{2,6}`, q11 `{2}` using `exp(J_2)|2q`. |
| G3-A/G3-C | No `d(Q)<=16` from normal generation; order bounds apply to generator images, not all quotient elements. |
| G3c-1 | `ell<=3` branch is bounded-length conjugacy, **not** word-redundancy if conjugator contains state; `S_3` counterexample; use G3d-5 avoiding form. |
| G3b rerank range | 114/120 cores have `E_cl 24..85`; 6 order-54 non-stage1 cores have `E_cl=6`. |
| G1-D original claim | Was false at `m=13`/`m=11` shifts; replaced by G1f-C (all odd primes `m>=17` and all proper `T`) + G1f-F certificates for `m=11,13`. |
| RA7 | Replaced `T`-th smallest `S`-smooth number by divisor-bounded `N_S(T)`, `M_S(T)`, `E_S(T)`. |
| RA13.1 | Ordered support-pattern encoding is false; cycle types depend on multisets. |
| RA15 threshold | Earlier claim `t=R^α` or `t=cR/log R` suffices for `exp(cR)` with `k=R` is FALSE: only positive-density `t=Ω(R)` suffices; corrected by RA24/A5. |
| RA7 exponent set | RA31 refines `E_S(T)` to `Ω_S(T)` using `Ω(exp H)≤T-1`; keep `T_*^Ω`/`M_{r,S}` for multi-prime S. |
| A4-8 level-quotients | `p`-group level quotients do NOT imply G is a torsion p-group (Bellaterra `C2*C2*C2` VF with 2-group quotients; odometer `Z` with cyclic p^n quotients); retain VF branch in automaton p-quotient case. |
| RA17 | Word-ball count bound corrected to `(2r+1)^R` (not `(2r)^R`). |
| RA21.1 / D′ | Unqualified D′ cannot hold with virtually free Bellaterra if its `O(n)` bit pattern persists; use **D′-NF**. Old Bellaterra `Theta(sqrt n)` extrapolation withdrawn. |
| RB12 | `L_i` with `b_D` is a wrong/superseded quantity for sharp tower control; use RB17 `Λ_i=max t_D`. |
| B4/B5 point fibers | Product `∏N_i` overcounts composite point fibers; use RB29 `N_{0,s}^{glob}` in P3''. `M` is not bounded by `N_glob` alone (RB29.7 class-mass factor needed). |
| RB17 injective case | `L_i=max_D min(|K_i|,|B_i∩D|)`; equals raw max class-fiber only if `|B_i∩D|<=|K_i|` for max class. |
| RB22 girth | Need `girth>2R0` (avoid words length `<=2R0`), not `>2R0-1`, for free radius-`R0` ball. |
| RC2-1 Lemma 7 | Lemma 7 is a threshold abelian generator-order statement; no general `ord(x)<=2R` bound. |
| RC2-MH | Sufficient for T through proved screens, not logically equivalent to T without an actual `E_cl` lower bound. |
| G3c-3 / D29 | D29 is a counterexample under tight budget alone (finite/root-cover, stage-failing), not a non-finite-window survivor. |
| G3e-5 restriction | Raw `S_j→S_{j-1}` restriction need not be injective; `g_{j-1}<=g_j` follows by lifting effective actions. |
| G3e non-finite equivalence | `non-finite <=> G_m never ≅P` is false; only `non-finite => G_m not≅P` (G3f-A1). |
| Cor G3-E nonabelian generator orders | Generator-image order bounds <=16/<=9 in nonabelian p-group quotients are false/unsupported (D64 order32 E_cl=11); keep Frattini/rank and cyclic abelian consequences. |
| G3 pure numerical stage evidence | q11 pure-V tight E=16, g=2, all stage numerical conditions but finite stabilization: no purely numerical proof of g_3>=3 or P-independent threshold without non-finiteness. |
| Route A2 L1` / Cover | Linear Cover fails for branch groups by RA18; bridge requires D′-NF and ball-local Step-1. |
| G2d / G3e scope | Exhaustive finite computations apply exactly to stated families (q=5 H-section masks, q=11 two-state tight, D_m boundary m=5..29); do not promote to general extra states or all primes. |
| Route D old (A) | `finite rigid stabilizers => virtually free` FALSE: lamplighter (exponential, solvable) and Z^2 3-state automaton (polynomial) have trivial rigid stabilizers. Replace by D-A′. |
| D2 H wr Z test | The suggested finite non-solvable `H wr Z` D-A′ test is impossible: `H wr Z` is not residually finite and cannot act faithfully on a rooted tree (D2-1/2). |
| Route D old (B) | `virtually solvable = solvable` FALSE (finite non-solvable extensions); use virtually solvable and D4. |
| Route D rigid-stab step | `finite rigid stabilizers => finite level stabilizers` FALSE (odometer/lamplighter); `St(n)=prod rist(v)` false. |
| Route D support injection | Distinct support patterns do NOT inject into cycle types; cycle type is multiset of local types. Bounded local variety gives only `exp(O(sqrt R))`; earlier positive-density `t_l>=2` exponential claim withdrawn. |

## 11. Ledger maintenance

- Every new lemma goes into §2/§3/§4/§5/§6 with one status and its dependency/role.
- Every new open gate gets a §8 row; mark closed with date and replacement lemma IDs.
- Every correction goes into §10 immediately when an audit finds an error.
- Assembly recipes §9 are updated only when a proved/conditional premise changes; never insert a GOAL as a premise.
- Keep this file, `docs/analytic_proof_worklog.md`, `docs/lemma_audit_2026-12-16.md`, `docs/proof_programme_status.md`, and `docs/no_automata_survives_dashboard.md` synchronized.
