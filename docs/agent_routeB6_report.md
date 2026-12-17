# Route B6 report: free-conjugacy shell theorem, actual-tower failures, and worst-case moving-`M` bounds

Date: 2026-12-17. Scope: Route B after Route B5. No shared docs were edited.
New files only:

- `scripts/routeB6_shell_conjugacy.py` and `output/routeB6_shell_conjugacy.json`
- `scripts/routeB6_global_bounds.py` and `output/routeB6_global_bounds.json`
- `scripts/routeB6_audit.py` and `output/routeB6_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant counts retain the B4/B5
caveat: they are exact for the recursive wreath invariant and are lower
bounds / diagnostics if completeness for the stated finite wreath group is
not assumed. Balls, point projections, and GAP conjugacy checks are exact.

## Executive summary

1. **Under exact free-conjugacy ball control, the RB26.2 direct shell bound
   follows unconditionally from cyclic reduction (RB34, PROVED/CONDITIONAL).**
   For `F_2` and for `C2*C2*C2`, the number of conjugacy classes meeting the
   radius-`R` ball is `Theta(3^R/R)` respectively `Theta(2^R/R)`. New
   cyclically reduced classes of lengths `R+1,R+2` alone contribute
   `Omega(lambda^R/R)`. Therefore the free shell class ratio is bounded below
   by a uniform `p>1`, i.e. `Delta f >= (p-1)f(R)` for large `R`. Exact data:
   `F_2` ratios `R=4->6:4.61, 6->8:5.90`; `C2*C2*C2` ratios `6->8:2.54,
   8->10:2.87, 10->12:3.11`. For a quotient `H`, the same shell bound holds
   whenever the ball conjugacy partition equals the free/free-product one
   (hypothesis FC). This supplies a clean positive solution of RB26.2 in the
   FC regime, in sharp contrast with the odometer (`A_split=0`, ratio ->1).

2. **The actual alternating tower quotients fail FC at radius 1, not just at
   large radius (RB35, PROVED/COMPUTATIONAL).** In `W_3` and `W_4`, the four
   radius-1 generators partition into `{X,Xi}`, `{Y}`, `{Yi}`, giving 3
   generator classes (4 total including identity) versus 5 in `F_2`.
   In `W_3`, GAP verifies actual conjugacy `X~X^{-1}`; for `W_4` the merge is
   in the recursive invariant. At `R=8`, where the ball is exactly free
   (`13,121` elements), the recursive invariant merges `7,020/13,121=53.5%`
   of the `W_3` ball across 228 invariant classes containing 702 free classes,
   and `4,770/13,121=36.4%` of the `W_4` ball across 170 invariant classes
   containing 450 free classes. Thus failure of free-conjugacy reflection is
   not a measure-zero boundary effect. The fixed-suffix/local-shell route must
   control this merging directly; the free-group shell theorem cannot be
   transferred by girth/ball injectivity.

3. **Composite point fibers remain the right density transfer object, but do
   not supply bottom density by themselves (RB35/RB36).** In the alternating
   tower at `R=10`, composite point fibers are `W_4->W_3:1`, `W_4->W_2:32`,
   `W_4->W_1:2,053`; fixed-degree `d=5` gives `1,5,1,484`. Deep projections
   are injective on the computed balls (so RB23 transfers density with
   `N=1`), but after iterating to a moving bottom the killed factor is the
   composite `N_{0,s}^{glob}` (2,053 / 1,484 here), not the per-step product.
   The bottom `W_1=A5` is saturated and free-conjugacy fails at moving levels;
   no asymptotic subexponential bound on `N_{0,s}^{glob}` is proved.

4. **Worst-case moving `M` has a new exact class-fiber bound, and typical
   free-conjugacy control is provably insufficient to bound it (RB36,
   PROVED/COMPUTATIONAL).** With `F_Q^{max}(B_s)` the maximum quotient ball
   conjugacy-class fiber,
   \[
   \boxed{\ M_{0,s}\le \max_D b_D(B)\le
           N_{0,s}^{glob}\,F_Q^{max}(B_s).\ }
   \tag{RB36.1}
   \]
   At `R=10`, exact checks include alternating `W_4->W_3`:
   `M=35 <= b_max=690 = 1*690`, equality at injective projection;
   `W_4->W_1`: `M=2,270 <= b_max=39,416 <= 2053*20=41,060`;
   fixed `d=5` `W_4->W_1`:
   `M=701 <=28,276 <=1484*20=29,680`.
   However, even in `F_2` and `C2*C2*C2` the **maximum** fiber is exponential
   (`exp((log 3/2)R+O(log R))` / `exp((log 2/2)R+O(log R))` from conjugates
   `u X u^{-1}`), so RB27/RB31 typical `O(R^3)` control does not bound
   `F_Q^{max}`. Thus
   (RB36.1) plus FC gives no worst-case `M` bound unless a strictly stronger
   **uniform** subexponential max-fiber hypothesis is assumed.

5. **Conditional closure packages are now cleaner but still not closed.**
   - **P3'' density (PROVED UNDER HYPOTHESES):** bottom density
     `D_{G_s}(P(R))>=e^{-delta R}` plus composite
     `N_{0,s}^{glob}<=e^{o(R)}` transfers density to the top (RB29).
   - **Worst-case M (PROVED UNDER HYPOTHESES):** uniform
     `F_Q^{max}(B_s)<=e^{o(R)}` plus `N_{0,s}^{glob}<=e^{o(R)}` gives
     `M_{0,s}<=e^{o(R)}` by (RB36.1), hence RB24 rate preservation.
   - **Uniform M remains GOAL:** neither finite-state degree, nor ball
     injectivity, nor typical free-conjugacy density implies the uniform
     max-fiber hypothesis. Exact moving `M` continues to grow
     (`5,62,355` alternating and `5,27,125` fixed at target radii
     `m=2,3,4`; `2270/701` at `W_4,R=10`).

No claim below proves B-G1..B-G4, T, or F8. The new rigorous content is the
free-conjugacy/free-product shell theorem RB34, the exact failure diagnostics
RB35, and the worst-case class-fiber bound plus uniform-hypothesis obstruction
RB36.

---

## RB34 — Direct shell-split theorem under free-conjugacy control — PROVED / CONDITIONAL

Let `c_R(G)` denote the number of conjugacy classes met by the symmetric word
ball of radius `R` with respect to the standard generating set (rank-2 free
group with four letters, or `C2*C2*C2` with three involution letters).

### Free rank-2 count

Reduced words of length `m>=1` in `F_2` number `4*3^{m-1}`. Every element of
length `<=R` has unique reduced form `u c u^{-1}` with cyclic reduction `c`
of length `m>=1`, prefix length `t>=0`, and `m+2t<=R` (identity separately).
Cyclically reduced words are reduced.

**Upper bound.** Let `N_m` be the number of cyclic-rotation classes of
cyclically reduced words of length `m`. Every such class has a unique
primitive root of length `d|m`; primitive words have exactly `d` rotations,
so
\[
N_m\le \sum_{d\mid m}\frac{4\cdot3^{d-1}}{d}+O(1)
\le C\,\frac{3^m}{m}
\tag{RB34.1}
\]
for `m>=2` (divisors `d<=m/2` contribute `O(3^{m/2})`). A conjugacy class
meeting `B_R(F_2)` is determined by its cyclic core class and a prefix `u`
with `|u|=t<= (R-m)/2`. Hence, using at most `4*3^{t-1}` prefixes of length
`t` (and `1` for `t=0`),
\[
c_R(F_2)\le 1+\sum_{t=0}^{\lfloor(R-1)/2\rfloor}U_t
       \sum_{m\le R-2t} N_m
 \le C'\,\frac{3^R}{R}
\tag{RB34.2}
\]
for all large `R`. The tail `t>R/4` has `t+m<3R/4` and is
`poly(R)3^{3R/4}=o(3^R/R)`; for `t<=R/4` the sum over `m` is
`O(3^{R-2t}/(R-2t))`, giving `O(3^R/R)\sum_t 3^{-t}`.

**New classes lower bound.** A cyclically reduced word of length `m>=2` is
obtained by choosing the first letter (`4`), any reduced continuation for
positions `2..m-1` (`3` choices each), and a final letter not equal to the
inverse of its predecessor nor of the first letter (at least `2` of the `4`
letters). Hence at least `8*3^{m-2}` cyclically reduced words of length `m`
exist. Each conjugacy class of cyclic length `m` contains at most `m`
rotations, and its minimal conjugacy length is `m`, so for `m=R+1,R+2` these
give distinct classes disjoint from those meeting `B_R(F_2)`:
\[
\Delta c_R(F_2):=c_{R+2}(F_2)-c_R(F_2)
 \ge \frac{8\,3^{R-1}}{R+1}+\frac{8\,3^R}{R+2}
 = \Omega\!\left(\frac{3^R}{R}\right).
\tag{RB34.3}
\]
Combining (RB34.2) and (RB34.3):
\[
\boxed{\ \frac{c_{R+2}(F_2)}{c_R(F_2)}
 \ \ge\ 1+c_0\quad\text{for a universal }c_0>0\ \text{and all large }R,\ }
\tag{RB34.4}
\]
equivalently `Delta c_R >= (p-1)c_R` with `p=1+c_0>1`.

### `C2*C2*C2` count

Reduced words are words with no equal adjacent letters; shells have
`3*2^{m-1}` words. Cyclic reduction deletes equal first/last letters, and
cyclically reduced conjugacy classes are cyclic rotations. The same
primitive-root counting gives `N_m^{C2}<=C 2^m/m` and
`c_R(C2*C2*C2)<=C'2^R/R`. At least `3*2^{m-2}` cyclically reduced words
exist (choose first letter `3`, internal `2` choices, final at least `1`
choice distinct from predecessor and first), so `Delta c_R=Omega(2^R/R)`.
Therefore the ratio is also uniformly `>1`: `c_{R+2}/c_R>=1+c_1`.

