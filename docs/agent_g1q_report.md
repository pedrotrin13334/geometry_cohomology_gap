# Agent G1q report: diagnosis of the D3 F8 counterexamples, H8 repaired window, and small-family checks under the repair

Date: 2026-12-17. Scope: continue G1p after F8 refutation:
(1) diagnose which G3d/G3e/G3f/G3g hypotheses the 8 D3
two-reflection counterexamples violate and formulate/test a repaired
F8 window excluding them; (2) check for further D3/small counterexamples
under the repair; (3) remaining monomial/regular structural proof.
No shared docs edited. Labels: **PROVED**, **COMPUTATIONAL**,
**CONDITIONAL**, **GOAL**.

## Files added

Scripts:
- `scripts/g1q_diagnose.py`
- `scripts/g1q_repair.py`
- `scripts/g1q_small_search.py`

Outputs:
- `output/g1q_diagnose.json`
- `output/g1q_repair.json`
- `output/g1q_small_search.json`

---

## 1. Exact structural diagnosis of the 8 D3 counterexamples

From `output/g1q_diagnose.json` (all 8 tables have identical structural
values):

- Root group `P = S3`, `|P|=6`; generating roots are two reflections
  `a=(0 1)`, `b=(1 2)`.
- Root ball sizes: `|B_1(P)|=3`, `|B_2(P)|=5`,
  `|B_3(P)|=|B_4(P)|=|B_8(P)|=6`; `E_P(B_8(P))=3` conjugacy classes.
- Effective-state data at depth 3: `g_1 = g_3 = 2`, `u = 0`
  root-identity effective states, `D = 0` duplicate-root effective
  states, `R` has size 2. So the state-count/injectivity parts of
  G3e-1 hold numerically, and no state-collision/root-identity witness
  exists.
- Root-cover false (`R != P\{1}`); root diameter = 3.
- G3e-2 boundary equalities: `|B_1(P)|=3=|P|/2` and
  `g_3=2=|P|/2-1`; G3d-4 bounds `g_3<=|P|/2=3` and root diameter>=3
  are both satisfied (diameter=3, not <=2). Thus **neither root-cover
  nor the diameter/count thresholds are violated**.
- Exact classes: `E_cl^{G_3}(B_8)=16`, `E_P=3`, so **not tight**
  (`E_cl > E_P`); slack `E_cl-E_P=13` equals the full non-tight budget
  `b=16-E_P=13`.
- Ball inflation / short kernel: `B_4(G_3)=30` while `B_4(P)=6`; there
  is an explicit root-kernel word of length 2 (`b^2` in four rows,
  `a^2` in four rows), root identity and nontrivial already at depth 2.
  Equivalently `pi_3` is **not injective on B_4(G_3)**.
  `B_8(G_3)=229 > |B_4(P)|^2=36` (ratio `229/36 = 6.36`), and
  `B_8(G_3)/|B_8(P)| = 229/6 = 38.17`.

### Hypotheses violated

- **Tight zero excess** `E_cl=E_P` is false (3 vs 16).
- **No short root-kernel word <=8 / B4-injectivity** (G3e-3(1),
  G3f-1 premise, G3g-6 tight premise) is false; length-2 kernel word.
- **Ball-factorization/inflation bound** `|B_8|<=|B_4(P)|^2`
  (G3e-3(2)) is false (`229>36`).
- Consequently the tight delayed-kernel equivalence G3f-1 and tight
  depth/inflation bounds G3g-2/G3g-6 do not apply.
- They do **not** violate G3g-1 (non-finite tower holds, indeed is
  proved by the odometer word), saturation `<1/2`, beta or last-ratio,
  or the numerical G3e-2/G3d-4 count/diameter inequalities.

---

## 2. Repaired F8 window: hypothesis H8

### Proposal (**CONDITIONAL / GOAL**)

Let **F8-H8** be the original F8 window plus:

> **(H8)** There is no nonidentity root-kernel word of length <=8 in
> the state generators and their inverses; equivalently `pi_m` is
> injective on `B_4(G_m)` (two elements of `B_4` with equal root
> difference give a root-kernel word of length <=8, and conversely a
> length<=8 kernel word splits into two length<=4 witnesses).

