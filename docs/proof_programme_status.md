# Proof programme status snapshot (2026-12-16)

## Target

For finite-level automaton quotients with stage-1 exponential word growth,
certify `E_cl(B_8) >= 17` (equivalently `h_exact >= log(17)/8 = 0.3541`),
or find a counterexample.

## Generally proved lemmas / theorems

- **Lemma 1:** quotient monotonicity `E_cl^G(B) >= E_cl^{G/N}(pi B)`.
- **Lemma 2:** central additive lift
  `E_cl^G(B) >= E_cl^{G/H}(pi B) + |B cap H| - 1` for `H <= Z(G)`.
- **Lemma 3:** abelian elimination; abelian `E_cl = |B|`.
- **Lemma 4:** saturation-center bound `E_cl >= |B||Z(G)|/|G|`.
- **Lemma 5:** pigeonhole / collision / centralizer bounds.
- **Lemma 6-7:** R=8 size thresholds and abelian generator-order bound.
- **Lemma 8:** collision lifting under normal quotient.
- **Lemma 9 (corrected):** Q-class orbit lower bound with `c_D, rho_D`.
- **Lemma 10:** coset-incidence bound
  `E_cl^G(B) >= sum_D (1/c_D) sum_{z in D} r_z(B)`.
- **Lemma 11:** split-extension affine orbit formula
  `#G-classes over Q-class h = # C_H(h)-orbits on M/T_h` for
  `G=M semidirect H`, `T_h=im(phi(h^{-1})+1)`.
- **Lemma 12:** linear-action orbit lower bound
  `r >= 1 + ceil((2^v - 1)/|C|)`, yielding lower bounds on `K(G)`.
- **Lemma 13 / 13':** ball-side incidence and single-coset affine-orbit hit
  bounds; in a split extension `G=M⋊H`, every `G`-class over a quotient
  class `D` meets every coset `z∈D`, giving
  `E_D(B) >= max_z o_z(B)` and the linear-algebraic
  `E_D(B) >= max_z ceil(t_z(B)/m_V)` using `T_h`-cosets.
- **Lemma 14:** level-m generator reduction invariance: all level-m filter
  statistics depend only on `g_m = # distinct nonidentity state actions on
  depth-m tree`.
- **Lemma 15 (relative entropy T-coset ladder):** for abelian normal M,
  T_x-cosets refine affine orbit classes, giving
  `H(Y) ≥ H(D)+H(V|D)−Σ_D P(D) log qmax_D`; certifies 4/5 tested
  monolithic examples, misses longrun_03 by 0.136 due to crude log qmax.
- **Lemma 16:** Mealy root prime-recursion constraint: all prime divisors of
  every level group `G_m` divide the order of the root output group
  `P=<σ_s> ≤ S_A` (proved by induction; kernel sections inject into
  `G_{m-1}^A`).
- **Theorem A:** conditional quotient-witness implication.
- **Theorem B:** abelian exclusion.
- **Theorem C:** bounded exhaustive statement for canonical cores over
  `(A,S) in {(2,2),(2,3),(3,2)}`; extended empirically to
  `(A,S)=(4,2)` (3181 canonical cores, no barrier-breaking survivor;
  stage1 exact-OK cores have E_cl(B_8) in 24..320).

## Empirical certificates (current corpus)

- 26 atlas stage-1 unsaturated exact examples: `E_cl(B_8) in 27..256`,
  uniform-ball Shannon `H(Y) >= log17` in 26/26.
- 44 census stage-1 unsaturated exact cores: all have center-quotient
  witness `>=36` (hence E_cl>=17 by quotient monotonicity).
- 90 stage-1 exact-rerank cores: `E_cl(B_8) in 24..85`; Shannon
  `H(Y) >= log17` in 90/90 (minimum 2.9627); total-class minus ball-class
  gap ranges 2..116, median 27.5.
- Level-3 generator count `g3`: exact unsaturated survivors `g3 <= 3`
  (120 rerank cores: `{2:78, 3:40, 4:2}`; the two g3=4 cores are already
  class-rich exact with E_cl=52,57). Higher-state stage-1 proxies can reach
  g3=4; no observed stage-1 survivor with g3>=5.