### Transfer to quotients and RB26.2

Let `pi:F_r->H` be a quotient. Say the **exact free-conjugacy ball
hypothesis FC(R+2)** holds if:

1. the reduced word map is injective on `B_{R+2}(F_r)` (or on the relevant
   distinct words), and
2. two elements of `B_{R+2}(H)` are `H`-conjugate iff their reduced lifts are
   free/free-product conjugate, with the quotient conjugacy class exactly the
   image of the free conjugacy class intersected with the ball.

Under FC(R+2), `f_H(R)=c_R` and `f_H(R+2)=c_{R+2}`. Since
`Delta f = A_new + A_split`, (RB34.4) proves **directly**
\[
\boxed{\ A_{\rm new}+A_{\rm split}\ \ge\ c_0 f_H(R)\ }
\tag{RB34.5}
\]
along all large `R` satisfying FC(R+2). This is a positive all-radii
(hence positive-density) solution of RB26.2 under a structural hypothesis.
It is **unconditional** in `F_2` and `C2*C2*C2` (using free/free-product
normal forms, not a quotient reflection assumption). In particular the
Bellaterra group, a finite-state automaton group isomorphic to
`C2*C2*C2`, satisfies (RB34.5) unconditionally on its own word-ball
conjugacy partition.

### Exact shell data — COMPUTATIONAL

