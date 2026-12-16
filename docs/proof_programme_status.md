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
- Consolidated the full proof structure in
  `docs/full_proof_architecture.md`: Layer 1 universal inequalities
  (Lemmas 1–15), Layer 2 Mealy constraints (Lemmas 16–17 + transitivity
  obstruction), Layer 3 closure paths (global entropy/orbit bound,
  structural elimination of small-class affine survivors, or explicit
  counterexample). The outstanding obligation is a Mealy-realization or
  relative-entropy inequality ruling out the unique abstract seed
  `F2^10⋊C11` or a relator-delayed realization hiding kernel growth
  beyond radius 8.