Relations (**PROVED**):
- Tight zero-excess implies H8 (G3e-3(1)).
- H8 implies the factorization injection of G3e-3(2), hence
  `|B_8(G_m)| <= |B_4(P)|^2`.
- Under H8 + `beta>0.6` (`|B_8|>=122`), `|B_4(P)|^2>=122` gives
  `|B_4(P)|>=12`, hence `|P|>=12`. In particular every root group with
  `|P|<=11` is automatically excluded: `|B_4(P)|<=11` gives
  `|B_8|<=121` and `log(121)/8=0.59887<0.6`.
- Under H8, the proofs of G3d-1/2/3, the state-injection parts of
  G3e-1, G3e-2, G3e-3(2)-(4), G3e-5 and the G3f-1 delayed dichotomy
  go through with “B4-injective” replacing full tight equality. In
  particular a root-identity/duplicate-root state is forbidden by a
  length-1/2 kernel word, and a delayed kernel word then has length in
  `[9,16]`.

### Testing the repair (`output/g1q_repair.json`)

- All 8 D3 counterexamples: `B4(P)=6`, `B4(G3)=30` -> H8 false; B8
  bound false; tight false. Excluded by F8-H8.
- D3 `B8=201,E_cl=17` resolved row: also fails H8 (closed by E_cl=17).
- Monomial d5 tight delayed-kernel `E_cl=14` table (`B8=219`,
  `G3=G2=2560`): `B4(P)=36=B4(G3)` -> **H8 true**, B8 bound true
  (`219<=1296`), tight true, numerical window passes; excluded only by
  the non-finite hypothesis. Thus F8-H8 retains the delayed-kernel
  9..16 branch.
- Monomial d5 `E_cl=16` table (`B8=330`): `B4(G3)=38>36` -> H8 false
  (bound true); finite anyway.
- Monomial d4 single-cell `E_cl=15` row: H8 true but ratio/beta fail.
- G1o decorated D5 candidate and three low cases: `B4(P)=10`,
  `B4(G3)=46/97/149` -> H8 false and bound false. These were already
  closed directly by level2 quotient classes (`>=17`); they remain
  proven, though outside F8-H8.
- Regular m=4,5 representatives: H8 false (`B4(G3)=28,46,42` vs
  `B4(P)=8,8,10`); one satisfies the B8 bound (`m4 T=0123`: `59<=64`)
  and others violate it (`m4 T=02`: `624>64`; `m5`: `202>100`). These
  regular cases are already directly closed by mod-M quotient
  certificates; their original proofs are unchanged.

### Tradeoff / alternative repairs

- **F8-tight** (add `E_cl=E_P`) is stronger than H8 and retains all
  tight G3e/G3f/G3g scopes, but drops the non-tight slack O2 branch and
  many non-tight decorated/regular examples already closed directly.
- **F8-bound** (add only `|B8|<=|B4(P)|^2`) is weaker than H8 and
  excludes the D3 counterexamples, but does not by itself recover the
  B4-injectivity/state-count structural lemmas.
- A simple minimal restriction `|P|>=12` excludes all D3/S3/D4/D5
  natural/P-order<=11 examples by counting, and retains large sparse
  G1 scopes, but alone does not supply the G3e/G3f structural bounds.
- **Recommendation:** use F8-H8 as the structurally correct repaired
  window; it just excludes the short-kernel inflation branch where the
  D3 counterexamples live and preserves the tight/delayed-girth
  machinery. Full proof of `E_cl>=17` under F8-H8 remains **GOAL**.

---

## 3. Additional D3 / small-family checks under H8

`output/g1q_small_search.json` plus the G1p exclusions:

- D3 exhaustive all generating pairs (both pair orbits, all 729 tables
  each) had exactly 8 rows with E_cl<17 total; all 8 fail H8. No D3
  F8-H8 counterexample exists.
- `|P|<=11` is impossible under H8+beta (analytic bound above).
- D6 two-reflection (`s0=-a`, `s1=1-a`, `|P|=12`): `B4(P)=9 <12`, so
  H8+beta impossible; structured single/double/random 409-table screen
  gave 30 H8-passing tables, 0 numerical-window pass.
- D6 standard rotation+reflection (`B4(P)=12`): 369 tables, 4 H8-pass,
  0 numerical pass.