| model | R0->R1 | old classes | new classes | Delta | ratio |
|---|---:|---:|---:|---:|---:|
| `F_2` | 4->6 | 51 | 235 | 184 | 4.61 |
| `F_2` | 6->8 | 235 | 1,387 | 1,152 | 5.90 |
| `C2*C2*C2` | 6->8 | 35 | 89 | 54 | 2.54 |
| `C2*C2*C2` | 8->10 | 89 | 255 | 166 | 2.87 |
| `C2*C2*C2` | 10->12 | 255 | 793 | 538 | 3.11 |

By contrast the binary odometer has `A_split=0`, `Delta f=4`,
`f(R)=2R+1`, ratio `(2R+5)/(2R+1)->1` (RB30). Thus the polynomial-growth
tower is excluded exactly by the exponential `c_R` asymptotic used in
(RB34.3).

**Audit.** The upper bound (RB34.2) must divide cyclic words by the number of
rotations; primitive-root decomposition handles periodic words, and the
shorter-divisor tail is negligible. The lower bound (RB34.3) uses only
cyclically reduced words of lengths `R+1,R+2`, whose minimal conjugacy length
is their own length. The FC hypothesis is strictly stronger than ball
injectivity; RB35 shows the actual tower does not satisfy it.

---

## RB35 — Actual tower quotients: early and massive free-conjugacy failure; point-fiber status — PROVED / COMPUTATIONAL

