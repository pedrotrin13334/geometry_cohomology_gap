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