- S4 natural (`B4(P)=20`): 169 tables, 6 H8-pass, 0 numerical pass.
- A5 natural (`B4(P)=51`): 60 random tables, 0 H8-pass.
- A4/AGL(1,5) structured families from G1p had no numerical-passing
  E_cl<17 cases; A4 has `B4(P)=12` at the beta threshold.

No additional small F8-H8 counterexample was found. Full classification
of larger `P`/arbitrary decorated actions remains **GOAL**.

---

## 4. Priority 3: monomial and regular structural status

- **Monomial d=4,5 under F8-H8.** H8 gives B4-injectivity, so
  `B4(P)=28 (d4), 36 (d5)`, `B8<=784/1296`; beta is feasible. By
  G1n-A, ratio>1.5 forces a root-kernel word length <=16; H8 forbids
  length<=8, so any monomial F8-H8 candidate is in the **delayed
  kernel length 9..16 branch**, and the G3f-1 equivalence applies under
  H8. The d5 `B8=219,E_cl=14` tight table is an H8-passing delayed
  example, but finite (`G3=G2=2560`); no nonfinite monomial F8-H8
  counterexample was found. Uniform all-table proof remains **GOAL**.
- **Exceptional regular split all-m.** The direct linear mod-M quotient
  closures from G1o remain valid; representative m4/m5 regular examples
  mostly fail H8 (see above), so they lie outside F8-H8 but were already
  closed directly. A uniform all-shape/all-m analytic proof remains
  **GOAL**; H8 does not provide it.

---

## 5. Adversarial audit

- **Diagnosis data.** `E_P=3` is the number of P-conjugacy classes on
  `B8(P)=P=S3`; `B4(P)=6`, `B8(P)=6` were computed by BFS in P;
  `B4(G3)=30`, `B8(G3)=229` by BFS in the depth-3 permutation group.
  `g3=2` counts the two nontrivial state actions at depth 3; `u=D=0`
  follows because the two state roots are distinct nontrivial
  reflections. All values agree across the 8 rows.
- **H8 equivalence.** `pi_m` injective on B4 is equivalent to no
  length<=8 root-kernel word: split/concatenate as in the proof.
  Tight=>B4-injective is G3e-3(1); the B8 factorization bound follows
  from the same injection without using class equality. The beta
  consequence `|B4(P)|>=12` uses only `|B8|>=122` and
  `11^2=121<122`.
- **Scope honesty.** F8-H8 is a conditional repair; it is not proved
  that E_cl>=17 under it. It excludes the known counterexamples and
  preserves the tight/delayed structural lemmas, but some directly
  closed non-tight cases fail H8. No claim that F8-H8 is necessary or
  that the short-kernel branch is harmless.
- **Small search limits.** D6/S4/A5 searches are structured/random
  samples, not exhaustive over all `3^{2|A|}` tables; only the
  `|P|<=11` exclusion is universal. The D3 exhaustive result is from
  G1p and fully covers all 729 arbitrary tables per pair orbit.

---

## 6. Status summary

**PROVED**
- Exact counterexample diagnosis: not tight (`E_P=3,E_cl=16`), short
  length-2 root-kernel word, `B4` non-injective (`30>6`), inflation
  bound violated (`229>36`); state-count/root-diameter inequalities hold.
- Implication chain tight => H8 => `|B8|<=|B4(P)|^2`; H8+beta =>
  `|B4(P)|>=12`, `|P|>=12`, excluding all `P<=11`.
- H8 retains the B4-injectivity proofs of G3d/G3e/G3f structural lemmas.

**COMPUTATIONAL**
- All 8 D3 counterexamples fail H8 and the B8 bound.
- Monomial d5 219 tight delayed-kernel table passes H8 and finite;
  d5 330 fails H8; d4 Ecl15 passes H8 but stage-fails.
- Decorated D5 candidate/lows and representative regular m4/m5 fail H8.
- D6/S4/A5 small H8-filtered searches: no numerical-passing low case.

**CONDITIONAL / GOAL**
- F8-H8 (or F8-tight) is a proposed repaired window; proof of
  `E_cl>=17` under it remains GOAL.
- Uniform monomial delayed-kernel branch and uniform regular all-m
  proof remain GOAL; short-kernel branch outside H8 needs separate
  classification.
