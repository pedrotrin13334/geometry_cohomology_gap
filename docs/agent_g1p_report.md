# Agent G1p report: F8 counterexamples from D3 two-reflection decorated tables, finite tight/slack monomial kernel-branch examples, regular orbit exhaustion

Date: 2026-12-17. Scope: continue G1o on: (1) attack hypothesis K /
uniform monomial d=4,5 kernel<=16 branch by structured exhaustive
search; (2) exceptional regular all-shape/all-m via linear mod-M
quotient algebra; (3) general decorated transitive O4 / arbitrary D5
or small transitive P; (4) other sparse P/generating pairs. No shared
docs edited. Labels: **PROVED**, **COMPUTATIONAL**, **CONDITIONAL**,
**GOAL**, and explicit counterexample status where applicable.

## Files added

Scripts:
- `scripts/g1p_regular_orbits.py`
- `scripts/g1p_monomial_structured.py`
- `scripts/g1p_sparse_small.py`
- `scripts/g1p_d3_two_refl_audit.py`

Outputs:
- `output/g1p_regular_orbits.json`
- `output/g1p_monomial_structured.json`
- `output/g1p_sparse_small.json`
- `output/g1p_d3_two_refl_audit.json`

---

## 0. Main result: F8 is FALSE as stated

The exhaustive D3 (S3) natural-action two-reflection decorated-table
screen, followed by exact GAP class counting, produced **8 genuine
counterexamples to the finite-window theorem F8** in the form stated
in `docs/proof_ledger.md` and `docs/agent_g3e_report.md`.

Setting: alphabet `A={0,1,2}`, state roots `e`, `a=(0 1)` and
`b=(1 2)` (two reflections generating `P=S_3`), arbitrary 3-state
sections `SH` for `a` and `ST` for `b` (entries `0=e,1=a,2=b`). The
automaton has 3 states (one identity), finite-state Mealy.

The 8 tables (from `output/g1p_d3_two_refl_audit.json`) are:

| SH | ST | B8 | G3 | E_cl | odometer word |
|---|---|---|---|---|---|
| [0,0,1] | [2,0,1] | 229 | 1632586752 | 16 | abb |
| [0,0,1] | [2,1,0] | 229 | 1632586752 | 16 | abb |
| [0,2,1] | [2,0,0] | 229 | 1632586752 | 16 | aab |
| [0,2,1] | [2,2,2] | 229 | 1632586752 | 16 | aab |
| [1,1,1] | [2,0,1] | 229 | 1632586752 | 16 | abb |
| [1,1,1] | [2,1,0] | 229 | 1632586752 | 16 | abb |
| [2,0,1] | [2,0,0] | 229 | 1632586752 | 16 | aab |
| [2,0,1] | [2,2,2] | 229 | 1632586752 | 16 | aab |

For every one of these 8 tables:
- `B8 = 229`, `B7 = 140`, so `B8/B7 = 229/140 = 1.635714... > 1.5`;
- `beta = log(229)/8 = 0.679215... > 0.6`;
- `|G_3| = 1,632,586,752 = 2^10 * 3^13`, so saturation
  `B8/|G_3| = 1.40268e-7 < 1/2`;
- exact `E_cl^{G_3}(B_8) = 16 < 17` (GAP conjugacy-class count);
- the level tower is **non-finite** (rigorous proof below).

Thus all F8 stage-window hypotheses hold and the conclusion
`E_cl^{G_3}(B_8) >= 17` fails. **F8 as stated is refuted by a PROVED
non-finiteness argument + COMPUTATIONAL exact class count.**

### Non-finiteness proof (PROVED for all 8 tables)

Let `a` be state 1 and `b` state 2. In every one of the 8 tables one
of the words `w = a b^2` (tables 1,2,5,6 above) or `w = a^2 b`
(tables 3,4,7,8) satisfies:
1. root action of `w` has order 2;
2. `w^2` has trivial root action, and its section at some fixed
   first-level letter (letter 0 or 1/2; recorded in
   `output/g1p_d3_two_refl_audit.json`, `nonfinite_word_proofs`) equals
   `w`.

