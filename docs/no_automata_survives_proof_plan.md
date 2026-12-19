# Proof plan: ladder to the no-automata-survive theorem (2026-12-17)

This document states the target theorem, the lemma ladder already built,
the missing goal lemmas, and how the blocks combine. Epistemic labels:
**PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL/EMPIRICAL**,
**CONJECTURE/GOAL/HEURISTIC**.

## Target theorems

### T (asymptotic theorem, atlas notes)
No finite-state automaton group of exponential word growth has
subexponential conjugacy growth. Equivalently, no finite-state automaton
is a counterexample to "exponential word growth implies exponential
conjugacy growth"; equivalently no finite-state automaton survives the
asymptotic sieve stages 1 (exponential growth), 2 (type-poor ball), 4
(class-poor ball). Stage 3/level-class budget is heuristic only.

### F_8 (finite-window theorem, worklog)
For a finite-state Mealy automaton in the stage-1 unsaturated,
non-finite window (`beta>0.6`, `|B_8|/|B_7|>1.5`, `s<1/2`, level growth
non-finite), the level quotient satisfies
`E_cl(B_8) >= 17`, equivalently `h_exact >= log(17)/8 > 0.35`.

**Logical relation.** F_8 is a fixed-radius, finite-window certificate /
sieve theorem (the stage-4 shadow). It is **not by itself** T. To obtain
T from finite-window algebra one needs either the structural dichotomy
S' (Route A), the radius-growth / typical-fiber theorem (Route B), or a
scaled/uniform-in-R promotion and diagonal transfer (Route C).

## The proved ladder

### Level 0: definitions
Tree automorphisms, level quotients `G_n`, symmetric word ball `B_R`,
`E_cl^G(B)`, `f_G(R)` (number of G-classes met by `B_R`), cycle types,
type-poor/rich, saturation, root output group `P=G_1`.

### Level 1: universal word-ball inequalities — PROVED
- **L1 + transfer principle:** for `pi:G->Q`, `pi(B_R(G))=B_R(Q)` and
  `E_cl^G(B) >= E_cl^Q(pi B)`; hence `f_G(R) >= f_Q(R)`.
- **L2–L8:** central additive lift, abelian elimination, saturation-center,
  pigeonhole/collision/centralizer, R=8 consequences, abelian
  generator-order bound, collision lifting.
- **L9–L13:** corrected coset affine-orbit correspondence, coset-incidence,
  split-extension affine-orbit formula, linear-action orbit lower bound,
  single-coset/T-coset incidence.
- **L14–L15:** reduced-generator invariance; relative-entropy T-coset
  ladder.
- **L30:** abelian quotient image witness (`E_cl^G(B) >= |pi(B)|`).
- **L33 (PROVED):** central-series ball bound (telescoped Lemma 2): for
  nilpotent `G`, `E_cl^G(B) >= 1 + sum_i (|B_{i-1} cap Z_i/Z_{i-1}| - 1)`;
  class-2 corollary `>= |pi_{G/G'}(B)| + |B cap G'| - 1`. Clears
  nilpotent/p-group quotient families when the bound reaches 17.
- **L34 / Cor 34.1 (PROVED):** upper-central-series reduction for
  arbitrary finite quotients plus Frattini-quotient screen for p-group
  quotient families (`E_cl^Q(B)>=|pi_{Q/Phi(Q)}(B)|`), alongside the
  central-series and class-2 derived screens.
- **L35 / Cor 35.1-35.2 (PROVED):** normal-kernel additive lift
  `E_cl^G(B) >= E_cl^Q(pi B)+c_N(B)-1`; derived-subgroup screen
  `E_cl^H(B)>=|pi_{H/H'}(B)|+c_{H'}(B)-1` for arbitrary finite H; and
  normal-series additive bound `E_cl^G(B)>=1+sum_i(c_i-1)`, which
  unifies Lemmas 2/19/33/34 and clears any quotient with a normal
  series whose layer class counts sum to >=17.
- **L36 / Cor 36.1 (PROVED UNDER HYPOTHESES):** fixed-point-free affine
  quotient formula `E_cl^Q(B)=n_nonid(B)+o_0(B)` for `Q=M semidirect H`
  with `phi(h)-1` invertible for `h!=1`; clears any such quotient family
  when the nonidentity-H-class count plus identity M-orbit count is
  `>=17`.
- **L38 / Cor 38.1 (PROVED):** general abelian-kernel extension ball
  bound for arbitrary actions (including unipotent/non-fixed-free and
  non-split cocycles):
  `E_cl^E(B) >= o_0(B) + sum_D ceil(b_D/(|H| tau_{h_D}))`, screen at
  `>=17`.
- **L39 / Cor 39.1 (PROVED):** joint quotient class-pair bound
  `E_cl^G(B) >= |{([pi_1(b)],...,[pi_s(b)])}|`; clears direct/subdirect
  product quotient families when the tuple count (or product class
  count on product balls) reaches 17.
- **L40 / Cor 40.1 (PROVED):** class-function tuple bound
  `E_cl^G(B) >= |{(f_1(pi(b)),...,f_r(pi(b)))}|` for characters, orders,
  centralizer sizes, cycle types; clears any quotient family whose
  class-function tuple takes `>=17` values on the ball image.
- **L41 / Cor 41.1 (PROVED):** kernel-orbit class-size bound
  `c_N(B)>=ceil(|B cap N| |Z(N)|/|G|)` and
  `E_cl^G(B)>=E_cl^{G/N}(pi B)+ceil(|B cap N||Z(N)|/|G|)-1`; screens
  nonabelian normal-kernel quotient families with large center/ball
  intersection.
- **L42 / Cor 42.1 (PROVED):** sharpened kernel-orbit bound
  `c_N(B)>=ceil(|B cap N| |C_G(N)|/|G|)` (dominates L41 since
  `Z(N)<=C_G(N)`) and centralizer-weighted normal-series bound.
- **Cor 33.2 / central-series remark (PROVED):** lower-central-series
  bound for nilpotent quotients (class 2 recovers Cor 33.1); any central
  series `[N_i,G] subset N_{i-1}` gives a proved screen, take the max.
- **Cor 33.3 (PROVED):** lower exponent-p (Jennings) central series
  bound `E_cl^Q(B)>=1+sum_i(|pi_{Q/P_{i+1}}(B) cap P_i/P_{i+1}|-1)` for
  finite p-group quotients; third independent p-group screen capturing
  power layers.
- **L43 (PROVED):** residual-loss class-fiber identity
  `|[g]_G cap gK|=[S_{G,K}(g):C_G(g)]=:r`, constant over the `K`-cosets
  over `[pi(g)]_Q`, and `|[g]_G|=r|[pi(g)]_Q|`, `1<=r<=|K|`; exact
  cloud/level fiber bookkeeping.
- **Cor 38.2 (PROVED):** per-coset refinement
  `E_cl^E(B) >= o_0(B)+sum_{D!=1} max_{h in D} ceil(b_h/r_h)` using the
  exact class-fiber size `r_h<=|M|` from Lemma 43.
- **Cor 43.1 (PROVED):** general quotient coset-fiber screen for any
  normal kernel `K`: `E_cl^G(B) >= sum_D max_{q in D} ceil(b_{D,q}/r_D)`
  with exact class-fiber `r_D<=|K|` from Lemma 43.
- **Cor 43.2 (PROVED):** central-kernel fiber formula
  `r_{G,K}(g)=|{[x,g]:x in G} cap K|<=|K cap G'|` and
  `|[g]_G|=r*|[pi(g)]_Q|`; `K cap G'=1` implies exact conjugacy lifting.
- **L44 / Cor 44.1 (PROVED):** kernel class-fusion bound
  `c_N(B)>=ceil(d_N(B)/|G/N|)` with `d_N(B)` the number of internal
  `N`-classes met by `B cap N`; nonabelian kernel screen and layer
  bound `E_cl^G(B)>=E_cl^{G/N}(pi B)+ceil(d_N(B)/|G/N|)-1`.
- **L45 / Cor 45.1 (PROVED):** sharpened fusion factor
  `o_N=[G:N C_G(N)]<=|G/N|`: `c_N(B)>=ceil(d_N(B)/o_N)`; unifies with
  Lemma 42 and sharpens nonabelian layer terms.
- **L46 (PROVED):** normal-series layer class-function bound
  `t_i<=c_i`, `E_cl^G(B)>=1+sum_i(t_i-1)` with per-layer max against
  centralizer/fusion bounds; imports Lemma 40 into normal series.
- **L47 / Cor 47.1 (PROVED):** quotient class-size screen
  `E_cl^Q(B)>=ceil(|B|/M)` and class-2 p-group corollary
  `E_cl^Q(B_Q)>=ceil(|B_Q|/|Q'|)`; clears when `|B_Q|>16|Q'|`.
- **L48 (PROVED):** split cyclic-by-abelian exact formula
  `E_cl^E(B)=o_0+sum_j o_j` with `o_j` C_r-orbits on `M/T_j`, and
  lower bound `>=ceil(|B_0|/r)+sum_{j!=0}ceil(|B_j|/(tau_j r))`.
