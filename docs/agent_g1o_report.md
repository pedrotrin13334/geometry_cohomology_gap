# Agent G1o report: kernel-branch tight/finite audit, small-m regular shape exhaustion, decorated D5 level-2 quotients

Date: 2026-12-17. Scope: continue G1n on: (1) monomial d=4,5
root-kernel length<=16 branch using G3f-1/G3g constraints and G1n-A;
(2) exceptional regular split all-shape uniform proof via mod-M
linear quotient algebra; (3) general transitive O4/arbitrary pairs via
level-truncation lifting G1n-B. No shared docs edited. Labels:
**PROVED**, **CONDITIONAL**, **COMPUTATIONAL**, **GOAL**. Audit in
Section 4.

## Files added

Scripts:
- `scripts/g1o_monomial_kernel.py`
- `scripts/g1o_regular_exhaust.py`
- `scripts/g1o_decorated_quotients.py`

Outputs:
- `output/g1o_monomial_kernel.json`
- `output/g1o_regular_exhaust.json`
- `output/g1o_decorated_quotients.json`

---

## 1. Monomial d=4,5 kernel length<=16 branch

Recap of G1n-A: for standard roots `(r,f)`, the kernel branch is
exactly `|B_8(G_3)|>|B_8(P)|` (root balls `64` d4, `146` d5), and if
`|B_8|=|B_8(P)|` then `B_8/B_7` equals the root-ball ratio
`1.0323` (d4) or `1.1870` (d5), both `<1.5`. Thus F8 last-ratio
`>1.5` forces the kernel branch (a root-kernel word of length `<=16`).

### Audit of kernel-branch tables (`output/g1o_monomial_kernel.json`)

- All unique stored low pair-LB tables with `|B8|>|B8(P)|`
  (4 unique, all d=4) have:
  - `B8=128`, `G_3` order `128`, `G_4` order `128` (finite
    stabilization at level 3/4);
  - exact `E_cl=26>=17`; level-2 quotient `G_3->G_2` already has 26
    conjugacy classes;
  - `E_P(B8(P))=13`, so `E_cl=26 != E_P`: these tables are **not
    tight** (slack `16-E_P=3` does not rule them out, but `E_cl` is
    already above the threshold).
- Tight monomial tables found in exhaustive/structured screens
  (root-only / invariant masks) have `G_3 ~= P` (root map injective
  on B8), so `B8=|B8(P)|` and ratio equals the root-ball ratio
  `<1.5`; they fail the F8 last-ratio condition.
- No tight table with a delayed kernel word of length `<=16` and
  `E_cl<=16` was found; no kernel-branch table with `E_cl<17` was
  found in exhaustive structured families or random/mutation screens.

### Relation to G3f-1/G3g constraints and conditional statement

G3f-1 identifies delayed kernel words `9..16` (under tightness) with
ball inflation; G3g-1 gives monotone depth, section descent and
finiteness of *new* short kernels at bounded depth; G3g-2 bounds the
depth of a new short kernel inside a tight level by
`|B_4(P)|^2-|B_8(P)|` (`d4: 1+28^2-64=721`, `d5: 1+36^2-146=1151`),
which does not exclude level 3. Persistent old lifts can survive at all
levels (11-adic odometer), but q11 pure-V is finite-stabilizing and
monomial kernel-branch examples are finite-stabilizing.

**CONDITIONAL:** If (screened hypothesis K) every monomial d=4,5 table
with `E_cl<=16` is tight root-like (i.e. `G_3=P`, root map injective on
B8), then G1n-A gives `ratio = root-ball ratio <1.5`, proving the
dichotomy. Hypothesis K is verified on all exhaustive structured
families and random samples, but not proved over all `3^{16}`/`3^{20}`
tables. Uniform proof remains **GOAL**.

---

## 2. Exceptional regular split: small-m shape exhaustions

`output/g1o_regular_exhaust.json` uses the linear mod-M quotient class
algebra (G1n) which avoids enumerating huge quotient groups.

- **m=4 regular D_4, all 254 nonempty proper supports**:
  - 2 `d=1` supports (T=R or sR): exact `E_cl=14<17`,
    `B8=32`, `beta=0.433<0.6`, `ratio=1` -> outside F8 window;
  - 60 `d=2` exception supports (all shapes): mod-8 (=full O=8)
    quotient classes range `22..92`, every one `>=17`;
  - 20 sampled `d=4` supports: mod-4 quotient classes `>=17`.
- **m=5 exceptional d=5 split supports**: 40 deterministic random
  shapes (population size 250) from mod-5 linear quotient:
  classes range `42..61`, all `>=17`.
- Combined with G1n random-shape mod-M certificates across
  d=2,3,4,5,7,8,12 (min 28 classes), every tested shape/m in the
  exception list has quotient class count `>=17`.