For example, for table `[0,0,1],[2,0,1]` the state recursions are
`a = (e,e,a)(0 1)` and `b = (b,e,a)(1 2)`; `w=abb` has root `(0 1)`
and `w^2 = (w, b^2 a, e)` with trivial root. Hence on depth `d`,
`W_d = phi_d(w)` has even order and `W_d^2` has branch section
`W_{d-1}`. The restriction map on the cyclic subgroup `<W_d^2>` has
order a multiple of `ord(W_{d-1})`, so
`ord(W_d) = 2 ord(W_d^2) >= 2 ord(W_{d-1})`. Since `ord(W_1)=2`,
induction gives `ord(W_d) >= 2^d` for all `d`. Therefore
`|G_d| >= 2^d` is unbounded, so the level tower is non-finite. The
script verifies for each of the 8 tables that the candidate word has
orders `[2,4,8,16,32]` at depths 1..5 and that the recursion
`w^2` root-trivial with a fixed-letter section equal to `w` holds at
depths 2..4 (`orders_at_least_2_to_d` and `all_recursions_hold` all
True).

### Resolution of the other 8 unresolved D3 rows

The same exhaustive D3 two-reflection screen had 16 unresolved rows:
- 8 rows have `B8=201`, `G3=816,293,376 = 2^9*3^13`, and **E_cl=17**
  (closed, not counterexamples).
- the 8 rows above have `B8=229`, `E_cl=16` (F8 counterexamples).

All 8 B8=201 rows satisfy E_cl=17 exactly; all 8 B8=229 rows have
`G4>G3` by huge factors and the odometer proof above. The 16 rows
together with the 44 already-resolved D3 two-reflection numerical
passing rows (exact E_cl set `{30,36,38,54,103,105,116}` and 8 rows
closed by level-2 quotient classes 22) show the D3 arbitrary-table
low-pair-LB landscape contains both finite/stage-failing examples and
genuine F8 counterexamples.

**Consequence:** any claim of a universal F8 theorem over arbitrary
finite-state Mealy automata, including general transitive decorated
O4, is false. The remaining open structural question is not proving
E_cl>=17 universally; it is classifying/avoiding such non-finite
counterexamples (e.g. under additional hypotheses such as tight
zero-excess, bounded state count, or root cover) — **GOAL**.

---

## 1. Monomial d=4,5 structured search and hypothesis K

### Expanded families (`output/g1p_monomial_structured.json`)

Screened all tables in:
- single nonzero entry (exhaustive d=4,5): d4 33 rows (identity + 32
  one-entry), d5 41;
- double nonzero entries (exhaustive both): d4 `C(16,2)*4=480`, d5
  `C(20,2)*4=760`;
- pair-index state + constant other in `{1,2}` (deterministic sample
  70 each): d4/d5.

Results:
- d4 single-cell: 30 ok17, 3 low; 2 kernel-branch low with
  `B8=97, ratio=1.276, beta=0.572, G3=256, exact E_cl=15`, so
  ratio/beta stage fail.
- d4 double-cell: 464 ok17, 16 low, 0 kernel-branch interesting.
- d4 pair-index+constant sample: 58 ok17, 12 low, 1 kernel-branch
  low (stored E_cl=26).
- d5 single-cell: 40 ok17, 1 low, 0 kernel-branch.
- d5 double-cell (exhaustive 760): 727 ok17, 33 low, **8
  kernel-branch** all 8 numerically window passing:
  - 4 tables `SH=0`, `ST` nonzero target 2 at two cells in
    `{12,13} x {18,19}` (i.e. `ST[2/3]=2, ST[8/9]=2`):
    `B8=330`, `ratio=1.609756`, `beta=0.724887`, exact E_cl=16,
    `G3=G2=2560`, `E_P=14`, not tight.
  - 4 tables `SH=0`, `ST` nonzero target 2 at two cells in
    `{14,15} x {16,17}` (i.e. `ST[4/5]=2, ST[6/7]=2`):
    `B8=219`, `ratio=1.510345`, `beta=0.673634`, exact E_cl=14,
    `G3=G2=2560`, tight `E_cl=E_P=14`.
- d5 pair-index+constant sample: 67 ok17, 3 low, 0 kernel-branch.

### What this does to hypothesis K

- Strong hypothesis K as written in G1o (“every E_cl<=16 table is
  tight root-like, i.e. `G3=P`, pi_3 injective on B8”) is **REFUTED**
  by the 8 d5 double-cell kernel-branch tables above. In particular
  the 4 tight rows have `E_cl=14=E_P`, `B8=219>146`, `G3=2560 != P`
  (P order 160), so they are tight delayed-kernel tables.
- Refined `K'` (“E_cl<=16 => pi_3 injective on B8, ratio <1.5”) is
  also **REFUTED** by the same 8 rows (all have ratio>1.5 and
  beta>0.6).