### Failure at radius 1 and merged mass at radius 8

The radius-8 balls of `W_3` and `W_4` are free rank-2 balls (`13,121`
elements), so distinct reduced words of length `<=8` have not collided.
Nevertheless, using the exact recursive wreath invariant at radius 8
(`output/routeB6_shell_conjugacy.json`):

| tower | first diverging R | radius-1 generator classes | merged invariant classes | free classes inside them | ball mass merged | fraction |
|---|---:|---|---:|---:|---:|---:|
| `W_3` | 1 | `{X,Xi},{Y},{Yi}` | 228 | 702 | 7,020 / 13,121 | 53.50% |
| `W_4` | 1 | `{X,Xi},{Y},{Yi}` | 170 | 450 | 4,770 / 13,121 | 36.35% |

At radius 1, `F_2` has 5 conjugacy classes (identity and four generators),
whereas `W_3` and `W_4` have 4 invariant classes, with the three generator
classes shown above. For `W_3`, a bounded exact GAP query confirms
`IsConjugate(G_{W_3},X,X^{-1})=\texttt{true}`; this is actual conjugacy in
the finite permutation group, not only an invariant coincidence. The `W_4`
and mass statistics are computed on recursive invariant fibers; under the
standard identification of the recursive invariant with `W_m` classes they
are exact conjugacy statistics, and otherwise are lower-bound invariant
diagnostics.

Consequences:

- Exact free-conjugacy reflection (FC of RB34) fails at radius 1 and at
  every larger radius in the computed alternating levels, independently of
  whether the ball itself is injective.
- The loss is not a negligible exceptional set: at radius 8, a majority of
  the `W_3` ball and over a third of the `W_4` ball lie in invariant classes
  mixing multiple free conjugacy classes.
- Therefore RB34's shell theorem cannot be transferred to `W_3`/`W_4` by
  ball injectivity or girth alone. An actual-tower shell proof must bound the
  class-merging mechanism (or use the class-folded local wreath invariant).
  The positive free-product Bellaterra example and the negative winding
  tower behavior coexist; finite-state does not decide between them.

### Composite point-fiber diagnostics for actual towers — COMPUTATIONAL

From B5/B6 at `R=10`, composite projections of `W_4`:

| model | `W_4->W_3` | `W_4->W_2` | `W_4->W_1` |
|---|---:|---:|---:|
| alternating `N_glob` | 1 | 32 | 2,053 |
| fixed `d=5` `N_glob` | 1 | 5 | 1,484 |

At moving target ends `R=2D+2`, the immediate deepest point fibers are:
alternating `D=2:R=6:27 -> D=3:R=8:11 -> D=4:R=10:1`;
fixed `d=5`: `27 -> 2 -> 1`. The deepest projection is injective through the
computed radii, but the composite fiber back to the saturated `W_1=A_5`
remains exponential-scale in the window (`2,053` alternating, `1,484`
fixed). RB23 transfers density from `W_3` to `W_4` with factor `N=1`; it does
not prove the required density at the moving quotient `W_3`, which already
fails FC at radius 1 and whose exact `mass<=4R` at R=10 is only `0.481`
alternating (`0.243` fixed). Thus the point-fiber route still needs an
independent bottom-density or moving-bottom estimate; no subexponential
bound on composite `N_{0,s}^{glob}` is proved.

