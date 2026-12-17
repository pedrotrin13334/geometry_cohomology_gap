# Route B7 report: shell mechanisms, ball-ratio composite fibers, and obstructions to uniform max-fiber control

Date: 2026-12-17. Scope: Route B after Route B6. No shared docs were edited.
New files only:

- `scripts/routeB7_shell_mechanisms.py` and `output/routeB7_shell_mechanisms.json`
- `scripts/routeB7_bounds.py` and `output/routeB7_bounds.json`
- `scripts/routeB7_audit.py` and `output/routeB7_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant counts retain the B4-B6
caveat: exact for the recursive wreath invariant, lower bounds / diagnostics
if completeness for the finite wreath group is not assumed. Permutation ball
sizes, point projections, and shell mechanism classifications use exact
permutation elements.

## Executive summary

1. **The new shell classes have three exact mechanisms, and the dominant
   mechanism changes with level (RB37, PROVED bookkeeping / COMPUTATIONAL).**
   Each new top class over an old quotient class (`A_split`) is either
   - **M1:** it has a member over a quotient point already present in the old
     ball (a genuine new lift, possible only when the point fiber is `>1`);
   - **M2:** all its quotient points are new in the shell, but their quotient
     conjugacy class is old (quotient-class enlargement).
   New quotient classes are **M3=A_new**. Exact target data:
   - `m=2`: `Delta=39`, `(M1,M2,M3)=(39,0,0)` — all kernel/lift splitting;
   - `m=3`: `Delta=739`, `(129,226,384)` — mixed;
   - `m=4`: `Delta=5,558`, `(0,1,208,4,350)` — projection is injective, so no
     M1; all `A_split=1,208` is quotient-class enlargement in `W_3`.
   Thus an actual-tower shell proof cannot everywhere count new lifts over old
   points: at high computed levels the entire `A_split` comes from new
   quotient points conjugate to old quotient classes. At `m=4`, `52,502` of
   `104,840` new quotient points lie in old `W_3` classes, while only `1,208`
   new top classes survive the projection—an exact measure of merging.

2. **Composite point fibers satisfy a two-sided ball-size sandwich
   (RB38, PROVED).** For any surjection `pi:H->Q` and radius ball `B_R` with
   image `B_R(Q)`,
   \[
   \boxed{\ \left\lceil\frac{|B_R(H)|}{|B_R(Q)|}\right\rceil
   \le N_{H\to Q}^{glob}(R)
   \le |B_R(H)|-|B_R(Q)|+1.\ }
   \tag{RB38.1}
   \]
   The lower bound is the average point fiber; the upper is the elementary
   RB23.8 refinement. At `R=10`, back to the saturated `W_1=A_5` ball (`60`
   elements), alternating `W_4->W_1` has lower `ceil(117961/60)=1,967` and
   actual `2,053` (only 4.4% above); fixed-degree `d=5` has lower `1,413`
   and actual `1,484` (5.0% above). Intermediate projections are much
   smaller: alternating `W_4->W_2` lower `2`, actual `32`, upper `35,821`;
   `W_4->W_3` lower=actual=upper `1`. Consequently, if the moving bottom
   quotient has smaller exponential word-growth rate than the top, the
   composite point fiber is automatically exponential. **Asymptotic
   subexponential `N_{D,j}^{glob}` forces preservation of word-growth rate**
   from top to bottom, not only class-growth rate.

3. **A centralizer-orbit bound obstructs uniform subexponential max class
   fibers (RB39, PROVED).** For any group `H`, symmetric word balls, and
   `x in B_{R0}(H)`,
   \[
   \boxed{\ |[x]_H\cap B_{R0+2t}(H)|
   \ \ge\
   \frac{|B_t(H)|}{|C_H(x)\cap B_{2t}(H)|}.\ }
   \tag{RB39.1}
   \]
   Proof: `u |-> u x u^{-1}` maps `B_t` into the conjugacy class in
   `B_{R0+2t}`; if `u x u^{-1}=v x v^{-1}`, then `v^{-1}u in C_H(x)`, so
   every image has at most `|C_H(x)cap B_{2t}|` preimages. For a generator of
   `F_2` (infinite-order cyclic centralizer) or `C2*C2*C2` (centralizer of
   order 2), this recovers the exponential max-fiber lower bounds of RB36.2:
   max conjugacy fibers grow exponentially even though RB27/RB31 typical
   fibers are `O(R^3)`. Thus no free/free-product/typical-FC hypothesis can
   yield the uniform subexponential `F_Q^{max}` required by RB36.3. In the
   abelian odometer the hypothesis fails in the opposite direction
   (`C_H(x)=H`), giving max fiber 1. Finite-state structure alone does not
   choose between these cases.

4. **Moving `M` now has both lower and upper structural anchors, but no
   finite-state upper theorem (RB40, PROVED/COMPUTATIONAL/GOAL).** In addition
   to RB36.1,
   \[
   M_{D,j}\ge \frac{f_D(B_R)}{f_j(B_R)}
   \ge \frac{|B_R(W_D)|}{F_D^{max}(B_R)\,f_j(B_R)}
   \tag{RB40.1}
   \]
   (average class lift; the second uses `f_D>=|B_D|/F_D^{max}`). Exact moving
   `M` to `W_1` remains `5,62,355` alternating and `5,27,125` fixed at target
   `m=2,3,4` (`2,270` and `701` at `R=10`). The odometer gives a finite-state
   tower with `M=1` at every diagonal level because its classes are
   singletons; the fixed-degree `d=5` tower gives rising `M`. Thus
   finite-state/bounded-degree hypotheses do not imply subexponential moving
   `M`.

No claim below closes B-G1..B-G4, T, or F8. The new rigorous content is the
mechanism bookkeeping RB37, the two-sided fiber sandwich RB38, the
centralizer-orbit lemma RB39, and the lower moving-`M` bound RB40.1; all
numerical tower statistics are exact at the stated radii.

---

## RB37 — Shell mechanism decomposition: lifts versus quotient-class enlargement — PROVED / COMPUTATIONAL

Let `pi:H->Q`, `B=B_R(H) subset B'=B_{R+2}(H)`, with quotient images
`B_Q=pi(B)` and `B'_Q=pi(B')`. For every `H`-class `C` new at `B'`
(`C cap B' != empty`, `C cap B = empty`), define:

- **M1:** `C` contains an element `x` with `pi(x) in B_Q` (an old quotient
  point). Necessarily `pi(x)` lies in an old quotient class, so `C` is in
  `A_split`.
- **M2:** M1 does not hold, but `pi(C)` is an old quotient class met by `B`.
  Then all images `pi(C)cap B'_Q` lie in `B'_Q\setminus B_Q`; the class is
  splitting only because new quotient points entered an old quotient class.
- **M3:** `pi(C)` is a new quotient class; this is exactly `A_new`.

The categories are disjoint and exhaustive. Exactly
\[
\boxed{\ \Delta f=|M1|+|M2|+|M3|,\qquad
A_{\rm split}=|M1|+|M2|,\qquad A_{\rm new}=|M3|.\ }
\tag{RB37.1}
\]
Moreover,
\[
|M1|\le |\{C\text{ new}: \exists x\in C,\ \pi(x)\in B_Q\}|,
\]
and if `pi` is injective on `B'`, then `M1=0`; in that case no new top class
can lie over an old quotient point because its unique lift was already in
`B`.

Also count quotient-point shell classes:
\[
r_{\rm old}=|\{q\in B'_Q\setminus B_Q: [q]_Q\in{\cal Q}(B)\}|,\qquad
r_{\rm new}=|B'_Q\setminus B_Q|-r_{\rm old}.
\tag{RB37.2}
\]
For exact invariants, `r_old` counts new quotient points absorbed into old
quotient classes, while `r_new` counts genuinely new quotient points in new
classes.

### Target-shell mechanisms — COMPUTATIONAL

Strongly connected alternating tower (`W_D -> W_{D-1}`, target shells
`R0=2D -> R0+2`):

| m / shell | `Delta_f` | M1 lift over old q-point | M2 q-class enlargement | M3 new q-class | new quotient points `r_old+r_new` |
|---|---:|---:|---:|---:|---:|
| 2 (`4->6`) | 39 | 39 | 0 | 0 | `9+0` |
| 3 (`6->8`) | 739 | 129 | 226 | 384 | `5,816+3,016` |
| 4 (`8->10`) | 5,558 | 0 | 1,208 | 4,350 | `52,502+52,338` |

At `m=2`, the quotient `W_1=A_5` has all five classes met by `R=4` (`51` of
`60` elements); the `9` new quotient points all fall in old classes, and all
new top classes are new lifts over old quotient points. At `m=4`, the
balls of `W_4` and `W_3` both have size `117,961`, so the projection is
injective; as predicted, M1=0. All `1,208` non-new-quotient top classes are
M2: new quotient points in old `W_3` classes. The 1,208 vs 52,502 ratio shows
that most quotient-class enlargement collapses under the `W_4` projection;
the surviving top classes depend on the fine local wreath data—not on new
kernel elements over old points.

Consequences for B-G1:

- At `m=2`, any proof must control point-fiber lifts/kernel splitting.
- At `m=3`, all three mechanisms coexist; no single mechanism dominates
  enough to ignore the others.
- At `m=4`, a kernel-layer construction is structurally irrelevant
  (`M1=0`), and a direct proof must count local refinements over new
  quotient points in old quotient classes plus M3 new quotient classes.
  This is the exact reason the RB34 free-conjugacy shell theorem cannot be
  applied by ball injectivity alone.

All mechanism identities pass for every computed shell
(`output/routeB7_audit.json`).

---

## RB38 — Two-sided ball-size sandwich for composite point fibers — PROVED

Let `pi:H->Q` be a surjection with `pi(B_R(H))=B_R(Q)`. Write
`B=B_R(H)`, `B_Q=pi(B)`, and `n(q)=|B cap pi^{-1}(q)|` for `q in B_Q`.
Then `sum_{q in B_Q} n(q)=|B|`, so
\[
N_{H\to Q}^{glob}=\max_{q\in B_Q}n(q)
 \ge \left\lceil\frac{|B|}{|B_Q|}\right\rceil.
\tag{RB38.1a}
\]
If the maximum is `N`, the remaining `|B_Q|-1` point fibers are each at
least 1, so
\[
|B|\ \ge\ N+(|B_Q|-1),\quad\text{hence}\quad
N\le |B|-|B_Q|+1.
\tag{RB38.1b}
\]
This proves the sandwich (RB38.1). Moreover, if `B_Q` has at least two points
and the maximum fiber is `N`, equality in the upper bound places `N` in one
fiber and 1 in every other fiber.

For a composite level projection `W_D->W_j` and `R=10`
(`output/routeB7_bounds.json`; all checks pass):

| model | projection | `|B_top|` | `|B_Q|` | lower `ceil(ratio)` | actual `N_glob` | upper `diff+1` |
|---|---|---:|---:|---:|---:|---:|
| alternating | `W_4->W_1` | 117,961 | 60 | 1,967 | 2,053 | 117,902 |
| alternating | `W_4->W_2` | 117,961 | 82,141 | 2 | 32 | 35,821 |
| alternating | `W_4->W_3` | 117,961 | 117,961 | 1 | 1 | 1 |
| fixed `d=5` | `W_4->W_1` | 84,753 | 60 | 1,413 | 1,484 | 84,694 |
| fixed `d=5` | `W_4->W_2` | 84,753 | 82,009 | 2 | 5 | 2,745 |
| fixed `d=5` | `W_4->W_3` | 84,753 | 84,753 | 1 | 1 | 1 |

Also `W_3->W_1` at `R=10`: alternating lower `1,967`, actual `2,053`;
fixed lower `1,413`, actual `1,484`. `W_2->W_1`: alternating lower `1,370`,
actual `1,452`; fixed lower `1,367`, actual `1,452`. The lower bound is
tight to within 5% at the saturated `A_5` bottom and exact when balls agree.

### Consequence for moving-bottom asymptotics

Let
\[
\beta_D=\liminf_{R\to\infty}\frac1R\log|B_R(W_D)|
\quad\text{(or along moving levels)}.
\]
Then (RB38.1a) gives
\[
\frac1R\log N_{D,j}^{glob}(R)\ \ge\
\frac1R\log|B_R(W_D)|-\frac1R\log|B_R(W_j)|.
\tag{RB38.2}
\]
Thus subexponential composite `N_{D,j}^{glob}` requires matching exponential
word-growth rates between top and bottom (`beta_D=beta_j` along the moving
levels). Since `W_1=A_5` has bounded ball and `W_D` has exponential word
growth in the computed levels, `N_{D,1}^{glob}` is necessarily exponential.
This is a stronger obstruction than class-rate mismatch: it uses only ball
cardinalities.

**Audit.** The lower bound uses only `pi(B)=B_Q` and finite counting; the
upper uses nonempty point fibers. No conjugacy-class data enters. The `A_5`
ball sizes were computed exactly (`R=4:51`, `R=6,8,10:60`); `A_5` reaches all
five conjugacy classes by `R=3` but all 60 elements only by `R=6`. All
fiber/class bound checks pass in `output/routeB7_bounds.json`.

### Related average class-fiber lower bound

For the maximum ball conjugacy-class fiber `F_Q^{max}(B_R)`,
pigeonhole on quotient classes gives
\[
\boxed{\ F_Q^{max}(B_R)\ \ge\
\left\lceil\frac{|B_R(Q)|}{f_Q(B_R)}\right\rceil.\ }
\tag{RB38.3}
\]
This is valid but weak in free groups (average fiber polynomial while max is
exponential); it is recorded as a check and contrasts with the much stronger
centralizer-orbit bound RB39.

---

## RB39 — Centralizer-orbit lower bound and obstruction to uniform subexponential max fibers — PROVED

Let `H` be generated by a finite symmetric set `S`, with word balls `B_t`.
Fix `x in B_{R0}(H)` and let `C=C_H(x)`. For `u in B_t`, the conjugate
`u x u^{-1}` lies in `B_{R0+2t}` and in the conjugacy class `[x]_H`. If
`u x u^{-1}=v x v^{-1}`, then `v^{-1}u x = x v^{-1}u`, so
`v^{-1}u in C`; also `v^{-1}u in B_{2t}`. Therefore the map
\[
\phi:B_t(H)\longrightarrow [x]_H\cap B_{R0+2t}(H),
\qquad u\longmapsto u x u^{-1}
\tag{RB39.1}
\]
has all fibers of size at most `|C cap B_{2t}(H)|`, and hence
\[
\boxed{\
|[x]_H\cap B_{R0+2t}(H)|\ \ge\
\frac{|B_t(H)|}{|C_H(x)\cap B_{2t}(H)|}.\ }
\tag{RB39.2}
\]
This is **PROVED** group-theoretically for any finitely generated group and
symmetric ball.

### Applications

1. **Free rank-2 group.** Take `x` a generator (length 1). Its centralizer is
   infinite cyclic `<x>`, so `|C cap B_{2t}|<=4t+1`. Since
   `|B_t(F_2)|=2*3^t-1`,
   \[
   F_{F_2}^{max}(B_{1+2t})\ge \frac{2\cdot 3^t-1}{4t+1}
   =\exp\!\left(\frac{\log 3}{2}R-O(\log R)\right).
   \tag{RB39.3}
   \]
   This matches the upper/rate discussion RB36.2 and rigorously refutes any
   uniform subexponential max-fiber hypothesis for `F_2`.

2. **`C2*C2*C2` (Bellaterra).** Take `x` one involution generator; its
   centralizer is `<x>` of order 2, so `|C cap B_{2t}|<=2`.
   `|B_t|=1+3(2^t-1)` gives
   \[
   F_{C2*C2*C2}^{max}(B_{1+2t})\ge \tfrac12(1+3(2^t-1))
   =\exp\!\left(\frac{\log 2}{2}R-O(1)\right).
   \tag{RB39.4}
   \]
   Thus Bellaterra, while satisfying RB31 typical `O(R^3)` fiber control,
   cannot satisfy uniform subexponential max-fiber control.

3. **Abelian odometer.** All elements commute with every group element, so
   `C_H(x)=H` and the bound is `1`; max ball fiber is actually 1 for
   singletons. Large centralizer is exactly what defeats the exponential
   obstruction.

4. **Actual towers.** Computed maximum balls fibers are already far above
   polynomial: alternating maximum ball class fibers `W_2` `606,4,172` at
   R8,R10; `W_3` `152,690`; `W_4` `152,610`; fixed `d=5` `W_3`
   `502,2,906` at R8,R10. They are
   exponential in the computed window. No centralizer-ball bound in the
   finite tower was computed, so RB39.2 does not by itself prove their
   asymptotic growth, but it isolates the only way uniform subexponential
   `F_Q^{max}` could survive: short elements must have exponentially large
   centralizer balls comparable to the group ball. In finite wreath towers
   whose generator sections move support across the tower, this is a concrete
   structural question rather than a generic finite-state consequence.

**Audit.** The map `u |-> u x u^{-1}` is well-defined; `u,v in B_t` implies
`v^{-1}u in B_{2t}` because word balls are symmetric. No freeness or
residual-finiteness assumption is used. In free products the centralizer of
a free-product syllable is contained in its finite factor (normal form
theorem), giving the stated `O(t)`/constant bounds. The abelian odometer
shows the bound can be trivial, so it cannot be strengthened to a universal
lower bound on max fibers.

---

## RB40 — Moving `M`: lower anchors, exact data, and finite-state status — PROVED / COMPUTATIONAL / GOAL

### Lower anchor

Let `f_D(B_R)` be the number of top classes met by `B_R(W_D)` and
`f_j(B_R)` the number of `W_j` classes met by its image. Since
`f_D=sum_D N_D <= M_{D,j} f_j`, we have the RB24 average lower bound
`M_{D,j}>=f_D/f_j`. Combining with `f_D>=|B_D|/F_D^{max}` (each top class
has at most `F_D^{max}` ball elements) gives
\[
\boxed{\
M_{D,j}\ \ge\ \frac{f_D(B_R)}{f_j(B_R)}
\ \ge\ \frac{|B_R(W_D)|}{F_D^{max}(B_R)\, f_j(B_R)}.\ }
\tag{RB40.1}
\]
This is **PROVED** finite counting. It is the lower counterpart to
`M<=N_glob F_j^max` (RB36.1). When both `F_D^{max}` and `N_glob` are
subexponential, (RB40.1) and RB36.1 sandwich `M` between essentially the
average class ratio and the product of a point and class fiber.

### Exact moving data

Target radii `m=2,3,4` (`R=4,6,8`), global `M` to `W_1`:

| model | m=2 | m=3 | m=4 | W_4,R=10 |
|---|---:|---:|---:|---:|
| alternating | 5 | 62 | 355 | 2,270 |
| fixed `d=5` | 5 | 27 | 125 | 701 |

Average top classes per `W_1` class at the same points:
alternating `7.4,37.4,221.4,1333.0`;
fixed `3.4,13.6,67.4,336.8` (from B4/B5).
The ratios `M/average` are modest (`1.35,1.66,1.60,1.70` at R10 alternating;
`1.47,1.98,1.69,2.08` fixed), so the moving `M` growth is not a rare-class
artifact at these radii; both average and maximum grow exponentially.

### Finite-state constraints and remaining GOAL

- The binary odometer is finite-state, single-generator, and has `M=1` at
  every diagonal level because its balls are injective and classes are
  singletons. It shows finite-state structure does not force `M` to grow.
- The fixed-degree `d=5` tower is a genuine finite-state bounded-degree
  automaton tower and has `M` growing through the computed window. It shows
  finite-state/bounded-degree structure does not force subexponential `M`.
- RB39 shows that even free/free-product groups — the clean positive FC
  models — have exponential maximum class fibers whenever a short element has
  small centralizer ball. Thus the uniform max-fiber hypothesis
  `F_Q^{max}<=e^{o(R)}` needed in RB36.3 is a substantive restriction, not a
  byproduct of FC or typical density.
- **GOAL:** prove either (a) uniform subexponential `F_j^{max}` at the moving
  bottom and subexponential composite `N_{D,j}^{glob}` (yielding `M`
  subexponential via RB36.1 and P2_global rate preservation), or (b) directly
  bound `M_{D,j}` by a structural recursive-invariant argument that avoids
  worst-case class fibers. Ball-ratio RB38.2 says (a) already forces word-
  growth rate preservation.

## Status mapping to Route B gates

| Gate | B7 rigorous progress | B7 computation/obstruction | Remaining GOAL |
|---|---|---|---|
| B-G1 actual-tower shell bound | RB37 exact M1/M2/M3 mechanism split; RB34 shell theorem remains the positive FC benchmark | m=2 all M1; m=3 `129/226/384`; m=4 `0/1208/4350`; 52,502 old-class new quotient points in W3 | Prove combined shell growth for actual `W_m`; at m=4 kernel lifts vanish, so proof must control quotient-class enlargement + local refinement |
| B-G2 moving-bottom density / composite `N_glob` | RB38 two-sided ball-size sandwich; subexp `N_glob` forces word-growth rate preservation | Bottom W1 lower vs actual: 1967/2053 alt, 1413/1484 fixed at R10; deep W3 exactly1 | Asymptotic subexp composite `N_glob` or bottom density at a moving level; ball ratio shows bottom word-growth must match top |
| B-G4 uniform max fiber / moving `M` | RB39 centralizer-orbit lower bound; RB40.1 lower `M` bound; RB36.1 upper `M` bound | Free/product max fibers exp; odometer M=1 vs fixed tower M rising; exact M table | Uniform subexp `F_Q^max` (or structural alternative); RB39 shows typical FC cannot supply it |

**Audit conclusion.** RB37.1 and RB38.1/RB38.3 and RB39.2 and RB40.1 are
finite algebra/counting proofs. The shell mechanism classifications and all
bound tables are exact computations; all B7 audit checks pass
(`output/routeB7_audit.json`). The `A_5` ball-size correction (`51` at R=4,
`60` at R>=6) is incorporated. None of these results proves B-G1..B-G4, T,
or F8.