- However all these d5 kernel-branch examples are **finite-stabilizing**:
  `|G3|=|G2|=2560` and projection `G3->G2` is surjective, hence the
  kernel `J_3=1`; by G3g-1(2), `J_n=1` for all `n>=3` and the level
  tower stabilizes at G2. They are finite/root-covering-like, not F8
  counterexamples.
- The d4 single-cell kernel-branch E_cl=15 row is stage-failing
  (`ratio=1.276<1.5`, `beta=0.572<0.6`).
- On all exhaustive structured families tested, the weaker dichotomy
  “finite tower OR fails numerical window OR E_cl>=17” survives; no
  non-finite monomial counterexample was found. Uniform proof for all
  `3^16/3^20` arbitrary tables remains **GOAL**.

---

## 2. Exceptional regular split: right-translation orbit exhaustion

### Symmetry lemma (PROVED)

For the regular action of `D_m` on `A=D_m` (`2m` letters), right
multiplication by `q in D_m` commutes with the left-multiplication
roots `r,s`. Relabeling all letters by `rho_q` and transporting the
support sends `T -> T rho_q` and gives an isomorphic depth-m
automaton. Hence exact and quotient conjugacy class counts are
invariant under the right `D_m` action on supports:
`E_cl^G(B8(T rho_q)) = E_cl^G(B8(T))` and same for `G_M`.
Spot-verified numerically in `output/g1p_regular_orbits.json` for
m=4,5,6.

### Orbit-exhaustive results (`output/g1p_regular_orbits.json`)

- **m=4**: all 126 exception supports `(d1=2, d2=60, d4=64)` reduce
  to **25 right-D4 orbits** (1 d1,12 d2,12 d4). Checked one rep per
  orbit: non-d1 quotient classes min **17**, max **52**, all `>=17`
  (d2 full M=8; d4 M=4 with 2 fallbacks). d1 orbit stage-fails.
  Thus **all m=4 exception shapes are covered**.
- **m=5**: all 252 exception supports `(d1=2, d5=250)` reduce to
  **26 orbits** (1 d1,25 d5). Checked all 26: non-d1 class counts
  **42..61**, all `>=17`. d1 stage-fail/exact E_cl=20. Thus **all
  m=5 d5 exception shapes are covered** (stronger than G1o's
  40-of-250 sample).
- **m=6**: exception supports count `d1=2,d2=480,d3=450,d6=252`,
  reducing to 113 orbits (1,52,39,21). Recorded full counts; checked
  d1 + deterministic sample of 4 orbits each for d2,d3,d6 (12 sampled
  orbits): non-d1 quotient classes **24..86**, all `>=17`, no
  fallbacks. Full 113-orbit run not executed (CPU-light), and
  uniform all-m proof remains **GOAL**.

Small modulus M was used with fallback to full `O=m*d` whenever any
quotient count was <17; quotient class counts give valid lower bounds
because distinct quotient classes lift to distinct classes in G.

---

## 3. Other sparse P / arbitrary generating pairs

`output/g1p_sparse_small.json` + `output/g1p_d3_two_refl_audit.json`.

### D3 natural, all generating pairs and all arbitrary decorated tables

S3 has 9 unordered generating pairs; simultaneous conjugation by
`Sym(3)` gives 2 orbits (rotation+reflection: 6 pairs; two
reflections: 3 pairs). We exhaust all `3^6=729` arbitrary tables for
one representative of each orbit (1458 tables), covering every
generating pair of D3 natural.

- Rotation+reflection `( (1 2 0), (1 0 2) )`: 620 ok17, 109 low pair-LB;
  9 numerical-window passing; exact E_cl values `{37,39,41,56}` (G3 up
  to 13122), all `>=17`.
- Two-reflection `( (1 0 2), (0 2 1) )`: 504 ok17, 225 low; 60
  numerical-window passing; 8 closed by level-2 classes 22; 52 exact
  E_cl values `{30,36,38,54,103,105,116}`; 16 G3>50000 rows resolved
  by GAP:
  - 8 rows B8=201, exact E_cl=17;
  - **8 rows B8=229, exact E_cl=16 — the F8 counterexamples of Sec. 0.**

Thus D3 natural arbitrary tables contain genuine F8 counterexamples.

### A4 and AGL(1,5) structured screens

