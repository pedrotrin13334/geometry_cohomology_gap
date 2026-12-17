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