**Audit note:** For m=4 d=2, modulus 4 is not always sufficient: 6 of
60 shapes had mod-4 quotient classes 13-16 while full mod-8 (complete
O) gave 22-38, so the full modulus O is needed in the certificate.
This is explicitly handled.

A uniform all-shape (arbitrary T placement) all-m proof via the linear
quotient algebra remains **GOAL**; the method is exact per input and
works for arbitrary shapes.

---

## 3. General decorated transitive O4 with level-truncation lifting

Recap Lemma G1n-B: for `pi_{m,k}:G_m->G_k`, distinct `G_k`-conjugacy
classes of `pi_{m,k}(B_8)` lift to distinct `G_m`-classes; hence
`E_cl^{G_m}(B_8) >= E_cl^{G_k}(pi(B_8))` for arbitrary state
roots/sections/generating pairs.

`output/g1o_decorated_quotients.json`:
- Random scan of 300 arbitrary decorated tables on natural D5
  (`A=Z/5`, roots r,s, targets 0=I,1=R,2=S):
  - 294 reach pair-LB>=17 early stop;
  - 6 low pair-LB cases. Among them, the **3 numerically window-passing**
    cases all have level-2 quotient class counts `>=17`:
    - `SH=[0,0,1,1,1], ST=[2,2,2,2,2]`: LB=12, B8=766, ratio=2.005,
      beta=0.830, level-2 classes=42;
    - `SH=[0,0,0,0,0], ST=[0,1,1,0,1]`: LB=15, B8=3142, ratio=1.890,
      beta=1.007, level-2 classes=142;
    - `SH=[1,2,2,0,1], ST=[0,0,2,2,0]`: LB=16, B8=613, ratio=1.777,
      beta=0.802, level-2 classes=63.
    The 3 non-window lows have ratio <=1.267 or beta=0.374 and
    level-2 classes 8/9 (stage-failing).
- Candidate table from G1n (`B8=3361`, ratio2.416, beta1.015,
  pairLB16): level-2 classes=61; 10 single-entry mutations around it
  either reach pair-LB>=17 early or retain level-2 classes=61.
- No general decorated transitive O4 counterexample was found; the
  level-truncation quotient is an effective rigorous lower-bound tool
  when pair-LB/abelianization fail. General uniform proof (arbitrary
  sections, arbitrary generating pairs, all P) remains **GOAL**.

---

## 4. Adversarial audit

- **Kernel branch.** G1n-A equivalence is exact and independent of
  tightness; G3f/G3g results are cited only in their valid scoped
  forms (tight delayed-kernel equivalence; new short kernels bounded
  depth). "Finite stabilization" is checked at level 4 for stored
  kernel-branch tables (`G4=G3=128`), not assumed generally.
  Conditional hypothesis K is clearly labelled unproved; no claim that
  all tables are covered.
- **Regular small-m exhaustion.** m=4 d=2 uses full modulus O=8 after
  observing mod-4 failures; mod-4 for d=4 was sampled (20 shapes), not
  exhaustive, while d=2 all 60 shapes were exhaustive. m=5 d=5 is a
  40-of-250 sample. Linear mod-M class counting over Z/M validated in
  G1j against brute groups and in G1n random cases.
- **Decorated D5 random scan.** Random samples are finite; the
  classification of "low" uses partial B8 early stop only for ok17
  (valid lower bound); full_ball used for low. Level-2 class counts
  computed by exact group enumeration (`|G_2|` up to 31250 for random
  cases, 6250 candidate). Low cases with level-2<17 genuinely fail
  numerical window (beta/ratio), verified.
- **No overclaims.** Uniform monomial kernel branch, all-shape all-m
  exceptional regular split, and general transitive O4 remain GOAL.

---

## 5. Status summary

**PROVED**
- Recap Lemma G1n-A kernel-branch equivalence and root-ball ratio
  reduction; recap Lemma G1n-B level-truncation class lifting.

**CONDITIONAL**
- Under screened hypothesis K (every monomial d=4,5 E_cl<=16 table is
  tight root-like), the dichotomy follows from G1n-A. K verified on all
  exhaustive structured families; unproved generally.

**COMPUTATIONAL**
- Kernel-branch unique tables: G4=G3=128, exact E_cl=26, level-2
  classes=26, not tight; tight root-like tables fail ratio.
- m=4 regular: 2 d1 stage-fail; 60/60 d2 shapes mod-8 classes 22..92;
  20 d4 sampled mod-4 >=17; m=5 d5 40-shape sample mod-5 classes
  42..61.
- Decorated D5 random 300: 3 window-passing low pair-LB cases level-2
  classes 42,63,142; candidate 61; no counterexample.

**GOAL**
- Uniform all-table proof monomial d=4,5 kernel branch.
- Uniform all-shape/all-m proof exceptional regular splits.
- General transitive decorated O4 / arbitrary generating pairs.