- **L49 (PROVED):** power-map/equivariant class-function screen
  `E_cl^Q(B) >= |{(f_{i,j}(w_i(b)))}|` for `w_i(x)=x^m` etc.; includes
  power-order and power-centralizer profiles.
- **L50 (PROVED):** kernel-plus-quotient class-function lift
  `E_cl^G(B) >= c_N(B)+t_F(B)-1` for class-function tuples `F` on `G/N`;
  combines with kernel bounds from L42/L45 into a unified screen.
- **L51 (PROVED):** internal class-function fusion screen
  `d_N(B)>=t_F^N(B)`, `c_N(B)>=ceil(t_F^N(B)/o_N)`, and
  `E_cl^G(B)>=t_Q(B)-1+ceil(t_F^N(B)/o_N)`.
- **L52 (PROVED):** class-function-stratified class-size bound
  `E_cl^Q(B)>=sum_u ceil(|B_u|/M_u)` over `F`-tuple strata; sharpens
  Lemma 47.
- **Cor 52.1 (PROVED):** stratified kernel-plus-quotient lift
  `E_cl^G(B) >= c_N(B)-1 + sum_u ceil(|B^Q_u|/M_u)`, combining
  Lemma 35 with Lemma 52 and kernel bounds L42/L45/L51.
- **L53 (PROVED):** abelian-by-abelian extension exact affine-orbit
  formula `E_cl^E(B)=sum_h o_h(B)` for any `1->M->E->H->1` with
  `M,H` abelian; lower bound `>=sum_h ceil(|B cap C_h|/(tau_h |H|))`.
- **L54 (PROVED):** Sylow-product class-tuple screen for finite
  nilpotent quotas: `E_cl^Q(B)>=#` distinct tuples of Sylow classes,
  and `>=prod_p E_cl^{Q_p}(B_p)` on product balls.
- **L55 (PROVED):** abelian-root commutator screen
  `E_cl^{G_m}(B_8)>=E_P+q_comm`; tight `E_P=16` excludes abelian-root
  nonabelian candidates, and commuting states force `G_m` abelian
  (`E>=122`).
- **L56 (PROVED):** lifted root-normal-subgroup screen for `N=pi^{-1}(R)`
  (`R normal in P`): `E_cl^{G_m}(B)>=E_cl^{P/R}(pi_{P/R}(pi B))+c_N(B)-1`;
  root-derived preimage specialization `R=P'`.
- **Cor 47.2 (PROVED):** extraspecial/small-derived class-2 p-group
  screen `E_cl^Q(B_Q)>=max(ceil(|B_Q|/|Q'|), |pi_ab(B_Q)|+|B_Q cap Q'|-1)`.
- **L57 (PROVED):** direct-power/wreath-base internal class screen for
  normal `N≅A^r`: `E_cl^Q(B)>=E_cl^H(pi B)+ceil(d_N(B)/o_N)-1` with
  `d_N` coordinate `A`-class tuples and `d_N>=prod E_cl^A(B_i)` on
  product balls.
- **Thm 58 / Cor 58.1 (PROVED synthesis):** quotient-family master
  screen combining all ten proved quotient-level bounds; a surviving
  quotient counterexample must have every screen value `<=16`.
- **Cor 53.1 (PROVED):** exact class-2 affine-translation formula
  `E_cl^Q(B)=sum_h o_h(B)` with classes over `h` = cosets of
  `B_h={[x,x_h]}<=Q'`; lower bound `|B cap M|+sum_{h!=1}ceil(n_h/|B_h|)`.
- **Cor 53.2 (PROVED):** stratified class-2 coset screen using class
  functions on `M/B_h`; `o_h>=max(ceil(n_h/|B_h|), t_h)`.
- **L59 (PROVED):** level-tower class-fiber factorization
  `|[g]_{G_m}|=|[g_1]_{G_1}| prod_{i=2}^m r_i(g_i)` with exact Lemma 43
  indices `r_i<=|K_i|`; `r_i=1` all levels = exact conjugacy lifting.
- **L60 (PROVED):** stratified Cauchy-Schwarz collision screen
  `E_cl^Q(B_u)>=|B_u|^2/Sigma_u`, sum over `F`-strata; reduces to L52
  under a max-class-intersection cap.
- **Cor 60.1 (PROVED):** stratified collision kernel-plus-quotient lift
  `E_cl^G(B)>=c_N(B)-1+sum_u |B^Q_u|^2/Sigma_u` combining L35/L60.
- **L61 (PROVED):** internal collision-fusion screen
  `d_N(B)>=sum_u |(B cap N)_u|^2/Sigma_u^N` and
  `c_N(B)>=ceil((1/o_N) sum_u ...)`, yielding
  `E_cl^G(B)>=E_cl^{G/N}(pi B)-1+ceil((1/o_N) sum_u ...)`.
- **Thm 62 (PROVED):** normal-series collision-layer bound
  `E_cl^G(B)>=1+sum_i(ceil((1/o_i) sum_u |(L_i)_u|^2/Sigma_{i,u})-1)`
  over any normal series; subsumes L46/L61/layer screens.
- **L63 (PROVED):** short kernel-word tariff: for words `W` of length
  `<=8` with `pi(w)=1`, `E_cl^{G_m}(B_8)>=E_cl^Q(pi B)+q_W` where
  `q_W` is the number of distinct kernel classes represented.
- **Cor 53.3 (PROVED):** metabelian quotient exact formula: since
  `Q'` and `Q/Q'` are both abelian, Lemma 53 applies to every finite
  metabelian `Q`, giving exact affine-orbit class count and the
  ceiling screen `sum_h ceil(|B cap C_h|/(tau_h |Q/Q'|))>=17`.
- **Thm 64 (PROVED):** recursive derived-series screen for all finite
  solvable quotients (base abelian/metabelian, peel abelian derived
  layer with L35 and L42/L45/L51/L61 kernel bounds).
- **L65 (PROVED):** quotient center-saturation bound
  `E_cl^Q(B_Q)>=ceil(|B_Q||Z(Q)|/|Q|)` and prime-index normal-subgroup
  lift `E_cl^Q(B_Q)>=|pi_{Q/N}(B_Q)|+c_N(B_Q)-1`.
- **Cor 28.5 / Thm 66 (PROVED):** radical-semismple decomposition:
  solvable radical `R=rad(Q)` kernel bounded via Thm 62 + L45 + L35;
  radical-free quotient screened by Thm 58; composition factors confined
  to the finite simple-section pool of subgroups of `S_m`.
- **Thm 67 (PROVED):** chief-series recursive screen
  `E_cl^Q(B)>=1+sum_i(c_i-1)` with chief layers elementary abelian or
  `S^k`; layer bounds from L42/L51/L57/L61.
- **Cor 16.1 (PROVED):** root-prime-support reduction: all primes of
  every `G_m` and quotient divide `|P|`; `p`-group root gives p-group
  quotient families where all p-group screens apply (GS 3-group case).
- **Cor 35.4 (PROVED):** abelian-quotient lift
  `E_cl^G(B)>=|pi_{G/N}(B)|+c_N(B)-1` for `G/N` abelian; subsumes
  derived/Frattini/cyclic-quotient screens with kernel class terms.
- **L68 (PROVED):** abelian-root ball-image screen
  `E_cl^{G_m}(B_8)>=|B_8(P)|`; surviving abelian-root candidates need
  `|B_8(P)|<=16`, root orders `<=16`, and `q_comm<=16-|B_8(P)|`.
- **Routes A/B/C report (2026-12-17):** see
  `docs/agent_routes_ab_report.md`; added RA1 (PROVED bounded ell_n iff
  solvable), RA4/RA5 (conditional S'/D'->T), RB1-RB3 (conditional
  transfer/radius-growth/T), RC1 (scaled promotion needed); open goals
  A-G1..G5, B-G1..G4, C-G1..C-G2.
- **G3 fork report (2026-12-17):** see `docs/agent_g3_state_alphabet_report.md`;
  G3-A tight-budget normal-generation collapse (audited; no d(Q)<=16),
  G3-B twin alphabet bound/dichotomy, G3-C class concentration;
  computational audits of 120 rerank/459 census/g3>=5 probe/twin deletions.
- **G2 fork report (2026-12-17):** see `docs/agent_g2_delayed_kernel_report.md`;
  G2-P1 kernel transfer homomorphism `Phi:J->C_q` (PROVED),
  G2-P2 short-relator normal-generation reduction (PROVED), G2-C
  exhaustive inversion-parity check q=5,9,11 (COMPUTATIONAL); remaining
  relation-module generation and derived-invisible-kernel gaps listed.
- **G1 fork report (2026-12-17):** see `docs/agent_g1_sparse_orbit_report.md`;
  G1.1 root-only dihedral stabilization, G1.2 delayed kernel word `R^m`,
  G1.3 `D_m` root ball baseline; computational min LB 16 at m=11
  exceptions, >=17 for m>=13 samples; G1-D general cycle-splitting
  conjecture listed.
- **G3 follow-up report (2026-12-17):** see `docs/agent_g3b_report.md`;
  G3-D elementary-abelian order>=17 screen, Cor G3-E quotient rank and
  p-group generator bounds, G3-F tight-budget conjugate-state witness
  dichotomy, G3-G high-g3 reduction; computational audits recorded.
