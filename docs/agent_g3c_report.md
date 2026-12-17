# G3c fork report: high-g3 tariffs, conjugate-state bounds, decorated-orbit splitting

Date: 2026-12-17. Scope: remainders of G3 from
`docs/no_automata_survives_proof_plan.md`, building on
`docs/agent_g3_state_alphabet_report.md`, `docs/agent_g3b_report.md`,
Lemmas 25-32/66-69 and the G3 CPU audits. Labels: **PROVED**,
**PROVED UNDER HYPOTHESIS**, **COMPUTATIONAL**, **GOAL/CONJECTURE**.
No shared docs were edited. New files:
- `scripts/g3c_state_orbit_audit.py`
- `output/g3c_state_orbit_audit.json`
- `docs/agent_g3c_report.md` (this file).

## 1. Tight-budget state-count reduction (formal sharpening of G3-F/G-G)

### Theorem G3c-1 (tight-budget state-separation tariff) — PROVED
Assume the tight zero-excess condition
`E_cl^{G_m}(B_8)=E_P(B_8(P))=16` (forced by `E_cl<=16` when `E_P=16`).
Let `S_eff` be the reduced set of distinct nonidentity depth-`m` state
permutations, `g_3=|S_eff|`, and let `C_1,...,C_r` be the `P`-conjugacy
classes of the roots `pi(s)`, `s in S_eff` (so `r<=16`). For each
nonempty class `C_j` pick a representative state `s_j in S_eff` with
`pi(s_j) in C_j`. For every other `s in S_eff` in the same root class
as `s_j`, let `ell(s)` be the minimal word length of a word `w` in the
state generators (and their inverses) whose root permutation conjugates
`pi(s_j)` to `pi(s)`:
`pi(w) pi(s_j) pi(w)^{-1}=pi(s)`. Put
`u(s)=w s_j w^{-1} s^{-1}` (word length `<= 2 ell(s)+2`, root identity).
Then:
1. **Injection/bounds:** `pi:S_eff -> P\setminus{1}` is injective, all
   state roots lie in `B_1(P)`, and for each class `C_j`
   `n_j := |{s in S_eff : pi(s) in C_j}| <= |C_j cap B_1(P)|`.
   Hence
   `g_3 <= sum_{j=1}^r |C_j cap B_1(P)| <= |B_1(P)|-1 <= |P|-1`.
2. **Conjugacy:** all states in a class `C_j` are `G_m`-conjugate
   (Lemma 27), hence have the same order, same depth-`m` cycle type and
   equal images in every abelian quotient.
3. **Dichotomy for every extra state `s` in class `C_j`:**
   - if `ell(s)<=3`, then `u(s)` has length `<=8`, so tight budget forces
     `u(s)=1` in `G_m`; therefore
     `s = w s_j w^{-1}` in `G_m` with word length `2 ell(s)+1 <= 7`
     (overt **short word-redundancy**);
   - if `ell(s)>=4`, then either
     (a) `u(s)=1` in `G_m`: `s` is conjugate by a long word of length
         `2 ell(s)+1 >= 9` (**long word-redundancy**); or
     (b) `u(s)!=1`: `u(s)` is a nonidentity **delayed kernel word** in
         `ker(G_m->P)` of length `2 ell(s)+2 >= 10` (and is invisible in
         `B_8`).
4. In particular, if `g_3>=17`, then by `r<=16` some root class contains
   at least two states, and the dichotomy above applies; if in addition
   no extra state is word-redundant (in the sense `s=w s_j w^{-1}` in
   `G_m` for some state word `w`), then `g_3<=16` immediately (because
   every same-root-class pair is `G_m`-conjugate by Lemma 27).
   The word-redundant branch and the delayed-kernel branch are the only
   possibilities.
Proof. (1) Lemma 26/32 gives injectivity into `P\setminus{1}` and state
roots in `B_1(P)`; distinct states have distinct roots, so class counts
are bounded by `|C_j cap B_1(P)|`. (2) Lemma 27. For (3): `u(s)` has
`pi(u(s))=1`; if `ell<=3`, `|u|<=8` and Lemma 19 forbids a nonidentity
kernel word in `B_8`, so `u=1`; giving `s=w s_j w^{-1}` of length
`<=7`. For `ell>=4`, either `u=1` or `u` is a nonidentity kernel element
of length `>=2*4+2=10`, hence delayed. (4) pigeonhole with `r<=16`;
the last sentence follows since Lemma 27 produces a word conjugator for
any two states in the same root class. QED.
**Audit:** proof is a direct composition of Lemmas 19, 26/27/32 and
G3-F; note the middle "long word-redundancy" case (`ell>=4` and `u=1`)
was implicit in G3-F and is now stated explicitly. No numeric
`g_3<=4` bound is proved.

### Corollary G3c-2 (bounded-root-conjugator tariff) — PROVED
Under the tight budget of Theorem G3c-1, suppose all state pairs in the
same root `P`-class admit a root conjugator word of length at most `L`
(so `ell(s)<=L` for every extra state `s`). Then each extra state `s`
is in one of two cases:
- `u(s)=1` in `G_m`: `s=w s_j w^{-1}` is word-redundant in `G_m` via
  a word of length `<=2L+1`;
- `u(s)!=1`: then necessarily `ell(s)>=4` and `u(s)` is a nonidentity
  delayed kernel word in `ker(G_m->P)` of length `2 ell(s)+2`, with
  `10 <= 2 ell(s)+2 <= 2L+2`.
