# Route B/C fork report: transfer, diagonal criteria, typical-fiber T (2026-12-17)

Scope: push Routes B/C (asymptotic transfer/fiber route) from
`docs/no_automata_survives_proof_plan.md` and
`docs/agent_routes_ab_report.md`. Labels follow the standing convention:
**PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.
No shared docs were edited.

New data/script:
- `scripts/routeBC_transfer_checks.py`
- `output/routeBC_transfer_checks.json`

## 1. Rigorous transfer lemmas

### Lemma RB5 (finite two-sided class-count transfer) — PROVED
Let `pi:G->Q` be a surjective homomorphism of finite groups with kernel
`K`, and let `B subset G` be a subset with `1 in B` and `pi(B)` the
image. Let `f_G(B)` (resp. `f_Q(pi B)`) be the number of `G`-classes
(resp. `Q`-classes) meeting `B` (resp. `pi B`). Then
\[
f_Q(\pi B)\ \le\ f_G(B)\ \le\ |K|\, f_Q(\pi B).
\]
Proof. Lower bound is Lemma 1/quotient monotonicity. For the upper
bound: fix a `Q`-conjugacy class `D` met by `pi(B)`. Every `G`-class
`C` meeting `B` with `pi(C)=D` intersects the coset `pi^{-1}(q)` for any
`q in D`: if `g in C` and `q = a pi(g) a^{-1}` in `Q`, lift `a` to
`tilde a in G`; then `tilde a g tilde a^{-1}` lies in `C cap pi^{-1}(q)`.
These intersections for distinct `G`-classes are disjoint subsets of the
coset `pi^{-1}(q)` of size `|K|`; hence at most `|K|` `G`-classes meet
`B` over `D`. Summing over the `f_Q(pi B)` classes `D` met by `pi(B)`
gives the upper bound. QED.

In particular for level quotients `W_m -> W_n` (`m>=n`) and any ball
`B_R` (whose image is the ball `B_R(W_n)`):
\[
f_{W_n}(R)\ \le\ f_{W_m}(R)\ \le\ |K_{m,n}|\, f_{W_n}(R),
\qquad K_{m,n}=\ker(W_m\to W_n).
\]
So exponential class growth transfers in either direction between
finite levels up to the additive rate `log|K_{m,n}|/R`; fixed-size
kernels preserve the exponential-growth property and its rate.

### Lemma RB6 (ball-level lifting multiplicity bound) — PROVED
For any surjection `pi:G->Q` (not necessarily finite kernel) and ball
`B_R(G)`, let
\[
L_R=\max_{\substack{D\ Q\text{-class}\\ D\text{ met by }\pi B_R}}
\#\{\,G\text{-classes }C \text{ meeting }B_R : \pi(C)=D\,\}.
\]
Then
\[
f_Q(R)\ \le\ f_G(R)\ \le\ L_R\, f_Q(R).
\]
If `G` and `K=ker pi` are finite, `L_R<=|K|` (Lemma RB5).
Proof. First inequality as above. For the second, each `Q`-class `D`
met by `pi(B_R)` has at most `L_R` preimage `G`-classes meeting `B_R`;
summing over the `f_Q(R)` such `D` gives the bound. QED.
This isolates the exact finite-quotient lifting multiplicity needed to
pass upper bounds from `G` to finite levels (the length-graded residual
loss issue).

### Lemma RB7 (geometric-sequence propagation) — PROVED
Let `a_R` be a nondecreasing sequence of positive integers (e.g.
`f_G(R)`). Suppose `R_j -> infinity` satisfies
`R_{j+1} <= C R_j` for all `j` (fixed `C>0`) and
`a_{R_j} >= exp(c R_j)` for some `c>0`. Then
\[
a_R\ \ge\ \exp\Bigl(\frac{c}{C} R\Bigr)
\]
for all sufficiently large `R`. Consequently a lower bound along a
geometric sequence promotes to exponential growth at all radii (at rate
`c/C`).
Proof. For `R>=R_1`, choose `j` with `R_j <= R < R_{j+1}`. Then
`R < R_{j+1} <= C R_j`, so `R_j >= R/C`. Monotonicity gives
`a_R >= a_{R_j} >= exp(c R_j) >= exp((c/C)R)`. QED.