- **Cor 69 (PROVED):** surviving abelian quotients uniformly bounded:
  `|A|<=2^16*3^4*5*7*11*13`; no prime >=17, explicit p-rank/exponent
  bounds.
- **Cor 70 (PROVED):** nilpotent quotient Frattini/rank bounds:
  `|Q_p/Phi(Q_p)|<=16`, `|Q/Phi(Q)|<=720720`, `d(Q)<=4`, no primes
  >=17.
- **Cor 69.2 (PROVED):** abelian quotients have exponent dividing
  `lcm(1..16)=720720`, `d(A)<=4` (max p-rank), cyclic quotients order
  `<=720720`.
- **L71 (PROVED):** central state-generator images in any quotient
  have order `<=16` (17 central powers would give 17 singleton classes).
- **Cor 71.1/71.2 (PROVED):** `|B_8(Q) cap Z(Q)|<=16`; central direct
  abelian factors obey Cor 69 bounds.
- **G3c follow-up report (2026-12-17):** see `docs/agent_g3c_report.md`;
  G3c-1 tight-budget state-separation tariff, Cor G3c-2 bounded
  conjugator tariff, Theorem G3c-3 D29 regular-action counterexample to
  any unconditional g3 threshold (stage-1/non-finite essential),
  G3c-4 computational decorated-orbit insufficiency.
- **G3d follow-up report (2026-12-17):** see `docs/agent_g3d_report.md`;
  G3d-1/G3d-2/G3d-3 collapse lemmas, Cor G3d-4 non-finite constraints
  `g3<=|P|/2`, diameter>=3, girth>8, G3d-5 minimal-generator conjugate
  delay; V4/D29 computational audits.
- **G2b follow-up report (2026-12-17):** see `docs/agent_g2b_report.md`;
  G2b-3 kappa homomorphism for arbitrary state sets, G2b-1 q=11
  two-state relation-module generation certificate, G2b-2 17-power
  abelian tariff (audit-corrected scope); residuals extra roots/q=9/
  derived-invisible.
- **G1-D follow-up report (2026-12-17):** see
  `docs/agent_g1d_report.md`; G1d-A/B/C and Theorem G1d-D (PROVED)
  clear singleton `T={0}` template for m>=11; G1-D correction (m=13
  cosingleton LB16, m=11 shifts LB15-16) and revised G1-D' goal
  (m>=17; m=11,13 via abelianization); G1d-E conditional at m=11.
- **G2c follow-up report (2026-12-17):** see `docs/agent_g2c_report.md`;
  G2c-1 odd kernel abelian/2-kernel, G2c-2 small-order exception lists;
  explicit derived-invisible H^q examples q=5,9,11 killed by class
  screens (q5 E=29, q9 LB28, q11 LB20), correction that derived-
  invisible H^q exists.
- **G1e follow-up report (2026-12-17):** see `docs/agent_g1e_report.md`;
  G1e-A/B/C analytic cycle-type lemmas, Theorem G1e-D all singleton
  shifts cleared m>=13, Theorem G1e-E GAP abelianization certificates
  for m=11,13 low cases; residual general multi-support m>=17 and
  cyclic/affine/monomial families.
- **Thm 72 (PROVED conditional disjunction):** T follows from any of
  Route A package, Route B1 radius-growth, Route B2 typical-fiber T, or
  Route C scaled diagonal SD; F8 is the R=8 slice requiring G1-D', G2,
  G3 plus scaled promotion. See `docs/no_automata_survives_dashboard.md`.
- **Route A follow-up report (2026-12-17):** see `docs/agent_routeA_report.md`;
  RA6 bounded-exponent collapse, RA7 divisor-bounded type/order bound
  (audit-corrected), RA8 no infinite automaton group has uniformly
  bounded level cycle-type counts; L1'/D'/S' remain open.
- **Route B/C follow-up report (2026-12-17):** see
  `docs/agent_routeBC_report.md`; RB5 two-sided transfer, RB6 ball
  multiplicity, RB7 geometric propagation, RB8 shell/diagonal criteria,
  RB9 T=>classes, RC2 SD=>T, RC3 conditional converse.
- **L37 / Cor 37.1 (PROVED UNDER HYPOTHESES):** non-split extension
  version: for any extension `1->M->E->H->1` with abelian `M` and
  fixed-point-free induced `H`-action, `E_cl^E(B)=n_nonid(B)+o_0(B)`;
  clears split and non-split/cocycle-twisted affine quotient families
  with the same `>=17` screen.
Role: quotient witnesses, orbit/entropy lower bounds, sieve inequalities.

### Level 2: Mealy / self-similar structural constraints
- **L16–L24 (PROVED, audited with caveats):** root prime recursion;
  finite collapse (`K_2=1 => G_m~=P`); root-image ball reduction; kernel
  tariff and relator-delay criterion; template rigidity; abelianization
  invariant/splitting; derived-kernel/inversion reduction; orbit-parity
  obstruction (with stated composite-`q`/relation-module caveats).
- **L25–L27 (PROVED, audited):** section-subgroup stabilization
  criterion; pure-V/involutive-section tariff (tight-budget qualification);
  section-state relator delay (`F(T)->P` normally generated by short
  relators); zero-budget word lifting / state and inert-letter reductions;
  tight-budget fiber conjugacy and short kernel-product rigidity.
- **L28 (PROVED):** composition-factor alphabet barrier: every
  composition factor of every subgroup of `G_n` is a factor of a subgroup
  of `S_m`; `A_k` factor forces `k<=m`; `m<=4` solvable; fixed alphabet
  has a finite simple-section pool.
- **L29 (PROVED, external restricted Burnside theorem):** bounded level
  exponents are impossible in an infinite finitely generated branch group;
  bounded-exponent Burnside family excluded.
- **L31–L32 (PROVED; heuristic parts labelled):** twin-orbit alphabet
  compression and finite `(g,|P|)` alphabet bound; large-state rigidity
  and abelian-quotient collapse under tight zero excess (`E_cl=E_P=16`).
Role: these turn automaton structure into class tariffs, delay
conditions, quotient-family exclusions, and state/alphabet compression.
They assemble into **Theorem D (PROVED as a normal form)**:

> Any counterexample to F_8 must simultaneously have: class-poor root
> action P; nonzero kernel/section-state kernel delayed past word length
> 8 (in the tight budget); all proper quotients class-poor; no inert/twin
> padding; section-state subgroup with nontrivial `L_2 cap J_2`; delayed
> derived kernel invisible to the `C_{q^2}` abelianization split or an
> explicit abelianization/cycle-type split witness.

### Level 3: finite-window sieve / certificates
- **Theorem A (PROVED):** proper quotient witness `E_cl^Q >=17` implies
  `E_cl^G(B_8)>=17`.
- **Theorem B (PROVED):** abelian exclusion.
- **Theorem C (PROVED, bounded computational):** exhaustive canonical
  cores over `(A,S) in {(2,2),(2,3),(3,2)}`; ORDER_BOUND cores excluded
  explicitly, not silently.
- **COMPUTATIONAL/EMPIRICAL:** atlas 26 stage-1 unsaturated exact cases
  (`E_cl 27..256`), 44 census cores (`E_cl>=36`), 120 rerank cores
  (114 with `E_cl 24..85`; 6 order-54 non-stage1 with `E_cl=6`), uniform-ball Shannon 90/90, g3 threshold data,
  section-subgroup audit (70/70), twin-compression check.

### Level 4: residual goals of F_8 (currently OPEN)
To prove F_8 it suffices to prove the following three **GOAL** lemmas;
together with Theorem D they eliminate every residual branch:
- **G1 (sparse large-orbit class splitting) — GOAL.** For root actions in
  sparse large-orbit families (dihedral/cyclic/affine rank-one/monomial),
  distinct decorated moving orbits/columns (Lemma 31) or nonconstant
  sections force at least `17` classes on `B_8`, or force level-2
  stabilization via Lemma 25. This closes the large-alphabet single-orbit
  case and the empirical `g_3<=4` threshold.
- **G2 (delayed section/derived kernel elimination) — GOAL.** In a
  class-tight non-finite candidate, a nontrivial element of
  `L_2 cap J_2` requiring section-state words of length `>=9` (or a
  derived delayed kernel word of length `>8`) cannot remain invisible:
  either its relation module produces an abelianization split (generalizing
  the `C_{q^2}` obstruction) or it generates a short derived class in
  `B_8`. Includes the relation-module generation check and composite `q`.
- **G3 (effective state/alphabet bound) — GOAL.** Under the tight or
  general budget, prove a universal bound on `g_3` / effective alphabet
  `A` beyond the proved compression/rigidity statements (Lemma 31/32),
  or a structural dichotomy reducing any large-`(S,A)` counterexample to
  G1/G2.
Once G1–G3 are proved, Theorem D has no surviving branch and F_8 follows.

## Level 5: from F_8 to T (three alternative closure routes)

### Route A: structural dichotomy S' / derived-length D' (atlas notes)
Chain (labels):
1. **Type-rich => exponential classes — PROVED trivially:** classes
   met >= cycle types met.