In particular for `L<=3`, every extra state is short word-redundant of
length `<=7`; for `L=4`, any non-word-redundant extra state gives a
delayed kernel word of length `10`.
Proof. Apply Theorem G3c-1(3) to each extra state; if `ell(s)<=3` then
u=1 automatically; if `ell>=4` and `u!=1` the word length bounds give
`10 <= 2ell+2 <= 2L+2`. QED.
**Audit:** direct from Theorem G3c-1; no claim that word-redundancy can
be eliminated (Lemma 27 always provides some conjugator in `G_m`; the
content is the length dichotomy).

## 2. No universal numeric bound under tight budget alone: D_29 counterexample

### Theorem G3c-3 (failure of unconditional tight-budget g3 threshold) — PROVED
There is an explicit finite-state automaton with:
- root output group `P=D_29` (`|P|=58`, faithful regular action on
  `A=58` letters);
- state set consisting of the identity state plus all `57` nonidentity
  elements of `P` as root permutations, all transition sections
  identity (root-only/trivial-section automaton);
- level groups `G_n ≅ P` for every `n` (finite stabilization);
- `B_8(G_m)=P` with the state generators equal to all nonzero elements;
- `E_cl^{G_m}(B_8)=K(D_29)=16=E_P(B_8(P))` (tight zero excess);
- `g_3=57` (all `57` nontrivial states have distinct depth-`m` actions),
  and the reflection root `P`-class contains `29` states (all in one
  `G_m`-conjugacy class; every one is short-word-redundant length `<=3`);
- `beta(8)=log(58)/8=0.5076<0.6`, saturation `=1`, so it fails the
  stage-1 unsaturated non-finite window.
Thus **no unconditional numeric g3 threshold** of the form
`g_3>=5` (or `>=17`) `=> E_cl^{G_m}(B_8)>=17` holds under the tight
budget alone; any such threshold must use the stage-1/non-finite
hypotheses or exclude root-only/finite/word-redundant states. The only
general proved bounds under tight budget are
`g_3 <= sum_C |C cap B_1(P)| <= |P|-1` (Theorem G3c-1(1)).
Verification: `scripts/g3c_state_orbit_audit.py` part A,
`output/g3c_state_orbit_audit.json` (`A_D29_counterexample`): P_order 58,
K_P 16, g3 57, B8_size 58, E_cl 16, E_P 16, beta 0.5076.
Proof. In `D_29` odd, conjugacy classes: identity, `(29-1)/2=14`
rotation pairs, one reflection class => `K=1+14+1=16`. With all
nonidentity elements as generators, `B_1=P`, hence `B_8=P` and
`E_cl=P`-classes `=16`. Root-only states with distinct roots are
distinct permutations at every level, so `g_3=57`. The automaton is
root-only, so its level groups equal `P` for all levels (finite).
QED.
**Audit:** explicit construction; the verification script checks the
regular-action group order, class number, ball data, g3 and beta.

## 3. Decorated-orbit splitting: computational evidence and residual

### Proposition G3c-4 (decorated-orbit distinctness alone is not enough) — COMPUTATIONAL
Two checks (script part B/C; `output/g3c_state_orbit_audit.json`):
1. **Rerank corpus:** among the 120 exact rerank cores, `0/120` are
   twin-orbit compressible (Lemma 31); `39/120` have more than one
   `P`-orbit on the alphabet (`orbit_count_distribution {1:81, 2:39}`).
   Thus the canonical rerank cores are twin-reduced and often have
   multiple `P`-orbits, yet no counterexample to the class bound occurs.
2. **Random C2 small tables:** 80 random twin-reduced `P=C2, A=4`
   tables with two distinct decorated 2-orbits; 70 survive twin
   reduction. Their depth-3 cycle-type + root-class LB ranges 2..24;
   in particular the same-root-output cases have LB=2 and even
   distinct-root cases reach LB=3 (e.g. `trans=[[1,1,1,1],[1,1,0,0]]`,
   `out=[sigma,id]`, ball 4, LB 3). Thus **distinct decorated `P`-orbits
   do not by themselves force depth-3 cycle/class splitting or LB>=17**
   without the tight/stage-1/non-finite hypotheses (these small examples
   have root-identity states and/or finite levels and fail stage 1).
The residual decorated-orbit splitting statement must therefore include:
(a) tight budget or stage-1 unsaturated non-finite window;
(b) exclusion of root-identity/duplicate-root states (Lemma 26/G3-A);
(c) a condition ruling out short/long word-redundant state generators
    (Theorem G3c-1); and
(d) a proof that distinct decorated moving orbits supply either
    distinct cycle types/classes or a section-state kernel word (open,
    shared with G1).

## 4. Residual G3 goals after this pass
- **G3c-G1 (GOAL):** universal `g_3<=4` (or high-`g_3` tariff) under the
  actual stage-1 unsaturated non-finite window; current proved
  reduction is Theorem G3c-1 (short/long word-redundant or delayed
  kernel) plus the D29 counterexample showing stage/non-finite
  hypotheses are essential.
- **G3c-G2 (GOAL):** bound on conjugate state generators in
  `S_eff subset B_1(G_m)` independent of `|P|`; D29 shows 29 states in
  one `P`-class under tight budget when word-redundant/root-only cases
  are allowed; any bound must exclude those or use stage/non-finite.
- **G3c-G3 (GOAL, shared G1):** decorated-orbit class-splitting lemma
  under tight/stage hypotheses; computational evidence in part B/C.
- **G3c-G4 (GOAL):** small-rank p=2,3 p-group quotient families after
  G3-E rank bounds.

## Files
- `scripts/g3c_state_orbit_audit.py`
- `output/g3c_state_orbit_audit.json`