### Lemma RB8 (transfer shell and diagonal criteria) — PROVED
Let `G` be a finitely generated automaton group with compatible finite
level quotients `W_n` and surjections `pi_n:G->W_n` such that
`pi_n(B_R(G))=B_R(W_n)`.
(i) (Shell transfer.) If `f_{W_n}(R_n) >= exp(c R_n)` for a sequence
`R_n -> infinity`, then `f_G(R_n) >= exp(c R_n)`; if the sequence is
geometric, Lemma RB7 promotes this to all-radii exponential conjugacy
growth at rate `c/C`.
(ii) (Diagonal shell.) If `f_{W_n}(2n) >= p^n` for all `n>=n0` with
fixed `p>1`, then `f_G(2n) >= p^n` and geometric propagation (with
`C=2`) gives `f_G(R) >= exp((log p)/4 * R)` for all large `R`.
(iii) (Radius-growth lemma.) If there is `m0` with
`f_{W_m}(2m+2) >= p f_{W_m}(2m)` for all `m>=m0` and fixed `p>1`, then
induction with level monotonicity
`f_{W_{m+1}}(2m+2) >= f_{W_m}(2m+2)` gives
`f_{W_n}(2n) >= p^{n-m0} f_{W_{m0}}(2m0)`, hence (ii).
Proof. (i) is Lemma 1/transfer: a `W_n`-class met by `B_{R_n}(W_n)`
lifts to at least one `G`-class by quotient monotonicity, and distinct
classes stay distinct. (ii) is (i) with `R_n=2n`. (iii): for
`n>m0`, `f_{W_n}(2n) >= f_{W_{n-1}}(2n) >= p f_{W_{n-1}}(2n-2)` using
the radius-growth hypothesis at `m=n-1` and level monotonicity
`f_{W_n}(2n)>=f_{W_{n-1}}(2n)`. QED.

### Lemma RB9 (typical-fiber T implies exponential classes) — PROVED UNDER HYPOTHESES
Let `Inv` be a conjugacy-class function on a finite group `Q` (or on
`G`), and let `B_R` be a ball of size `>= exp(beta R)` for `R>=R0`.
Assume there exist `delta<beta` and a polynomial `P(R)` such that for
all `R>=R0` at least `exp(-delta R)|B_R|` elements of `B_R` have
`Inv`-fiber inside `B_R` of size at most `P(R)`. Then the number of
conjugacy classes met by `B_R` is at least
\[
\frac{\exp(-\delta R)|B_R|}{P(R)}
\ \ge\ \frac{\exp((\beta-\delta)R)}{P(R)}
\ = \exp((\beta-\delta-o(1))R).
\]
Proof. Since `Inv` is constant on conjugacy classes (a class function),
each `Inv`-value is a union of conjugacy classes. Let `X` be the set of
ball elements in small `Inv`-fibers. For each small fiber `F` with
`1<=|F|<=P(R)`, the elements of `F` occupy at least `1` and at most
`|F|` classes; more importantly the number of distinct small Inv values
hit is at least `|X|/P(R)`, and distinct Inv values lie in distinct
conjugacy classes. Hence classes met `>=|X|/P(R)`. QED.
Taking `Q=W_n` and/or a quotient via transfer gives the standard T
implication (also stated in `tower_fiber_lemma_T*.md`).

## 2. Route C: scaled finite-window promotion

### Theorem RC2 (scaled diagonal criterion for T) — PROVED
Define the **scaled diagonal property SD(c)** for a level-quotient tower:
there exist radii `R_j -> infinity` with `R_{j+1} <= C R_j` (fixed
`C`) and levels `n_j` such that
\[
E_{\mathrm{cl}}^{G_{n_j}}(B_{R_j})\ \ge\ \exp(c R_j).
\]
Then SD(c) implies exponential conjugacy growth of `G`, with class rate
at least `c/C`: for every large `R`, `f_G(R) >= exp((c/C)R)`.
Proof. Quotient monotonicity gives `f_G(R_j) >= E_cl^{G_{n_j}}(B_{R_j})
>= exp(c R_j)`. Apply Lemma RB7 to `f_G`. QED.
In particular fixed-radius `F_8` (constantly `E_cl(B_8)>=17`) gives only
a constant at `R=8`; it provides no `c>0` in SD(c). A genuine promotion
requires a family `E_cl^{G_{n_j}}(B_{R_j})>=exp(cR_j)` at linearly
growing radii along a geometric sequence (RC-H1/H2).

### Corollary RC3 (converse under subexponential lifting multiplicity) — PROVED UNDER HYPOTHESES
Suppose there are radii `R_j` geometric (`R_{j+1}<=C R_j`) and finite
quotients `pi_j:G->H_j` (e.g. `H_j=G_{n_j}`) with ball-lifting
multiplicity `L_{R_j} <= exp(o(R_j))` (Lemma RB6). If `G` has
exponential conjugacy growth `f_G(R)>=exp(cR)` for all large `R`, then
the quotients satisfy
\[
f_{H_j}(R_j)\ \ge\ \frac{f_G(R_j)}{L_{R_j}}
\ \ge\ \exp((c-o(1))R_j),
\]
so SD(`c/2`) holds along the sequence. Conversely SD(`c`) implies T by
RC2. For finite level quotients `W_m->W_n`, `L_R<=|K_{m,n}|` by Lemma
RB5, so subexponential kernel sizes along the sequence suffice.
The obstruction in the atlas tower without kernel bounds is exactly
`L_R`: the global kernel `|K_{4,5}|=exp(20342.58)` vastly exceeds the
log class counts (`<=7.07` at `R=8`), so the global two-sided bound is
vacuous there; one needs ball-local lifting multiplicity / length-graded
residual loss.

## 3. Computed diagnostics (`output/routeBC_transfer_checks.json`)

All numbers below are COMPUTATIONAL on the atlas alternating-tower exact
census (`alt_growing_exact_classes_d2..d6.json`) and
`alt_D4_fiber_histogram.json`.