**Audit.** The `W_3` conjugacy fact uses one bounded GAP `IsConjugate` query
(no representative search). The merged-mass fractions are exact ball counts
with recursive invariant ids; the free canonical map is exact cyclic
reduction. If the recursive invariant is only a class function, the mass
fraction is still the mass in coarser invariant fibers, and the exact
`X~X^{-1}` check independently establishes FC failure in `W_3`.

---

## RB36 — Structural movement-`M` bounds and the uniform-max obstruction — PROVED / COMPUTATIONAL / CONDITIONAL / GOAL

RB29 proved `M_{D,j}<=max_D b_D`. Refining `b_D` by a point-fiber bound gives
the **class-fiber bound**:
\[
\begin{aligned}
b_D(B)
 &=\sum_{q\in D\cap B_j}|B\cap \pi^{-1}(q)|\\
 &\le N_{D,j}^{glob}\,|D\cap B_j|
 = N_{D,j}^{glob}\,F_{W_j}(D,B_j),
\end{aligned}
\]
where `F_{W_j}(D,B_j)=|D\cap B_j|` is the ball fiber of quotient class `D`.
Taking maxima,
\[
\boxed{\ M_{D,j}\le \max_D b_D(B)\le
 N_{D,j}^{glob}\,F_{W_j}^{max}(B_j).\ }
\tag{RB36.1}
\]
This is **PROVED** finite counting. When `N=1` (injective projection),
`b_D` is exactly the quotient ball class fiber, so the second inequality is
an equality at the maximizing class.

### Exact checks — COMPUTATIONAL

At `R=10` (`output/routeB6_global_bounds.json`; all checks pass):

| model | projection | `M` | exact max class mass `b_max` | `N_glob` | quotient `F^max` | `N*F^max` |
|---|---|---:|---:|---:|---:|---:|
| alternating | `W_4->W_3` | 35 | 690 | 1 | 690 | 690 |
| alternating | `W_4->W_2` | 298 | 6,000 | 32 | 4,172 | 133,504 |
| alternating | `W_4->W_1` | 2,270 | 39,416 | 2,053 | 20 | 41,060 |
| fixed `d=5` | `W_4->W_3` | 16 | 2,906 | 1 | 2,906 | 2,906 |
| fixed `d=5` | `W_4->W_2` | 64 | 5,088 | 5 | 4,946 | 24,730 |
| fixed `d=5` | `W_4->W_1` | 701 | 28,276 | 1,484 | 20 | 29,680 |

The `W_4->W_3` rows are tight (injective projection). The bound is loose
when the maximizing quotient class fiber and the maximizing point fiber occur
at different elements. Moving global `M` to `W_1` at target radii:

| model | m=2 (R4) | m=3 (R6) | m=4 (R8) | W_4,R10 |
|---|---:|---:|---:|---:|
| alternating `M` | 5 | 62 | 355 | 2,270 |
| fixed `d=5` `M` | 5 | 27 | 125 | 701 |

All grow exponentially in the computed window, consistent with RB25.

### Why typical FC does not bound worst-case `M` — PROVED obstruction

The `O(R^3)` control in RB27/RB31 is a **typical-mass** bound, not a
maximum bound. In `F_2`, every conjugate `u X u^{-1}` with reduced `u` of
length `t=floor((R-1)/2)` and no boundary cancellation lies in `B_R` in the
class of `X`; there are `Theta(3^{t})=Theta(3^{R/2})` such words. Likewise
`C2*C2*C2` has `Theta(2^{R/2})` conjugates of a generator. Thus
\[
F_{F_2}^{max}(B_R)=\exp\!\left(\frac{\log 3}{2}R+O(\log R)\right),\qquad
F_{C2*C2*C2}^{max}(B_R)=\exp\!\left(\frac{\log 2}{2}R+O(\log R)\right).
\tag{RB36.2}
\]
The `O(log R)` accounts for quotienting conjugators by the cyclic centralizer
of the generator (at most `O(R)` variants in the ball), and still leaves
exponential growth.
Computed values reflect this: free `F_2` max fiber `162` at R=10,
`C2*C2*C2` max fiber `64` at R=12, versus typical bounds `O(R^3)`. Hence the
free-conjugacy hypothesis FC alone cannot supply `F_Q^{max}=e^{o(R)}` in
(RB36.1), and it does **not** imply subexponential worst-case `M`.

