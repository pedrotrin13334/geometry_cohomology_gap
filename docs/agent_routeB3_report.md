# Route B3 report: shell/class-increment criteria, lifting-multiplicity audit, and obstructions to tower-product and inverse-expectation bounds

Date: 2026-12-17. Scope: Route B after Route B2. This report attacks the two
remaining Route B gaps:
(1) radius-growth / diagonal exponential class growth for wreath-level groups
`W_m = G_m = A_{m+4} wr ... wr A_5` (target `f_{W_m}(2m+2) >= p f_{W_m}(2m)`),
using kernel layers, RB11 ball-local lifting multiplicity, and shell arguments;
(2) uniform subexponential control of the RB12 tower product `L_i`, or of the
RB10/RB13 inverse-expectation/density bound, under stage-1 non-finite-window or
exponential word growth assumptions.

No shared docs were edited. New files:
- `scripts/routeB3_target_radii.py` and `output/routeB3_target_radii_D{2,3,4,5}.json`
- `scripts/routeB3_lifting_fibers.py` and `output/routeB3_lifting_fibers.json`
- `scripts/routeB3_counterexamples.py` and `output/routeB3_counterexamples.json`

Labels: **PROVED** (finite deterministic algebra/counting only),
**PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.

## Executive summary

1. **Radius growth is strongly supported by exact target-radius data but is not
   proved.** We computed the previously missing exact target pairs:
   `f_{W_2}(4)=16 -> f_{W_2}(6)=55` (ratio 3.4375),
   `f_{W_3}(6)=174 -> f_{W_3}(8)=913` (ratio 5.2471),
   `f_{W_4}(8)=1107 -> f_{W_4}(10)=6665` (ratio 6.0208).
   Cycle-type ratios are 3.0, 4.8608, 5.6991. The ratios increase with `m`.

2. **A new shell/class-increment inequality gives a much sharper conditional
   criterion than RB11/RB12's multiplicative comparison (RB16).** The exact
   form is
   `f_H(B') >= f_H(B) + (f_Q(pi B') - f_Q(pi B))`, hence
   `f_H(B')/f_H(B) >= 1 + (q - 1)/Lambda`, where `q` is the quotient class
   growth and `Lambda` is the maximum number of `H`-classes met over a
   `Q`-class (not the number of ball elements). Applied at target radii this
   passes the naive RB11 test at `m=3,4` where the multiplicative bound
   `q/L_b` failed (values below 1), but it does **not** close B-G1:
   at `m=2` the quotient `W_1=A_5` is already saturated (`q=1`); diagonal
   induction from finite levels always hits saturation of small levels.

3. **RB12's `L_i` has a serious quantifier defect and cannot be subexponential
   even under a typical-fiber regime.** RB12 bounds `t_D` (number of source
   classes over a quotient class) by `b_D` (number of source ball elements over
   it). Replacing `b_D` by the exact `t_D` gives the improved tower sandwich
   (RB17) with `Lambda_i = max_D t_D <= L_i`. When the projection is injective
   on the ball, `L_i` equals the maximum ball class-fiber size of the quotient,
   which grows exponentially in the computed alternating tower (`W_3` max fiber
   44 -> 152 -> 690 at R=6,8,10; `L_4` on `W_4 -> W_3` is 44,152,690 at
   R=6,8,10). By contrast `Lambda_i` can be 1 once finite-level class counts
   stabilize (proved), and observed `Lambda` decreases at deeper levels
   (`W_5 -> W_4` has max `t_D = 2` through R=7 and `3` at R=8 vs
   `W_4 -> W_3` max 7 at R=8).
   Thus the exact object for the tower route is `Lambda_i`, not RB12's `L_i`;
   subexponential control of RB12's `L_i` is false already at fixed adjacent
   levels in the data and is not implied by typical-fiber density T.

4. **Tower-product subexponential control is a rate-preservation statement, not
   a consequence of exponential word growth.** By the tower sandwich,
   `prod_i L_i >= prod_i Lambda_i >= f_G(B_R)/f_H(B_R)`. If the top has
   exponential class growth and the chosen finite quotient has subexponential
   class growth, the product is exponential. Explicit counterexamples to any
   derivation from exponential word growth alone are `F_2 -> abelianization`
   and `F_2 x F_2 -> F_2` (both top and quotient have exponential word growth;
   lifts over the identity quotient class have exponential cardinality).
   With moving levels `n(R)`, subexponential `prod Lambda_i` is exactly the
   rate-preservation hypothesis needed for SD/T; it is not implied by
   exponential word growth alone.