1. **Diagonal exact/cycle/ball data (levels `D=2,3,4`, `R=2D`):**
   - `D=2` (`R=4`): ball 149, exact classes 16, cycle types 13;
     rates: exact .6931, types .6412, ball 1.2510.
   - `D=3` (`R=6`): ball 1457, exact 174, types 79;
     rates: exact .8598, types .7282, ball 1.2140.
   - `D=4` (`R=8`): ball 13121, exact 1107, types 535;
     rates: exact .8762, types .7853, ball 1.1852.
   Diagonal multipliers: exact 10.875, 6.362; cycle 6.077, 6.772;
   ball 9.78, 9.01.
2. **Fixed-R stabilization across depths** (exact invariant counts):
   - `R=3`: d2 9, d3 17, d4 17, d5 19, d6 19;
   - `R=4`: d2 16, d3 37, d4 37, d5 39, d6 39;
   - `R=5`: d3 75, d4 79, d5 85, d6 85;
   - `R=6`: d3 174, d4 187, d5 203, d6 203;
   - `R=8`: d4 1107, d5 1171.
   This confirms monotone level splitting and stabilization with depth
   at fixed radius, consistent with finite conjugacy depth in the
   computed range.
3. **Two-sided transfer check:** all `log f_d(R)-log f_{d-1}(R)` are
   nonnegative and `<= log|K_{d,d-1}|` (verified); the kernel bound is
   enormously loose (e.g. between d4,d5 `log|K|=20342.58` versus
   `<=0.083` log class ratio at the computed radii).
4. **Typical-fiber T diagnostics (D4):**
   - at `R=8`, `beta=1.185`, `gamma_max=.723`, margin `.462`;
     mass in fibers `<=64=8R` is `.926`, giving
     `delta_upper=-log(.926)/8=.00961`,
     `beta-delta=1.1754`,
     certified small-fiber lower class bound
     `13121*.926/64=189.84`, rate `log(189.84)/8=.6558`.
   - median fiber equals `R` for `R=1..8` (linear); max fiber grows at
     rate `.63`; mass in fibers `<=8,16,32,64` at R=8 is
     `.48,.61,.80,.926`.
   This is far inside the T-safe regime at the computed radii, but the
   data only covers D4 up to R=8; it is not a proof of T.
5. **Fink ceiling illustration:** with local degrees
   `[5,6,7,8,9,10]` and illustrative addressing `M_i=2d_i`, the formula
   `sigma_n=sum log d_i / sum(log d_i+log M_i)` increases from
   `0.4114` (n=1) to `0.4258` (n=6), approaching 1/2 from below; this
   is consistent with the atlas note's ceiling but is not a theorem for
   all towers (the actual M_i need not be 2d_i).

## 4. Sharpened remaining Route B/C goals

- **B-G1 (radius-growth):** prove
  `f_{W_m}(2m+2)>=p f_{W_m}(2m)` (fixed p>1, all large m) or the weaker
  diagonal `f_{W_n}(2n)>=p^n`; Lemma RB8 shows either suffices for T.
- **B-G2 (typical-fiber T):** prove for the exact invariant of rank
  towers that a density `>=e^{-delta R}` (`delta<beta`) of the ball has
  fibers `<=poly(R)`; Lemma RB9 converts it to exponential classes.
- **B-G3 (local genericity/density product):** local centralizer
  genericity/failure rates with summable delta over levels.
- **B-G4 (length-graded residual loss):** control ball-local lifting
  multiplicity `L_R` (Lemma RB6); global kernel bounds `|K_{m,n}|` are
  useless (computed `log|K|~2e4`), so the metric short-lift count
  `f_{m,n}(y,R)` is the essential object; cloud residual-loss identity
  gives the total fiber index only, not its ball slice.
- **C-G1 (scaled finite-window):** prove SD(`c`) (Theorem RC2) along a
  geometric sequence with linear radii `R_j`; fixed `F_8` is only the
  `R=8` slice and cannot supply SD.
- **C-G2 (converse/equivalence):** prove ball-lifting multiplicity
  `L_{R_j}<=e^{o(R_j)}` along a geometric sequence (Corollary RC3) to
  make SD equivalent to T; alternatively prove a scaled finite-window
  theorem directly at all large R (RC-H1).

## Status summary
- **PROVED:** RB5 two-sided finite transfer; RB6 ball-level lifting
  multiplicity bound; RB7 geometric-sequence propagation; RB8 shell and
  diagonal/radius-growth transfer criteria; RB9 T⇒exponential classes;
  RC2 scaled diagonal criterion SD⇒T.
- **PROVED UNDER HYPOTHESES:** RC3 converse under subexponential
  ball-lifting multiplicity.
- **COMPUTATIONAL:** `output/routeBC_transfer_checks.json` diagnostics
  (diagonal rates, fixed-R stabilization, transfer checks, T fiber
  metrics, Fink sigma illustration).
- **OPEN GOALS:** B-G1..B-G4, C-G1..C-G2 as listed above.