- Monolithic exceptions: longrun_03/04 (G order 41472, M=64, quotient 648)
  and counterex_03/11 (order 17496, M=C9^3 order729, quotient 24) all split
  over their last derived subgroup with unique complement class. Lemma 12
  gives K(G)>=25 for longrun_03 vs actual 37. Corrected Lemma 13' bounds:
  longrun_03 single36/T22; longrun_04 single38/T30; counterex_03/11
  single27/T23 (all >17); single-coset orbit hits equal actual E_cl in all
  four.
- Branching subgroup K index 2 exists in all four monolithic cases, but the
  K-multiset Fink count overestimates actual G-classes (19 vs 9; 20 vs 7).
- All seven stage-1 cores where the single-level wreath cycle-product
  invariant failed are now certified by Lemma 13′: two split C9^3 cases
  (35172, dcd13) plus five handled by the generalized non-split abelian
  version (single bounds 28-31, Tcoset bounds 25-29). Four of these five
  are non-split extensions (M=C9^2, C3, or C3^3).
- Abstract group seed cloud (52 scalar fixed-free affine seeds): 13 pass
  stage1 ball growth; exactly one has E_cl(B8)<=16, the C11⋉F2^10 seed
  (B8=466,beta.768,ratio1.726,E_cl16); all 13 stage1 seeds have
  H(class)<log17.
- Random higher-state probe (`g3_high_state_probe.py`): 6000 tables for
  (A,S) in {(2,5),(2,6),(3,5),(3,6)}, 1146 with g3>=5 and minimal states
  >=5; 500 ball-evaluated; 0 stage1, 0 stage2 — further biased-random
  support for the g3 threshold.
- Literature checks: conjugacy-growth and Mealy-automaton computation
  literature contain no ball-indexed conjugacy-class inequality or state-
  count bound for our setting.

## Routes examined and downgraded

- Proper quotient witness: false universally (longrun_03 counterexample).
- Naive random-walk endpoint entropy: weaker than uniform-ball entropy;
  fails 6/26 atlas examples.