5. **The inverse-expectation bound is tautologically equivalent to exponential
   class growth (RB13), and the density bound is strictly stronger.** RB13
   gives `E[1/F_R] = f_G(R)/|B_R|`, so a lower bound
   `E[1/F_R] >= e^{-(beta_R-c)R}` with `c>0` is exactly `f_G(R)>=e^{cR}`.
   Exponential word growth alone gives no positive lower bound on `E[1/F]`
   (the only universal bound is `E>=1/M_R>=1/|B_R|`), and a lower bound on
   `E[1/F]` does not imply poly-fiber density T: all fibers of size
   `e^{gamma R}` give `E=e^{-gamma R}` and zero poly-fiber mass while still
   producing exponential classes at rate `beta-gamma`.

6. **Stage-1 / F8 finite-window data cannot yield uniform-in-R bounds.**
   Fixed-radius ball/relation data is blind to long relations: residual
   finiteness of `F_2` gives 2-generator finite quotients with girth `>2R0`
   whose radius-`R0` ball is the free ball, while later relations can be
   chosen arbitrarily. F8 is an `R=8` constant; RC1 already shows it cannot
   give a rate.

---

## RB16 — Quotient class-increment (additive shell) lemma — PROVED

Let `pi:H -> Q` be a group surjection (finite not required) and let
`B subset B' subset H` be nonempty finite subsets. Put
`mathcal Q(B) = {D in Cl(Q) : D cap pi(B) != empty}` and
`f_Q(pi B)=|mathcal Q(B)|`. Then
\[
\boxed{\ f_H(B') - f_H(B)\ \ge\ f_Q(\pi B') - f_Q(\pi B).\ }
\tag{RB16.1}
\]
For `D in mathcal Q(B)`, define
`t_D(B) = #{ C in Cl(H) : C cap B != empty, pi(C)=D }` and
`Lambda(B) = max_{D in mathcal Q(B)} t_D(B)`. Then
\[
f_H(B)=\sum_{D∈\mathcal Q(B)} t_D(B)\le \Lambda(B) f_Q(\pi B),
\tag{RB16.2}
\]
and for `q=f_Q(pi B')/f_Q(pi B)>0`,
\[
\boxed{\ \frac{f_H(B')}{f_H(B)}
\ \ge\ 1+\frac{q-1}{\Lambda(B)}.\ }
\tag{RB16.3}
\]

**Proof.** Let `D in mathcal Q(B') \ mathcal Q(B)` be a new quotient class
met by `B'`. Choose `x_D in B'` with `pi(x_D) in D`. If the `H`-class
`[x_D]_H` met `B`, say at `y in B`, then `pi(y) in pi([x_D]_H)=D`, so
`D in mathcal Q(B)`, contradiction. Distinct new `D` give distinct
`H`-classes because projections of classes are classes and the projections
differ. Hence these classes are new and
`f_H(B')-f_H(B) >= |mathcal Q(B')\setminus mathcal Q(B)| = Δ`.
(RB16.2) is the partition of `H`-classes meeting `B` by their projected
`Q`-class. Then
`f_H(B')/f_H(B) >= 1+Δ/f_H(B) >= 1+Δ/(Lambda f_Q(pi B))`, proving
(RB16.3). QED.

**Tower version (PROVED).** For a chain
`G_0 -> ... -> G_s` and `B_0 subset B'_0`, with images `B_i`, `B'_i`,
\[
f_{G_0}(B'_0)-f_{G_0}(B_0)\ \ge\
f_{G_s}(B'_s)-f_{G_s}(B_s).
\tag{RB16.4}
\]
Indeed every new `G_s`-class met by `B'_s` lifts to a `G_0`-class not met
by `B_0` (if it met `B_0`, its projection would be met by `B_s`), and
distinct `G_s`-classes lift to distinct `G_0`-classes. Consequently
\[
\frac{f_{G_0}(B'_0)}{f_{G_0}(B_0)}
\ge 1+\frac{q_s-1}{\Lambda^{(s)}(B_0)},
\qquad
q_s=\frac{f_{G_s}(B'_s)}{f_{G_s}(B_s)},
\tag{RB16.5}
\]
where `Lambda^{(s)}(B_0)` is the maximum number of `G_0`-classes meeting
`B_0` over a `G_s`-class met by `B_s`.

**Audit.** The only non-formal point is that distinct new `G_s` classes
lift to distinct `G_0` classes; this holds because `pi_s` sends conjugacy
classes onto conjugacy classes. No finiteness of kernels or groups is used.
`Lambda(B)>=1`; if `B` is a ball containing 1, `f_Q(pi B)>=1`.
(RB16.1) is stronger than the multiplicative RB11/RB12 inequality: the
quotient's new classes are added to `f_H(B)`, not multiplied against
`f_H(B)`.

**Corollary (cycle-type shell) — PROVED.** If `tau_H(B)` is the number of
cycle types (or values of any class function) met by `B`, then
\[
f_H(B')-f_H(B)\ \ge\ \tau_H(B')-\tau_H(B),
\qquad
\frac{f_H(B')}{f_H(B)}
\ge 1+\frac{\tau_H(B')-\tau_H(B)}{f_H(B)},
\tag{RB16.6}
\]
because a new cycle type cannot have been met in `B` and distinct new
cycle types give distinct new classes. If in addition the splitting factor
`f_H(B)/tau_H(B) <= C` is bounded, then
`f_H(B')/f_H(B) >= 1 + (tau_H(B')/tau_H(B)-1)/C`.

---

## RB17 — Improved class-lift tower sandwich (fixing RB12's `b_D` vs `t_D`) — PROVED

Retain the finite surjection tower of RB12:
`G_0 -> G_1 -> ... -> G_s`, kernels `K_i`, balls `B_0` and images
`B_i = pi_i(B_{i-1})`. For each step define
\[
\Lambda_i(B_{i-1}):=\max_{D\in\mathrm{Cl}(G_i),\,D\cap B_i\ne\varnothing}
t_D(B_{i-1}),
\]
where `t_D(B_{i-1})` is the number of `G_{i-1}`-classes meeting `B_{i-1}`
over `D`. Then
\[
\boxed{\ f_{G_s}(B_s)\ \le\ f_{G_0}(B_0)\ \le\
       \Bigl(\prod_{i=1}^{s}\Lambda_i(B_{i-1})\Bigr) f_{G_s}(B_s),\ }
\tag{RB17.1}
\]
and for each `i`
\[
\boxed{\ \Lambda_i(B_{i-1})\ \le\ L_i(B_{i-1})\ :=\
\max_{D}\min\bigl(|K_i|,\,b_D\bigr),\qquad
b_D=|B_{i-1}\cap\pi_i^{-1}(D)|.\ }
\tag{RB17.2}
\]
Moreover, when `f_{G_{i-1}}(B_{i-1}) = f_{G_i}(B_i)`, one has
`Lambda_i(B_{i-1})=1`; and if `pi_i` is injective on `B_{i-1}`, then
`b_D = |B_i cap D|`, and `L_i(B_{i-1})` equals the maximum ball class-fiber
size in `G_i` over classes met by `B_i` provided the truncation
`b_D <= |K_i|` is inactive (audit correction: without this condition
`L_i=max_D min(|K_i|,|B_i cap D|)` need not equal the raw max fiber).

**Proof.** `f_{G_s}<=f_{G_0}` is iterated quotient monotonicity (Lemma 1 /
RB5). For the upper bound, `f_{G_0}(B_0)=sum_D t_D(B_0) <= Lambda_1 f_{G_1}(B_1)`;
iterate. RB11's bound `t_D <= min(|K_i|,b_D)` gives (RB17.2). If
`f_{G_i}=f_{G_{i-1}}`, sum over `D` of `t_D` equals the number of terms
`f_{G_i}` and each `t_D>=1`, so all `t_D=1`. Injectivity gives
`|B_{i-1} cap pi^{-1}(D)| = |pi(B_{i-1}) cap D| = |B_i cap D|`; for an
exact class invariant this is the ball class-fiber of `Q`-classes.
QED.

**Audit / why this matters.** RB12 used `b_D` inside a max, which is the
number of *ball elements* over `D`. Even when no class splits (`t_D=1`),
`b_D` can be the full ball class-fiber and grow exponentially. The exact
quantity in the class sum is `t_D`, not `b_D`. Data below shows `L_b` vs
`Lambda_t` differ by up to three orders of magnitude and that `L_b` stays
exponential after `Lambda_t` has dropped to 2 at deeper levels. Any
subexponential-control route should use (RB17.1), not RB12's formula.

---

## RB18 — Ball-fiber residual-loss tower factorization — PROVED

Let `pi:H -> Q` be a surjection, `B_R(H)` a ball with
`pi(B_R(H))=B_R(Q)`. Let `F_H(g,R)=|[g]_H cap B_R(H)|` and let `r_g` be
the RB14 residual-loss factor. Then
\[
\boxed{\ F_H(g,R)\ \le\ r_g\, F_Q(\pi g,R).\ }
\tag{RB18.1}
\]
For a tower `G_0 -> ... -> G_s`, with `g_i=pi_i(g_{i-1})`,
\[
\boxed{\ F_{G_0}(g,R)\ \le\
       \Bigl(\prod_{i=1}^{s} r_{g_i}\Bigr) F_{G_s}(g_s,R),
\qquad r_{g_i}\le |K_i|.\ }
\tag{RB18.2}
\]

**Proof.** By RB15,
`F_H(g,R) <= sum_{q in D cap pi(B_R)} min(r_g,n_R(q))`, where
`D=[pi g]_Q`. For each `q`, the number of ball elements over `q` is at
most `n_R(q)` and the total class fiber over `q` is `r_g` (RB14.1); each
term is at most `r_g`. There are `|D cap B_R(Q)| = F_Q(pi g,R)` terms
because `pi(B_R(H))=B_R(Q)`. This proves (RB18.1); iterate. QED.

**Interpretation.** This is the exact length-graded residual-loss
factorization at the level of ball class fibers. It gives a sufficient
typical-fiber mechanism: if on a density `e^{-delta R}` set of `g`, the
product `prod_i r_{g_i} F_{G_s}(g_s,R)` is `poly(R)` and
`delta<beta`, then RB9 gives exponential classes. The obstruction is again
that `r_{g_i}` can be as large as `|K_i|` and no subexponential bound on
the product follows from exponential word growth; (RB18.2) is only an
upper bound.

---

## RB19 — Inverse-expectation, density, and their exact relation — PROVED / COMPUTATIONAL

Let `B_R` be finite, `Inv` a class function on the group separating the
classes met by `B_R`, and `F_R(y)=|Inv^{-1}(y) cap B_R|`. RB13 gives
\[
E_R:=E_{X\in B_R}[1/F_R(\mathrm{Inv}(X))]
   =\frac{f_G(R)}{|B_R|},
\qquad
\frac1R\log f_G(R)=\beta_R+\frac1R\log E_R.
\tag{RB19.1}
\]
Consequences:

1. **RB13 lower bound is equivalent to T, not weaker.** For any
   `c>0`, `E_R >= e^{-(beta_R-c)R}` is literally `f_G(R) >= e^{cR}`.
   Exponential word growth only says `beta_R>0`; it gives no positive
   lower bound on `E_R`. The universal bounds are
   `E_R >= 1/M_R >= 1/|B_R|` (`M_R=max_y F_R(y)`) and `E_R<=1`; the first
   is `f_G(R)>=|B_R|/M_R`, the crude max-fiber bound.

2. **Poly-fiber density is strictly stronger than RB13.** Let
   `D_P(R)=|{x in B_R : F_R(Inv(x))<=P}|/|B_R|`. Then
   \[
   E_R\ \ge\ D_P(R)/P
   \tag{RB19.2}
   \]
   because a fiber of size `F<=P` consists of `F` points each contributing
   `1/F` to `|B_R|E_R`, hence contributes `1` in total; the number of such
   fibers is at least `D_P |B_R|/P`. Thus `D_P(R)>=e^{-delta R}` with
   `P=poly(R)` and `delta<beta_R` gives `E_R>=e^{-(delta+o(1))R}` and
   exponential classes by RB13. The converse fails: if every fiber has size
   `F=e^{gamma R}` (`0<gamma<beta`), then `E_R=e^{-gamma R}` satisfies the
   RB13 lower bound with `c=beta-gamma>0`, and `f=|B|/F=e^{(beta-gamma)R}`,
   but the mass in `poly(R)`-fibers is zero. (Combinatorial check in
   `output/routeB3_counterexamples.json`.)

3. **Empirical exact values at target radii** (COMPUTATIONAL; exact
   separating invariant on `W_m`): `E_R=f/|B|`:
   - `W_2`: R=4 `.10738`, R=6 `.04475`;
   - `W_3`: R=6 `.11942`, R=8 `.06958`;
   - `W_4`: R=8 `.08437`, R=10 `.05650`.
   Mass in fibers `<=4R` at the target radii: `W_2` R=6 `.4516` (24),
   `W_3` R=8 `.6898` (32), `W_4` R=10 `.7020` (40). Thus the data are far
   inside the T-safe regime (`delta` small vs `beta~1.1`).

**Audit.** (RB19.2) uses only fiber counting; no independence assumptions.
The "all fibers `e^{gamma R}`" counterexample is a finite-set model, not
claimed to be a group counterexample; it shows the density statement and
the inverse-expectation lower bound are different combinatorial conditions.
For general finitely generated groups, Ivanov-Osin-style groups with
exponential word growth and subexponential conjugacy growth (cited in the
atlas route notes) witness failure of any group-theoretic implication from
exponential word growth to a positive `c` in RB19.1; in the finite-state
automaton class this is exactly the open problem T.

---

## RB20 — Tower-product obstructions to RB12 `L_i` control — PROVED / COMPUTATIONAL

1. **Exact lower obstruction.** From RB12/RB17,
   \[
   \prod_{i=1}^{s} L_i(B_{i-1})
   \ \ge\ \prod_{i=1}^{s}\Lambda_i(B_{i-1})
   \ \ge\ \frac{f_{G_0}(B_0)}{f_{G_s}(B_s)}
   \ \ge\ \frac{f_{G_0}(B_0)}{k(G_s)}
   \tag{RB20.1}
   \]
   when `G_s` is finite. Thus if `G_0` (a ball or an infinite group) has
   exponential class growth and `G_s` is fixed or has subexponential class
   growth at radius `R`, then the tower product is exponential in `R`.
   Subexponential tower-product control is possible only when the chosen
   quotient's class growth matches the top's rate.

2. **Consequence for SD/T.** If along geometric radii `R_j`, with moving
   levels `s_j=s(R_j)`, one has
   `prod_{i<=s_j} L_i(B_{R_j}) <= e^{o(R_j)}` and `f_{G_0}(R_j)>=e^{cR_j}`
   (i.e. T for the top), then RB12/RB17 gives
   `f_{G_s}(R_j)>=e^{(c-o(1))R_j}`: SD(`c/2`) holds, and RC2 gives
   exponential conjugacy growth. Conversely SD implies T by RC2. Thus
   subexponential control of the product is exactly a rate-preservation
   condition equivalent to the T↔SD bridge, not a consequence of
   exponential word growth.

3. **Counterexamples from exponential word growth alone (COMPUTATIONAL).**
   - `F_2 -> F_2^{ab}=Z^2`: the free ball grows at rate `beta~1.17`
     (`|B_10|=118097`), while the abelian quotient has 221 classes at R=10;
     the maximum abelianization fiber is `L_1=2601` at R=10 (rate
     `log L/R=0.786`), hence exponentially large. `E[1/F]=221/118097=0.00187`.
     The quotient ball is polynomial, so this also shows why stage-1
     exponential quotient growth matters.
   - `F_2 x F_2 -> F_2` (projection onto the first factor, standard product
     generating set): both the top and the quotient have exponential word
     growth; the kernel is a free group. For the identity class `D={1}` of
     the quotient, `b_D=|B_R(F_2)|=1+2(3^R-1)`, so `L_1` is exponential.
     If finite kernels are required, use finite quotients of the second
     factor with injectivity radius `>R`; the same `b_D` is exponential in
     the radius window.

4. **Why RB12's `L_i` fails even under a typical-fiber regime
   (COMPUTATIONAL).** In the alternating tower, the projection
   `W_4 -> W_3` is bijective on the ball for `R<=10` (both balls equal:
   13121 at R=8, 117961 at R=10), so by RB17 the RB12 quantity
   `L_4(B_R)` equals the maximum `W_3` ball class-fiber:
   `R=4:14, R=6:44, R=8:152, R=10:690` (exponential growth rate ~0.63).
   This persists even when classes hardly split (`Lambda_4` values:
   `R=4:1, R=6:2, R=8:7, R=10:35`, much smaller). At `W_5 -> W_4` the
   exact run gives max `t_D=2` through R=7 and `3` at R=8, with exact
   class counts 19,39,85,203,477,1171 at R=3..8 (matching the atlas d5
   counts 477 at R=7 and 1171 at R=8). Hence a subexponential bound for
   RB12's `L_i` is false at fixed adjacent
   levels in the atlas data, even though the typical fiber is small. The
   exact tower invariant must be `Lambda_i` in RB17.

5. **Tower product table on the computed fixed segment `W_4 -> W_3 -> W_2 -> W_1=A_5`**
   (COMPUTATIONAL):

   | R | f(W4) | f(W3) | f(W2) | f(W1) | prod L_b W4->W1 | prod Lambda W4->W1 |
   |---:|---:|---:|---:|---:|---:|---:|
   | 4 | 37 | 37 | 16 | 5 | 24,640 | 40 |
   | 6 | 187 | 174 | 55 | 5 | 3,971,968 | 736 |
   | 8 | 1107 | 913 | 155 | 5 | 471,032,800 | 16,170 |
   | 10 | 6665 | 4557 | 312 | 5 | 1.134e11 | 549,780 |

   Both products grow exponentially in `R`; `W_1=A_5` has 5 classes for
   all `R>=3`. The improved `Lambda` product is vastly smaller but still
   exponential because the bottom is fixed/saturated. Any subexponential
   claim must use moving levels, not a fixed segment.

**Audit.** (RB20.3) `F_2 x F_2 -> F_2`: `b_D` counts source ball elements
whose projection is conjugate to `1`, i.e. projects to `1`; with the
product generating set these are `(1,k)` with `l(k)<=R`, exactly the kernel
ball. Good. (RB20.4) relies on the computational equality of ball sizes for
`W_3,W_4` through R=10; the projection is surjective on balls by
compatibility, hence injective. The atlas exact invariant is taken as
separating (per atlas notes); if one treats it only as a lower bound, all
relations involving `f` remain valid for invariant classes as well.

---

## RB21 — Radius-growth: exact criterion, shell data, and obstructions — PROVED UNDER HYPOTHESES / COMPUTATIONAL

### Exact criterion

Apply RB16.3 to `H=W_m`, `Q=W_{m-1}`, `B=B_{2m}(W_m)`,
`B'=B_{2m+2}(W_m)`. Since `pi(B)=B_{2m}(W_{m-1})`,
\[
\boxed{\ \frac{f_{W_m}(2m+2)}{f_{W_m}(2m)}
\ \ge\ 1+\frac{q_m-1}{\Lambda_m(B_{2m}(W_m))},\qquad
q_m=\frac{f_{W_{m-1}}(2m+2)}{f_{W_{m-1}}(2m)}.\ }
\tag{RB21.1}
\]
In particular the radius-growth lemma `f_{W_m}(2m+2)>=p_m f_{W_m}(2m)`
with a uniform `p>1` follows if there is `p>1` such that
\[
q_m\ \ge\ 1+(p-1)\Lambda_m(B_{2m}(W_m))\quad\text{for all large }m.
\tag{RB21.2}
\]
Sufficiently, uniform quotient same-radius growth `q_m>=q>1` and uniform
`Lambda_m<=L` with `(q-1)/L>0` give `p=1+(q-1)/L`. A sparse subsequence
is subtler: if the target inequality holds only at levels `m_j` that grow
exponentially in `j` (even with `m_{j+1}<=C m_j`), monotonicity gives only
`f_{W_{m_j}}(2m_j)>=p^j`, which is `exp(O(log R_j))`, not exponential in
`R_j=2m_j`. It suffices instead that the target inequality holds at a
positive-density set of levels `m_j<=D j` (with `m_{j+1}<=C m_j`): then
`p^j >= p^{m_j/D} = exp((log p/(2D)) R_j)` and RB7 promotes to all-radii
exponential class growth. The clean RB8 hypothesis remains all large `m`.

### Computed target pairs (COMPUTATIONAL; exact atoms at 2m and 2m+2)

| m | model | R=2m -> 2m+2 | ball ratio | exact f | exact ratio | cycle types | cycle ratio | max fiber | E[1/F] at 2m,2m+2 |
|---:|---|---|---:|---|---:|---|---:|---|---|
| 2 | `W_2` | 4 -> 6 | 8.248 | 16 -> 55 | 3.4375 | 13 -> 39 | 3.000 | 36 -> 144 | .1074,.0447 |
| 3 | `W_3` | 6 -> 8 | 9.005 | 174 -> 913 | 5.2471 | 79 -> 384 | 4.8608 | 44 -> 152 | .1194,.0696 |
| 4 | `W_4` | 8 -> 10 | 8.990 | 1107 -> 6665 | 6.0208 | 535 -> 3049 | 5.6991 | 152 -> 610 | .0844,.0565 |

The cycle-type shell bound RB16.6 gives (using exact data) certified finite
lower bounds `1+Δτ/f(2m)`:
`m=2: 2.625`, `m=3: 2.753`, `m=4: 3.271`. If the splitting factor
`f/τ` were uniformly bounded by `C`, the cycle-type ratio `τ(2m+2)/τ(2m)`
would give `f`-growth `>= τ_ratio/C`; the measured `f/τ` is
`1.23,1.41` (W2 R4,6), `2.20,2.38` (W3 R6,8), `2.07,2.19` (W4 R8,10).
No uniform bound on `f/τ` is proved.

### Lifting/RB16 diagnostic at target radii (COMPUTATIONAL)

| m | quotient q | L_b (RB12/RB11) | Lambda_t (RB17) | actual f ratio | naive q/L_b | RB16 lower with Lambda_t | RB16 lower with L_b |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | `W1`: 5->5 (ratio 1) | 44 | 5 | 3.4375 | 0.023 | 1.000 | 1.000 |
| 3 | `W2`: 55->155 (2.818) | 208 | 16 | 5.2471 | 0.014 | 1.1136 | 1.0087 |
| 4 | `W3`: 913->4557 (4.991) | 152 | 7 | 6.0208 | 0.033 | 1.5702 | 1.0263 |

**Observations.**
- At `m=2`, the quotient `W_1=A_5` has all 5 conjugacy classes met by
  `B_3` (`f_{W_1}(R)=5` for `R>=3`), so `q_2=1`. The actual growth
  `16->55` is entirely class splitting over old quotient classes: the
  shell `R=4->6` has 0 new quotient classes and 39 new top classes, all 39
  over old quotient classes.
- At `m=3`, shell `R=6->8`: quotient new classes 100, new top classes 739,
  of which 384 over new quotient classes and 355 over old (class splitting).
- At `m=4`, shell `R=8->10`: quotient new 3644, new top 5558, of which
  4350 over new quotient classes and 1208 over old; projection `W_4->W_3`
  is bijective on the ball, so these 1208 are class splitting, not new
  kernel elements.
- The naive multiplicative RB11/RB12 comparison `q/L_b` is `<1` at every
  target (so it proves nothing), whereas the additive shell bound
  RB16.3 with the optimal `Lambda` gives `1.11` and `1.57` for `m=3,4`;
  even using `L_b` it gives `1.0087` and `1.0263`. Thus the additive shell
  form is essential.
- **Base-saturation obstruction.** Even if `q_m>1` and `Lambda_m` were
  bounded at all large levels, RB16.1 applied at `m=2` loses because
  `W_1` saturates. More generally, proving the target pair at level `m`
  by descending quotients requires growth of `W_{m-1}` at radius `2m`
  (excess `+2`), then `W_{m-2}` at the same radius (excess `+4`), etc.;
  eventually the finite small level is saturated and the chain dies.
  Hence RB16 plus quotient transfer cannot by itself prove B-G1 for all
  `m`; one needs either a direct top-level construction of new classes at
  radius `2m` or a separate uniform two-parameter growth theorem for all
  excesses.
- **Kernel-layer observation.** In the alternating model the ball is free
  through radius 8 (first deficit at R=9, girth 9), so there are no
  nonzero kernel elements of word length `<=8`. At `m=4` the projection
  `W_4->W_3` remains injective on the ball through R=10 (ball sizes equal);
  target growth there is class splitting, not new kernel elements. At
  `m=2` the kernel of `W_2 -> W_1` already meets the ball (class splitting
  and lifts over old quotient classes), so no uniform "multiply by short
  new kernel elements" mechanism is consistent with the data.

### Counterexamples to unconditional formulations

- **Saturation/cyclic:** For `C_N` generated by 1,
  `f(R)=min(2R+1,N)`, so `f(R+2)/f(R)->1` before saturation and equals 1
  after; no uniform `p>1`. In the alternating tower, `W_1=A_5` saturates
  at R=3. Any radius-growth statement must be along moving levels/radii
  with non-saturation.
- **General exponential word growth:** If a finitely generated group/tower
  with exponential word growth has subexponential conjugacy growth (as for
  Ivanov-Osin-type groups), then any diagonal radius-growth lower bound
  `f_{W_m}(2m+2)>=p f_{W_m}(2m)` with uniform `p>1` would imply exponential
  class growth by RB8, contradiction. For finite-state automaton groups
  such a counterexample is unknown precisely because T is open; hence
  B-G1 cannot be proved from exponential word growth alone in the general
  category.
- **No universal kernel-layer injection:** Even when kernel elements
  exist, the count of new `H`-classes depends on class splitting `t_D` and
  on the quotient increment; RB16.3 shows the exact dependence and RB17.2
  shows the kernel-size bound `|K|` is useless relative to `b_D`.

---

## RB22 — Stage-1 / F8 finite-window obstruction and conditional closure packages — PROVED / GOAL

### Finite-window insufficiency

- **F8 gives only an R=8 constant.** RC1 already proves fixed-radius
  `E_cl(B_8)>=17` yields no positive rate. For the quantities here, at
  fixed `R<=8` the alternating tower has finite exact counts (1107 at W4
  R=8, 1171 at W5 R=8) and finite `L_i`; these constants do not bound
  `L_i` or `E[1/F]` at larger radii.
- **Fixed-radius ball/relation data cannot determine long relations.**
  For every `R0`, residual finiteness of `F_2` gives a finite 2-generated
  quotient with girth `>2R0` (audit off-by-one; avoid length `<=2R0`):
  choose a finite-index normal subgroup avoiding all nontrivial words of
  length `<=2R0` (residual finiteness,
  finite intersection). Then its radius-`R0` ball is exactly the free ball
  `1+2(3^{R0}-1)`. Any two such quotients have identical ball-size data
  through `R0` but can have different relations at larger lengths and
  different future class/lifting behavior. Thus no finite-window stage-1
  inequality at radii `<=R0` can imply a uniform-in-`R` bound on `L_i` or
  on the inverse-expectation rate. (This is the same logical gap as RC1,
  now for the lifting/inverse-expectation quantities.)

### Conditional closure packages (PROVED UNDER HYPOTHESES)

- **Package P1 (radius-growth via shell increment).** Suppose for all
  `m>=m0` there is `p>1` with
  `f_{W_{m-1}}(2m+2) >= 1+(p-1)\Lambda_m(B_{2m}(W_m))` times
  `f_{W_{m-1}}(2m)` (equivalently `q_m` large enough in (RB21.2)).
  Then RB21.1 gives `f_{W_m}(2m+2)>=p f_{W_m}(2m)`, and RB8/RB3 gives
  exponential conjugacy growth of the dense group. This is the exact
  hypothesis needed for the quotient-transfer route; it is not verified
  uniformly (and fails at `m=2` due to saturation).
- **Package P2 (tower rate-preservation / SD).** Under T for the top
  (`f_{G_0}(R_j)>=e^{cR_j}` along geometric radii) and subexponential
  product of the **improved** multiplicities `prod_i Lambda_i <= e^{o(R_j)}`
  at moving levels with finite `Lambda_i` (no kernel-size bound needed,
  since `Lambda_i` is finite for finite balls), RB17.1 gives SD(`c/2`)
  and hence T. Conversely SD gives T by RC2. Proving
  `prod Lambda_i <=e^{o(R)}` is rate preservation; it is not implied by
  exponential word growth alone (RB20.3) and cannot be replaced by RB12's
  `L_i` (RB20.4).
- **Package P3 (inverse expectation / density).** A density
  `e^{-delta R}` of `B_R` in fibers `<=poly(R)` with `delta<beta` implies
  exponential classes via RB19.2/RB9. The RB13 lower bound with positive
  `c` is equivalent to exponential classes; it is not a weaker intermediate
  target. No derivation from exponential word growth alone exists
  (Ivanov-Osin obstruction in general groups); in the automaton case it is
  the open target T.

---

## Status mapping to Route B gaps

| Route B gap | New rigorous content | Computed confirmation | Still open / exact obstruction |
|---|---|---|---|
| Radius-growth `f_{W_m}(2m+2)>=p f_{W_m}(2m)` | RB16 shell/class-increment inequality; RB21 exact criterion (RB21.2); cycle-type shell RB16.6; positive-density subsequence version via RB8/RB7 | Exact target ratios 3.44,5.25,6.02 at m=2,3,4; RB16 lower bounds 1.11,1.57 (m=3,4) | No uniform proof; quotient saturated at W1; all-excess descent hits saturation; exponential-word-growth-only impossible in general; sparse superlognormal level subsequences do not suffice; kernel-layer injection not universal |
| Tower product `L_i` subexponential | RB17 improved sandwich with `Lambda_i=max t_D`; RB20 exact lower obstruction and counterexamples | `L_b` exponential at fixed adjacent levels (44->690); `Lambda` much smaller and drops at deeper levels (W5->W4 max 3 vs W4->W3 max 7 at R=8) | Original RB12 `L_i` false even under typical-fiber regime; `Lambda` control at moving levels encodes SD/T rate preservation, not implied by exp word growth |
| Inverse expectation / density | RB19 exact equivalence of RB13 lower with T, density strictly stronger, counterexamples; RB18 residual-loss tower bound | Exact E[1/F] at target radii; mass **<=4R** 45-70% at target radii | No positive lower bound from exp word growth alone; density poly-fiber requires short-conjugate/centralizer control (B-G3/G4) |
| Stage-1 / F8 window | RB22 finite-window girth/invisibility obstruction; conditional packages P1-P3 | Fixed R=8 data cannot bound moving radii | F8/R=8 finite window gives constants only (RC1) |

**Audit conclusion.** All PROVED statements (RB16, RB17, RB18, RB19
identities/bounds, RB20.1-2, RB21 criterion, RB22 finite-window girth
argument) are finite algebra/counting. All numerical tower values are
exact computations of the atlas recursive split-resolved invariant and
match every previously published atlas row at common radii; the step
"invariant count = W_D class count" uses the atlas completeness/separating
statement for this invariant. If completeness were not assumed, the
lemmas remain true for actual classes with `Lambda` defined on actual
classes, while the computed invariant counts are lower bounds and the
numerical `Lambda` values are diagnostics on invariant fibers. No
heuristic is promoted to a proof of B-G1..B-G4 or T.