2. **Assume type-poor.** Need **S' (GOAL):** type-poor finite-state
   automaton group of exponential word growth is virtually free or
   solvable. Ingredients:
   - **L28 (PROVED)** fixed alphabet bounds simple factor degree by m;
     **L29 (PROVED)** excludes bounded-exponent Burnside regular-like
     level actions for f.g. branch groups.
   - **L1'/L1'' (GOAL):** automaton-specific few-cycle-type /
     regular-like dichotomy (unbounded-exponent p-group case remains).
   - **D' (GOAL):** derived-length dichotomy: solvable (`ell_n` bounded)
     or `ell_n >= c sqrt n` infinitely often; Bellaterra attains the
     sharp equality at `c sqrt n`; GGS/Grigorchuk slopes known in
     literature.
   - **L3 closure (PROVED conditional on uniform bound):** bounded
     `ell_n` => `G^{(D)}=1` by trivial intersection of level stabilizers
     => solvable.
3. **Virtually free exponential growth => exponential classes — PROVED
   (literature free products); solvable exponential growth => not
   virtually nilpotent by Gromov => Breuillard--de Cornulier gives
   exponential classes — PROVED (literature).**
Thus Route A closes T once S'/D' goals are proved. Remaining open core:
type-poor neither virtually free nor solvable.

### Route B: transfer + radius-growth / typical fiber T (atlas notes)
1. **Transfer principle (L1) — PROVED:** `f_G(R) >= f_Q(R)`; reduce to
   finite wreath level quotients `W_n`.
2. **Class supply (PROVED from class formula):**
   `log k(W_n) >= D_{n-1}(log k(B_n) - log|W_{n-1}|/D_{n-1})`.
3. **GOAL B1 (radius-growth lemma):** `f_{W_m}(2m+2) >= p f_{W_m}(2m)`
   for an absolute `p>1`; with transfer/induction gives
   `f_{W_n}(2n) >= p^n` and exponential growth. Measured p=3.0,4.86,5.70.
   OR **GOAL B2 (typical fiber density T):** at least `e^{-delta R}`
   (`delta<beta`) of the ball lies in exact-invariant fibers of size
   `poly(R)`; transfer gives `e^{(beta-delta-o(1))R}`.
4. Supporting **GOAL** inputs: local centralizer genericity/density
   product; length control / addressing cost bound; cloud residual-loss
   exact fiber recursion is **PROVED** identity but length-graded version
   is the gap.
Route B closes T once the radius-growth/T lemma and length control are
proved.

### Route C: scaled finite-window promotion (worklog bridge)
- **GOAL C:** prove a uniform-in-radius version of F_8:
  `E_cl^{G_n}(B_R) >= exp(c R)` (or a diagonal lower bound
  `f_{W_n}(2n)>=p^n`) for stage-1 exponential-growth level quotients in
  the unresolved residual. Combined with transfer/L1 this gives T.
- F_8 (fixed R=8) is the base/benchmark and sieve certificate; Route C
  asks to promote the same finite-level arguments along `R=cn`.

## Assembly diagram (proved vs goals)

```
L1..L15, L30 (PROVED)
        |  quotient monotonicity, orbit/entropy, abelian witness
        v
L16..L24 (PROVED) + L25..L29 (PROVED) + L31..L32 (PROVED)
        |  Mealy constraints, tariffs, alphabet/state compression
        v
Theorem D (PROVED normal form)  --- requires ---> G1, G2, G3 (GOALS)
        |                                               |
        v                                               v
      F_8 (finite-window sieve/F_8 certificate)
        |
        +-- Route C: scaled uniform F_R (GOAL) --------+
        |                                              |
        +-- Route A: S' / D' dichotomy (GOALS) <-------+--> T (full theorem)
        |   + literature: vfree/solvable => exp classes
        |
        +-- Route B: transfer (PROVED) + radius-growth/T (GOALS)
            + cloud residual-loss (PROVED identity; length gap GOAL)
```

## Milestones (next pushes)
1. **Close the finite-window residual:** attack G1 (sparse-orbit
   class-splitting; uses Lemma 31 and depth-3 cycle types), G2
   (disabled/derived delayed kernel relation module, abelianization),
   G3 (effective state/alphabet bound using Lemmas 25-32); audit every
   new lemma and label status.
