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
  (`E_cl 24..85`), uniform-ball Shannon 90/90, g3 threshold data,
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
