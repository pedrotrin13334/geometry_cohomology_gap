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
- 90 stage-1 exact-rerank cores: `E_cl(B_8) in 24..85`; (of all 120 rerank cores, 114 have `E_cl 24..85` and 6 are order-54 non-stage1 with `E_cl=6`); Shannon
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
  (and `>=17` when `E_P=16`). Under the tight budget `E_P=16` this
  closes the pure-V q=11 natural-module family and all `{I,M}` pure-V
  templates; for `E_P<16` the second alternative only gives the tariff
  `E_cl>=E_P+1`.
- **Corollary 25.2 (section-state relator delay):** a class-tight
  candidate (`E_cl^{G_3}(B_8)=E_P=16`) must have every nonidentity
  element of `L_2 cap J_2` require a section-state word of length `>= 9`;
  if the kernel `F(T)->P` is normally generated by relators of length
  `<=8`, the automaton stabilizes at level 2. This extends the
  relator-delayed obstruction of Corollary 19.1 from root relators to
  section-state relations.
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
- for even `R` (in particular `R=8`), `pi` is injective on
  `B_{R/2}(G_m)`, so `B_4(G_m) <-> B_4(P)` is a bijection and every
  root relation of length `<=8` lifts trivially;
- the reduced state set `S_eff` has injective root map into
  `P\{1}` (no root-identity or duplicate-root states); general budget
  `b=16-E_P` bounds the number of such short kernel-class violations;
- deleting inert fixed letters (fixed by all root outputs with identity
  sections) does not change `G_n`, giving an alphabet-padding reduction;
- combined with Lemma 25, a non-finite class-tight automaton needs a
  section-state word of length `>=9` in `L_2 cap J_2`.
This is the rigorous core of the higher-state / larger-alphabet
obstruction; the claim that "extra states/letters can only shrink
relation lengths" is heuristic only and is not used as a theorem. The
remaining gap is a universal bound on `g_3` or effective `A` (sparse
large-orbit root families and root-saturated small groups such as `S_4`
keep `E_P` small), to be paired with the sparse large-orbit
cycle-type/abelianization splitting and the short-relation tariff.
Recorded in `docs/analytic_proof_worklog.md`.

## Quotient-level family sieve lemmas (2026-12-17)

- **Lemma 28 (composition-factor alphabet barrier):** every
  composition factor of every subgroup of a level quotient `G_n` of an
  `m`-ary self-similar group is a composition factor of a subgroup of
  `S_m` (wreath recursion + Goursat). Hence `A_k` factor implies `k<=m`;
  `m<=4` forces all level quotients solvable; for fixed `m` the simple
  chief factors of all level quotients and their normal quotients lie in
  a finite pool. This clears fixed-alphabet growing-simple-factor
  quotient families (`A_k wr S_n`, `k>m`) and restricts quotient-witness
  searches to that finite simple-section pool.
- **Lemma 29 (bounded-exponent Burnside exclusion):** in an infinite
  finitely generated branch group the level-quotient exponents tend to
  infinity (rank bound + restricted Burnside theorem + faithful inverse
  limit). This eliminates the bounded-exponent regular-like Burnside
  family (two cycle types, unbounded derived length) at every level;
  the unbounded-exponent `p`-group case (Gupta--Sidki) remains.
- **Lemma 30 (abelian quotient image witness):** for abelian `Q=G/N`,
  `E_cl^G(B) >= |pi(B)|`; any abelian quotient with `|pi(B_8)|>=17`
  clears the candidate, and every surviving candidate must have
  `|pi(B_8)|<=16` for every abelian quotient (including `G_m^ab`).
Recorded in `docs/analytic_proof_worklog.md`; these import the
proof-bearing atlas notes (`fixed_alphabet_barrier.md`,
`s_prime_proof_attempt.md`) into the finite-window lemma list.

## Large-state / large-alphabet obstruction (2026-12-17)

- **Lemma 31 (alphabet twin-orbit compression):** if two `P`-orbits of
  letters are `P`-equivariantly isomorphic with identical transition
  columns, deleting one orbit preserves all level groups. In a minimal
  alphabet, the alphabet size is bounded explicitly in terms of
  `(g=|S|, N=|P|)`: `A <= sum_s (#transitive P-actions of degree s) *
  s * (g+1)^{g s}`. Thus at fixed state count and fixed root group,
  arbitrarily large alphabet is twin-orbit padding; genuinely new
  alphabet must create distinct decorated moving orbits/columns, which
  is the remaining cycle-type/class-splitting target.
- **Lemma 32 (large-state rigidity / abelian collapse):** under the
  tight budget `E_cl(B_8)=E_P=16`, `S_eff` injects into `P\{1}`; there
  are at most 16 root `P`-classes met by states, and once `|S_eff|>=17`
  two states have `P`-conjugate roots, hence (Lemma 27) are
  `G_m`-conjugate and share order/cycle type. All states in one root
  class collapse to one value in every abelian quotient, so `G_m^ab` is
  grouped over at most 16 root classes. Further state distinctions must
  be nonabelian and are subject to the quotient-witness/cycle-type
  sieves.
Together with Lemma 28 (composition-factor alphabet barrier) and Lemma
29 (bounded-exponent Burnside exclusion), these form the current
analytic package against large state/alphabet families.

## Full proof plan document
See `docs/no_automata_survives_proof_plan.md` for the full lemma ladder
from the proved L1-L32 stack and Theorem D to the finite-window target
F_8, the three goal lemmas G1-G3, and the three closure routes to the
asymptotic no-automata-survive theorem T (structural S'/D', transfer +
radius-growth/typical-fiber T, and scaled finite-window promotion).

## Lemma 33 (central-series ball bound, 2026-12-17) — PROVED
For a central series `1=Z_0 <= ... <= Z_c=G` (upper central series of a
nilpotent group), with `pi_i:G->G/Z_i` and `B_i=pi_i(B)`,
`E_cl^G(B) >= 1 + sum_{i=1}^c (|B_{i-1} cap (Z_i/Z_{i-1})| - 1)`.
Proof: telescope Lemma 2 over the central layers. Class-2 corollary:
`E_cl^G(B) >= |pi_{G/G'}(B)| + |B cap G'| - 1` when `G'<=Z(G)`.
Consequence: any nilpotent/p-group quotient (including Gupta--Sidki
3-group type quotients) with central-series ball sum `>=17` is cleared
as a quotient-level counterexample family. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 34 / Corollary 34.1 (upper-central reduction and Frattini screen, 2026-12-17) — PROVED
- **Lemma 34:** for any finite `G` with upper central series to
  `Z_c=Z_infty(G)`,
  `E_cl^G(B) >= E_cl^{G/Z_c}(B_c) + sum_i (|B_{i-1} cap Z_i/Z_{i-1}| - 1)`
  (iterate Lemma 2); includes Lemma 33 when `G` is nilpotent and reduces
  arbitrary quotients to their centerless quotient plus central layers.
- **Corollary 34.1:** for a p-group quotient `Q`, the Frattini quotient
  `Q/Phi(Q)` is elementary abelian and Lemma 30 gives
  `E_cl^Q(B)>=|pi_{Q/Phi(Q)}(B)|`; combined with the central-series and
  class-2 derived screens, p-group quotient families have three
  independent proved algebraic clearance tests.
Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 35 (normal-kernel additive lift and normal-series bound, 2026-12-17) — PROVED
For any normal `N normal in G`, `Q=G/N`, ball `B` with `1 in B`:
`E_cl^G(B) >= E_cl^Q(pi B) + c_N(B) - 1`, where `c_N(B)` is the number
of `G`-conjugacy classes contained in `N` meeting `B`. This generalizes
Lemma 2 (central `N`, `c_N=|B cap N|`) and the kernel tariff.
- Corollary 35.1 (derived screen): `E_cl^H(B) >= |pi_{H/H'}(B)| +
  c_{H'}(B) - 1` for arbitrary finite `H` (generalizes class-2
  Corollary 33.1 to non-class-2 derived subgroups).
- Corollary 35.2 (normal-series bound): for any normal series
  `1=N_0 normal in ... normal in N_r=G`,
  `E_cl^G(B) >= 1 + sum_i (c_i - 1)`
  with `c_i` the number of conjugacy classes in the kernel layer
  `N_i/N_{i-1}` of `G/N_{i-1}` meeting the ball image; includes
  Lemmas 33/34 as the upper-central case and gives derived-layer screens
  for solvable quotients of arbitrary derived length.
Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 36 (fixed-point-free affine quotient formula, 2026-12-17) — PROVED UNDER HYPOTHESES
For `Q=M ⋊ H` with `M` finite abelian normal and `phi(h)-1` invertible
on `M` for every `h!=1` (fixed-point-free), with projection `p:Q->H`:
`E_cl^Q(B) = n_nonid(B) + o_0(B)`, where `n_nonid(B)` is the number of
nonidentity `H`-conjugacy classes met by `p(B)` and `o_0(B)` the number
of `H`-orbits on `M` met by `B cap M`. Any fixed-free affine quotient
family with this sum `>=17` is cleared; the abstract `C11` seed sits at
`10+6=16`. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 37 (non-split fixed-point-free extension formula, 2026-12-17) — PROVED UNDER HYPOTHESES
For any finite extension `1->M->E->H->1` with abelian `M` whose induced
conjugation action of `H` on `M` is fixed-point-free (`phi(h)-1`
invertible for every `h!=1`), with `pi:E->H`, symmetric ball `B`:
`E_cl^E(B) = n_nonid(B) + o_0(B)`, where `n_nonid(B)` counts nonidentity
`H`-conjugacy classes met by `pi(B)` and `o_0(B)` counts `H`-orbits on
`M` met by `B cap M`. This extends Lemma 36 to non-split/cocycle-twisted
extensions; the fixed-point-free affine quotient screen
`n_nonid(B_8)+o_0(B_8)>=17` covers both split and non-split families.
Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 38 (general abelian-kernel extension ball bound, 2026-12-17) — PROVED
For any finite extension `1->M->E->H->1` with `M` abelian (any action
`phi`, split or non-split), `tau_h=|im(phi(h^{-1})-1)|`, ball `B`:
`E_cl^E(B) >= o_0(B) + sum_{D!=1} ceil(b_D/(|H| tau_{h_D}))`,
where `o_0(B)` counts `H`-orbits on `M` met by `B cap M` and `b_D` is the
number of ball elements over the nonidentity `H`-conjugacy class `D`.
This gives a quantitative screen for non-fixed-free/unipotent affine
quotient families, complementing the exact fixed-free formula (Lemma 37)
and the nilpotent series bounds (Lemmas 33-35). Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 39 (joint quotient / direct-product class-pair bound, 2026-12-17) — PROVED
For homomorphisms `pi_i:G->Q_i` and ball `B`, the tuple of quotient
conjugacy classes `tau(b)=([pi_1(b)],...,[pi_s(b)])` is a conjugacy
invariant, so `E_cl^G(B) >= |tau(B)|`. This recovers Lemma 1 for
`s=1`, gives the direct-product class formula
`E_cl^{Q1 x Q2}(B) >= #{([pi_1(b)],[pi_2(b)])}` and
`>= E_cl^{Q1}(B1) E_cl^{Q2}(B2)` for product subsets, and clears
direct/subdirect product quotient families when the tuple count reaches
17. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 40 (class-function tuple/character separation bound, 2026-12-17) — PROVED
For any finite quotient `Q=G/N` and class functions `f_1,...,f_r` on `Q`,
`E_cl^G(B) >= #{(f_1(pi(b)),...,f_r(pi(b))): b in B}`. Covers
character values, element orders, centralizer sizes, permutation cycle
types, and abelianization values; if the tuple takes >=17 values on the
ball image the quotient family is cleared. In particular `>=17`
distinct element orders in a quotient image clear it. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 41 (kernel-orbit class-size bound, 2026-12-17) — PROVED
For `N normal in G`, `c_N(B) >= ceil(|B cap N| |Z(N)| / |G|)`, hence
`E_cl^G(B) >= E_cl^{G/N}(pi B) + ceil(|B cap N| |Z(N)| / |G|) - 1`.
Gives a nonabelian normal-kernel quota screen: kernels with large center
or many ball elements forced into many kernel conjugacy classes; abelian
`N` reduces to orbit-size bound, trivial-center `N` is vacuous and
covered by other lemmas. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 42 (sharpened kernel-orbit bound via centralizer, 2026-12-17) — PROVED
For `N normal in G`, `c_N(B) >= ceil(|B cap N| |C_G(N)| / |G|)`, hence
`E_cl^G(B) >= E_cl^{G/N}(pi B) + ceil(|B cap N| |C_G(N)| / |G|) - 1`.
Strictly sharpens Lemma 41 since `Z(N)<=C_G(N)`. Corollary 42.1 gives
the centralizer-weighted normal-series bound with layer terms
`ceil(|B_{i-1} cap K_i| |C_{H_i}(K_i)|/|H_i|)`. Recorded in
`docs/analytic_proof_worklog.md`.