2. **Structural route:** push S'/D' items (L1', unbounded-exponent
   p-group case, derived-length D') using atlas data/GGS/Bellaterra.
3. **Fiber/transfer route:** push radius-growth lemma and typical fiber
   T / length-graded residual loss / addressing cost.
4. Keep the four labels per lemma and update this plan whenever a goal
   moves to proved or a counterexample forces a revision.

- **Route A2 report:** see `docs/agent_routeA2_report.md` (RA9-RA12).

- **Route C2 report (2026-12-17):** RC2-1..RC2-6 uniform-in-R screens, scaled condensation, abelian quotient polynomial obstruction `|B_R(A)|<=(2R+1)^r`, elementary abelian uniform bound, nonabelian-locus theorem; exact open bridge RC2-MH (geometric `R_j`, levels `n_j`, `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}`).
- **G2d report (2026-12-17):** G2d-1 odd-kernel rank cap `<=2q` independent of extra states; G2d-2 root-class LB 8/13/16 and q=11 tight rigidity; G2d-3 exhaustive q=5 H-section theorem (all 510 short-valid masks E_cl>=17, 112 derived exact 29). Open extra states/q9/q11.
- **Route B2 report (2026-12-17):** RB10 inverse-fiber identity; RB11 ball-local lifting multiplicity; RB12 tower product sandwich; RB13 exact criterion; RB14 residual-loss formula; RB15 length-graded addressing bound. Open target-radius growth and uniform L_i/centralizer bounds.
- **G1f report (2026-12-17):** G1-D′ CLOSED. Theorem G1f-C proves E_cl^{G_3}(B_8)>=17 for all odd primes m>=17 and every nonempty proper T via homomorphism `phi_T=Phi∘tau:G_3->Z/m`, `phi_T(R)=|T|`, using 17 powers R^j. Exhaustive m=11,13 low cases (503) cleared by GAP abelianization certificates; m=17 census no cases below 17. G1f-A/B/D/E proved; monomial analytic family still GOAL.
- **Route C3 report (2026-12-17):** RC3-1 depth lower bounds; RC3-2 exponential word growth forces exponential commutator-ball mass `|B_R|<= (2R+1)^r |B_{2R}∩Q'|`; RC3-2a class-2 separating levels close T; RC3-2b lamplighter shows nonabelian kernel not forced; RC3-3 abelian derived-subgroup fusion bound; exact open fusion defect `F_N(R)=d_N(L)/c_N(L)`; RC3-6 lamplighter SD under normal-form hypotheses.
- **G3e report (2026-12-17):** G3e-1 tight `g_3=g_1<=|P|-1`; G3e-2 `|B_1(P)|<=|P|/2`, `g_3<=|P|/2-1` (`(|P|-2)/4` if no inverse pairs); G3e-3 `|B_8|<=|B_4(P)|^2`, `|B_4(P)|>=12`, `g_3>=2`; G3e-4 slack injection modulo `M`; G3e-5 level-m twin compression + P-independent orbit count. Corrections: G3c-1 ell<=3 = bounded conjugacy not word-redundancy (S3); rerank range 114 cores 24..85 + 6 non-stage1 E=6. D_29 boundary sharpness.
- **Route B3 report (2026-12-17):** RB16 additive shell inequality `f_H(B')-f_H(B)>=f_Q(πB')-f_Q(πB)`; RB17 tower sandwich with `Λ_i=max t_D` (replaces defective RB12 `L_i`); RB18 residual-loss tower; RB19 inverse-expectation equivalence and density strictness; RB20 product obstructions; RB21 exact shell criterion and target pairs (3.44,5.25,6.02); RB22 finite-window girth obstruction/P1-P3. B-G1..B-G4 still open.
- **Route A3 report (2026-12-17):** RA13-22 added: wreath cycle formula/multiset collapse (ordered support patterns collide); RA14/15 conditional depth/multiset encoding; RA16 counterexamples to `|B_R|/R` and `O(R)` support; RA17/19 Cover basics; RA18 branch-cover obstruction; RA20 delta(k) reformulation of D'; RA21 p-group derived-length bound; RA21.1 Bellaterra conditional refutation of unqualified D'; RA22 solvable Aut(T_n) bound. Corrected bridge needs D'-NF (exclude virtually free) and ball-local handling for branch groups.

- **Proof ledger (2026-12-17):** `docs/proof_ledger.md` is the authoritative table joining proved results, conditional gates, open obligations, assembly recipes for T/F8, and corrections.
- **Route D report (2026-12-17):** corrected trichotomy `S''` (VF, VS, or type-rich) ⇒ T for level-transitive groups. Proved D1-D14 incl. VF/VS class-rich, type-rich⇒classes, Z^2/lamplighter refute finite-rist=>VF, support-pattern injection false, bounded local variety gives exp(O√R). D-A dead -> D-A' open; D-C open; non-level-transitive case open.
- **Route B4 report (2026-12-17):** RB23 point-fiber/density transfer with `N_B`; RB24 global lift `M`/P2_global; RB25 finite-state moving-rate obstruction; RB26 shell split `A_new+A_split` and positive-density sharpness; RB27 free-group poly-fiber density/conditional transfer; RB28 residual-loss counterexample/P3'. B-G1..B-G4 open.

- **Route A5 report (2026-12-17):** RA23 level-localized moved-point encoding; RA24 multiset multiplication and threshold correction (only t=Ω(R) positive density for exp(cR); R^α, R/logR withdrawn); RA25 bounded-activity section mass; RA26 p-group spectrum cap; RA27 LS/pure-swap obstruction; RA28 branching localization/local-Cover trade-off. O1/O2 remain open.
- **G3f report (2026-12-17):** G3f-1 tight delayed-kernel equivalence; G3f-A1 non-finite equivalence correction; G3f-A2 nonabelian p-group generator-order correction; G3f-3/4/5 rank elimination/abelianization/class-2 quotient reduction; G3f-7/8 M cap/truncated presentation; q11 pure-V tight E=16 finite-stabilizing example shows numerical constraints insufficient.

- **G2e report (2026-12-17):** G2e-1 root-class tariff; G2e-2 exp(J2)|2q and small-order lists q5 {2,10}, q9 {2,6}, q11 {2}; G2e-3 q11 tight extra roots 615->386; G2e-4 q9 Z/9 module rank19 vs18 and mod3 witness; G2e-5 q9 H-section split; G2e-6 q5 order-10 finite E=16 edge. Open full extra-state budget/q9 derived-invisible/q11 classes.

- **Route A4 report (2026-12-17):** A4-1..A4-11 finite p-group toolkit, W_n exact cycle-type theorem `τ(W_n)=b_p(p^n)` (log Θ(n²)), stable p-group `T_*(r,p,d)` non-effective, universal L1' false via regular W_n; A4-8 correction: p-group level quotients ≠ torsion p-group (Bellaterra/odometer), retain VF branch; conditional Cover+p-L1'+p-D' closure. Open A4-G1..G4.

- **Route B5 report (2026-12-17):** RB29 composite point-fiber N_glob/P3''; RB30 shell formulas and odometer A_split=0 counterexample; RB31 free-product poly-fiber/Bellaterra; RB32 W3/W4 long-conjugator; RB33 moving M; B-G1/B-G2/B-G4 remain open.

- **Route D2 report (2026-12-17):** D2-1/2 nonabelian H wr Z not residually finite/no rooted-tree action (kills test); D2-3 finite rist eventually trivial; D2-4 partial D-A'; D2-5..9 support subadditivity/H1 failures/Cover/H-local; D2-10..12 partial non-level-transitive reduction; open D-A',D-C,D-intrans.

- **Route A6 report (2026-12-17):** RA29 min tau=o(H) regular action; RA30 o=2 classification; RA31 Ω-exponent refinement/T_*^Ω; RA32 p-group order sharpening; RA33/34 explicit metabelian/fixed-d bounds; RA35 p-group linear-Cover bypass ell=O(log n) under D'-NF. Restricted Burnside rate remains open for general/multi-prime/branch.

- **Route C4 report (2026-12-17):** C4-1 fusion identities; C4-2 metabelian finite-group exponential F_N counterexample; C4-3 torus lamplighter polynomial fusion; C4-4/5 conditional NF-n lamplighter fusion/access `c<ln2/4`; C4-6 naive disjoint addressing exp(O√R). C-MH gates sharpened but open.

- **G1g report (2026-12-17):** G1g-A lifted section-sum homomorphism dihedral order d^2 closes all odd supports d>=5 (all odd primes m>=5); residual d=3 m=3c; G1g-B monomial d>=6 root classes (d>=17 analytic, 6..16 certificates), d4,5 standard LB19; G3e-O3 mostly closed, residual dihedral d3/decorated.

- **G3g report (2026-12-17):** G3g-1/2 mealy section-descent, new short kernel depth bounds, tight inflation depth, O6 old-lift wording correction; G3g-6 section-state g=1,2 dichotomy; G3g-7 root-multiplicity M bound/injective M=1; G3g-4/5/9/10 class-2 census and inert non-splitting; G3 open.

- **G2f report (2026-12-17):** q9 binary all 117 short relators trivial + G2f-1 H^d splitting 13+k; q9 full sections rotation exact/V sampled; q11 72 roots reduce to elementary 2-kernel, 38 module-failure comp; q5 finite order10 edge excluded by window; open universal all-2^18 q9, q11 2-kernel/multiple extra states, q5 unsat edge.

- **Route A8 report (2026-12-17):** RA29 increment bound; RA30 order-bit constraints (binary D'-NF forces double-exp bits; Bellaterra VF failure); RA31 branch inclusions no rate; RA32 commutator-depth recurrence => linear delta conditional; D'-NF refined O3a-d.

- **Route A7 report (2026-12-17):** A7-RA29 depth-marker obstruction; A7-RA30 no A=1 localization; A7-RA31 p-group partition cap; A7-RA32 LTS/LTS-mult/WS exact conjectures; O1/O2 reduced, alternatives killed.

- **Route B6 report (2026-12-17):** RB34 free/free-product shell theorem under FC; RB35 W3/W4 FC failure R1/massive merge; RB36 M≤N_glob Fmax and exponential free max fibers; B-G1/B-G2/B-G4 open.

- **Route C5 report (2026-12-17):** C5-1 critical-depth outer fusion polynomial; C5-2 conditional SD; C5-3 double defect; C5-4 shared path; C5-5 Basilica access delay; C5-6 cyclotomic finite-group exponential-ball linear-class obstruction; C-MH open.

- **Route D3 report (2026-12-17):** D3-1 general nonabelian wreath obstruction; D3-2 diagonal subdirect normal form; D3-3 tame D-A'; D3-5 depth1 regular-branch localization; D3-6 multiset wall for D-C; D3-7/8 partial D-intrans; open.

- **Route C6 report (2026-12-17):** C6-1 prime-smoothness/Zsigmondy obstruction to cyclotomic transitive layers fixed alphabet; C6-2 max-fibre/collision criterion; critical-depth ball growth/growing M_N computational; C-MH open.

- **G1h report (2026-12-17):** G1h-A closes all odd dihedral m≥3 via Psi=(Phi2,chi) E_cl(B5)≥18; G1h-B even d≥3 closed; G1h-C even d=2 N criterion N≥9; monomial d4,5 wider screens; residual even d2 N=8/uniform monomial/G3e decorated.

- **G2g report (2026-12-17):** G2g-1 pair-sum; exhaustive size-9 + 800 pair cert -> q9 binary family CLOSED for all H9!=1 masks (262,140); q11 2-kernel visibility/5 probes; q5 acyclic finite-tower theorem; residual q11 derived-invisible/multiple extras, q5 cyclic edge.

- **Route B7 report (2026-12-17):** RB37 M1/M2/M3 shell mechanisms; RB38 ball sandwich N_glob; RB39 centralizer-orbit max-fiber obstruction; RB40 moving-M lower anchor; B-G1/B-G2/B-G4 open.

- **Route A9 report (2026-12-17):** A9-RA33 CSP branch reduction St(r)≤K'; named branch statuses; a2t_0a03 solvable length3 classified; a2t_a15 log pattern computational; RA36 subsequence/all-k; D'-NF refined.

- **G2h report (2026-12-17):** q11 shared dim21 B_HM samples; q5 cyclic probes none edge; q9 discrete I/M V-rank0 samples; exact-class restated. No universal theorem.

- **G1i report (2026-12-17):** G1i-A 8|N even d2; G1i-B closes even m>=4, standard dihedral all m>=4; monomial d4,5 finite obstructions/screens; G3e-O3 scope clarified.

- **Route D4 report (2026-12-17):** D4-1/2 section/cycle-product budget; D4-3 multiset wall for cycle products; D4-4 binary Goursat; D4-5 fake finite kernels; D4-6 pro-2 section obstruction; open D gates.

- **Route C7 report (2026-12-17):** C7-1 diameter+entropy reduction; C7-2 unipotent rank bound supercritical outer fusion; critical-depth ball/inner M_N/M_Q data; open diameter/M_N/M_Q.


- **Route A10 report (2026-12-17):** A10-RA37 conditional infinity of a2t_a15 via return-word root permutations (verified k≤6); A10-RA34 infinite-abelianization obstruction to `St(r)≤K'` (Basilica); slow-order atlas survey and tiny derived tables; CSP/solvability/VF and all-`k` invariant open.


- **Route B8 report (2026-12-17):** RB41 two-level M2 shell bound and W3/W4 R8→10 data; RB42 exact short centralizer balls and Fmax lower bounds; RB43 word-rate-gap exclusion of fixed W1 bottom (window) and moving W_{D-1}/W_{D-2} candidates; RB44 centralizer-explosion necessary condition for uniform subexp max fiber; B-G1/B-G2/B-G4 open.


- **Route D5 report (2026-12-17):** growth correction Grigorchuk/FG intermediate; D5-1 type-poor ⇔ subexp new sphere types (H5=D-C); D5-3 depth-1 localization/multiset wall insufficient; D5-4/D5-5 tame just-infinite + diagonal subdirect normal form; D5-7 a2t_0a03 section closure loops to G; D-C, D-A′, D-intrans open.


- **Route D6 report (2026-12-17):** GS3/Hanoi finite new-sphere counts; free assignment multiplicity non-realizable; Basilica infinite-index obstruction; just-infinite reduction (infinite abelianization⇒Z; finite-abelianization non-solvable diagonal required for D-A′ counterexample); local transitivity criterion D6-6 and ternary spine-orbit lemma D6-7; D6-D proposed GOAL; D gates open.


- **Route B9 report (2026-12-17):** RB45 centralizer rate inequality and W commuter finite checks; RB46 injective collapse of two-level moving-bottom fibers (general `≤min` withdrawn, corrected product sandwich); RB47 exact W4 absorption U=37,674 and M2/M3 profiles; gates open.


- **Agent G1j report (2026-12-17):** exact metabelian/semidirect conjugacy criterion (PROVED, validated regular D3); regular D_m m5..13, alternative D5 pair, non-twin decorated two-orbit cases all exact E_cl≥20 in window; monomial d4,5 bit-constant/random screens no high-ratio low-pair table; uniform all-table/general generating/O4 GOAL.


- **Route A11 report (2026-12-17):** a2t_a15 SLP root period k≤16/24 (unproved); PROVED a3t_22a finite order48, a3t_d50e infinite solvable length3; a3_cafed quotient of VF open; binary linear-ell candidates; CSP lower bounds r≥4/3/3; Basilica WB-R candidate.


- **Route B10 report (2026-12-17):** corrected composite fiber sandwich; five-token TI reduction of `[X,W]=1` verified D≤30; exact shell recurrence `Δf_D=Δf_{D-1}+E_lift+M1+M2` with W2-W4 components resolved; immediate two-level fibers small in tested models; gates open.


- **Route A12 report (2026-12-17):** a2t_a15 depth-2 collision; a3_cafed no short relator; GS3/FG higher-level order checks; Basilica abelianization 2^n finite data; D′-NF open.

- **Route C8 report (2026-12-17):** ball domination/subexp diameter obstruction; saturation-avoiding hierarchy H1-H4; abelian p-layer and bounded-class fusion bounds (C8-3 proof patched); nonabelian M_N/M_Q/branch bounds and abstract wreath obstruction; chief-layer criterion conditional on log|G_n''|=o(R); C6/C7 collision direction corrected.


- **Route B11 report (2026-12-17):** PROVED RB51 `[X_D,W_D]=1` all D via parity section induction; RB52 successive universal centralizer commuters at lengths10,11,12; RB53 fixed-radius cumulative shell identity and diagonal obligation.


- **Route B12 report (2026-12-17):** RB54 all-D commutation of V,Z, four-generator coverage of W2 R12 commuters; RB55 free-deficit bound for immediate two-level fibers; RB56 fixed-radius restatement; gates open.


- **Route A13 report (2026-12-17):** a2t_a15 parity law (all-k reduces to Q_fixed=0, checked k≤6); a3_cafed length≤10 search zero hits; GS3 r=3 level4 finite containment true only; FG/Grig open; Basilica WB-R open.


- **Route C9 report (2026-12-17):** C9-1 subexp H2/H3/H4 obstruction; C9-2 lamplighter H3/H4 failure under NF-n; C9-3 just-infinite branch refutation of log|G_n''|=o(R); C9-4 ball-local chief bound; C9-5 supercritical exponent correction; C gates open.


- **Route D7 report (2026-12-17):** D7-1 realizability obstruction; Basilica B_n' generator data; D7-3 finite-abelianization D-A′ reduction; a2t_a15 spine/parity finite audit; D gates open.


- **Route A14 report (2026-12-17):** a3_cafed non-injective (ABC)^4=1 proper quotient of infinite P; a2t_a15 Q_fixed 3-state formula; CSP/Basilica finite data; D'-NF open.


- **Agent G1k report (2026-12-17):** PROVED odd-m two-orbit decorated D_m closure, odd D_m transitive action classification, regular Rsub/reflected coset E_cl≥17 all odd m≥5; monomial d4,5 and regular rows screens COMPT; even-m/arbitrary T/general O4/uniform monomial GOAL.


- **Route A15 report (2026-12-17):** P≅D8 *_C2 (C2×C2) virtually free non-solvable; G strict quotient of P via exact (ABCAB)^4=1; ell=3 through n=8; a2t_a15 Q_fixed/CSP/Basilica unchanged.


- **Route D8 report (2026-12-17):** faithful GS3/Hanoi level6 sphere windows; Basilica B_n' finite distortion data; 29-sweep D-A' scan; a2t_a15 aggregate period-2 parity profile k≤6; D gates open.


- **Route A16 report (2026-12-17):** reduced-P search to syllable10 no new relators; P2 unclassified; a2t_a15 transducer hierarchy 3^n; CSP/Basilica unchanged.


- **Route C10 report (2026-12-17):** C10-1 entropy-dilution barriers; C10-2 conditional separating-depth H2-o/H3 criterion; C10-3 ball-local inner-defect bound; Basilica level5 G'' ratio .375; C gates open.


- **Route B13 report (2026-12-17):** RB57 exact W2 centralizer structure/index108; RB58 free-deficit monotonicity/stabilization depth and drop bound; RB59 class monotonicity/fixed-R stabilization; B gates open.


- **Route D9 report (2026-12-17):** level6 witnesses; Basilica conjugate failure; abstract coset-tree counterexample to D-A′ without finite-state (SL(3,Z)); Q_fixed balanced/parity k≤7.


- **Route C11 report (2026-12-17):** C11-1 approximate-kernel H2-o criterion; C11-2 solvable derived-layer constraint o_{Q'}>1; C11-3 Basilica G'' Ω(2^n) conditional weak branch; C gates open.


- **Route D10 report (2026-12-17):** a3_cafed finite-state D-A′ candidate data; aggregate parity profile not closed under F; D gates open.


- **Route B14 report (2026-12-17):** RB60 length13 commuters/index3; RB61 kernel-girth equivalence; RB62 conditional diagonal class-stabilization criterion; B gates open.


- **Agent G1l report (2026-12-17):** even-m two-orbit decorated closure; multi-orbit projection/O4 closure; regular Phi_2 order≥9 closure and d=1; monomial adversarial screens; residual exceptions/generating pairs/non-orbit columns open.


- **Route A17 report (2026-12-17):** reduced-P syllable12 search; a3_cafed level9 order2^14 ell3; a2t_a15 parity k≤10; CSP/Basilica unchanged.


- **Route A18 report (2026-12-17):** a3_cafed level11 ell3, reduced-P syllable13 no new relators; richer descriptor conflict; CSP/Basilica unchanged.


- **Route C12 report (2026-12-17):** lower-central stratification, second-moment H2-o, solvable o_{Q'}=2 family, unconditional Basilica weak branch; C gates open.
- **Route B15 report (2026-12-17):** R14 commuter census/index3 persistence, relator/kernel girth sandwich RB64, RB65 restatement; B gates open.


- **Route B16 report (2026-12-17):** RB66 all-D R13 commutation, R15 light probe, RB67 girth sandwich, RB68 restatement.

- **Route D11 report (2026-12-17):** a3_cafed structural recursions, finite kernels, depth-2 descriptor conflict; D gates open.


- **Route C13 report (2026-12-17):** fixed-stratum scaling obstruction, small strata masses, Basilica n2 kernel/collision test, small p-group o_N search; C gates open.


- **Agent G1m report (2026-12-17):** regular exception certificates; exhaustive D5 two-reflection pairs; G1m-A automatic orbit preservation/O4 reduction; G1m-B monomial root-ball ratio reduction to kernel≤16 branch.


- **Route A19 report (2026-12-17):** a3_cafed structural St(1) with K not metabelian but ell(G)=3 open; a2t_a15/CSP/Basilica unchanged.


- **Route B17 report (2026-12-17):** RB69 universal commuter product bound 6448 at R50 and γ<β/2 criterion; 45/119 R14 lifting failures; B gates open.


- **Route C14 report (2026-12-17):** C14-1 o_{Q'}≥p² for finite p-groups; C14-2 single-stratum reduction; H2/realization open.


- **Route A20 report (2026-12-17):** a3_cafed W=[U,V]∈G'' nontrivial, finite G_n'' elementary abelian 2^{n-3} through n9/ell3 through n11; G''≤St2; abelianity/infinity open.


- **Route B18 report (2026-12-17):** RB71 centralizer short-ball upper bounds and D_δ bounded ⇒γ=0; exact W2/W3 full centralizer orders; B gates open.


- **Route C15 report (2026-12-17):** C15-1 p=2 o=4 module reduction, C15-2 shallow-stratum obstruction; H2/realization open.


- **Agent G1n report (2026-12-17):** G1n-A kernel-branch equivalence/finite tables; G1n-B level-truncation lifting closes striking D5 decorated table; random regular mod-M certificates; remaining GOAL.


- **Route A21 report (2026-12-17):** G''≤St(3); finite diagonal depth-3 sections D_{n-3}; conditional DIAG3 gives ell(G)=3.


- **Route B19 report (2026-12-17):** exact g2=3,g3=5; RB75 lift obstruction and cost census; B gates open.


- **Route B20 report (2026-12-17):** RB77 exact commutator image/fixed kernel, cycle recurrence, centralizer extension D2,3, short-ball kernel-product bound; B gates open.


- **Route C16 report (2026-12-17):** C16-1 p=2 o=4 dim2-4/full order256 scan; C16-2 exponential factor requirement; H2/realization open.


- **Agent G1o report (2026-12-17):** monomial kernel-branch audit/hypothesis K; m4 regular exhaustive d2 mod8, m5 d5 sample; decorated D5 level2 quotient closures; remaining GOAL.


- **Route C17 report (2026-12-17):** C17-1 unique dim2 module for p=2 o=4; C17-2 separating-depth criterion and C13-3 correction; C gates open.


- **Route C18 report (2026-12-17):** residual dim2 square constraints; depth11 Basilica quotient ball 7545 not certified exact; C gates open.


- **Route D12 report (2026-12-17):** conditional H_N ⇒ a3_cafed virtually solvable; GS3 alternating family nonexponential; a2t_a15 cycle-type period-2 fails level6.


- **Route B21 report (2026-12-17):** correction to B20 commutator image formula; D4 centralizer surjectivity; exact K2^α short ball; B gates open.


- **Route A22 report (2026-12-17):** exact partial diagonal sections and commutator identities; finite n≤13 structural pattern; ord_n(AB) evidence; G'' abelianity/infinity open.


- **Route D13 report (2026-12-17):** PROVED a3_cafed normalizes abelian XOR translation subgroup T and G/T quotient D∞ ⇒ G'''=1, solvable length≤3, satisfies D-A′; resolves main finite-state D-A′ candidate.


- **Route B22 report (2026-12-17):** RB82 sparse K2/K3/K4 balls and R5 centralizer bound45; RB83 D5 kernel-power lifts; B gates open.


- **Route B23 report (2026-12-17):** RB85 D5 centralizer surjectivity (349 lifts), RB86 K4-6 trivial≤R20; B gates open.


- **Route B24 report (2026-12-17):** RB88 D6 kernel-power lifts; RB89 h_j intervals; B gates open.


- **Route A23 report (2026-12-17):** MAJOR PROVED a3_cafed structural theorem D_m=H_m order2^m ⇒ G infinite, N=<<S>> abelian, G/N dihedral, G'' abelian, G'''=1, ell(G)=3, DIAG3 all n. a3_cafed fully resolved.


- **Route B25 report (2026-12-17):** MAJOR PROVED all-D centralizer surjectivity RB91 and exact centralizer order recursion; remaining short-ball/girth/shell open.


- **Route B26 report (2026-12-17):** RB94 section localization, RB95 lamplighter probe; B gates open.


- **Route B27 report (2026-12-17):** RB97 segment dichotomy, RB98 X_D cycle spectrum; B gates open.


- **Route A24 report (2026-12-17):** MAJOR PROVED a2t_a15 infinite via all-k Q_fixed=0 (T_a²=id + 48-state portrait lemma + RA37); solvability/VF/type still open.


- **Route B28 report (2026-12-17):** RB100 counting obstruction, RB101 lamplighter girths; B gates open.


- **Route D14 report (2026-12-17):** small-sweep D-A′ candidates have infinite rigid stabilizers; GS3 explicit rigid element; a2t_a15 transient level rigid kernels; D gates open.


- **Agent G1p report (2026-12-17):** F8 REFUTED as stated (8 D3 two-reflection counterexamples E_cl=16, non-finite); monomial K/K' refuted; regular orbit exhaustion and D3 exhaustive screens; repaired F8 hypotheses needed.


- **Route A25 report (2026-12-17):** a2t_a15 proved ell(G)≥5; finite structure n≤8; solvable/VF/type open; CSP/Basilica open.


- **Route B29 report (2026-12-17):** RB103 support localization, RB105 rate correction, RB104/106 exact data; B gates open.


- **Agent G1q report (2026-12-17):** diagnosis of D3 counterexamples; repaired F8-H8 (B4 injectivity/no kernel≤8) excludes counterexamples and |P|≤11; proof under F8-H8 remains GOAL.


- **Route A26 report (2026-12-17):** GS3 quotient reduction |G/G''|≤729 ⇒ St(3)≤G''; Basilica WB-R weak branch only monotone ell; binary a3 linear-ell candidates level7, classification open.


- **Route B30 report (2026-12-17):** PROVED RB107 D_δ logarithmic lower bound; RB108 relator-split short nonbase K_5^α length72<81; B gates open.


- **Route C19 report (2026-12-17):** PROVED C19-1 centralizer-of-subgroup class bound; small-level abelian enumeration; all-n mass/index, H2/o4/deep strata open.


- **Route D15 report (2026-12-17):** GS3 h∈G′ deep rigid copies; a2t_a15 two-level drop from T_a²=id; new candidate a3_094aa47880 rigid word; transient kernels levels4-8; D gates open.


- **Route B31 report (2026-12-17):** RB109 prime-power girth caps g_j≤L_j~e^j; RB110 exact support/orbit counts and j7 K7^α length632<729; RB111 RB108 templates o(R); RB112 D_δ,D_f logarithmic lower bounds and coefficient obstruction; B gates open.


- **Route D16 report (2026-12-17):** PROVED a2t_a15 trivial rigid stabilizers all-n (via D15-4), z involution, a3_094aa47880 all-n pro-2 and TgT=g^{-1}, GS3/Basilica infinite rigid stabilizers (conditional/proved); corrected D15 reversed-word orders; D gates open with a2t_a15 classification as sharp test case.


- **Route C20 report (2026-12-17):** PROVED C20-1 abelian-index lower bound exp(cR) for Basilica/Grig/GS3 (kills slow-index abelian branch), C20-2 centralizer-rate criterion, and C20-3 o_{Q'}≠4 ⇒ o_{Q'}≥8 for finite 2-groups; metric access/H2/deep/C12-3 open.


- **Route B32 report (2026-12-17):** PROVED RB113 universal length-18 relator in all W_j (R_def≤18; relator girth cannot bound g_j); RB114 packing/first-failure test; RB115 Theta(√R) class increment; RB116 negative search; B gates open.


- **Route A27 report (2026-12-17):** PROVED GS3 CSP St(3)≤G″ and FG r=3 CSP St(3)≤G″=K′ via Fox/metabelian SNF order81 certificates; Grigorchuk 128≤|G/G″|≤256 (St4/K′ open); binary a3 finite level8/branching data, classification open.


- **Route D17 report (2026-12-17):** PROVED a2t_a15 [z,y] order3 and quotient of virtually free HNN (injectivity open); corrected a3_094aa47880 exact orders g16/u128 (finite plateau), q_n rigid elements all n with finite certs n≤6; D-C open.


- **Route C21 report (2026-12-17):** conditional S1-S3 Basilica structure gives sharp rates and centralizer ball-fraction threshold (M5=8192 correction; upper gain≤5/12R); nonabelian A reduced to center; free lift excess nonconstant; conditional depth10 separates B8; S1-S3/ball access/H2 open.


- **Route B33 report (2026-12-17):** PROVED RB117 J(w)≤4|w|+4, law decidability, g_j≥ceil((j-4)/4), D_δ≤8R+5=O(R); RB118 conjugate fixed-point families large finite-level lower bounds; RB119 lamplighter shell ratio1; exponential girth/o(R) upper/shell open.


- **Route A28 report (2026-12-17):** PROVED Grigorchuk St(4)≤G″ (Lyndon SNF16, |G/G″|=128) and St(5)≤K′ (RS SNF64, optimal r5, St4 not≤K′); binary a3_b AB/AC infinite order all-n, a3_cc no all-n full cycle; all explicit CSP instances settled.


- **Route C22 report (2026-12-17):** PROVED all-n Basilica S1-S3 and bounded center |Z(N_n)|=4; C21 rates unconditional; exact G5 BFS all A5≤32 and excess max8; conditional E_k≤9 ⇒ positive rate; strict ball threshold/all-n E_k/H2/λ/deep/C12-3 open.


- **Route B34 report (2026-12-17):** PROVED RB120 RB118 product-sum expression o(R); RB121 sharper stability and h=2 local-identity lemma; RB122 small-X sector exp(o(R)) partial; arbitrary large-X K_j^α/shell open.


- **Route D18 report (2026-12-17):** PROVED a2t_a15 u²=1 (HNN not injective), corrected virtually free amalgam A=S3 *_<z> V4 (injectivity open); PROVED all-n a3_094aa47880 support depth q_n=2n+9 ⇒ infinite torsion rist(0) and G infinite; D-C open.


- **Route A29 report (2026-12-17):** PROVED both binary candidates infinite order, Z² subgroup, NOT virtually free, level-transitive all n; exact order recurrences; COMPT ell n≤9; solvability/all-n ell open; Basilica WB-R reduced to ell(P_n) bound (verified n4-7).


- **Route C23 report (2026-12-17):** COMPT CERT exact E4=4,E5=8,E6≥16 refutes uniform E_k≤9 at k6; new conditional A5-leaf Σ_{k≥6}E_k/2^k≤0.5 and average-excess Markov <0.2793 criteria; strict ball threshold/H2/λ/deep/C12-3 open.


- **Route C24 single-target note (2026-12-17):** GOAL; average lift-excess Markov gate not closed, no obstruction; elementary lift overheads2/0 only; word-metric/β-aligned representative input missing.


- **Route C25 hourly report (2026-12-17):** PROVED all-n |C_{N_n}(A_n)|=2^{E_n}, E_n/2^n→5/12, margin1/8 if centralizer-coset ball fraction ε<1/8; average criterion=limsup m_n/2^n<1; peeling/equidistribution open; C-MH2a sharply reduced not closed.


- **Route C26 hourly report (2026-12-17):** PROVED two-coset recursion, explicit γ_m powers ρ_m and flips τ_m, quotient bits rate1/24, μ lower bound; local cost heuristic only; C-MH2a ball access/open.


- **Route D27 hourly report (2026-12-17):** PROVED A=N⋊S3 (N=C2*C2*C2), ker⊂N, Γ-transducer orbit-in-S_m kernel equivalence; Conjecture Γ-transitivity all m would prove A→G injective and resolve a2t_a15 D-A′; open.


- **Route D28 hourly report (2026-12-17) — MAJOR:** PROVED Γ-transitivity all m via local-toggle families; no orbit in S_m; A→G injective; G≅S3 *_<z> V4 virtually free non-solvable; a2t_a15 resolves D-A′ positively (general D-A′ theorem open).


- **Route C29 hourly report (2026-12-17):** PROVED register budget, sharpened μ5 lower0.763954, low-distance S39 conditional criterion (loss0.0863<1/8, excess budget0.407R); C-MH2a open.


- **Route A31 hourly report (2026-12-17) — MAJOR:** PROVED all-n Basilica WB-R ell(G_{n+3})≥ell(G_n)+2, projection bound ell(P_n)≥ceil((2n-3)/3), ell(G_n)≥ceil(2n/3); A-O3 WB-R sub-target closed; binary/D′-NF open.


- **Route A32 hourly report (2026-12-17):** binary a3 supported elements not in G'; G',H not regular branch over selves; K≠H; conditional ell(R_n)⇒non-solvability; all-n classification open.


- **Route C30 hourly report (2026-12-18):** conditional b-weight scheduling+variance criterion; subset S26 minimax budgets; no all-n variance/lift bound or obstruction; C-MH2a open.


- **Route C31 hourly report (2026-12-18) — MAJOR:** PROVED λ monotonicity, explicit kernel words, β11≥18, λ11≥18>16 ⇒ depth10 separates B8 and certifies exact |B8(B)|=7545; all-n λ/H2 open.


- **Route A33 hourly report (2026-12-18):** PROVED all-n G_{n-1}'≤Q_n≤G_{n-1} for binary candidates; A32 hypothesis reduces to plateau levels; n7 data; all-n ell/solvability open.


- **Route C32 hourly report (2026-12-18):** signed b-invariant/c0≥2; ideal variance diagnostic; all-m SCHED/variance/C-MH2a open.


- **Route D29 hourly report (2026-12-18):** pro-2 power collapse, quantitative multiset lemma, simplified rigid involution P; GS3 local H5/Basilica/B'/missing local variety; D-C open.


- **Route B36 hourly report (2026-12-18):** RB127 orbit-support conditions/nonzero-E h4 o(T)/h4 E0 excludes66 patterns; RB128 refinement; B-G4 open; B35 audit pending.


- **Agent G1r hourly report (2026-12-18):** refutes literal level-local m=1 F8-H8 via A7 automaton; requires m≥2/global H8; H8 bounds/short-presentation criterion; safe R2 E_P≥17; delayed/tight branches open.


- **Route B37 hourly report (2026-12-18):** RB129 SCP+superlinear girth⇒D_f=o(R); SCP(C) bound +4; RB130 C≥5/16; Basilica finite shell ratios>1; B-G1 open.


- **Route B38 hourly report (2026-12-18):** RB138 exact-depth dichotomy (linear unchanged), girth⇒D_delta implication, BFS diagnostic; B-G2 open.


- **Route A34 hourly report (2026-12-18):** PROVED all-n S_n≥D_{n-2}' ⇒ell(Q_n)≥ell_{n-2}-1; A32 hypothesis verified n4-7; final plateau/solvability open.


- **Route C33 hourly report (2026-12-18):** C33-1 wreath lower-central uniserial; C33-2 o=8 exponential inner defect D_{2^s} wr C2; depth2 C12-3 instance; all-e/tower/deep strata open.


- **Route B39 hourly report (2026-12-18):** RB139 h4/h6 sector kills, nonzero-E fixed-h O(log²T), parity-law separation/conditional m(d); B-G4 open.


- **Route D30 hourly report (2026-12-18):** D30-1 binary section-surjective finite-rigid VF⇒VS; small scan; M1/M2/L1/L2 gaps; general D-A′ open.


- **Route C34 hourly report (2026-12-18):** mixed nonabelian A_n^mix center3/8 index64, centralizer rate5/12 ratio1/8; level5 witness; subexp [A:Z] center domination; C-MH2a open.


- **Route D31 hourly report (2026-12-18):** a3 finite-level commutator data; ordered-scrambler and moved-support commutator reductions; local H5 gap; D-C open.


- **Route A35 hourly report (2026-12-18):** p-group threshold/Burnside small data, beta(d) watershed, bounded-ell solvability, finite-abelianization obstruction, Cover/order dichotomy; A-O5/A-G5 open.


- **Route B40 hourly report (2026-12-18):** B40.2 centralizer filtration/B40.3 high-height collapse; B40.1 corrected/withdrawn; B-G3 reduces to kernel product-sum/low-window synthesis; open.


- **Route C35 hourly report (2026-12-18):** C35-1/C35-4/C35-5 and conditional C35-2; λ11∈[26,32], β_n≥2n+4; H2-o reduces to kernel-ball saturation; C-MH1' open.


- **Route D32 hourly report (2026-12-18):** D32-1/D32-2/D32-4 binary Goursat/Euler constraints, Bellaterra proper-K model, G≅index2 S/L² vanishing, profinite rigid lifting criterion; M1/M2/L1 open.


- **Route B41 hourly report (2026-12-18):** suffix lemma m(d)≥d-2, J≤2L+3, g_j≥(j-3)/2, D_δ≤4R+3; local stability sharp; B-G2 open.


- **Route A36 hourly report (2026-12-18):** all-n ell(G_n)≥1+floor(n/2) for both binary candidates; non-solvable and δ(k)≤2k; binary solvability closed; upper/exact and general D'-NF open.


- **Route G1s hourly report (2026-12-18):** cyclic-section invariant; explicit H8 non-finite delayed-kernel lifts (A9 E_cl≥582, PSL2(11) E_cl≥74); branch (i) nonempty/non-tight; F8-H8 open.


- **Route B42 hourly report (2026-12-18):** RB62 corrected: universal law r0 gives constant-fraction deficit c_R(F2)-L(R)≥εc_R(F2); L(R) shell needed; B-G1 open.


- **Route C36 hourly report (2026-12-18):** C33 |G3'| corrected; ternary Basilica cannot realize C12-3 e=2; tree-wreath orbit bound under tree alignment + product cube (exact-limit formula corrected); Q_s M_lc=8/C12-1 O(R); C-MH2b open.


- **Route D33 hourly report (2026-12-19):** Basilica B' 3-generated and bilipschitz to B (D29 localization-blocking corrected); regular coset action boundary; a3_094 support filtration; D-C open.


- **Route C37 hourly report (2026-12-19):** C^N_n abelian self-centralizing all n, C-MH2a margin 1/8→1/6, d_N5≥128, leaf subset threshold |S|≥17 under mean-lift hypothesis; C-MH2a open.


- **Route D34 literature D-C report (2026-12-19):** Fink branch-group bounds apply to Grigorchuk/GS3/Hanoi3 only subexp; multiset wall; literal D-C/local H5 needs exponential-growth hypothesis (Grigorchuk correction logged); D-C open.


- **Route D35 D-C push report (2026-12-19):** Basilica unique-ray section budget, type counts partition-like L≤14; if asymptotically exp(o(R)), corrected D-C refuted by Basilica; decisive test next.


- **Route D36 Basilica test report (2026-12-19):** positive-word Basilica subfamily subexp exp(O(log³R)); general cyclic word height lemma D36-H open; proving it refutes D-C via Basilica.


- **Route D37 report (2026-12-19):** D36-H proved via Φ; Basilica type-poor T_B≤exp(O(log³R)); REFUTES corrected D-C and A-O4/S′-NF. Route D S'' and Route A recipes need replacement.


- **Route C38 report (2026-12-19):** p-Basilica contraction gives λ11=λ12=32 exact, improved λ13-16 bounds, all-n exponential lower, explicit lifts W_k; C-MH1' open.


- **Route D38 literature report (2026-12-19):** D-A′ proved under literature hypotheses for ≤3-state binary trivial-Rist(1) stratum (16 types all VF/VS); general D-A′ open.


- **Route B43 literature report (2026-12-19):** Mishra infinite-girth non-translation; post-drop suffix bound L≥2d−8/2d−6; B38 qualification; B-G2 open.


- **Route A37 report (2026-12-19):** exact Basilica ell(B_n)=ceil(2n/3), δ_B=floor(3k/2)+1; Recipe T-A dead as stated; general D'-NF open.