- Abelianization quotient: certifies only 7/120 rerank cores.
- Old ball-side sum-incidence bound (Lemma 13) gives only 14 for
  longrun_03 (no full cosets in B_8); the corrected single-coset/T-coset
  version (Lemma 13') certifies all four monolithic examples, but still
  needs a priori control of `t_z(B)` in general.
- Naive finite-level Fink multiset via branching K: overcounts G-classes
  under P-conjugation and word-length distortion.
- Depth-D twin inflation caveat: naive twin chain changes G_3 through
  auxiliary generator states; raw padding leaves reduced states unchanged.

## Central open problem

No universal bound proving `E_cl(B_8) >= 17` for all finite-state automata
with stage-1 growth is known. The sharpest empirical certificate is the
uniform-ball Shannon entropy, which holds on every tested stage-1 exact
core but has no a priori proof. Remaining attacks:
(1) prove a ball-restricted entropy/splitting bound in the monolithic
split-extension setting;
(2) prove a small-effective-state (`g3`) structural dichotomy;
(3) classify/eliminate the small reduced-state strata using cohomology and
exhaustive census;
(4) use B_{2R} ⊇ B_R·B_R and Kneser/Cauchy–Davenport sumset inequalities in
the finite abelian quotient M/T_h to prove a priori lower bounds on t_z(B),
with periodic-subgroup reduction to quotient-witness cases;
(5) formalize the relative conjugacy-entropy profile H(Y)=H(D)+H(Y|D) along
the chief series (see `docs/relative_conjugacy_entropy_profile.md`) and prove
a chain-rule lower bound combining quotient entropy, affine-orbit entropy,
and generator-state complexity.

## New structural lemmas and full proof architecture (2026-12-16)

- **Lemma 16 (root prime recursion):** every prime divisor of every level
  group `G_m` divides `|P|`, where `P=<sigma_s>` is the root output group.
- **Lemma 17 (finite collapse criterion):** if the root map
  `pi_2:G_2->P` has trivial kernel `K_2=1`, then `G_m≅P` for all `m>=2`.
  Hence any non-finite automaton with faithful root action has nontrivial
  level-2 kernel already at depth 2; kernel growth cannot be delayed to
  higher levels.
- **Lemma 18 (root-image ball reduction):** `pi_m(B_R(G_m))=B_R(P)`, so
  `E_cl^{G_m}(B_R) >= E_cl^P(B_R)`; a counterexample inherits both its
  prime set and radius-R class-poorness to its root permutation group.
- **Lemma 19 (kernel-ball excess):** a nonidentity kernel element in
  `B_R(G_m)` raises the radius-R class count by at least one over the
  root ball. Corollary 19.1: with `E_cl^P(B_8)=16`, a realization with
  `E_cl<=16` must have `B_8 cap ker(pi_3)=1`, so all root relations of
  length<=8 lift trivially and the shortest nonzero kernel word has
  length>=9 — the kernel must be **relator-delayed** past radius 8.
- **Lemma 20 (template rigidity):** in the minimal `{I,H,M}` template over
  the faithful degree-22 root action (root-only `H`, `M`-sections in
  `{I,H,M}`), trivial lift of the length-2 relator `M^2` forces
  `M^2=1` at all levels and finite stabilization `|G_2|=|G_3|=...` inside
  `C2^22 semidirect P`; if `M^2` does not lift trivially, Lemma 19 forces
  `E_cl>=17`. The remaining relator-delayed escape needs nonconstant
  `H`-sections or extra inverse states.
- **Lemma 21 (abelianization class splitting):** any homomorphism
  `G_3 -> G_k -> G_k^ab -> A` is constant on `G_3`-conjugacy classes.
  A relator-delayed `T={0}` candidate was built: states `{I,H,M}`, `M`
  diagonal involution, `H` sections `H` on pair 0 and `I` elsewhere.
  It passes stage-1 ball growth (`B_8=490`, beta `.774`, ratio `1.763`),
  has only 6 depth-3 cycle types and 16 root `P`-classes, with all
  length<=8 root relators lifting trivially. But GAP gives
  `G_2^ab=C_121`, `M` maps trivially, `H` to a generator, and
  `(P-class, H-exp mod 121)` takes **22** values on `B_8`, so
  `E_cl(B_8)>=22>16`. Audit:
  `scripts/relator_delayed_C11_pairT0_audit.py` ->
  `output/relator_delayed_C11_pairT0_audit.json`. The kernel must also be
  invisible in the projected abelianization, a new necessary condition
  for any counterexample.
- **Structured root-template audits:** the same partial-self-section
  template over dihedral `D_11` (A=11) and `S_4` (A=4) passes stage-1
  ball growth on proper subsets (`D_11`: B8=731, beta .824, ratio 1.949;
  `S_4`: B8=415/416, beta .754, ratio 1.59) but `(root P-class,
  depth-3 cycle type)` lower bounds are already 17..21 (`D_11`) and
  23..30 (`S_4`), >16. Full-support diagonal sections keep class count
  low but lose the growth ratio. Supports the partial-self-section
  class-splitting heuristic; no universal lemma yet.
- **C9 near-miss seed audit:** faithful degree-18 realization of
  `F2^6⋊C9` with the same `{I,H,M}` template gives B8=490, beta .774,
  ratio1.763, root P classes13, cycle-type lower bound14, but
  `G_2^ab=C81` and `(P-class, H-exp mod81)` has 21 values on B8, so
  `E_cl(B8)>=21>16` (audit `scripts/relator_delayed_C9_degree18_audit.py`).
  Confirms delayed power `H^q` creates extra abelian exponent obstruction.
- **Random A=4,S=3 search:** 3000 biased tables → 126 stage1-ball-like
  and 23 with <=16 cycle types; exact ball-conjugacy orbit counts on
  sampled cases are 24..61, all >16. Cycle-type lower bounds significantly
  undercount exact classes in small-degree groups.
- **Degree-7 AGL(1,7) search:** binary self-section patterns reach B8=2729
  (beta~.991, ratio2.014) with cycle-type bound14-16, but level orders
  stabilize at 15309 by level2 (finite heuristic true) and exact
  E_cl(B8)=33>16. Mixed sections generally ball-explode; no nonfinite
  low-class case.

## Lemma audit and finite-core reduction (2026-12-16)

- Full audit in `docs/lemma_audit_2026-12-16.md`: no invalidating error
  found in Lemmas 1-21; corrections recorded for Lemma 2 (`1 in B`),
  Lemma 6 (`|G|>=245`), Lemma 8 (push-forward collision weights),
  Lemma 9 (Q-class `c_D`-sum; raw coset sum invalid), Lemma 11
  (`T_h=im(phi(h^{-1})-1)`), and Lemma 14 (depend on reduced generator
  set, not numerical `g_m` alone).
- **Finite-core reduction:** for fixed depth `D` and alphabet `A`, all
  level-D filter statistics depend only on the D-core subset
  `{phi_D(s): s in S, phi_D(s)!=1} <= Sym(A^D)`; there are at most
  `2^{(A^D)!}` such cores. For bounded `A<=A0, S<=S0`, the number of
  labelled tables is finite: `sum (A! S^A)^S`. Across unbounded A/S raw
  tables are infinite because trivial-state/fixed-letter padding leaves
  the D-core unchanged. A global finiteness theorem for unproven
  categories therefore needs an a priori bound on effective alphabet and
  effective generator count, which is not yet proved.
- **Alphabet-bound refinement:** a naive bound `A<=A(E_P)` is false:
  dihedral `D_m` (m odd, m>16) has root `E_cl(B8)=10` in unbounded
  faithful degree `m`. But the partial-self-section `{I,R,S}` template on
  `D_13,D_17,D_19` gives `(P-class, depth-3 cycle type)` lower bounds
  17..25, growing with m. Refined target: bound `g_3`, and either bound
  effective `A` or handle sparse large-orbit root families
  (dihedral/cyclic/affine rank-one/monomial) by cycle-type/abelianization
  splitting or short-relation tariff. Initial proof of the short-relation
  tariff: `E_cl^G >= E_P + k`, `k<=16-E_P`, where `k` counts nontrivial
  kernel classes in `B_8`.
- **Nonabelian fixed-point-free Q test:** `Q=SL(2,3)` on its fixed-free
  `F_7^4` module with one translation state reaches B8=17728; the identity
  coset alone hits 38 nonzero Q-orbits, giving E_cl>=39>16. A5 degree-5
  partial-self-section scans either ball-explode (>1200) or fail ratio
  (full support ratio1.0).
- **Root-bound counterexamples:** `A<=f(E_P)` fails (large dihedral
  `D_m`, E=10); `g<=f(E_P)` also fails at root level (S4 has E=5 for
  many distinct generating subsets). Dihedral reflection-generator tests
  give E=6,10,14,18,22 for g=2..6 clustered reflections (exhaustive
  index choices in 0..9 give minima 14/18/22 for g=4/5/6), supporting
  `g<=4` as an empirical threshold but requiring the Mealy lift tariff
  to prove it.
- **C5 degree-10 near-miss audit:** `F2^4⋊C5` realization with
  `{I,H,M}` template gives B8=490, root classes8, cycle-type bound13-14,
  and 4 short kernel elements in B8, but `G2^ab=C25` gives
  `(P-class,H-exp mod25)` count26, so `E_cl(B8)>=26>16`
  (`scripts/relator_delayed_C5_degree10_audit.py`). Further structure:
  `|G_n|=2^{5^n-1}*5^n` for n=1,2,3; G2 derived elementary abelian
  rank24; level3 has 125 commuting conjugates of rank124; this is the
  even-weight lamplighter quotient, hence exponential word growth and
  exponential conjugacy-class growth (finite-support conjugate basis
  gives ~2^r/(2r) classes in word radius O(r); K(G_n)~2^{5^n-1}/5^n),
  not a subexponential candidate in either metric.
- **A4 degree-4 template audit:** proper partial supports pass stage-1
  ball growth (B8=504..742, beta .78-.83) with cycle-type bound12-14,
  but exact `E_cl(B8)=32..53` (G3 orders8748-26244); another exact
  class-splitting failure.
- **C11 central C2 route (expert route Step1):** invariant quadratic
  forms on V=F2^10 have dim5; short relators length<=8 leave dim3
  (7 nonzero forms). All 7 central extensions (order22528) have exact
  `E_cl(B8) in {22,24,26}`, so the central C2 stem layer for C11 is
  closed. Next: noncentral natural module and odd derived kernel.
  The same central C2 audit for q=9 (7 forms) gives E_cl=21/22>16;
  for q=5 (3 forms) gives saturated order160 extensions with E_cl=13.
  Entire central C2 stem layer across q=11,9,5 is closed.
- **Odd-derived parity obstruction (Expert A):** in cyclic seeds the
  two root orbits cannot be swapped by P (even-weight translations), so
  inversion forces q-primary kernel coordinates k=-k=0; nonzero q-primary
  H^q not derived; remaining 2-primary layer handled; relation-module
  generation check remains.
- **Noncentral natural-module candidate (Expert B):** q=11, K=F2^10
  natural module; delay-valid H^2 has dim30 (q9/q5 only coboundaries).
  Explicit B-cocycle gives abstract extension order 2^20*11 with
  B8=520 (beta .7817, ratio1.818, ker={1}) and exact E_cl(B8)=16,
  non-split K⊂E'. Mealy-realized at level2 by explicit 3-state pure-V
  table (A_H={0,2,3,6,11,13,14,15,16,18},
  A_M={7,8,9,10,12,13,15,16,17,18}); B8=520 verified and
  |G2|=11,534,336 exactly, but |G3|=|G2| for the entire pure-V
  two-state family (finite stabilization). Remaining escapes: H-sections
  with C11-components or extra root-identity states.
- **Single H-component perturbations:** all 22 one-letter H-section
  changes give B8=544 (ker0) or766 (ker4), with cycle/root lower bounds
  sample 28 and37 >16; single-flip escape closed. All 231 pair
  H-self patterns give B8=544(ker0) or766(ker4), no low-class pair.
  Extra root-identity states are ruled out when E_P=16 by Lemma19
  (nonidentity root-trivial state is a length-1 kernel element).
- **Lemma 24 (orbit-parity obstruction, audited):** for standard cyclic
  seeds, inversion of w=H^q forces pi_A(w)=0; q odd then gives w^2=1
  and (with H^{q^2}=1) w=1. Caveat: requires sigma_H of full order q;
  composite q=9 proper-divisor root states need separate analysis, and
  relation-module generation check remains.
- **C5 derived-kernel escape test:** exhaustive 3^10 scan of ternary
  H-section maps found 51,240 level-2 cases with H^5!=1,H^25=1 and none
  satisfying M H^5 M=H^{-5}; no direct inversion putting H^5 in the
  derived subgroup. Random mixed/partial M-section cases still had
  G2^ab=C25.
- **Lemma 23 (derived-kernel reduction):** if `M w M^{-1}=w^{-1}` for
  `w=H^q` with `M^2=1`, `H^{q^2}=1` and q odd, then in `G^ab`,
  `[w]^2=1` and `[w]^q=1`, so `[w]=1`: the `C_{q^2}` abelianization
  split of Lemma 21 collapses (to at most C_q x C_2; other abelian
  invariants from extra generators would still need checking). If w is
  derived with length<=8 it still costs a kernel class by Lemma 19;
  derived delayed kernels of length>8 (e.g. q=9,11) escape the q^2
  exponent obstruction and the direct B_R kernel tariff and are the
  genuinely residual escape. Proof audited in
  `docs/lemma_audit_2026-12-16.md`.
- **Dihedral inversion template test:** random D13 states {I,R,S} with
  S self on sigma_s-invariant supports and R self on random supports
  gave no controlled low-class case (cap>900, ratio fail, or LB>18 in
  80 samples).
- **Two-reflection D13 test:** generating D13 by two reflections puts
  (xy)^13 in the derived subgroup, but sampled self-section patterns
  either cap>900 or give a stage-1 hit with level orders
  26,106496,106496,106496 (finite stabilization). No nonfinite
  derived-delay counterexample.
- **A5 ternary section search:** 400 random ternary self-section tables
  over A5 degree-5 (perfect root quotient) all exceeded B8 cap1200; no
  controlled perfect-root candidate.
- Consolidated the full proof structure in
  `docs/full_proof_architecture.md`: Layer 1 universal inequalities
  (Lemmas 1–15), Layer 2 Mealy constraints (Lemmas 16–17 + transitivity
  obstruction), Layer 3 closure paths (global entropy/orbit bound,
  structural elimination of small-class affine survivors, or explicit
  counterexample). The outstanding obligation is a Mealy-realization or
  relative-entropy inequality ruling out the unique abstract seed
  `F2^10⋊C11` or a relator-delayed realization hiding kernel growth
  beyond radius 8.
- **Visible-derived tariff & stress examples:** `E_cl>=E_P+k_ker>=E_P+k_der`
  for derived kernel classes visible in B8. Length>8 derived case remains
  open: abstract two-reflection D_M has E_cl=6 with long derived kernel
  but fails beta; actual Mealy two-reflection D13 candidate has stage-1
  ball growth and exact E_cl(B8)=13<=16 but level orders stabilize at
  level2 (finite heuristic true), showing the non-finite hypothesis is
  essential.

## Lemma 25 (section-subgroup stabilization criterion, 2026-12-17)

Let `T = {s|_a}` be the set of state names appearing as first-level
sections, `L_2 = <phi_2(t): t in T> <= G_2`, and
`J_2 = ker(G_2 -> G_1) = ker(G_2 -> P)`. Every first-level section of
every element of `G_n` lies in `L_{n-1}`. If `L_2 cap J_2 = {1}`, then
`ker(G_n -> G_{n-1}) = 1` for all `n >= 3`, so `G_n ≅ G_2` for all
`n >= 2` (level stabilization at level 2).
Consequences:
- **Corollary 25.1 (involutive-section / pure-V collapse):** if all
  transition sections lie in `{1, T}` with `root(T)` an involution, then
  either `T^2 = 1` in `G_2` and `L_2 ≅ C_2` injects into the root group
  (hence all levels stabilize at level 2), or `T^2 != 1` is a length-2
  kernel element in `B_2`, so Lemma 19 gives `E_cl^{G_2}(B_8) >= E_P+1`
  (and `>=17` when `E_P=16`). This completely closes the pure-V q=11
  natural-module family and all `{I,M}` pure-V templates.
- **Corollary 25.2 (section-state relator delay):** a class-tight
  candidate (`E_cl^{G_3}(B_8)=E_P=16`) must have every nonidentity
  element of `L_2 cap J_2` require a section-state word of length `>= 9`;
  if all relators of the section-state subgroup have length `<=8`, the
  automaton stabilizes at level 2. This extends the relator-delayed
  obstruction of Corollary 19.1 from root relators to section-state
  relations.
Proof and audit recorded in `docs/analytic_proof_worklog.md`.

**Atlas/census validation:** in the 70 stage1-unsaturated exact cores of
`output/section_recursion_audit.json` (26 atlas + 44 census), `L_2=G_2`
in 66/70 (index 27 or 36 in the other four), `order2>order1` and
`order3>order2` in 70/70, and exact `E_cl(B_8) in 27..256`. Thus genuine
level growth always carries a nontrivial section-state kernel
`L_2 cap J_2`, exactly complementary to the Lemma 25 stabilization
criterion.

## Lemma 26 (zero-budget word lifting, state/alphabet reduction, 2026-12-17)
When `E_cl^{G_m}(B_R)=E_P(B_R)` (zero class budget over the root, in
particular tight `R=8, E_P=16`):
- `pi` is injective on `B_{floor(R/2)}(G_m)`, so `B_4(G_m) <-> B_4(P)`
  is a bijection and every root relation of length `<=8` lifts trivially;
- the reduced state set `S_eff` has injective root map into
  `P\{1}` (no root-identity or duplicate-root states); general budget
  `b=16-E_P` bounds the number of such short kernel-class violations;
- deleting inert fixed letters (fixed by all root outputs with identity
  sections) does not change `G_n`, giving an alphabet-padding reduction;
- combined with Lemma 25, a non-finite class-tight automaton needs a
  section-state word of length `>=9` in `L_2 cap J_2`.
This is the rigorous core of the higher-state / larger-alphabet
obstruction; the remaining gap is a universal bound on `g_3` or
effective `A` (sparse large-orbit root families and root-saturated small
groups such as `S_4` keep `E_P` small), to be paired with the sparse
large-orbit cycle-type/abelianization splitting and the short-relation
tariff. Recorded in `docs/analytic_proof_worklog.md`.