- A4 natural degree 4, roots `(0 1 2)` and `(0 1)(2 3)`: 439 tables
  (405 one-state-constant/arbitrary-other deterministic + 40 random).
  351 ok17, 88 low; 17 numerical passing; exact E_cl values
  `{24,32,43,63}` (G3 up to 26244), all `>=17`. No counterexample.
- AGL(1,5)=C5⋊C4 degree 5, roots `a->a+1` and `a->2a`: 525 tables
  (485 one-state-root-only/arbitrary-other + 40 random). 520 ok17,
  5 low, 0 numerical passing. No counterexample.
- Larger/general P remains **GOAL**; D5 general exhaustive was not run
  due CPU budget, but G1o's 300 random D5 tables plus the D3 exact
  counterexample already settle the universal negative statement.

---

## 4. Adversarial audit

- **F8 counterexamples.** Exact `E_cl=16` on each of the 8 B8=229 rows
  was computed by GAP greedy `IsConjugate` over all 229 B8 permutation
  elements in G3; an independent invariant count
  (`(level-2 class, depth-3 cycle type)`) gives 16 classes, so GAP must
  have merged exactly the same-invariant pairs and no classes beyond
  16. The E_cl=16 matches the invariant bound in all 8 rows.
  `G3` order and `E_cl` match across all 8 rows. The non-finite proof
  is analytic (wreath-section induction) and independently checked at
  depths 2..5 for every row (`w` orders `[2,4,8,16,32]`; recursion
  verified).
- **Stage conditions.** `beta=0.6792>0.6`, `ratio=1.6357>1.5`,
  `saturation=1.40e-7<1/2`, tower non-finite. The automaton is a
  3-state Mealy automaton on alphabet size 3; no extra hypotheses are
  hidden in the F8 statement. Thus the universal F8 claim is false,
  not merely unproved.
- **Monomial finite examples.** The 8 d5 E_cl=14/16 tables satisfy
  `G3=G2=2560`, so `J3=1`; finiteness for all levels follows from
  G3g-1(2), not from an unchecked stabilization assumption. Tightness
  of the 4 E_cl=14 rows is checked against `E_P=14`. These refute K
  and K' but not the finite-or-window-or-E_cl>=17 dichotomy.
- **Regular orbits.** Right-translation invariance is verified
  numerically at one rep per `(m,d)` and proved structurally. m=4 and
  m=5 exhaustive statements cover one representative per orbit of all
  exception supports (126/126 and 252/252); m=6 is explicitly a
  12-orbit deterministic sample, not exhaustive. Modulus fallbacks
  recorded.
- **D3 generating pair coverage.** Simultaneous-conjugation orbit
  count 9 -> 2 is computed in the script; thus all generating pairs of
  S3 are covered by the two representatives. D3 low-E_cl rows outside
  the numerical window are ignored only with respect to F8, as
  intended.
- **No overclaims.** Uniform monomial all-table proof, all-m regular
  proof, and general sparse P classification remain GOAL. F8 is
  reported false, not closed.

---

## 5. Status summary

**PROVED**
- Right-translation symmetry of regular D_m split support class counts.
- Non-finiteness of the 8 B8=229 D3 two-reflection automata via the
  odometer word `abb` / `aab` section recursion.
- G3g-1(2) finite stabilization of the 8 d5 monomial kernel-branch
  E_cl=14/16 tables after `G3=G2=2560`.
- F8 as stated is FALSE (combined with computational exact E_cl=16).

**COMPUTATIONAL**
- D3 exhaustive all-generating-pair arbitrary decorated tables: 8 F8
  counterexamples (E_cl=16), other low cases closed (`>=17` or stage
  fail).
- Monomial structured exhaustive/sample families: large kernel-branch
  high-ratio single-cell families closed by pair-LB; exhaustive d5
  double-cell found 8 finite E_cl=14/16 kernel-branch tables.
- Regular exceptions: m=4 all 25 orbits, m=5 all 26 orbits, m=6
  12-orbit sample; all non-d1 quotient classes `>=17`.
- A4/Agl(1,5) structured screens all numerical-passing cases `>=17`.

**REFUTED / CONDITIONAL**
- Hypothesis K and K' (monomial E_cl<=16 => tight/root-like/injective
  pi_3) are refuted by finite d5 kernel-branch tables.
- F8 universal finite-window statement refuted by D3 two-reflection
  counterexamples.

**GOAL**
- Classification/extra-hypothesis repair of F8 excluding the D3
  counterexamples; uniform monomial all-table dichotomy; uniform
  all-shape/all-m regular exception proof; general sparse P.