## Corollary 33.2 (lower-central-series bound for nilpotent quotients, 2026-12-17) — PROVED
For nilpotent `Q` class `<=c` with lower central series `gamma_k`,
`E_cl^Q(B) >= 1 + sum_{k=1}^c (|pi_{Q/gamma_{k+1}}(B) cap (gamma_k/gamma_{k+1})| - 1)`.
This is the lower-central counterpart of Lemma 33 (class 2 recovers Cor 33.1)
and together with the upper-central and centralizer-weighted normal-series
bounds gives a family of independent proved central-series screens; take
the maximum. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 33.3 (lower exponent-p central series bound for p-group quotients, 2026-12-17) — PROVED
For finite `p`-group `Q`, lower exponent-p central series
`P_1=Q`, `P_{i+1}=P_i^p [P_i,Q]` terminating at `P_{s+1}=1`:
`E_cl^Q(B) >= 1 + sum_i (|pi_{Q/P_{i+1}}(B) cap (P_i/P_{i+1})| - 1)`.
A third independent p-group quotient screen alongside upper/lower central
and centralizer-weighted series; captures power layers relevant to
Gupta--Sidki 3-group quotients. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 43 (residual-loss / class-fiber identity, 2026-12-17) — PROVED
For finite `G`, normal `K`, `Q=G/K`, `g in G`, with
`S_{G,K}(g)={x: x(gK)x^{-1}=gK}`:
`|[g]_G cap gK| = [S_{G,K}(g):C_G(g)] =: r`, the same intersection size
on every `K`-coset over `[pi(g)]_Q`, and
`|[g]_G| = r |[pi(g)]_Q|`, with `1<=r<=|K|`.
`r=1` is the exact conjugacy-lifting condition; this is the cloud
residual-loss fiber identity. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 38.2 (per-coset refinement of abelian-kernel bound, 2026-12-17) — PROVED
With extension `1->M->E->H->1` (`M` abelian), cosets `C_h=pi^{-1}(h)`,
`b_h=|B cap C_h|`, `r_h=max_{g in C_h} r_{E,M}(g)<=|M|`:
`E_cl^E(B) >= o_0(B) + sum_{D!=1} max_{h in D} ceil(b_h/r_h)`.
Uses the exact Lemma 43 class-fiber identity; max-over-cosets avoids
double counting. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 43.1 (general quotient coset-fiber screen, 2026-12-17) — PROVED
For arbitrary normal `K normal in G`, `Q=G/K`, quotient classes `D`,
`r_D=max_{pi(g) in D} r_{G,K}(g)<=|K|` (Lemma 43), and
`b_{D,q}=|B cap pi^{-1}(q)|`:
`E_cl^G(B) >= sum_D max_{q in D, b>0} ceil(b_{D,q}/r_D)`.
Generalizes Cor 38.2 to arbitrary kernels/non-fixed-free actions and
includes identity-class/kernel classes; reaching 17 clears a quotient
family. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 43.2 (central-kernel fiber formula, 2026-12-17) — PROVED
For central `K<=Z(G)`, `S_{G,K}(g)={x:[x,g] in K}` and
`r_{G,K}(g)=|{[x,g]:x in G} cap K| <= |K cap G'|`; hence
`|[g]_G| = |{[x,g]} cap K| * |[pi(g)]_Q|` for `Q=G/K`. If `K cap G'=1`
then `r=1` globally (exact conjugacy lifting). Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 44 (kernel class-fusion bound, 2026-12-17) — PROVED
For `N normal in G`, let `d_N(B)` be the number of `N`-conjugacy classes
contained in `N` meeting `B cap N`. Then
`c_N(B) >= ceil(d_N(B)/|G/N|)` and
`E_cl^G(B) >= E_cl^{G/N}(pi B) + ceil(d_N(B)/|G/N|) - 1`.
Complements Lemma 42 (class sizes via centralizer) with internal class
counts divided by outer fusion; gives nonabelian kernel screens and
layer terms for normal series. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 45 (sharpened class-fusion factor, 2026-12-17) — PROVED
With `o_N=[G:N C_G(N)]<=|G/N|` and `d_N(B)` the number of `N`-classes
meeting `B cap N`: `c_N(B) >= ceil(d_N(B)/o_N)` and
`E_cl^G(B) >= E_cl^{G/N}(pi B) + ceil(d_N(B)/o_N) - 1`. Sharpens
Lemma 44; for abelian `N` recovers Lemma 42's orbit-size bound; unified
max screen with Lemma 42. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 46 (normal-series layer class-function bound, 2026-12-17) — PROVED
In a normal series with layer ball images `L_i=B_{i-1} cap K_i` and class
functions on `H_i=G/N_{i-1}`, the number `t_i` of distinct function
tuples on `L_i` satisfies `t_i<=c_i`, so
`E_cl^G(B)>=1+sum_i(t_i-1)`; combining per layer with the centralizer
and fusion bounds gives a termwise max normal-series screen. Unifies
Lemma 40 with the normal-series calculus. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 47 / Corollary 47.1 (quotient class-size screen, 2026-12-17) — PROVED
If every element of `B_Q subset Q` has conjugacy class size `<=M`, then
`E_cl^Q(B_Q) >= ceil(|B_Q|/M)`. For class-2 p-groups every class has
size `<=|Q'|`, giving `E_cl^Q(B_Q) >= ceil(|B_Q|/|Q'|)`; clears when
`|B_Q|>16|Q'|`. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 48 (split cyclic-by-abelian exact class formula, 2026-12-17) — PROVED
For `E=M semidirect_A C_r` (`M` abelian, `C_r=<h>`, `T_j=im(A^{-j}-1)`,
`tau_j=|T_j|`), ball `B`, with `B_j=B cap M h^j`:
`E_cl^E(B)=o_0(B)+sum_{j!=0}o_j(B)` where `o_0` counts `C_r`-orbits on
`M` met by `B_0`, `o_j` counts `C_r`-orbits on `M/T_j` met by `B_j`;
lower bound `>= ceil(|B_0|/r)+sum_{j!=0} ceil(|B_j|/(tau_j r))`.
Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 49 (power-map / equivariant class-function screen, 2026-12-17) — PROVED
For conjugation-equivariant maps `w_i:Q->Q` (e.g. `x^m`) and class
functions `f_{i,j}` on `Q`, tuples `(f_{i,j}(w_i(b)))` are conjugacy
invariants, so `E_cl^Q(B) >= #` distinct tuples on `B`. Captures
power-order profiles, power-centralizer profiles, characters of powers,
and cycle types of powers; extends Lemma 40. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 50 (kernel-plus-quotient class-function lift, 2026-12-17) — PROVED
For normal `N normal in G`, quotient `Q=G/N`, class functions `F` on
`Q` with `t_F(B)` distinct tuples on `pi(B)`, and `c_N(B)` kernel
classes: `E_cl^G(B) >= c_N(B)+t_F(B)-1`. Combined with Lemma 42/45
kernel bounds gives a unified screen; full character table recovers
Lemma 35. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 51 (internal class-function fusion screen, 2026-12-17) — PROVED
For normal `N`, class functions `F` on `N`, `t_F^N(B)` distinct tuples
on `B cap N` within `N`: `d_N(B)>=t_F^N(B)`, `c_N(B)>=ceil(t_F^N(B)/o_N)`,
and `E_cl^G(B) >= t_Q(B)-1 + ceil(t_F^N(B)/o_N)` combining Lemma 50
quotient class functions and Lemma 45 fusion. Full character table of
`N` recovers `d_N`. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 52 (class-function-stratified class-size bound, 2026-12-17) — PROVED
Partition a ball/image `B` by class-function tuples `F` into strata
`B_u`; if classes meeting `B_u` meet it in at most `M_u` elements, then
`E_cl^Q(B) >= sum_u ceil(|B_u|/M_u)`. Recovers Lemma 47 for one stratum;
gives a sharper strata-wise class-size screen for quotient families.
Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 52.1 (stratified kernel-plus-quotient lift, 2026-12-17) — PROVED
Combining Lemma 35 with Lemma 52's stratified quotient bound:
`E_cl^G(B) >= c_N(B)-1 + sum_u ceil(|B^Q_u|/M_u)`, with `c_N(B)`
bounded below by Lemmas 42/45/51 and strata given by any class-function
tuple `F` on `Q=G/N`. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 53 (abelian-by-abelian extension exact affine-orbit formula, 2026-12-17) — PROVED
For any finite extension `1->M->E->H->1` with both `M,H` abelian,
`phi:H->Aut(M)`, `T_h=im(phi(h^{-1})-1)`, `tau_h=|T_h|`, `C_h=pi^{-1}(h)`:
`E_cl^E(B) = sum_{h in H} o_h(B)` where `o_h` counts the `H`-orbits of
the well-defined affine action on `M/T_h` hit by `B cap C_h`; lower
bound `>= sum_h ceil(|B cap C_h|/(tau_h |H|))`. Generalizes Lemma 48 to
non-split and Lemma 37 in the fixed-free abelian case. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 54 (Sylow-product class-tuple screen, 2026-12-17) — PROVED
For finite nilpotent `Q=prod_p Q_p` (Sylow direct product) and ball `B`,
`E_cl^Q(B)>=#` distinct tuples of Sylow conjugacy classes on `B`; on a
product ball `prod B_p`, `E_cl^Q(B)>=prod_p E_cl^{Q_p}(B_p)`. Clears
nilpotent quotient families via Sylow factor separation. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 55 (abelian-root commutator screen, 2026-12-17) — PROVED
For abelian root `P=G_1` and `q_comm` distinct conjugacy classes of
nonidentity commutator words `[s_i^{±},s_j^{±}]` of length 4 in
`ker(G_m->P) cap B_8`:
`E_cl^{G_m}(B_8) >= E_P(B_8(P)) + q_comm`. In particular tight
`E_P=16` excludes nonabelian `G_m` with abelian root; commuting state
actions make `G_m` abelian and `E_cl=|B_8|>=122>16` for `beta>0.6`.
Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 56 (lifted root-normal-subgroup screen, 2026-12-17) — PROVED
For root map `pi:G_m->P` and `R normal in P`, `N=pi^{-1}(R)`:
`E_cl^{G_m}(B) >= E_cl^{P/R}(pi_{P/R}(pi(B))) + c_N(B) - 1`, with
`c_N` bounded by Lemmas 42/45/51. Special case `R=P'` gives root-derived
preimage screen `E_cl >= |pi_{P^{ab}}(pi(B))| + c_N(B)-1`. Recorded in
`docs/analytic_proof_worklog.md`.

## Corollary 47.2 (extraspecial / small-derived class-2 p-group screen, 2026-12-17) — PROVED
For class-2 finite p-group `Q`, `B_Q=pi(B_8)`:
`E_cl^Q(B_Q)>=max(ceil(|B_Q|/|Q'|), |pi_{Q/Q'}(B_Q)|+|B_Q cap Q'|-1)`.
For extraspecial `Q` (`|Q'|=p`), cleared if `|B_Q|>16p` or the derived
intersection bound reaches17. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 57 (direct-power / wreath-base internal class screen, 2026-12-17) — PROVED
For normal `N≅A^r` in `Q`, quotient `H=Q/N`, `o_N=[Q:N C_Q(N)]`, and
`d_N(B)` the number of internal `N`-classes met by `B cap N` (coordinate
`A`-class tuples):
`c_N(B)>=ceil(d_N(B)/o_N)` and
`E_cl^Q(B)>=E_cl^H(pi B)+ceil(d_N(B)/o_N)-1`; on a product subset,
`d_N(B)>=prod_i E_cl^A(B_i)`. Recorded in
`docs/analytic_proof_worklog.md`.

## Theorem 58 (quotient-family master screen, 2026-12-17) — PROVED (synthesis)
Collects the ten proved quotient-level screens (class-function tuples,
abelian/Frattini images, normal-series layer sums, fixed-free affine
formulas, general abelian-kernel/coset-fiber bounds, class-size strata,
product/Sylow tuples, kernel-orbit/fusion bounds, source-level root
screens, stratified kernel+quotient lifts). Any quotient of any level
is cleared when the maximum of the applicable bounds reaches 17;
Corollary 58.1 gives the explicit normal form for any surviving
quotient-level counterexample. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 53.1 (exact class-2 affine-translation formula, 2026-12-17) — PROVED
For finite class-2 `Q`, `M=Q'<=Z(Q)`, `H=Q/M`, `B_h={[x,x_h]:x in Q}`:
`E_cl^Q(B)=sum_h o_h(B)` where classes over `h` correspond to cosets of
`B_h` in `M`; lower bound
`>= |B cap M| + sum_{h!=1} ceil(n_h/|B_h|)`,
`n_h=|B cap C_h|`. Sharpens class-2 screens (L33.1/L47.1) by actual
commutator coset sizes. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 53.2 (stratified class-2 coset screen, 2026-12-17) — PROVED
For class-2 `Q`, `M=Q'`, `H=Q/M`, `h!=1`, `B_h={[x,x_h]}`, identify
`C_h` with `M/B_h`; for class functions `F_h` on `M/B_h` with `t_h(B)`
tuples on `B cap C_h`:
`o_h(B)>=max(ceil(|B cap C_h|/|B_h|), t_h(B))` and
`E_cl^Q(B)>=|B cap M|+sum_{h!=1} max(...)`. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 59 (level-tower class-fiber factorization, 2026-12-17) — PROVED
For level projections `G_i->G_{i-1}` with kernels `K_i` and `g in G_m`:
`|[g]_{G_m}| = |[g_1]_{G_1}| prod_{i=2}^m r_i(g_i)` with exact Lemma 43
indices `1<=r_i<=|K_i|`; hence
`|[g]_{G_m}| <= |[g_1]_{G_1}| |G_m|/|G_1|`. `r_i=1` all i is exact
conjugacy lifting along the tower. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 60 (stratified Cauchy-Schwarz / collision screen, 2026-12-17) — PROVED
Partition `B subset Q` into class-function strata `B_u`; with
`Sigma_u=sum_{C}|C cap B_u|^2`, `E_cl^Q(B_u)>=|B_u|^2/Sigma_u`, so
`E_cl^Q(B)>=sum_u |B_u|^2/Sigma_u=sum_u 1/P_{2,u}`. Reduces to
Lemma 52 when `|C cap B_u|<=M_u`. Recorded in
`docs/analytic_proof_worklog.md`.

## Corollary 60.1 (stratified collision kernel-plus-quotient screen, 2026-12-17) — PROVED
`E_cl^G(B) >= c_N(B)-1 + sum_u |B^Q_u|^2/Sigma_u`, combining Lemma 35
with Lemma 60 and kernel bounds L42/L45/L51/L57. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 61 (internal collision-fusion screen, 2026-12-17) — PROVED
With `N normal in G`, `o_N=[G:N C_G(N)]`, class functions `F` on `N`,
strata of `B cap N`, and internal `N`-class collision sums
`Sigma_u^N`:
`d_N(B)>=sum_u |(B cap N)_u|^2/Sigma_u^N`,
`c_N(B)>=ceil((1/o_N) sum_u ...)`, and
`E_cl^G(B)>=E_cl^{G/N}(pi B)-1+ceil((1/o_N) sum_u ...)`.
Internal-kernel counterpart of Cor 60.1. Recorded in
`docs/analytic_proof_worklog.md`.

## Theorem 62 (normal-series collision-layer bound, 2026-12-17) — PROVED
For any normal series `N_i`, layers `K_i=N_i/N_{i-1}`, `H_i=G/N_{i-1}`,
`L_i=B_{i-1} cap K_i`, class functions `F_i` on `K_i`, collision sums
`Sigma_{i,u}`, and `o_i=[H_i:K_i C_{H_i}(K_i)]`:
`c_i >= ceil((1/o_i) sum_u |(L_i)_u|^2/Sigma_{i,u})` and
`E_cl^G(B) >= 1 + sum_i(that - 1)`. Universal collision-weighted
normal-series screen; subsumes L46/L61 and central/derived/Jennings
layer bounds with collision sums. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 63 (short kernel-word class tariff screen, 2026-12-17) — PROVED
For `N normal in G_m`, `Q=G_m/N`, `B=B_8`, and a set `W` of words of
length `<=8` in state generators with `pi(w)=1`, let `q_W` be the
number of distinct `G_m`-conjugacy classes of nonidentity elements in
`N` represented by `W`: then
`E_cl^{G_m}(B)>=E_cl^Q(pi B)+q_W`. Includes root relator words,
commutators for abelian root (L55), power words, short quotient
relations as budget units. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 53.3 (metabelian quotient exact formula/screen, 2026-12-17) — PROVED
Every finite metabelian `Q` has `M=Q'` abelian normal and `H=Q/Q'`
abelian, so Lemma 53 gives the exact formula
`E_cl^Q(B)=sum_{h in Q/Q'} o_h(B)` (affine orbit count on `Q'/T_h`),
and the screen `sum_h ceil(|B cap C_h|/(tau_h |Q/Q'|))>=17` clears the
quotient family. Covers the entire metabelian stratum. Recorded in
`docs/analytic_proof_worklog.md`.

## Theorem 64 (recursive derived-series screen for solvable quotients, 2026-12-17) — PROVED
Recursive screen `L(Q,B)`: base abelian `|B|`; base metabelian exact
Cor 53.3; for derived length `d>=3`, peel `N=Q^{(d-1)}` (abelian
normal) with `E_cl^Q(B)>=E_cl^{Q/N}(pi B)+c_N(B)-1` and `c_N` bounded
by L42/L45/L51/L61. Applies to all finite solvable/p-group quotient
families; a solvable class-poor quotient must keep every derived layer
after fusion small. Recorded in `docs/analytic_proof_worklog.md`.