### Conditional packages

1. **Typical density route (PROVED UNDER HYPOTHESES; RB29 P3'').** If at
   bottom level `G_s` one has `D_{G_s}(P(R))>=e^{-delta R}` with `P=poly(R)`
   and composite `N_{0,s}^{glob}<=e^{o(R)}`, then the top has density in
   fibers `<=P*N_{0,s}^{glob}` at least `e^{-(delta+o(1))R}`. FC/free-product
   typical control can supply the bottom density, and Bellaterra supplies it
   unconditionally for itself; it does not by itself supply composite
   `N_{0,s}^{glob}` for the actual tower.
2. **Worst-case moving `M` (PROVED UNDER HYPOTHESES).** If additionally
   \[
   F_{G_s}^{max}(B_R)\le e^{o(R)}
   \quad\text{and}\quad
   N_{0,s}^{glob}(B_R)\le e^{o(R)},
   \tag{RB36.3}
   \]
   then (RB36.1) gives `M_{0,s}<=e^{o(R)}`, and RB24 P2_global yields rate
   preservation from top to bottom (and SD/T under top exponential growth).
   Hypothesis (RB36.3) is strictly stronger than FC/typical density: (RB36.2)
   shows neither free groups nor free products satisfy the first bound.
3. **Uniform `M` remains GOAL.** Finite-state structure does not imply
   (RB36.3): the fixed-degree tower has `M` growing exponentially; the
   odometer has `M=1` but polynomial class growth; and free products have
   exponential max class fibers while satisfying typical FC. No current
   structural hypothesis supplies the uniform max-fiber estimate.

## Status mapping and remaining GOALS

| Route B gap | B6 rigorous progress | B6 computations / obstructions | Remaining GOAL |
|---|---|---|---|
| B-G1 direct `A_new+A_split` shell growth | RB34 free/free-product shell theorem; under exact FC yields `A_new+A_split>=c_0 f(R)` | Free `F_2` ratios 4.61/5.90; `C2*C2*C2` 2.54/2.87/3.11; odometer ratio->1 with `A_split=0` | Prove shell bound for actual `W_m` despite FC failure; W3/W4 merge 53.5%/36.4% of radius-8 ball across free classes |
| B-G2 composite `N_glob` / free-conjugacy density | Composite `N_glob` computed; RB31 free-product typical density; exact FC fails at R1 in `W3/W4` | Composite fibers at R10: 1/32/2053 alternating, 1/5/1484 fixed; deepest immediate fibers shrink in window | Asymptotic subexp bound on moving composite `N_glob`, or direct density at a moving bottom; fixed-window blockage remains |
| B-G4 moving worst-case `M` | RB36.1 `M<=N_glob*F_Q^max`; tight at injective projections; conditional package under (RB36.3) | Exact M and bounds at R10; moving `M` target sequence 5,62,355 / 5,27,125; free max fibers exponential | Uniform subexp `F_Q^max` (or another worst-case bound); not implied by FC, finite-state, or typical density |

**Audit conclusion.** RB34's counting and shell inequalities are finite
combinatorics/normal-form proofs; the quotient transfer is explicitly
conditional on FC. RB35 conjugacy failure in `W_3` is independently verified
by GAP, while `W_4` and merged-mass figures are exact on recursive invariant
fibers and inherit the prior completeness caveat. RB36.1 and (RB36.2) are
proved counting. All six consolidated B6 audit checks pass, including all
RB36 bound checks and the B5 shell identities (`output/routeB6_audit.json`).
None of these results closes B-G1..B-G4, T, or F8.