## Lemma 65 (quotient center-saturation and prime-index lift screens, 2026-12-17) — PROVED
(a) `E_cl^Q(B_Q) >= ceil(|B_Q| |Z(Q)| / |Q|)` (Lemma 4 on quotient).
(b) If `N normal in Q` has prime index `p`, then
`E_cl^Q(B_Q) >= |pi_{Q/N}(B_Q)| + c_N(B_Q) - 1`, with `c_N` bounded by
the kernel lemmas; for index 2 and ball meeting nontrivial coset,
`E>=c_N+1`. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 28.5 / Theorem 66 (radical-semismple decomposition screen, 2026-12-17) — PROVED
- Cor 28.5: every quotient of `G_n` has composition factors among subgroups
  of `S_m`; solvable factors `C_p`, `p<=m`; nonabelian simple factors in a
  finite pool; `m<=4` all quotients solvable.
- Thm 66: for the solvable radical `R=rad(Q)`, Theorem 62 applied to `R`
  bounds `d_R(B)`, Lemma 45 bounds `c_R(B)>=ceil(d_R/o_R)`, Lemma 35 gives
  `E_cl^Q(B)>=E_cl^{Q/R}(pi B)+ceil(d_R/o_R)-1`, and the radical-free
  quotient is screened by Theorem 58. Recorded in
  `docs/analytic_proof_worklog.md`.

## Theorem 67 (chief-series recursive screen, 2026-12-17) — PROVED
For any chief series `Q=Q_0▹...▹Q_s=1` with chief factors `K_i`
(elementary abelian or `S^k`), layers `L_i`, fusion indices `o_i`:
`E_cl^Q(B) >= 1 + sum_i(c_i-1)` where
`c_i>=max(ceil(d_{K_i}(L_i)/o_i), ceil(|L_i||C_{H_i}(K_i)|/|H_i|),
class-function/collision bounds)`. For `K_i=S^k`, `d_{K_i}` counts
coordinate `S`-class tuples (L57); for abelian layers `d=|L_i|`. Fully
general chief-series normal form. Recorded in `docs/analytic_proof_worklog.md`.

## Corollary 16.1 (root-prime-support quotient family reduction, 2026-12-17) — PROVED
Every prime dividing every level quotient `G_m` or its quotient divides
`|P|` (Lemma 16). In particular a `p`-group root output gives `p`-group
level quotients and all p-group screens apply directly (Gupta-Sidki
3-group root `P=C3` is a 3-group). Recorded in
`docs/analytic_proof_worklog.md`.

## Corollary 35.4 (abelian-quotient lift formula/screen, 2026-12-17) — PROVED
For `N normal in G` with `G/N` abelian and `B`:
`E_cl^G(B) >= |pi_{G/N}(B)| + c_N(B) - 1`, with `c_N` bounded by
L42/L45/L51/L61. Recovers derived/Frattini/cyclic-quotient screens and
sharpens Frattini by retaining the kernel term. Recorded in
`docs/analytic_proof_worklog.md`.

## Lemma 68 (abelian-root ball-image screen, 2026-12-17) — PROVED
If root output group `P=G_1` is abelian:
`E_cl^{G_m}(B_8) >= |B_8(P)|`. Surviving abelian-root candidates need
`|B_8(P)|<=16`, state-root orders `<=16`, and the commutator tariff
`q_comm<=16-|B_8(P)|`. Recorded in `docs/analytic_proof_worklog.md`.

## Asymptotic route report (Routes A/B/C, 2026-12-17)
See `docs/agent_routes_ab_report.md` and `output/route_ab_data_summary.json`.
Proved/conditional results integrated: RA1 (bounded ell_n iff
solvable), RA2=L29, RA3=Cor28.5, RA4/RA5 conditional S'/D'->T,
RB1 transfer shell, RB2/RB3 conditional T/radius-growth->exponential
classes, RB4 computational atlas diagonal data, RC1 scaled-promotion
requirement. Open goals A-G1..5, B-G1..4, C-G1..2 recorded.

## G3 fork report (2026-12-17)
See `docs/agent_g3_state_alphabet_report.md` and
`output/g3_state_alphabet_audit.json`, `output/g3_census_state_audit.json`,
`output/g3_twin_orbit_random_check.json`. Proved: G3-A tight-budget
normal-generation collapse (with audit correction: no `d(Q)<=16`; only
at-most-16-conjugacy-classes generating and abelian rank bound), G3-B
twin alphabet bound, G3-C class concentration. Data: 120 rerank g3<=4,
459 census g3<=3 and 0 twin-compressible, 500 g3>=5 probe 0 stage1, 12/12
twin-orbit order matches. Open goals G3-goal1-3 recorded.

## G2 fork report (2026-12-17)
See `docs/agent_g2_delayed_kernel_report.md` and
`output/g2_delayed_kernel_audit.json`. Proved: G2-P1 kernel transfer
homomorphism `Phi:J->C_q` (G-conjugacy invariant), G2-P2 short-relator
normal-generation reduction. Computational: exhaustive inversion-parity
check for standard q=5,9,11 seeds removes the q=9 proper-divisor caveat
under M-inversion. Open: normal generation of q-primary kernel by `H^q`
alone with H-sections/extra states; derived-invisible delayed kernel
without M-inversion; general abelianization class-count threshold.

## Audit report integration (Lemmas 33-68, 2026-12-17)
Independent audit completed (`docs/agent_audit_33_68_report.md`); all
corrections applied in the worklog and summarized in
`docs/lemma_audit_2026-12-16.md`. Key fixes: Cor44.1/45.1 denominators,
Thm67 proof direction, Lemma43 `r=1` wording, Cor47.1 valid for all finite
groups, Thm58 item5 kernel generality, Lemma56 ceiling, Thm62/L46 max
combination, Thm64 operational metabelian screen, Thm66 step4 hypothesis.

## G1 fork report (2026-12-17)
See `docs/agent_g1_sparse_orbit_report.md` and
`output/g1_sparse_orbit_splitting_check.json`. Proved lemmas G1.1
(root-only dihedral template stabilizes), G1.2 (proper rotation support
gives delayed kernel word `R^m` in `ker(G_2->D_m)`), G1.3 (root-only
`D_m` ball baseline size32/10 classes). Computational cycle-type LB:
min 16 at m=11 exceptions, >=17 for m=13, >=18 for m>=17 samples;
G1-D general cycle-splitting conjecture recorded.

## G3 follow-up report (2026-12-17)
See `docs/agent_g3b_report.md` and `output/g3b_*.json`.
Proved: G3-D (elementary abelian quotient order >=17 clears), Cor G3-E
(rank/Frattini/generator-order bounds on surviving abelian and p-group
quotients), Lemma G3-F (tight-budget conjugate-state witness
dichotomy; audit correction: ell<=3 gives bounded conjugacy, not word-redundancy unless avoiding conjugator, see G3d-5), Cor G3-G (high-g3 reduction to bounded-conjugacy/G1/G2).
Computational audits recorded; universal g3 threshold still open.

## Corollary 69 (uniform bound on surviving abelian quotients, 2026-12-17) — PROVED
If `E_cl^{G_m}(B_8)<=16`, every abelian quotient `A` of `G_m` satisfies
generator images order `<=16`, p-ranks `r_2<=4, r_3<=2, r_5,r_7,r_11,r_13<=1`
and no prime `>=17`; hence
`|A|<=2^16·3^4·5·7·11·13=26,568,622,080` (extremal structure bounded by
`C16^4 x C9^2 x C5 x C7 x C11 x C13`). Recorded in
`docs/analytic_proof_worklog.md`.

## G2 follow-up (G2b) report (2026-12-17)
See `docs/agent_g2b_report.md` and `output/g2b_relation_module_audit.json`.
Proved: G2b-3 kappa homomorphism/2-kernel for arbitrary state sets;
G2b-1 exact q=11 two-state tight relation-module generation of odd kernel
by H^11 (F_11 linear-algebra certificate); G2b-2 17-power abelian tariff
(with audit correction: only actual image orders >=17 clear, not merely
H^q nontrivial in arbitrary abelian quotient). Open residuals same as
report; extra roots/q=9/derived-invisible remain.

## G1-D follow-up report (2026-12-17)
See `docs/agent_g1d_report.md` and `output/g1d_*.json`.
Proved: G1d-A rotation powers `R^k` are single `m^3`-cycles (all proper
T); G1d-B/C explicit cycle-type formulas for `T={0}`; Theorem G1d-D
analytically clears the singleton `T={0}` dihedral template for all odd
primes `m>=11`. Correction: G1-D for all m>=13 is false (m=13
cosingleton LB16; m=11 shifts LB15-16); revised goal G1-D' starts at
m>=17 with m=11,13 via abelianization. Computational data recorded;
G1d-E conditional abelianization screen at m=11.

## Corollary 70 (nilpotent quotient Frattini/rank bounds, 2026-12-17) — PROVED
If `Q` is a finite nilpotent quotient of `G_m` with `E_cl^{G_m}(B_8)<=16`:
`|Q_p/Phi(Q_p)|<=16`, p-ranks `d(Q_2)<=4, d(Q_3)<=2, d(Q_p)<=1
(p=5,7,11,13)`, no primes >=17; `|Q/Phi(Q)|<=16*9*5*7*11*13=720720`;
and `d(Q)<=4`. Recorded in `docs/analytic_proof_worklog.md`.

## G3c follow-up report (2026-12-17)
See `docs/agent_g3c_report.md` and `output/g3c_state_orbit_audit.json`.
Proved: G3c-1 tight-budget state-separation tariff (short/long
bounded-conjugacy/self-conjugator caveat vs delayed kernel dichotomy; Cor G3c-2 bounded
conjugator tariff; Theorem G3c-3 explicit D29 regular-action automaton
showing NO unconditional g3 threshold under tight budget alone (stage-1
saturation=1, beta<0.6; g3=57, E_cl=E_P=16); Proposition G3c-4
computational evidence that decorated-orbit distinctness alone is
insufficient. Residual G3 goals updated accordingly.

## G2c follow-up report (2026-12-17)
See `docs/agent_g2c_report.md` and
`output/g2c_derived_invisible_audit.json`. Proved: G2c-1 odd kernel
abelian/2-kernel for arbitrary state sets; G2c-2 small-order abelian
exception lists q=5,9,11. Computational: explicit short-relator-valid
derived-invisible H^q automata for q=5,9,11 (q=5 exact E_cl(B8)=29,
q=9 LB28, q=11 LB20; all >16 by class screens). Correction: derived-
invisible H^q is not contradictory; residual is full class-budget
condition.

## G1e follow-up report (2026-12-17)
See `docs/agent_g1e_report.md` and `output/g1e_*.json`. Proved:
G1e-A general cycle-type formula for S R^k; G1e-B eight distinct
singleton S R^k types at m>=13; G1e-C W_k formulas; Theorem G1e-D all
singleton shifts cleared for m>=13; Theorem G1e-E GAP abelianization
certificates clear all scanned m=11,13 low cases (R image order 121/169,
17-power tariff). Sparse probes for cyclic/affine/monomial recorded.
Residual: general multi-support m>=17, exhaustive m=11,13, arbitrary
sparse families.

## Corollary 69.2 (abelian quotient exponent/rank structure, 2026-12-17) — PROVED
Any abelian quotient `A` in a surviving `E_cl(B_8)<=16` candidate has
exponent dividing `lcm(1..16)=720720`, minimal generator number `d(A)<=4`
(max p-rank), and cyclic quotients have order `<=720720`; homomorphisms
to abelian groups have image exponent dividing 720720. Recorded in
`docs/analytic_proof_worklog.md`.

## Route A follow-up report (2026-12-17)
See `docs/agent_routeA_report.md` and
`output/routeA_type_derived_audit.json`. Proved: RA6 bounded-exponent
collapse for all infinite f.g. residually finite faithful filtrations;
RA7 (after audit correction: divisor-bounded N_S(T), not T-th smallest
S-smooth number) finite-order/type bound; RA8 no infinite finite-state
automaton group has uniformly bounded level cycle-type count. Sub-
exponential type growth / L1' / D' / S' remain open.

## Route B/C follow-up report (2026-12-17)
See `docs/agent_routeBC_report.md` and `output/routeBC_transfer_checks.json`.
Proved: RB5 finite two-sided class transfer f_Q(πB)<=f_G(B)<=|K|f_Q(πB);
RB6 ball-level lifting multiplicity; RB7 geometric-radii propagation;
RB8 shell/diagonal criteria; RB9 T=>exp classes; RC2 scaled diagonal SD=>T;
RC3 converse under multiplicity hypothesis. Diagnostics: diagonal rates
.6931/.8598/.8762, ball-local multiplicity key, D4 R8 92.6% fibers<=64,
lower class bound 189.84.

## G3d follow-up report (2026-12-17)
See `docs/agent_g3d_report.md` and `output/g3d_stage_root_audit.json`.
Proved: G3d-1 root-cover collapse (tight G_m≅P finite); G3d-2
short-presentation collapse; G3d-3 diameter<=2 collapse; Cor G3d-4
tight non-finite g3<=|P|/2, diameter>=3, girth>8; G3d-5 minimal-
generator conjugate delay (u delayed kernel >=10, with self-conjugator
caveat). Computational V4/D29/decorated-orbit audits recorded. Remaining
gap: P-independent g3 bound under stage-1 non-finite window.

## Lemma 71 (central state-generator order bound, 2026-12-17) — PROVED
If `E_cl^{G_m}(B_8)<=16` and a state-generator image lies in `Z(Q)` of
any quotient `Q`, its order is `<=16` (otherwise 17 distinct central
powers in `B_8(Q)` give 17 singleton classes). Recorded in
`docs/analytic_proof_worklog.md`.

## Corollaries 71.1/71.2 (central ball and central direct-factor screens, 2026-12-17) — PROVED
`|B_8(Q) cap Z(Q)|<=16` for any quotient of a surviving candidate
(central elements are singleton classes); hence 17 distinct central ball
words clear the quotient. Any abelian quotient/central direct factor K
satisfies the Cor 69 bounds: `|K|<=2^16*3^4*5*7*11*13`, `exp|720720`,
`d(K)<=4`. Recorded in `docs/analytic_proof_worklog.md`.

## Theorem 72 (precise gap disjunction for T, 2026-12-17)
T follows from any one of: Route A package (S' plus Cover/L1'/D' and
literature virtually-free/solvable class-growth theorems); Route B1
radius-growth `f_{W_m}(2m+2)>=p f_{W_m}(2m)`; Route B2 typical-fiber T;
Route C scaled diagonal SD `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}`. F8 is
the R=8 slice and requires G1-D', G2, G3 closure plus scaled promotion.
Recorded in `docs/analytic_proof_worklog.md`.

## Proof dashboard
See `docs/no_automata_survives_dashboard.md` for the live branch tree,
status labels, closure rules (F8 and T), running tracks, and latest
closed milestones. It is the single-page map to avoid losing the route
to the no-automata-survive theorem.

## Route A2 follow-up report (2026-12-17)
See `docs/agent_routeA2_report.md` and `output/routeA2_gap_audit.json`.
Proved: RA9 section word-length bound; RA10/RA10.1 derived-length and
quantitative type lower bound T_*(r,S,d) (non-effective); RA11 reduction
theorem isolating L1-explicit/D-effective+Cover; RA12 full-wreath class
lower bound. Open: S', D', effective rates, Step-1/Cover.

## Route C2 report (2026-12-17)
See `docs/agent_routeC2_report.md`, `output/routeC2_scaled_screen_check.json`.
Proved RC2-1..RC2-6: uniform-in-R screens and geometric condensation; all
abelian quotient balls polynomial `<= (2R+1)^r`; elementary abelian
quotients uniformly bounded; exponential promotion must come from a
nonabelian term. Open exact bridge RC2-MH (`E_cl^{G_{n_j}}(B_{R_j}) >=
e^{cR_j}` along geometric radii, avoiding saturation).

## G2d and Route B2 reports (2026-12-17)
- **G2d** (`docs/agent_g2d_report.md`): G2d-1 odd-kernel kappa rank
  cap independent of extra states; G2d-2 root-class LB 8/13/16 and
  q=11 tight rigidity ker(rho)∩B_8={1}; G2d-3 exhaustive q=5 H-section
  theorem (all 510 short-valid masks E_cl>=17; 112 derived masks exact
  E_cl=29). q=9/q=11 are computational samples only. Open: arbitrary
  extra state roots, exhaustive q9/q11, q11 exact classes.
- **Route B2** (`docs/agent_routeB2_report.md`): proved RB10 inverse-
  fiber identity, RB11 ball-local lifting multiplicity, RB12 tower
  product sandwich, RB13 exact criterion, RB14 residual-loss fiber
  formula, RB15 length-graded addressing bound. Open: target-radius
  growth, inverse-expectation/density, uniform tower L_i and centralizer
  control.

## G1f report (2026-12-17): G1-D′ closed
See `docs/agent_g1f_report.md` and `output/g1f_census_summary.json`.
Proved G1f-A (depth-3 cycle-type formula), G1f-B (root-identity witness),
**G1f-C (G1-D′ fully proved for all odd primes m>=17 and all nonempty
proper supports via section-sum homomorphism phi_T:G_3->Z/m)**,
G1f-D cyclic, G1f-E affine rank-one. Exhaustive census m=11,13,17 with
503 low cases at m=11,13 all cleared by GAP abelianization certificates
(ord image R = m^2>=121/169); m=17 has none below 17. Remaining G1 open:
general monomial sparse family (computational d>=4) and small-prime
composite extensions.

## Route C3 report (2026-12-17)
See `docs/agent_routeC3_report.md`, `output/routeC3_nonabelian_scaling.json`.
Proved RC3-A, RC3-1 (depth lower bounds), RC3-2 (exponential word growth
forces exponential commutator-ball mass `|B_{2R}(G_{n(R)})∩G'|>=e^{(beta-o(1))R}`),
RC3-2a (class-2 separating quotients close SD/T), RC3-2b (lamplighter
counterexample to nonabelian-kernel necessity), RC3-3 (abelian derived
subgroup fusion criterion), RC3-4 (collision/product/tuple synthesis).
RC3-6 proves SD for the lamplighter under standard normal-form hypotheses.
Open: general RC2-MH via depth/access, ball-local fusion defect
`F_N(R)=d_N(L)/c_N(L)`, or collision/chief-layer exponential term.

## G3e report (2026-12-17)
See `docs/agent_g3e_report.md` and `output/g3e_*.json`.
Proved G3e-1 tight level-constant effective state count (g_3=g_1, root
injection); G3e-2 symmetric root-ball bound |B_1(P)|<=|P|/2,
g_3<=|P|/2-1 (g_3<=(|P|-2)/4 if no inverse pairs); G3e-3 ball
factorization |B_8|<=|B_4(P)|^2, |B_4(P)|>=12, g_3>=2; G3e-4 slack
kernel-class injection (conditional on class-intersection cap M);
G3e-5 level-m twin compression and P-independent orbit/letter bound.
Corrections integrated: G3c-1 ell<=3 is bounded conjugacy, not word
redundancy (S3 counterexample); G3b rerank range is 114/120 E_cl 24..85
plus 6 order-54 E_cl=6 non-stage1 cores. D_29 boundary attains G3e-2
equality (finite/stage-failing); short-presentation GAP check m=5..29.
G3 remains OPEN (O1..O8).

## Main-thread strengthening (2026-12-17)
RC3-2' (PROVED): for any r-generated group G and normal N with abelian quotient, |B_R(G)| <= (2R+1)^r |B_{2R}(G)∩N|. Thus exponential word growth forces exponential commutator-ball mass directly in the infinite group (no separating level needed).

## Route B3 report (2026-12-17)
See `docs/agent_routeB3_report.md` and `output/routeB3_*.json`.
Proved RB16 additive shell inequality f_H(B')-f_H(B)>=f_Q(πB')-f_Q(πB)
and ratio >=1+(q-1)/Λ; RB17 improved tower sandwich with Λ=max t_D;
RB18 ball-fiber residual-loss factorization; RB19 inverse-expectation
equivalence and density separation; RB20 tower-product obstruction and
counterexamples; RB21 exact shell radius-growth criterion; RB22 finite
window girth obstruction and P1-P3 packages. Exact target pairs computed
(W2 3.44, W3 5.25, W4 6.02). Open: uniform target-radius growth, uniform
moving-level Λ/product control, density/centralizer bounds.

## Route A3 report (2026-12-17)
See `docs/agent_routeA3_report.md` and `output/routeA3_*.json`.
Proved RA13-RA13.2 (wreath cycle formula, multiset collapse, injectivity
criterion; ordered support encoding false); RA14-RA15 conditional depth
marking/multiset multiplication with explicit thresholds; RA16a-c
counterexamples to |B_R|/R and O(R) support bounds plus bounded-activity
lemma; RA17/RA19 Cover basics/section stability; RA18 Cover obstruction
for branch-kernel order growth; RA20 exact delta(k) reformulation of D';
RA21 p-group derived-length bound; RA21.1 Bellaterra audit (O(n) bits
imply O(log n) derived length if persists; unqualified D' must exclude
virtually free groups); RA22 solvable Aut(T_n) bound. Corrected
conditional bridge uses D'-NF + ball-local branch handling.

## Full proof ledger (2026-12-17)
See `docs/proof_ledger.md` for the complete dependency/status ledger, open-gate board, assembly recipes for T/F8, and corrections ledger.

## Route D report (2026-12-17)
See `docs/agent_routeD_report.md`, `output/routeD_structure_checks.json`.
Proved D1 finite-index transfer; D2 VF=>finite rigid stabilizers; D3 VF
exp classes; D4 VS exp classes; D5 VF∩VS empty under exp growth; D6
type-rich=>exp classes; D7 abelian level-transitive trivial rist; D8
lamplighter no linear support; D9 Bellaterra trivial rist; D11 Z^2
automaton; D12 lamplighter counterexample; D13 support patterns do not
inject; D14 bounded local variety subexponential. Corrected Route D:
S'' (VF, VS, or type-rich) ⇒ T for level-transitive groups; D-A dead,
replaced by D-A' (finite rist=>VF or VS, open); D-C open; non-level-
transitive case open.

## Route B4 report (2026-12-17)
See `docs/agent_routeB4_report.md`, `output/routeB4_*.json`.
Proved RB23 point-fiber reduction/density transfer with N_B and prod N_i;
RB24 global lift M exact sandwich/P2_global; RB26 exact shell split
A_new+A_split and positive-density threshold; RB27 free-group poly-fiber
density and conditional quotient transfer; RB28 residual-loss
counterexample/P3'. RB25 finite-state fixed-degree tower and moving-rate
obstructions computational. Exact wording correction: subexp M implies
SD, not equivalent; average f0/fs subexp is the exact average rate
condition. B-G1..B-G4 remain open.

## G3f report (2026-12-17)
See `docs/agent_g3f_report.md` and `output/g3f_*.json`.
Proved G3f-1 tight delayed-kernel/fiber-inflation equivalence; G3f-A1
non-finite equivalence correction; G3f-A2 nonabelian p-group
generator-order correction; G3f-3 p=2 d=1,4 and p=3 d=1 elimination;
G3f-4 abelianization forms; G3f-5 class-2 quotient orders ≤8,16,64,27
and γ3 delay dichotomy; G3f-7 trivial M cap/central M=1; G3f-8 truncated
presentation homomorphism. q11 pure-V tight stage-numerical level group
finitely stabilizes (Cor25.1), so non-finiteness essential. O6/O8/O2/O4
residual open.

## Route A5 report (2026-12-17)
See `docs/agent_routeA5_report.md`, `output/routeA5_*.json`.
Proved RA23 level-localized moved-point encoding; RA24 localized
multiset multiplication + threshold correction (only t=Ω(R) positive
density gives exp(cR) with k=R; R^α and R/logR withdrawn); RA25
bounded-activity section-mass lemma; RA26 p-group spectrum cap; RA27
local root-action obstruction; RA28 branching localization/local-Cover
trade-off. Branch computations validate GS3 recursion and show
localized mechanisms insufficient; O1/O2 remain open.

## G2e report (2026-12-17)
See `docs/agent_g2e_report.md`, `output/g2e_*.json`.
Proved G2e-1 root-class tariff; G2e-2 exp(J2)|2q and sharpened small
order lists q5 {2,10}, q9 {2,6}, q11 {2}; G2e-3 q11 tight extra-root
absorption 615->386 candidates; G2e-4 q9 Z/9 module ranks 16/18/19 with
mod-3 primitive direction and binary witness; G2e-5 q9 binary H-section
split. q5 order-10 E=16 edge realized but finite/saturated. Remaining:
full extra-state class budget, q9 derived-invisible sector, q11 exact
classes, unsaturated q5 edge.

## Route A4 report (2026-12-17)
See `docs/agent_routeA4_report.md`, `output/routeA4_*.json`.
Proved finite p-group toolkit A4-1..A4-7: order bound |P|≥p^{2dl-1},
τ≥1+log_p exp, W_n exact cycle types b_p(p^n) with Θ(n²) log count,
faithful p^n-point embedding bounds, p-group T_*(r,p,d) non-effective
RA10.1, universal L1' failure via regular W_n actions. A4-8 corrected:
torsion p-group not VF, but p-group level quotients do not imply
torsion (Bellaterra/odometer), retain VF alternative. A4-9/10 dl≤n and
conditional linear D'; A4-11 conditional closure with Cover+p-L1'+p-D'.
Remaining p-group goals A4-G1..G4.

## Route B5 report (2026-12-17)
See `docs/agent_routeB5_report.md`, `output/routeB5_*.json`.
Proved RB29 composite point-fiber N_glob refinement/P3'' and global
class-mass bounds; RB30 shell formulas plus odometer A_split=0
counterexample; RB31 free-product poly-fiber theorem and Bellaterra
positive example; RB32 long-conjugator W3/W4 witnesses and point-fiber
data; RB33 moving M bounds. B-G1/B-G2/B-G4 remain open.

## Route D2 report (2026-12-17)
See `docs/agent_routeD2_report.md`, `output/routeD2_*.json`.
Proved D2-1/2 nonabelian H wr Z not residually finite, no rooted-tree
action (kills A5/d≥5 test); D2-3 finite rist eventually trivial;
D2-4 partial D-A′ closures; D2-5/6 support subadditivity and bounded
automata; D2-7 H1 failures incl combined Grig+lamplighter; D2-8 Cover/
packing obstructions; D2-9 H-local criterion; D2-10/11 propagation to
finite-index/quotients/section quotients; D2-12 non-level-transitive
examples computational. D-A′, D-C, D-intrans remain open.

## Route A6 report (2026-12-17)
See `docs/agent_routeA6_report.md`, `output/routeA6_*.json`.
Proved RA29 regular-action reduction tau_min=o(H); RA30 o(H)=2
classification/extrema; RA31 Omega-exponent refinement and T_*^Ω;
RA32 p-group order sharpening; RA33 metabelian bound; RA34 fixed-d
Schreier bound; RA35 p-group linear-Cover bypass (ell=O(log n), with
D'-NF excludes non-solvable non-VF). Restricted Burnside remains open
for all-actions/multi-prime; census low-o high-ell examples computational.

## Route C4 report (2026-12-17)
See `docs/agent_routeC4_report.md`, `output/routeC4_*.json`.
Proved C4-1 exact fusion identities; C4-2 metabelian finite-group
counterexample with exponential F_N (only <=2 outer classes); C4-3
polynomial fusion for torus lamplighters; C4-4/C4-5 conditional NF-n
lamplighter fusion and shared-path metric access sharpening rate to
c<ln2/4; C4-6 naive disjoint-addressing exp(O√R) model obstruction.
Atlas/chief/small-level data computational. C-MH1'/MH2a/MH2b remain open.

## G1g report (2026-12-17)
See `docs/agent_g1g_report.md`, `output/g1g_*.json`.
Proved G1g-A lifted section-sum homomorphism dihedral order d^2, closing
all odd dihedral supports with d>=5 (all odd primes m>=5 and composite
d>=5); residual exactly d=3 m=3c, |T|=c,2c (general GOAL). Proved/piece
certified monomial d>=6 root-class >=17 (d>=17 analytic, 12..16 finite
symbolic, 6..11 exact certificates), d=4,5 exhaustive LB19 standard
pair supports; d3 outside beta. G3e-O3 sparse large-orbit mostly closed;
residual dihedral d3 and wider decorated variants.

## G3g report (2026-12-17)
See `docs/agent_g3g_report.md`, `output/g3g_*.json`.
Proved G3g-1 mealy section-descent/girth monotonicity/bounded-depth new
short kernels + O6 wording correction (persistent old lifts possible);
G3g-2 tight inflation depth bound; G3g-6 section-state dichotomy for
tight non-finite g=1,2; G3g-7 root-multiplicity M bound and injective
antipodal-free M=1 regime; G3g-9 inert fixed-letter non-splitting
observation. O8 class-2 census 33 groups, 10 order64 conditional
elimination, 23 residual; q11/odometer/A4 computations. G3 remains open.

## G2f report (2026-12-17)
See `docs/agent_g2f_report.md`, `output/g2f_*.json`.
PFEC q9 binary all 117 short relators zero H-functional; Lemma G2f-1
H^d/H^{d-9} splitting criterion 13+k; sample masks cleared incl
near-tight via explicit pair. PFEC q9 full-section rotation constraints
(e_H free,e_M rank16 kernel2); V-rank sampled. PFEC q11 72 vanishing
roots reduce J2 to elementary abelian 2-kernel; 38 roots comp module
tests. q5 order10 finite edge excluded by window; unsaturated residual
open.

## Route A8 report (2026-12-17)
See `docs/agent_routeA8_report.md`, `output/routeA8_derived_depth.json`.
Proved A8-RA29 level derived-length increment bound; A8-RA30 order-bit
constraints on delta(k) and Bellaterra VF failure; A8-RA31 regular-branch
section inclusions (no rate); A8-RA32 commutator-depth recurrence => linear
delta under hypotheses. Named/tiny tables computational; D'-NF refined
to O3a-O3d gaps (branch recurrence, tame tower classification, slow-order
exclusion, subsequence/rate).

## Route A7 report (2026-12-17)
See `docs/agent_routeA7_report.md`, `output/routeA7_*.json`.
Proved A7-RA29 depth-marker obstruction k(R)=o(R); A7-RA30 no A=1
branching localization (A≥2); A7-RA31 p-group partition cap
τ≤B_p(p^r)≤p^{r(r+1)/2}, window r=Ω(√log R); A7-RA32 exact LTS/
LTS-mult/WS conjectures for O1/O2; scaling computations show no
positive-density localized supply yet.

## Route B6 report (2026-12-17)
See `docs/agent_routeB6_report.md`, `output/routeB6_*.json`.
Proved RB34 free/free-product direct shell theorem (Theta(λ^R/R)
classes, uniform shell ratio>1; conditional quotient FC; unconditional
F2/Bellaterra); RB35 actual W3/W4 FC failure at R1 and 53.5%/36.4%
ball merge at R8, composite N_glob data; RB36 class-fiber bound
M≤N_glob F_Q^max and exponential max fibers in free groups/Free
products showing typical FC insufficient for worst-case M. B-G1/B-G2/
B-G4 remain open.

## Route C5 report (2026-12-17)
See `docs/agent_routeC5_report.md`, `output/routeC5_*.json`.
Proved C5-1 wreath-exponent critical-depth outer fusion bound
F_N≤L_d^{nr} polynomial at d^n≤CR; C5-2 critical-depth SD reduction
under level-ball growth + abelian G' or subexp M; C5-3 double-defect
factorization |L|=M F c; C5-4 general shared-path access; C5-6 cyclotomic
finite-group exponential ball with linear classes. C5-5 Basilica delay
computational/conditional. Deep C-MH gates remain open.

## Route D3 report (2026-12-17)
See `docs/agent_routeD3_report.md`, `output/routeD3_*.json`.
Proved D3-1 nonabelian wreath obstruction; D3-2 diagonal subdirect
normal form of finite rigid stabilizers; D3-3 tame D-A' cases (Bellaterra
fake rigid caveat); D3-5 regular-branch depth1 localization linear;
D3-6 multiset wall no support/multiset proof of D-C from type-poorness;
D3-7 root-action and D3-8 section closure partial intransitive facts;
D3-9 computational non-level-transitive examples. D-A', D-C, D-intrans
remain open.

## Route C6 report (2026-12-17)
See `docs/agent_routeC6_report.md`, `output/routeC6_*.json`.
Proved C6-1 Zsigmondy/prime-smoothness obstruction to transitive
cyclotomic layers in fixed-alphabet finite-state automata; C6-2 exact
max-fibre/collision criterion c_N≥|L|/M_Q≥|L|²/Σl_C². Critical/branch
ball growth and growing inner M_N data computational; supercritical
fusion, asymptotic M_N, general collision/chief term open.

## G1h report (2026-12-17)
See `docs/agent_g1h_report.md`, `output/g1h_*.json`.
Proved G1h-A E_cl^{G3}(B5)≥18 for all odd m≥3 all proper T, closing all
odd-m dihedral residual incl d=3/m=3; G1h-B even m d≥3 closed; G1h-C
even d=2 abelian order N criterion N≥9 closes, N=8 residual; monomial
d4,5 wider screens computational (low cases all ratio<1.5); G3e-O3
clarified standard vs general generating/decorated residual.

## G2g report (2026-12-17)
See `docs/agent_g2g_report.md`, `output/g2g_*.json`.
Proved G2g-1 pair-sum obstruction; exhaustive size-9 q9 scan + 800-mask
pair certificate => E_cl≥17 for all 262,140 binary H-section masks with
H^9≠1 (H^9=1 four masks finite/LB26): q9 binary family CLOSED. q11
2-kernel visibility conditional, multi-extra probes computational; q5
acyclic finite-tower theorem; cyclic q5 edge remains GOAL.

## Route B7 report (2026-12-17)
See `docs/agent_routeB7_report.md`, `output/routeB7_*.json`.
Proved RB37 shell mechanism split M1/M2/M3 (m4 M1=0 quotient-class
enlargement dominates); RB38 ball-size sandwich for composite N_glob;
RB39 centralizer-orbit lower bound showing typical FC cannot give
uniform subexp max fiber; RB40 moving-M lower anchor. B-G1/B-G2/B-G4
remain open.

## Route A9 report (2026-12-17)
See `docs/agent_routeA9_report.md`, `output/routeA9_ra32_and_tame.json`.
Proved RA33 regular-branch congruence self-similarity conditional
St(r)≤K' giving linear delta; named branch conditional statuses;
full classification a2t_0a03 (solvable length3 infinite); a2t_a15
computational log pattern; RA36 subsequence/all-k. D'-NF refined into
branch/LT/general pending O3a-O3d.

## G2h report (2026-12-17)
See `docs/agent_g2h_report.md`, `output/g2h_*.json`.
Computational q11 shared dim21 B_HM on 12 roots; four cyclic q5
perturbations none order2/10 E≤16; q9 discrete I/M V-rank0 on 9 masks
and g2c M-section sanity; exact-class implications restated. No new
universal theorem; F8-G2 residual unchanged.

## G1i report (2026-12-17)
See `docs/agent_g1i_report.md`, `output/g1i_*.json`.
Proved G1i-A 8|N alternating-sum for even d=2; G1i-B N=8 commutator
17th class / N≥16 abelian count, closing all even m≥4 dihedral cases;
standard dihedral template closed all m≥4 all proper T. Monomial d4,5
exact finite low tables obstruction and screens computational; G3e-O3
general generating/decorated residual clarified.

## Route D4 report (2026-12-17)
See `docs/agent_routeD4_report.md`, `output/routeD4_*.json`.
Proved D4-1/D4-2 section/cycle-product word budget KR; D4-3 cycle
products do not escape multiset wall under type-poorness (caveat);
D4-4 binary Goursat graph rigidity; D4-5 finite-quotient fake-kernel
tests; D4-6 pro-2 section quotient obstruction for ternary intransitive
candidates. D-C, D-A', D-intrans remain open.

## Route C7 report (2026-12-17)
See `docs/agent_routeC7_report.md`, `output/routeC7_*.json`.
Proved C7-1 diameter+entropy reduction for critical-depth ball growth;
C7-2 unipotent rank bound o_N≤(pm)^{r0}, polynomial supercritical
outer fusion at n=Θ(R),m=O(n). Diameter/inner M_N/M_Q asymptotics
computational/open; C-MH gates remain open.


## Route A10 report (2026-12-17)
See `docs/agent_routeA10_report.md`, `scripts/routeA10_tame_and_branch.py`, `output/routeA10_tame_and_branch.json`.
Proved A10-RA37 conditional infinity mechanism for a2t_a15 (`w_k` root permutations; verified k≤6); A10-RA34 infinite-abelianization obstruction to RA32-H1/RA33 CSP `St(r)≤K'` (Basilica obstructed; Grig/GS3/FG uninhibited but CSP open). Computational slow-order surveys and tiny derived tables (binary a3 candidates, a3t/a2t records). Solvability/VF/CSP remain open.


## Route B8 report (2026-12-17)
See `docs/agent_routeB8_report.md`, `scripts/routeB8_*.py`, `output/routeB8_*.json`.
Proved RB41 two-level M2 counting bound `(r_D-u_D)/F_shell≤b_D≤r_D` (M2≥(r_old-U)/F_shell); W3/W4 R8→10 mechanisms; RB42 exact short centralizer balls and actual-tower Fmax lower bounds; RB43 rate-gap exclusion of fixed W1 bottom in window; RB44 centralizer-explosion necessary condition for uniform subexp Fmax. All B gates remain open; no T/F8 closure.


## Route D5 report (2026-12-17)
See `docs/agent_routeD5_report.md`, `scripts/routeD5_audit.py`, `output/routeD5_audit.json`.
Growth correction: Grigorchuk and FG have intermediate word growth (not exponential); exponential branch cases are GS3, Basilica, Hanoi3. Proved D5-1 (type-poor ⇔ subexponential new sphere types, H5 equivalent to type-richness), D5-4/D5-5 tame just-infinite and diagonal subdirect normal form, D5-7 a2t_0a03 section-closure loop equals G; D5-2/3/6/8 computational/conditional. D-C, D-A', D-intrans remain open.


## Route D6 report (2026-12-17)
See `docs/agent_routeD6_report.md`, `scripts/routeD6_audit.py`, `output/routeD6_audit.json`.
Computational GS3/Hanoi new-sphere windows; negative audit of free assignment multiplicity; Basilica infinite-index localization obstruction; just-infinite infinite-abelianization ⇒ Z and finite-abelianization/non-solvable diagonal reduction for D-A′; local transitivity criterion D6-6 and ternary spine-orbit lemma D6-7; D6-D proposed dichotomy GOAL. D-C, D-A′, D-intrans remain open.


## Route B9 report (2026-12-17)
See `docs/agent_routeB9_report.md`, `scripts/routeB9_*.py`, `output/routeB9_*.json`.
Proved RB45 rate form of centralizer-fiber obstruction; computed length-10 commuter W of X in W1..W6 and truncated centralizer balls; RB46 injective first-step collapse `N_{D,D-2}=N_{D-1,D-2}` (general `≤min` bound withdrawn; corrected to product sandwich); RB47 exact W4 M2 absorption U=37,674 and surviving profiles. B-G1/B-G2/B-G4 remain open.


## G1j report (2026-12-17)
See `docs/agent_g1j_report.md`, `scripts/g1j_*.py`, `output/g1j_*.json`.
Proved exact metabelian/semidirect conjugacy criterion for dihedral templates (validated regular D3 E_cl59); exact computational closures of regular D_m m5..13, alternative D5 pair, non-twin decorated two-orbit cases (all exact E_cl≥20 in window); monomial d4,5 bit-constant/random/mutation screens and exact low obstructions; uniform all-table/general generating/O4 remain GOAL.


## Route A11 report (2026-12-17)
See `docs/agent_routeA11_report.md`, `scripts/routeA11_tame_proofs.py`, `output/routeA11_tame_proofs.json`.
SLP root period for a2t_a15 to k=16/24 (unproved); PROVED a3t_22a finite order48 and a3t_d50e infinite solvable length3; a3_cafed quotient of VF open; binary a3_b643/a3_cc linear-ell-compatible; small-r CSP lower bounds r≥4/3/3; Basilica RA34 and WB-R candidate. D'-NF open.


## Route B10 report (2026-12-17)
See `docs/agent_routeB10_report.md`, `scripts/routeB10_*.py`, `output/routeB10_*.json`.
Corrected composite sandwich RB48.1 (`N_{D-1,D-2}≤N_{D,D-2}≤N_{D,D-1}N_{D-1,D-2}`), refuting B9 min bound; section recursion reduces `[X,W]=1` to five-token TI (verified D≤30, conditional all D); exact shell recurrence RB50 `Δf_D=Δf_{D-1}+E_lift+M1+M2` and resolved W2-W4 terms; immediate two-level fibers RB49 small in tested models. B gates remain open.


## Route A12 report (2026-12-17)
See `docs/agent_routeA12_report.md`, `scripts/routeA12_followup.py`, `output/routeA12_followup.json`.
Depth-2 portrait collision blocks naive a2t_a15 invariant; a3_cafed no short relator ≤8 at level8 (injectivity open); GS3/FG level4 orders allow r=3 containment (tests timed out, no verdict); Basilica derived series/abelianization finite data; WB-R open.

## Route C8 report (2026-12-17)
See `docs/agent_routeC8_report.md`, `scripts/routeC8_*.py`, `output/routeC8_*.json`.
Proved ball domination and subexp/diameter obstruction (Grigorchuk literature-conditional); H1⇒H2⇒H3/H4 hierarchy; abelian p-layer unipotent fusion bounds (proof patched away from false f=pB step); bounded-class extension; nonabelian M_N/M_Q bounds and wreath counterexample to outer-fusion control; chief-layer c_N bound and critical-depth criterion conditional on log|G_n''|=o(R); corrected reversed C6/C7 collision chain. C-MH gates remain open.


## Route B11 report (2026-12-17)
See `docs/agent_routeB11_report.md`, `scripts/routeB11_*.py`, `output/routeB11_*.json`.
Proved RB51 `[X_D,W_D]=1` all D by parity section induction (TI upgraded PROVED); RB52 successive centralizer commuters at lengths10,11,12, `<X,W,V>` covers25/27 W2 R12; RB53 fixed-radius cumulative shell identity and diagonal two-parameter requirement. B gates remain open.


## Route B12 report (2026-12-17)
See `docs/agent_routeB12_report.md`, `scripts/routeB12_*.py`, `output/routeB12_*.json`.
Proved RB54 all-depth commutation of V,Z with X and `<X,W,V,Z>` covers all 27 W2 R12 commuters; RB55 free-deficit bound `N_{m,m-1}≤δ_{m-1}-δ_m+1` and conditional subexp criterion; RB56 restatement. B gates remain open.


## Route A13 report (2026-12-17)
See `docs/agent_routeA13_report.md`, `scripts/routeA13_followup.py`, `output/routeA13_followup.json`.
Proved parity conservation law for a2t_a15 reducing all-k to Q_fixed=0 (checked k≤6); a3_cafed length≤10 search 0 hits; GS3 r=3 level4 containment finite test true, FG/Grig open; Basilica WB-R open.


## Route C9 report (2026-12-17)
See `docs/agent_routeC9_report.md`, `scripts/routeC9_*.py`, `output/routeC9_*.json`.
Proved C9-1 subexp H2/H3/H4 obstructions; conditional C9-2 lamplighter critical-depth H3/H4 failure under NF-n; C9-3 just-infinite branch obstruction to log|G_n''|=o(R); C9-4 ball-local chief/collision refinement; C9-5 supercritical exponent correction. Hybrid Hcrit-or-Hsuper criterion GOAL; C-MH gates open.


## Route D7 report (2026-12-17)
See `docs/agent_routeD7_report.md`, `scripts/routeD7_audit.py`, `output/routeD7_audit.json`.
D7-1 realizability obstruction; D7-2 Basilica B_n' generator data; D7-3 finite-abelianization D-A′ reduction; D7-4/D7-5 spine/parity finite data and obstructions. D-C, D-A′, D-intrans remain open.


## Route A14 report (2026-12-17)
See `docs/agent_routeA14_report.md`, `scripts/routeA14_followup.py`, `output/routeA14_followup.json`.
PROVED a3_cafed non-injective via (ABC)^4=1 exact identities (proper quotient of infinite P); a2t_a15 Q_fixed 3-state formula through k≤7; CSP/Basilica finite data only; D'-NF open.


## G1k report (2026-12-17)
See `docs/agent_g1k_report.md`, `scripts/g1k_*.py`, `output/g1k_*.json`.
Proved G1k-A/B/C closure of all odd-m nonempty-T two-orbit decorated D_m (E_cl≥17/18), G1k-D classification of odd D_m transitive actions, G1k-E regular D_m T=<r>/reflected coset E_cl≥17 all odd m≥5; monomial d4,5 and regular rows computational screens; even-m/arbitrary T/O4/uniform monomial remain GOAL.


## Route A15 report (2026-12-17)
See `docs/agent_routeA15_report.md`, `scripts/routeA15_followup.py`, `output/routeA15_followup.json`.
Proved P≅D8 *_C2 (C2×C2) virtually free and G strict quotient of P via exact length-20 relator (ABCAB)^4=1; ell=3 through level8 (candidate solvable length3); a2t_a15 Q_fixed/CSP/Basilica unchanged. D'-NF open.


## Route D8 report (2026-12-17)
See `docs/agent_routeD8_report.md`, `scripts/routeD8_*.py`, `output/routeD8_*.json`.
Faithful GS3/Hanoi level6 sphere windows; Basilica B_n' small-level distortion data; 29-fingerprint D-A' scan; aggregate period-2 parity profile for a2t_a15 w_k through k≤6; all computations finite, D gates open.


## Route A16 report (2026-12-17)
See `docs/agent_routeA16_report.md`, `scripts/routeA16_followup.py`, `output/routeA16_followup.json`.
Reduced-P search to syllable10 no new relators; P2 unclassified; a2t_a15 transducer hierarchy obstruction; CSP/Basilica unchanged.


## Route C10 report (2026-12-17)
See `docs/agent_routeC10_report.md`, `scripts/routeC10_*.py`, `output/routeC10_*.json`.
Proved C10-1 entropy-dilution barriers, C10-2 separating-depth/entropy matching criterion for H2-o/H3, C10-3 ball-local inner-defect bounds; Basilica level5 |G''|=2^12 ratio .375 computed. H2/H2-o, wreath finite-state realization, C-MH gates remain open.


## Route B13 report (2026-12-17)
See `docs/agent_routeB13_report.md`, `scripts/routeB13_*.py`, `output/routeB13_*.json`.
Exact W2 centralizer structure (order3.5M, four-word index108); free-deficit monotonicity/stabilization D_δ(R) and drop bounds; class-count monotonicity/fixed-R stabilization. B gates remain open.


## Route D9 report (2026-12-17)
See `docs/agent_routeD9_report.md`, `scripts/routeD9_audit.py`, `output/routeD9_audit.json`.
D9-1 witnesses; D9-2 Basilica conjugates fail; D9-3 PROVED abstract coset-tree counterexample to D-A′ without finite-state (SL(3,Z)); D9-4/D9-5 Q_fixed balanced/parity k≤7. D gates remain open.


## Route C11 report (2026-12-17)
See `docs/agent_routeC11_report.md`, `scripts/routeC11_*.py`, `output/routeC11_*.json`.
Proved C11-1 approximate-kernel H2-o criterion; C11-2 solvable derived-layer constraint o_{Q'}>1; C11-3 Basilica G'' recurrence Ω(2^n) under standard weak branch. H2/H2-o, nonabelian inner mechanisms, C-MH gates remain open.


## Route D10 report (2026-12-17)
See `docs/agent_routeD10_report.md`, `scripts/routeD10_audit.py`, `output/routeD10_audit.json`.
a3_cafed finite-state D-A' candidate data; witness obstruction unchanged; aggregate parity profile not closed under F (6/14 conflicts); D gates open.


## Route B14 report (2026-12-17)
See `docs/agent_routeB14_report.md`, `scripts/routeB14_*.py`, `output/routeB14_*.json`.
Length13 commuters reduce W2 centralizer index to 3; kernel-girth equivalence RB61 and exact g_D bounds; conditional diagonal class-stabilization criterion RB62; B gates open.


## G1l report (2026-12-17)
See `docs/agent_g1l_report.md`, `scripts/g1l_*.py`, `output/g1l_*.json`.
Closed all even-m two-orbit decorated D_m; proved multi-orbit projection/O4 closure for standard dihedral templates; regular Phi_2 closure and d=1 Rsub; monomial adversarial search. Exceptional regular splits/general generating pairs/non-orbit columns/uniform monomial remain open.


## Route A17 report (2026-12-17)
See `docs/agent_routeA17_report.md`, `scripts/routeA17_followup.py`, `output/routeA17_followup.json`.
Reduced-P search syllable12 no new relators; level9 |G9|=2^14 ell3; a2t_a15 parity profile k≤10; CSP/Basilica unchanged.


## Route A18 report (2026-12-17)
See `docs/agent_routeA18_report.md`, `scripts/routeA18_followup.py`, `output/routeA18_followup.json`.
Level10/11 orders 2^15/2^16 ell3; reduced-P search syllable13 no new relators; richer descriptor conflict; CSP/Basilica unchanged.


## Route C12 report (2026-12-17)
See `docs/agent_routeC12_report.md`, `scripts/routeC12_*.py`, `output/routeC12_*.json`.
Proved C12-1 lower-central stratified inner bound; C12-2 second-moment H2-o criterion; C12-3 abstract solvable o_{Q'}=2 large-inner family; C12-4 Basilica weak-branch from Mealy recursion (C11-3 unconditional). C gates remain open.

## Route B15 report (2026-12-17)
See `docs/agent_routeB15_report.md`, `scripts/routeB15_*.py`, `output/routeB15_*.json`.
R14 exonerations leave W2 centralizer index3 open with missing length≥15; RB64 relator/kernel girth sandwich; RB65 restatement; B gates open.


## Route B16 report (2026-12-17)
See `docs/agent_routeB16_report.md`, `scripts/routeB16_*.py`, `output/routeB16_*.json`.
Proved RB66 all-D commutation of four R13 words via periodic rules; light R15 probe no index3 fill; RB67 girth sandwich; RB68 restatement. B gates open.

## Route D11 report (2026-12-17)
See `docs/agent_routeD11_report.md`, `scripts/routeD11_audit.py`, `output/routeD11_audit.json`.
D11-1 structural recursions A=(C,SC),C=(A,A),S=(1,1)σ for a3_cafed; D11-2 non-monotone finite kernels; depth-2 descriptor conflict; D gates open.


## Route C13 report (2026-12-17)
See `docs/agent_routeC13_report.md`, `scripts/routeC13_*.py`, `output/routeC13_*.json`.
Proved C13-1 fixed-stratum scaling obstruction for just-infinite towers; exact small strata masses, Basilica n2 kernel/collision test, small p-group o_N search. C gates remain open.


## G1m report (2026-12-17)
See `docs/agent_g1m_report.md`, `scripts/g1m_*.py`, `output/g1m_*.json`.
Regular exceptions mod-M certificates; exhaustive D5 two-reflection; PROVED automatic orbit preservation and O4 reduction; PROVED monomial root-ball ratio reduction to kernel word length≤16; remaining GOAL.


## Route A19 report (2026-12-17)
See `docs/agent_routeA19_report.md`, `scripts/routeA19_a3cafed_structure.py`, `output/routeA19_a3cafed_structure.json`.
a3_cafed St(1)=<A,A',C>, K' generated by U=[C,A],V=[C,A'] with [U,V]≠1 (K not metabelian, but ell(G)=3 not refuted); level data/status open.


## Route B17 report (2026-12-17)
See `docs/agent_routeB17_report.md`, `scripts/routeB17_*.py`, `output/routeB17_*.json`.
Proved RB69 universal commuter product lower bound (6448 by R50 every W_D) and sharpened centralizer rate criterion γ<β/2 ⇒ exponential Fmax; 45/119 R14 W2 commuters fail to lift to W3-6. B gates open.


## Route C14 report (2026-12-17)
See `docs/agent_routeC14_report.md`, `scripts/routeC14_*.py`, `output/routeC14_*.json`.
Proved C14-1 o_{Q'}≥p² for finite p-groups with nonabelian derived subgroup; C14-2 reduces stratified exponential d_N to one stratum ratio; H2/realization open.


## Route A20 report (2026-12-17)
See `docs/agent_routeA20_report.md`, `scripts/routeA20_a3cafed_derived.py`, `output/routeA20_a3cafed_derived.json`.
W=[U,V]∈G'' nontrivial; finite G_n'' elementary abelian rank n-3 through n9, ell3 through n11; G''≤St(2); abelianity/infinity D-A′ open.


## Route B18 report (2026-12-17)
See `docs/agent_routeB18_report.md`, `scripts/routeB18_*.py`, `output/routeB18_*.json`.
Proved RB71 centralizer short-ball upper bounds and bounded D_δ⇒γ=0; exact W2/W3 full centralizer orders/index growth; B gates open.


## Route C15 report (2026-12-17)
See `docs/agent_routeC15_report.md`, `scripts/routeC15_*.py`, `output/routeC15_*.json`.
C15-1 p=2 o=4 modular reduction; C15-2 shallow lower-central stratum obstruction; partial order-256 scan; H2/realization open.


## G1n report (2026-12-17)
See `docs/agent_g1n_report.md`, `scripts/g1n_*.py`, `output/g1n_*.json`.
G1n-A kernel-branch equivalence; stored low kernel tables finite E_cl26; G1n-B level-truncation class lifting; striking D5 decorated table closed by level-2 quotient 61 classes; random exceptional mod-M certificates; remaining GOAL.


## Route A21 report (2026-12-17)
See `docs/agent_routeA21_report.md`, `scripts/routeA21_a3cafed_diag.py`, `output/routeA21_a3cafed_diag.json`.
Proved G''≤St(3); finite-level diagonal depth-3 sections D_{n-3} elementary abelian; DIAG3 conditional proves ell(G)=3; all-n proof/infinity/D-A' open.


## Route B19 report (2026-12-17)
See `docs/agent_routeB19_report.md`, `scripts/routeB19_*.py`, `output/routeB19_*.json`.
Exact kernel girths g2=3,g3=5; RB75 exact centralizer lift obstruction and R14 lift-cost gap; B gates open.


## Route B20 report (2026-12-17)
See `docs/agent_routeB20_report.md`, `scripts/routeB20_*.py`, `output/routeB20_*.json`.
Proved RB77 exact commutator image/fixed kernel sizes, cycle recurrence, centralizer extension and short-ball kernel-product bound; surjectivity verified D2,3; B gates open.


## Route C16 report (2026-12-17)
See `docs/agent_routeC16_report.md`, `scripts/routeC16_*.py`, `output/routeC16_*.json`.
C16-1 p=2 o=4 module dim2-4 and full order-256 scan zero; C16-2 requires exponential lower-central factor at superlog depth; H2/realization open.


## G1o report (2026-12-17)
See `docs/agent_g1o_report.md`, `scripts/g1o_*.py`, `output/g1o_*.json`.
Kernel branch audit/hypothesis K; m4 regular exhaustive d2 mod8 and m5 d5 sample; decorated D5 low pair-LB closed by level2 quotients; remaining GOAL.


## Route C17 report (2026-12-17)
See `docs/agent_routeC17_report.md`, `scripts/routeC17_*.py`, `output/routeC17_*.json`.
C17-1 unique dim2 module for p=2 o=4; C17-2 separating-depth criterion and correction downgrading C13-3 depth10 numbers to quotient approximations; H2/deep/realization open.


## Route C18 report (2026-12-17)
See `docs/agent_routeC18_report.md`, `scripts/routeC18_ball_depth11.py`, `output/routeC18_ball_depth11.json`.
C18-1 residual dim2 square constraints; depth11 quotient ball 7545 not separation; H2/deep/realization open.


## Route D12 report (2026-12-17)
See `docs/agent_routeD12_report.md`, `scripts/routeD12_audit.py`, `output/routeD12_audit.json`.
D12-1 conditional H_N ⇒ a3_cafed virtually solvable (D-A′ holds); finite evidence; D12-3 alternating GS3 family nonexponential; D12-4 cycle-type period-2 fails level6. D gates open.


## Route B21 report (2026-12-17)
See `docs/agent_routeB21_report.md`, `scripts/routeB21_*.py`, `output/routeB21_*.json`.
Corrected B20 commutator image formula RB79.1; proved D4 centralizer extension surjectivity; exact sparse K2^α ball counts. B gates open.


## Route A22 report (2026-12-17)
See `docs/agent_routeA22_report.md`, `scripts/routeA22_a3cafed_sections.py`, `output/routeA22_a3cafed_sections.json`.
Exact partial diagonal depth-3 sections/commutators; finite n≤13 formulas and dihedral quotients D_m; ord_n(AB) formula n≤16. G'' abelianity/infinity/all-n structural conjecture open.


## Route D13 report (2026-12-17)
See `docs/agent_routeD13_report.md`, `scripts/routeD13_audit.py`, `output/routeD13_audit.json`.
PROVED D13-1/2: a3_cafed normalizes abelian XOR translation subgroup T, G/T quotient of D∞, hence G'''=1, solvable length≤3, finite or virtually solvable, satisfies D-A′. Main finite-state D-A′ candidate resolved affirmatively.


## Route B22 report (2026-12-17)
See `docs/agent_routeB22_report.md`, `scripts/routeB22_*.py`, `output/routeB22_*.json`.
RB82 K3^α ball and sparse K2/K3/K4 hierarchy, centralizer finite bound45 at R5; RB83 D5 kernel-power lifts pass; B gates open.


## Route B23 report (2026-12-17)
See `docs/agent_routeB23_report.md`, `scripts/routeB23_*.py`, `output/routeB23_*.json`.
Proved D5 centralizer surjectivity via all349 generator lifts; RB86 K4-6 trivial through R20 and sparse hierarchy. B gates open.


## Route B24 report (2026-12-17)
See `docs/agent_routeB24_report.md`, `scripts/routeB24_*.py`, `output/routeB24_*.json`.
RB88 D6 kernel-power lifts; RB89 centralizing-kernel length intervals h_j; B gates open.


## Route A23 report (2026-12-17)
See `docs/agent_routeA23_report.md`, `scripts/routeA23_a3cafed_proof.py`, `output/routeA23_a3cafed_proof.json`.
MAJOR: PROVED for all m D_m=<<S>>=H_m elementary abelian order2^m, whence a3_cafed is infinite, N=<<S>>^G abelian, G/N dihedral, G'' abelian, G'''=1, ell(G)=3, DIAG3 all n. a3_cafed fully resolved (infinite solvable length3); exact |G_n| formula/AB auxiliary open.


## Route B25 report (2026-12-17)
See `docs/agent_routeB25_report.md`, `scripts/routeB25_*.py`, `output/routeB25_*.json`.
MAJOR: PROVED all-D centralizer extension surjectivity via unique maximal X-cycle and two-support coboundary; exact all-D centralizer order recursion. Remaining B gates short-ball/girth/shell open.


## Route B26 report (2026-12-17)
See `docs/agent_routeB26_report.md`, `scripts/routeB26_*.py`, `output/routeB26_*.json`.
RB94 section localization and local <b>∩C(a)={1}; RB95 lamplighter girth/fiber probe; B gates open.


## Route B27 report (2026-12-17)
See `docs/agent_routeB27_report.md`, `scripts/routeB27_*.py`, `output/routeB27_*.json`.
RB97 maximal-cycle segment dichotomy; RB98 exact X_D cycle spectra through D6; short K_j^α count/gamma open.


## Route A24 report (2026-12-17)
See `docs/agent_routeA24_report.md`, `scripts/routeA24_a2t_proof.py`, `output/routeA24_a2t_proof.json`.
MAJOR: PROVED all-k Q_fixed(w_k)=0 via T_a²=id and 48-state portrait lemma; RA37 unconditional ⇒ ord_n(y)≥2^n ⇒ a2t_a15 infinite. Solvability/VF/type open; CSP/Basilica unchanged.


## Route B28 report (2026-12-17)
See `docs/agent_routeB28_report.md`, `scripts/routeB28_*.py`, `output/routeB28_*.json`.
RB100 counting obstruction (length+exponent leaves ~3^L/√L words); RB101 lamplighter girths; B gates open.


## Route D14 report (2026-12-17)
See `docs/agent_routeD14_report.md`, `scripts/routeD14_audit.py`, `output/routeD14_audit.json`.
PROVED small-sweep D-A′ candidates have infinite rigid stabilizers (removed); GS3 explicit rigid element; a2t_a15 transient order2 rigid kernels levels4-7. D-C/D-A′ general/D6-D open.


## G1p report (2026-12-17) — F8 REFUTED
See `docs/agent_g1p_report.md`, `scripts/g1p_*.py`, `output/g1p_*.json`.
F8 as stated is FALSE: 8 3-state D3 two-reflection non-finite tables satisfy full window with exact E_cl^{G3}(B8)=16<17. Monomial hypotheses K/K' refuted by finite d5 double-cell E_cl14/16 tables. Regular m4/m5 orbit exhaustion and D3 all-table exhaustive screens; repaired F8 needed.


## Route A25 report (2026-12-17)
See `docs/agent_routeA25_report.md`, `scripts/routeA25_a2t_structure.py`, `output/routeA25_structure.json`.
PROVED a2t_a15 ell(G)≥5 (G8^{(4)} order4); finite structure n≤8; solvable/VF/type open; D'-NF-general threat conditional. CSP/Basilica open.


## Route B29 report (2026-12-17)
See `docs/agent_routeB29_report.md`, `scripts/routeB29_*.py`, `output/routeB29_*.json`.
Proved RB103 support localization and base threshold; RB105 rate clarification (bounded Dδ⇒γ=0, sublinear alone insufficient); RB104/106 exact data. B gates open.


## G1q report (2026-12-17)
See `docs/agent_g1q_report.md`, `scripts/g1q_*.py`, `output/g1q_*.json`.
Diagnosed D3 counterexamples as non-tight/short-kernel (B4 non-injective); proposed F8-H8 repair excluding |P|≤11 and all 8 counterexamples, retaining delayed/tight scopes; no F8-H8 counterexample in small searches; proof under repair GOAL.


## Route A26 report (2026-12-17)
See `docs/agent_routeA26_report.md`, `scripts/routeA26_csp_candidates.py`, `output/routeA26_results.json`.
GS3 CSP quotient constancy n3-4 (|G_n/G_n''|=729) and proved reduction (|G/G''|≤729 ⇒ St(3)≤G''); all-n bound OPEN. Basilica WB-R weak branch only monotone ell; rate GOAL. Binary a3_b/a3_cc level7 exact ell_n=1+floor(n/2), D'-NF-compatible if persists; classification OPEN. CSP/Basilica open.


## Route B30 report (2026-12-17)
See `docs/agent_routeB30_report.md`, `scripts/routeB30_*.py`, `output/routeB30_*.json`.
PROVED RB107 D_δ(R)≥1+floor(log_3(2R)) (bounded D_δ impossible); RB108 relator-split short nonbase K_5^α words length72<81, h_5≤72,g_5≤72. No subexp nonbase count/product-rate/shell; B gates open.


## Route C19 report (2026-12-17)
See `docs/agent_routeC19_report.md`, `scripts/routeC19_centralizer_cover.py`, `output/routeC19_centralizer_cover.json`.
PROVED C19-1 centralizer-of-subgroup bound d_N≥|L∩C_N(A)|/[N:A], c_N≥/([N:A]o_N) bypassing |N'|/lower-central; best new small-level grig012 L4 R16 d_N≥24.75; all-n bounded-index/ball-mass GOAL. o=4, H2/H2-o, deep strata, C12-3 remain open.


## Route D15 report (2026-12-17)
See `docs/agent_routeD15_report.md`, `scripts/routeD15_audit.py`, `output/routeD15_audit.json`.
PROVED D15-1 GS3 h∈G′ gives deep rigid copies; D15-4 a2t_a15 branch-pointwise fixing at level n ⇒ trivial level n-2. COMPT D15-2 level6 decoration 729→10 types; D15-3 new candidate a3_094aa47880 exact rigid word w=acb²ca^{-1}b^{-2}c^{-2}; D15-5 kernels/transient order2 rigid stabilizers levels4-8. D-C/D-A′ general/D6-D open.


## Route B31 report (2026-12-17)
See `docs/agent_routeB31_report.md`, `scripts/routeB31_*.py`, `output/routeB31_*.json`.
PROVED RB109 prime-power girth caps g_j≤L_j~e^j (g5≤35,g7≤315); RB110 exact support/orbit counts including j7 252 commuting K7^α length632<729; RB111 RB108 templates contribute only o(R); RB112 D_δ≥(1-o(1))ln(2R), D_f≥(1-o(1))lnR and coefficient C≥1 obstruction. No O(logR)/o(R) upper D_δ, no D_f=o(R), no shell counterexample; B gates open.


## Route D16 report (2026-12-17)
See `docs/agent_routeD16_report.md`, `scripts/routeD16_*.py`, `output/routeD16_*.json`.
MAJOR: PROVED a2t_a15 all-n trivial rigid stabilizers rist_G(v)=1 via D15-4; exact z=(z,z,z)τ involution; exact kernel recurrence n3-5. a3_094aa47880: all-n pro-2, exact TgT=g^{-1}, x=(T,1), derived length4 at n5, growing supported commutator orders through n16; classification open. Corrected D15 reversed-word order bug (true w orders 4,4,8,8,16,...). GS3/Basilica infinite rigid stabilizers (GS3 under regular-branch input; Basilica via C12-4). D-C rate/Basilica localization open.


## Route C20 report (2026-12-17)
See `docs/agent_routeC20_report.md`, `scripts/routeC20_*.py`, `output/routeC20_*.json`.
PROVED C20-1 maximal abelian index lifting: Basilica I_n≥2^{R/8} all-n unconditional (C12-4), Grig/GS3 conditional; kills slow-index abelian branch of C19-1. PROVED C20-2 centralizer-rate criterion. PROVED MAJOR C20-3: o_{Q'}≠4 for finite 2-groups with nonabelian Q' ⇒ o_{Q'}≥8 (closes p=2 o=4). Metric access/rate, H2/H2-o, deep strata, C12-3 realization open.


## Route B32 report (2026-12-17)
See `docs/agent_routeB32_report.md`, `scripts/routeB32_*.py`, `output/routeB32_*.json`.
PROVED MAJOR RB113 universal length-18 relator r0=[X^3,YXYXY^{-2}] in every W_j, R_def≤18 all j; RB114 first-failure disjointness/packing 2·3^L−2 and fast test; RB115 support-size class increment Θ(√R); RB116 negative short commutator search. Kernel girth/D_δ/H2/shell open.


## Route A27 report (2026-12-17)
See `docs/agent_routeA27_report.md`, `scripts/routeA27_*.py`, `output/routeA27_*.json`.
MAJOR: PROVED GS3 CSP St(3)≤G″ and FG r=3 CSP St(3)≤G″=K′ via finite Fox/metabelian SNF order81 certificates plus exact level3 quotients order729. Grigorchuk 128≤|G/G″|≤256 (invalid mod2 order16 caught); St4≤G″/K′ CSP open. Binary a3 level8/order/branching data; classification open.


## Route D17 report (2026-12-17)
See `docs/agent_routeD17_report.md`, `scripts/routeD17_*.py`, `output/routeD17_*.json`.
PROVED a2t_a15 [z,y] exact order3 and G quotient of virtually free HNN H=<S3,y|yzy^{-1}=s>; injectivity open. REFUTED D16 infinite-order suspicion for a3_094aa47880: exact ord(g)=16, ord(u)=128 via section truncation; q_n∈rist(0) all n, finite orders up512 for n≤5, distinct support depths n≤6; infinite rist/classification open. D-C GOAL.


## Route C21 report (2026-12-17)
See `docs/agent_routeC21_report.md`, `scripts/routeC21_*.py`, `output/routeC21_*.json`.
Conditional S1-S3 Basilica structure gives sharp rates log|N_n|~2R/3, product lift margin1/12R, M5=8192 correction (margin7/48R), upper gain5/12R; ball-fraction threshold; nonabelian A reduced to center |Z(A)| (small centers); free lift excess nonconstant; conditional depth10 separates B8. S1-S3 all-n, ball access, bounded center, H2/open.


## Route B33 report (2026-12-17)
See `docs/agent_routeB33_report.md`, `scripts/routeB33_*.py`, `output/routeB33_*.json`.
PROVED MAJOR RB117 first-failure bound J(w)≤4|w|+4, law decidability at 4L+4, linear kernel girth g_j≥ceil((j-4)/4), D_δ≤8R+5=O(R), short relator stabilization; singleton-mask obstruction. RB118 conjugate fixed-point families huge finite-level lower bounds (j7 60480 supports cost≤750, ln≥6464 at R1e6); RB119 lamplighter shell ratio1 n5-10. G_j exponential lower/D_δ=o(R)/arbitrary K_j^α bound/shell open.


## Route A28 report (2026-12-17)
See `docs/agent_routeA28_report.md`, `scripts/routeA28_*.py`, `output/routeA28_*.json`.
MAJOR: PROVED Grigorchuk |G/G″|=128 and St(4)≤G″ via exact Lyndon module SNF order16; PROVED original K′ CSP St(5)≤K′ via RS SNF order64 optimal r5 (St4 not≤K′). Binary a3_b PROVED AB/AC full 2^n-cycles all n (infinite order); a3_cc no all-n full-cycle element; classification/all-n ell open. All explicit Route A CSP instances now settled.


## Route C22 report (2026-12-17)
See `docs/agent_routeC22_report.md`, `scripts/routeC22_*.py`, `output/routeC22_*.json`.
MAJOR: PROVED all-n Basilica S1-S3 (§Λ_n recurrence, c_n) and all-n bounded center |Z(N_n)|=4; all C21 rates unconditional. Exact G5 BFS all 4096 A5 elements in radius32 (ball fraction1), lift excess max8 mean2.58; conditional uniform lift-excess E_k≤9 gives positive C20-2 rate via Chernoff; strict ball-threshold/all-n E_k/H2/λ/deep/C12-3 open.


## Route B34 report (2026-12-17)
See `docs/agent_routeB34_report.md`, `scripts/routeB34_*.py`, `output/routeB34_*.json`.
PROVED RB120 RB118 product-sum expression is o(R) (no linear/superlinear contribution); RB121 sharper stability m>l+5 and h=2 kernel local-identity lemma (search len≤48), no superlinear girth; RB122 small-X sector global exp(o(R)) partial, large-X sector untouched; shell/arbitrary product bound open.


## Route D18 report (2026-12-17)
See `docs/agent_routeD18_report.md`, `scripts/routeD18_*.py`, `output/routeD18_*.json`.
MAJOR: PROVED a2t_a15 u²=1, HNN not injective; corrected virtually free amalgam quotient A=S3 *_<z> V4 (injectivity open, scan len≤28 none). PROVED all-n a3_094aa47880 support depth sd(q_n)=2n+9 ⇒ rist_G(0) infinite torsion and G infinite (q_n distinct; orders n≤6 up to1024). D-C open.


## Route A29 report (2026-12-17)
See `docs/agent_routeA29_report.md`, `scripts/routeA29_*.py`, `output/routeA29_*.json`.
MAJOR: PROVED both binary candidates a3_cc and a3_b have infinite-order elements, Z² subgroups, are NOT virtually free, and level-transitive all n (self-replicating); exact order recurrences for cc h,p,w and b hb,wb. COMPT ell_n=1+floor(n/2) n≤9 both; solvability/all-n ell OPEN. Basilica ell8=6 (ceil2n/3 data n≤8) and projection reduction to ell(P_n)≥ceil((2n-3)/3) OPEN.


## Route C23 report (2026-12-17)
See `docs/agent_routeC23_report.md`, `scripts/routeC23_*.py`, `output/routeC23_*.json`.
COMPT CERT: exact E4*=4,E5*=8; level6 A* certificate d6((0,w5,1))=48 ⇒ E6*≥16 refutes C22 uniform E_k≤9 at k6. Weighted S≥0.5 not yet refuted. New A5-leaf criterion Σ_{k≥6}E_k/2^k≤0.5 and average-excess Markov criterion <0.2793 ⇒ positive/constant ball fraction (conditional). Strict ball threshold/all E_k/H2/λ/deep/C12-3 open.


## Route C24 single-target note (2026-12-17)
See `docs/agent_routeC24_report.md`.
GOAL: average-excess Markov gate not closed; elementary lifts overhead2/0, general β-aligned lift/geodesic control missing; no obstruction. Two additional analytical angles blocked by same word-metric/equidistribution gap. Gate remains open.


## Route C25 hourly single-gate report (2026-12-17)
See `docs/agent_routeC25_report.md`, `scripts/routeC25_n4_abelian.py`.
PROVED all-n centralizer size |C_{N_n}(A_n)|=2^{E_n}, E_n/2^n→5/12, margin1/8 bits under centralizer-coset ball fraction ε<1/8; average criterion telescopes to limsup m_n/2^n<1; peeling/equidistribution still missing. C-MH2a sharply reduced, not closed.


## Route C26 hourly single-gate report (2026-12-17)
See `docs/agent_routeC26_report.md`.
PROVED two-coset recursion, explicit minimal γ_m reps ρ_m, odd flips τ_m, quotient C^N_n/A_n bits rate1/24, μ lower bound0.7236; no uniform excess (e6^00≥16); local cost heuristic1/6; ball access and λ_n remain GOAL. C-MH2a not closed.


## Route D27 hourly D-A′ report (2026-12-17)
See `docs/agent_routeD27_report.md`.
PROVED A=N⋊S3, N=C2*C2*C2, ker(A→G)⊂N; exact Γ=<T0,T1,T2> transducer equivalence: kernel words are reduced N-words whose entire Γ-orbit lies in S_m; computational 3 prefix orbits m≤10 none in S_m. Conjecture Γ-transitivity all m ⇒ A→G injective ⇒ a2t_a15 VF/non-solvable D-A′; all-n transitivity open.


## Route D28 hourly D-A′ report (2026-12-17) — MAJOR
See `docs/agent_routeD28_report.md`.
PROVED Γ=<T0,T1,T2> transitive on all three prefix classes for all m via prefix equivariance + local-toggle lemma + explicit infinite toggle families/induction. Every class has word outside S_m. Hence A→G injective all-n, G≅S3 *_<z> V4 virtually free non-elementary/non-solvable; a2t_a15 RESOLVED positively for D-A′ (general D-A′ theorem remains open).


## Route C29 hourly single-gate report (2026-12-17)
See `docs/agent_routeC29_report.md`.
PROVED register scheduling, sharpened μ5^0/32≥0.763954, and low-distance S39 subset conditional closure criterion (density loss0.0863<1/8, excess budget0.407R). No all-n lift bound; C-MH2a remains GOAL.


## Route A31 hourly A-O3 report (2026-12-17) — MAJOR
See `docs/agent_routeA31_report.md`.
PROVED all-n Basilica WB-R ell(G_{n+3})≥ell(G_n)+2, projection bound ell(P_n)≥ceil((2n-3)/3), and ell(G_n)≥ceil(2n/3). A-O3 WB-R sub-target CLOSED; remaining binary solvability/all-n ell and general D′-NF open.


## Route A32 hourly A-O3 binary report (2026-12-17)
See `docs/agent_routeA32_report.md`, `scripts/routeA32_checks.g`.
A32-1: supported elements not in G'; D_n section structure finite n5,6; implication ell(R_n)≥ell(G_{n-1}) all n ⇒ non-solvability/all-n lower (only finite R4,R5). A32-2: G' and H=<<h>> not regular branch over themselves; K≠H. Solvability/all-n ell/other branching OPEN.


## Route C30 hourly C-MH2a report (2026-12-18)
See `docs/agent_routeC30_report.md`.
Conditional b-weight scheduling+variance criterion (Cauchy tail0.106694√(2C)+c0/16; S26/S27 margins~0.109 at c0=2 leaf variance); subset optimization S26 min admissible eps.1229 budget.4808; A5/quotient no better; no variance/lift obstruction. C-MH2a remains GOAL.


## Route C31 hourly C-MH1' report (2026-12-18) — MAJOR
See `docs/agent_routeC31_report.md`, `scripts/routeC31_lambda_check.py`.
PROVED finite λ_n monotonicity, explicit kernel words, abelianization/excess bounds, β11≥18, λ11≥18>16 ⇒ depth10 separates B8 and certifies exact |B8(B)|=7545. Exact λ_n n2-8,10; COMPT λ9=16; all-n n≥11/H2 remain GOAL.


## Route A33 hourly A-O3 report (2026-12-18)
See `docs/agent_routeA33_report.md`.
PROVED all-n D_{n-1}=G_{n-1}'≤Q_n=π0(D_n)≤G_{n-1} via commutator section words; A32 hypothesis automatic on growth steps, only plateau ell_n=ell_{n-1} open; n7 finite data. All-n ell/solvability/plateau OPEN.


## Route C32 hourly C-MH2a report (2026-12-18)
See `docs/agent_routeC32_report.md`.
PROVED signed b-exponent invariant and c0≥2 witness; free BFS/G4 diagnostics; ideal variance recursion diagnostic only (S26/S27 stable, S39 conditional growth). All-m SCHED/variance bound/obstruction remain GOAL.


## Route D29 hourly D-C report (2026-12-18)
See `docs/agent_routeD29_report.md`.
PROVED simplified rigid involution P=(T,1); pro-2 power collapse q_n powers≤2n+10 types; quantitative multiset lemma polynomial local vocab⇒exp(O(R^{(d+1)/(d+2)})); GS3 local H5 reduction; Basilica localization blocked; D-C missing local variety. No exponential family/type-poor counterexample; D-C OPEN.


## Route B36 hourly B-G4 report (2026-12-18)
See `docs/agent_routeB36_report.md`.
PROVED RB127 orbit-support necessary conditions (E0 support orbits≤h; h≤5 fixed points only; nonzero E h≤4 contribution o(T); h4 E0 excludes66/190 mod5 patterns), RB128 refinement J>L+3. h4 remaining124/h≥6/arbitrary product bound open; B-G4 OPEN. B35 audit pending.


## Agent G1r hourly F8-H8 report (2026-12-18)
See `docs/agent_g1r_report.md`.
REFUTED literal level-local m=1 F8-H8 via A7 3-state automaton (B8=554,ratio1.8,sat.22,E_cl9, non-finite; fails H8 m2/global). PROVED H8 bounds/corrections, global-H8 short-presentation criterion, safe R2 repair E_P≥17⇒E_cl≥17. m≥2/global delayed/tight branches OPEN.


## Route B37 hourly B-G1 report (2026-12-18)
See `docs/agent_routeB37_report.md`, `scripts/routeB37_shell_check.py`.
RB129 class-split witness; SCP(C)+superlinear girth ⇒D_f=o(R); SCP(C)⇒D_f≤floor(8(1+C)R+4); RB130 C≥5/16 using B35 data; Basilica finite shell ratios>1 depths3,4; adding machine warning. B-G1 OPEN.


## Route B38 hourly B-G2 report (2026-12-18)
See `docs/agent_routeB38_report.md`.
PROVED exact-depth dichotomy/RB138 (still linear), D_delta implication from superlinear/exponential girth; tuple BFS diagnostic; h4/h≥6 obstructions; no superlinear girth/D_delta=o(R)/small girth tightening. B-G2 OPEN.


## Route A34 hourly A-O3 report (2026-12-18)
See `docs/agent_routeA34_report.md`, `scripts/routeA34_checks.g`.
PROVED all-n S_n=π0(Q_n')≥D_{n-2}' ⇒ell(Q_n)≥ell_{n-2}-1; A32 hypothesis verified n4-7 via n8 data; S_n/M_n logs finite. Final plateau +1/all-n ell/solvability OPEN.


## Route C33 hourly C-MH2b report (2026-12-18)
See `docs/agent_routeC33_report.md`.
PROVED C33-1 uniserial lower-central factors of wreath, C33-2 Q_s=D_{2^s} wr C2 with o_{Q'}=8 exponential inner defect |N'|=|Q|/64; depth2 finite-state p3m3 C12-3 instance; all-e/tower/deep strata OPEN.


## Route B39 hourly B-G4 report (2026-12-18)
See `docs/agent_routeB39_report.md`.
RB139: h4 E0 kills112+8 patterns leaving28 mod35; h6 kills3600/4420 plus276 leaves544; nonzero-E fixed-h O_h(log²T); parity-law separation + conditional m(d) product bound. B-G4 OPEN.


## Route D30 hourly general D-A′ report (2026-12-18)
See `docs/agent_routeD30_report.md`, `scripts/routeD30_scan.py`.
PROVED D30-1 binary section-surjective finite-rigid VF⇒VS via Euler characteristic; small 2/3-state raw scan; missing M1/M2/L1/L2; general D-A′ OPEN.


## Route C34 hourly C-MH2a report (2026-12-18)
See `docs/agent_routeC34_report.md`.
PROVED mixed nonabelian family A_n^mix center rate3/8 index64; centralizer F_n rate5/12 ratio1/8; level5 witness d_N5≥16; subexp-index center domination by abelian center. All-n ball access/exponential index/H2 OPEN.


## Route D31 hourly D-C report (2026-12-18)
See `docs/agent_routeD31_report.md`.
COMPT a3_094 commutator/support/Pm data; PROVED ordered-orbit scrambler local-H5 reduction and moved-support commutator multiset collapse; only same-vertex local H5 remains; D-C OPEN.


## Route A35 hourly A-O5/A-G5 report (2026-12-18)
See `docs/agent_routeA35_report.md`.
PROVED small p-group threshold improvements, beta(d) multi-prime watershed, bounded-ell solvability, finite-abelianization obstruction, Cover/order dichotomy; no asymptotic rate/closure; branch/no-Cover gap genuine.


## Route B40 hourly B-G3 report (2026-12-18)
See `docs/agent_routeB40_report.md`.
PROVED B40.2 centralizer-ball filtration and B40.3 high-height collapse |C_D(R)|=|C_{8R+12}(R)|; B40.1 cycle recurrence wrong (corrected to RB91 16,110,...); B-G3 reduces to kernel product-sum/low-window synthesis; OPEN.


## Route C35 hourly C-MH1' report (2026-12-18)
See `docs/agent_routeC35_report.md`.
PROVED C35-1 nonzero-section branch bound, C35-4 exact K_n recursion, C35-5 kernel-ball entropy criterion (H2-o up to factor4 radius); CONDITIONAL C35-2 H_lift⇒λ_n=L_n all n; beta_n≥2n+4, λ11∈[26,32]. H_lift/kernel saturation OPEN; C-MH1' remains GOAL.


## Route D32 hourly D-A' report (2026-12-18)
See `docs/agent_routeD32_report.md`.
PROVED D32-1 binary Goursat/Euler m=2|rist| and Bellaterra proper-K VF model; D32-2 K=G/trivial-rigid gives G≅index2 S and χ=L²-Betti=0; D32-4 unbounded R_n=1⇒\hat R=1, Bellaterra R_n≠1≤10. M1/M2/L1 OPEN; D-A' remains GOAL.


## Route B41 hourly B-G2 report (2026-12-18)
See `docs/agent_routeB41_report.md`.
PROVED suffix-cost lemma and m(d)≥d-2, doubling slope: J≤2L+3, g_j≥ceil((j-3)/2), D_δ≤4R+3, under SCP D_f≤4(1+C)R+3. Local stability sharp up to O(1); exact g4/g5 not feasible. B-G2 remains GOAL.


## Route A36 hourly A-O3 report (2026-12-18)
See `docs/agent_routeA36_report.md`.
PROVED all-n A36-L normal-closure equality and A36-1 ell(S_n)≥ell(Q_{n-2}) ⇒ ell(Q_n)≥1+ell(Q_{n-2}) ⇒ ell(G_n)≥1+floor(n/2). Both binary candidates non-solvable (binary solvability CLOSED positively), δ(k)≤2k. Exact equality/upper bound and general D'-NF remain OPEN.


## Route G1s hourly F8-H8 repair report (2026-12-18)
See `docs/agent_g1s_report.md`.
PROVED cyclic-section cycle-sum invariant; constructed explicit global-H8 non-finite m=2 window lifts with delayed kernels 9/11 (A9 E_P16 E_cl≥582; PSL2(11) E_P8 E_cl≥74), showing branch (i) nonempty/non-tight; root-screen pairs have infinite F/N8. Tight branch remains GOAL; F8-H8 OPEN.


## Route B42 hourly B-G1 report (2026-12-18)
See `docs/agent_routeB42_report.md`.
PROVED RB62 correction: universal law r0 gives constant-fraction deficit c_R(F2)-L(R)≥εc_R(F2); free saturation and RB34 transfer to stable L(R) invalid. Split-pair M(R) bound D_f≤4M(R)+4R+6; no exponential-shell counterexample. B-G1 remains GOAL.


## Route C36 hourly C-MH2b report (2026-12-18)
See `docs/agent_routeC36_report.md`.
C36-1 ternary Basilica depth3 derived order corrected (3^8); cannot realize C12-3 e=2. C36-2/3 tree-wreath orbit lower bound (audit: exact-limit equality corrected; positivity survives) gives classes under tree-aligned chief layer + product cube. C36-4/5 Q_s M_lc=8 constant, C12-1 stratified bound O(R). C-MH2b remains GOAL.


## Route D33 hourly D-C report (2026-12-19)
See `docs/agent_routeD33_report.md`.
PROVED regular binary coset action for f.g. residually2 groups, conditional type-poor boundary, bounded-exponent exclusion; Basilica B'=<c,d,e> 3-generated and B'→B bilipschitz (CORRECTS D29 localization-blocking claim), reducing Basilica D-C to local H5 for B'; a3_094 support-filtration theorem. D-C remains GOAL.


## Route C37 hourly C-MH2a report (2026-12-19)
See `docs/agent_routeC37_report.md`.
PROVED all-n C_n abelian and C^N_n self-centralizing ⇒ C19-1 margin improves 1/8→1/6 bits/R; d_N5(L32)≥128. C37-2 relaxes sufficient leaf subset to |S|≥17 with all-n mean lift bound; N4 subgroup lattice unique optimum A4. C-MH2a remains GOAL.


## Route D34 literature-first D-C report (2026-12-19)
See `docs/agent_routeD34_report.md`.
Fink arXiv:1409.8222v3 verified; applies to Grigorchuk/GS3/Hanoi3 (subexp e^{n^σ} conjugacy growth), not Basilica/a3_094. Multiset wall blocks expansion to exponential types; matched-cost branching needed. CORRECTION: literal D-C/local H5 without exponential word growth refuted by Grigorchuk; restated D-C remains GOAL.


## Route D35 D-C push report (2026-12-19)
See `docs/agent_routeD35_report.md`.
PROVED Basilica unique-ray section budget/cycle recursion and GS3 branch commutator localized/multiset structure. COMPT Basilica cycle-type counts up to L14 are partition-like (suggest exp Θ(√L), not proved). CONDITIONAL: type-poor Basilica would REFUTE corrected D-C; decisive test is prove T_B=exp(o(R)) or construct exp(cR) types. D-C OPEN.


## Route D36 Basilica decisive test report (2026-12-19)
See `docs/agent_routeD36_report.md`.
PROVED even-length P=1 full-cycle law, descriptor decomposition, and positive-word subfamily T^+_B(R)≤exp(O(log³R))=exp(o(R)). General cyclic-word height lemma D36-H (μ halves every ≤3 splits) open; proving it would refute corrected D-C via Basilica. Parity caveat corrected. D-C OPEN.


## Route D37 major integration (2026-12-19)
See `docs/agent_routeD37_report.md`.
PROVED D36-H via Φ drop (Lemma C V(c)≤U/2); T_B(R)≤exp(O(log³R))=exp(o(R)) for Basilica. REFUTED corrected D-C and A-O4 S′-NF via Basilica B. μ-halving candidate refuted. Route D S''/Route A recipe need replacement; T still open.


## Route C38 C-MH1' literature/contraction report (2026-12-19)
See `docs/agent_routeC38_report.md`.
PROVED contraction recursions from p-Basilica λ=2/3,C=1: λ11=λ12=32 exact (λ_n=L_n n≤12), β10≥26,β11≥32, improved λ13-16 intervals, all-n exponential lower; explicit lifts W_k length C_{2k+1}. H_lift and kernel entropy OPEN.


## Route D38 literature D-A' report (2026-12-19)
See `docs/agent_routeD38_report.md`.
PROVED UNDER LITERATURE HYPOTHESES (arXiv:1212.0605): D-A′ holds for all ≤3-state binary automata with trivial Rist(1) (16 types, all VF or VS). General D-A′ (≥4 states, d≥3, finite nontrivial rigid, M1/M2/L1) OPEN.


## Route B43 literature B-G2 report (2026-12-19)
See `docs/agent_routeB43_report.md`.
Literature Mishra infinite-girth criterion proven non-translatable to fixed layer girth g_j/D_δ. PROVED post-drop suffix bound giving strict-top-drop L≥2d−8/2d−6 and constant-chain reduction; qualified superlinear-m implication. B-G2 remains OPEN.


## Route A37 A-O3 report (2026-12-19)
See `docs/agent_routeA37_report.md`.
PROVED exact Basilica derived lengths ell(B_n)=ceil(2n/3), δ_B(k)=floor(3k/2)+1 all n via parity lemma and derived-length equalities. Basilica shows Recipe T-A dead as stated and D'-NF cannot repair S'-NF. General D'-NF/binary upper remain OPEN.
