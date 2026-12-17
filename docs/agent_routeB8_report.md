# Route B8 report: M2 quotient enlargement, short centralizer balls, and moving-bottom rate matching

Date: 2026-12-17. Scope: Route B after Route B7. No shared docs were edited.
New files only:

- `scripts/routeB8_centralizer.py` and `output/routeB8_centralizer.json`
- `scripts/routeB8_mechanisms10.py` and `output/routeB8_shell_mechanisms_ext.json`
- `scripts/routeB8_audit.py` and `output/routeB8_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant counts retain the B4-B7
caveat: exact for the recursive wreath invariant, lower bounds /
diagnostics if completeness for the finite wreath group is not assumed.
Permutation balls, point projections, shell mechanism classifications, and
centralizer intersections use exact permutation elements.

## Executive summary

1. **The quotient-class enlargement term `M2` is now quantified one level
   down and cannot be reduced to lifts (RB41, COMPUTATIONAL + PROVED
   counting).** At `W_3` shell `R=8->10`, the new classes split as
   `(M1,M2,M3)=(768,2,090,786)` with `Delta_f=3,644`; `63,976` of the
   `72,080` new `W_2`-point images lie in old `W_2` classes. At `W_4`
   shell `R=8->10`, projection is injective (`N=1`) so `M1=0`; all
   `A_split=1,208` is `M2`, fed by `52,502` new `W_3` points in old `W_3`
   classes, while `M3=4,350` comes from the remaining `52,338` new
   quotient points. Thus the high-level shell problem is exactly a local
   refinement problem over old quotient classes: `52502 -> 1208` top
   classes. Kernel lifts are structurally absent at `m=4`.

2. **Short centralizer balls in `W_D` are small and yield rigorous growing
   max-fiber lower bounds inside the actual tower (RB42, PROVED +
   COMPUTATIONAL).** Exact enumeration gives
   `|C_{W_2}(X) cap B_R| = 5,9,9,9,11` at `R=2,4,6,8,10`, and
   `|C_{W_3}(X) cap B_R| = |C_{W_4}(X) cap B_R| = 5,9,13,17 = 4t+1`
   at `R=2t=2,4,6,8`. Inserting into the proved RB39 bound
   `F^{max}(B_{1+2t}) >= |B_t| / |C(X) cap B_{2t}|` gives, for example,
   `F_{W_2}^{max}(B_{11})>=39` (`429/11`) and
   `F_{W_3}^{max}(B_9),F_{W_4}^{max}(B_9)>=10` (`161/17`), with smaller
   bounds `17` in `W_2` at `B_9` and `5` in `B_7`. These are lower bounds
   from exact centralizer counts, not invariant diagnostics. If the
   centralizer ball stays `O(t)` or subexponential along `D`, RB39 forces
   exponential max class fibers; avoiding that requires exponentially large
   short centralizers.

3. **Word-growth rate matching removes the `W_1` bottom from the
   subexponential composite-fiber route but leaves `W_2`/`W_3` as genuine
   candidates (RB43, PROVED RATE CONDITION + COMPUTATIONAL).** RB38 gives
   `N_{D,j}^{glob} >= |B_D|/|B_j|`. At `R=10`, finite-window word-growth gaps
   `(log|B_top|-log|B_j|)/R` for `W_4->W_j` are:
   - alternating: `j=1: 0.758`, `j=2: 0.036`, `j=3: 0.000`;
   - fixed `d=5`: `j=1: 0.725`, `j=2: 0.003`, `j=3: 0.000`.
   Actual composite fibers are `2053/32/1` alternating and `1484/5/1`
   fixed. Thus any asymptotic subexponential `N_glob` must use a moving
   bottom `j=D-1` or `j=D-2`, not the saturated `W_1`. At `j=D-1`, `N=1` in
   the computed balls but density is merely shifted to the moving quotient
   `W_{D-1}`; at `j=D-2`, `N` grows (`2,5,11,32` alternating and
   `1,2,2,5` fixed over `R=4,6,8,10`), so matching word rate is necessary
   but not sufficient.

4. **A finite-state structural alternative to uniform subexponential
   `F_Q^{max}` is narrowed to centralizer explosion (RB42/RB44, PROVED
   obstruction).** For every fixed short element `x`, uniform subexponential
   max class fibers force
   \[
   |C_H(x)\cap B_{2t}|\ \ge\ |B_t|\,e^{-o(t)}
   \quad\text{for every fixed short }x,
   \]
   i.e. every short centralizer must have the same exponential growth rate
   as the whole group ball. This holds in the abelian odometer (`C_H(x)=H`,
   max fiber 1), is impossible in `F_2`/`C2*C2*C2` (cyclic/order-2
   centralizers, exponential max fibers), and is not observed in the first
   radii of `W_3/W_4` (`4t+1` centralizer balls versus exponentially growing
   balls). No finite-state theorem currently forces or excludes this
   explosion; it is the sharp structural GOAL.

5. **Fixed bottom trade-off.** The fixed `W_1=A_5` bottom has uniformly
   bounded conjugacy class fibers (`<=20`) and thus trivially satisfies
   `F_Q^{max}<=e^{o(R)}`, but RB38 then forces exponentially growing
   `N_{D,1}^{glob}`. Moving deeper reduces `N` but exposes growing quotient
   class fibers and short-centralizer fiber lower bounds. Thus the two
   conditions needed for RB36.3 (`N_glob<=e^{o(R)}` and `F_Q^{max}<=e^{o(R)}
   at the same moving bottom) cannot currently be met by either extreme.

No claim closes B-G1..B-G4, T, or F8. The new rigorous content is the exact
extended shell mechanism data RB41, the exact short centralizer intersections
and fiber lower bounds RB42, the word-rate consequence RB43, and the
centralizer-explosion reformulation RB44.

---

## RB41 — Shell mechanism `M2` at `W_3` R=8->10 and local refinement at `W_4` — PROVED counting / COMPUTATIONAL

Recall from RB37 the disjoint split of new top classes into M1 (contains a
member over a quotient point already in the old ball), M2 (new quotient
points only, but quotient class old), and M3 (new quotient class = `A_new`):
\[
\Delta f=M1+M2+M3,\qquad A_{\rm split}=M1+M2.
\]
The extended computation to `W_2,W_3` at radius 10 gives:

| shell | `Delta_f` | M1 | M2 | M3 | new quotient points `r_old+r_new` |
|---|---:|---:|---:|---:|---:|
| `W_2`, `R=8->10` (to `A_5`) | 157 | 157 | 0 | 0 | `0+0` |
| `W_3`, `R=8->10` (to `W_2`) | 3,644 | 768 | 2,090 | 786 | `63,976+8,104` |
| `W_4`, `R=8->10` (to `W_3`) | 5,558 | 0 | 1,208 | 4,350 | `52,502+52,338` |

(`W_2` shows zero new quotient points because `A_5` already has all 60
elements at radius 6; every new top class there is an M1 lift over an old
point.) At `W_3`, all three mechanisms coexist and quotient-class enlargement
`M2=2,090` is larger than lift splitting `M1=768`. At `W_4`, the two radius-
10 balls have equal size `117,961`, so the projection is injective on the
ball; M1 must vanish, and indeed M1=0. The `A_split=1,208` top classes are
entirely local refinements of old `W_3` classes using new `W_3` elements:
there are `52,502` new `W_3` points in old `W_3` classes, which lift
injectively to `W_4` elements and collapse to `1,208` new `W_4` classes over
old `W_3` classes.

### Elementary two-level bounds

Let `pi:H->Q` be injective on `B'=B_{R+2}(H)` and let `D` be an old quotient
class met by `B_R(Q)`. Define:

- `r_D = |(D cap B'_{Q}) \setminus B_Q|` new quotient points in `D`;
- `a_D` old `H`-classes over `D` (so `a_D=t_D(B)`);
- `b_D` new `H`-classes over `D` counted in M2;
- `u_D` new quotient points in `D` whose (unique) lifts lie in old `H`-classes
  over `D`;
- `F_shell^{max}(D)` maximum number of new lifts per new `H`-class over `D`.

Then exactly
\[
r_D=u_D+\sum_{C\in M2(D)}|C\cap B'|,\qquad
\frac{r_D-u_D}{F_{\rm shell}^{max}(D)}\le b_D\le r_D,
\tag{RB41.1}
\]
and summing gives `M2<=r_old`, with the lower bound involving the residual
absorption `U=sum_D u_D`:
\[
\boxed{\ M2\ \ge\
\frac{r_{\rm old}-U}{F_{\rm shell}^{max}}\quad
\text{(whenever the numerator is positive).}\ }
\tag{RB41.2}
\]
This identifies the exact missing parameter for a shell proof at m>=4: bound
the fraction `U/r_old` of new quotient points absorbed into existing top
classes and the average new-class fiber. In the computed `W_4` shell,
`r_old=52,502`, `M2=1,208`, so the average number of surviving new M2 lifts
per new class is already `~43.5` if `U=0`; the global max top ball fiber is
`610`, so (RB41.2) with no further structure gives at most a weak bound.
**GOAL (B-G1):** prove a positive-density lower bound on `(r_old-U)/F_shell`
or directly on `M2+M3` using the local wreath cycle-product invariant.

**Audit.** Mechanism identities pass on all computed shells. Since
`W_4->W_3` is injective on `B_{10}`, each new `W_3` point in an old class has
a unique `W_4` lift; M1=0 is structural, not only numerical. `r_old` counts
new quotient points in old quotient classes, distinct from `M2` which counts
new top classes.

---

## RB42 — Exact short centralizer balls and actual-tower max-fiber bounds — PROVED / COMPUTATIONAL

By RB39, for any finitely generated group `H`, symmetric ball `B_t`, and
`x in B_{R0}(H)`,
\[
F_H^{max}(B_{R0+2t})\ \ge\ |[x]_H\cap B_{R0+2t}|
\ \ge\ \frac{|B_t(H)|}{|C_H(x)\cap B_{2t}(H)|}.
\tag{RB42.1}
\]
The denominator is now computed exactly inside `W_D` for the first generator
`X` (`output/routeB8_centralizer.json`). For `W_2` through radius 10 and
`W_3,W_4` through radius 8:

| D | centralizer counts `|C(X) cap B_{2t}|`, `t=1,2,...` | `|B_t|` | RB39 lower |
|---:|---|---:|---:|
| 2 | `R=2,4,6,8,10`: `5,9,9,9,11` | `t=5: 429` | `B_{11}: >=39` (`429/11`) |
| 3 | `R=2,4,6,8`: `5,9,13,17` | `t=4: 161` | `B_9: >=10` (`161/17`) |
| 4 | `R=2,4,6,8`: `5,9,13,17` | `t=4: 161` | `B_9: >=10` (`161/17`) |

Smaller bounds from the same table: `W_2` gives `17` at `B_9`, `6` at `B_7`;
`W_3,W_4` give `5` at `B_7`, `2` at `B_5`. These are rigorous lower bounds on
max class fibers in the stated finite balls, independent of invariant
completeness. They are much smaller than the actual exact/invariant max
fibers (`W_2` max `1508` at `B_9`; `W_3` `362`, `W_4` `310` at `B_9`), so the
centralizer bound is a proof certificate rather than a sharp estimate.

The centralizer sequence `5,9,13,17=4t+1` in `W_3,W_4` through radius 8 is
consistent with a linear/cyclic centralizer ball; in `W_2` the sequence is
bounded through radius 10 (`9,9,9,11`). If along the moving tower
`|C_{W_D}(X) cap B_{2t}|` stays polynomial or subexponential in `t`, (RB42.1)
immediately forces only modest growth initially and exponential growth
whenever `|B_t|` is exponential. The finite counts do not prove an asymptotic
centralizer bound; that is a precise structural target.

**Audit.** Enumeration counts every element of `B_{2t}(W_D)` and tests the
exact permutation equality `h X = X h`, so the denominator in (RB42.1) is
exact at the stated radii. `W_3` and `W_4` have different ambient groups but
the same short centralizer counts through radius 8; this is a finite-window
observation, not an assertion of asymptotic equality.

---

## RB43 — Moving-bottom choice under word-rate matching — PROVED consequence / COMPUTATIONAL

RB38 gives
\[
N_{D,j}^{glob}(R)\ \ge\
\left\lceil\frac{|B_R(W_D)|}{|B_R(W_j)|}\right\rceil,
\qquad
\frac1R\log N_{D,j}^{glob}\ \ge\
\frac1R\log\frac{|B_R(W_D)|}{|B_R(W_j)|}.
\tag{RB43.1}
\]
At `R=10`, exact finite-window ball growth rates for `W_D->W_j` in `W_4`:

| model | `j` | `|B_j|` | `|B_4|` | rate gap `(log|B_4|-log|B_j|)/10` | lower `ceil ratio` | actual `N_glob` |
|---|---:|---:|---:|---:|---:|---:|
| alternating | 1 | 60 | 117,961 | 0.7584 | 1,967 | 2,053 |
| alternating | 2 | 82,141 | 117,961 | 0.0362 | 2 | 32 |
| alternating | 3 | 117,961 | 117,961 | 0.0000 | 1 | 1 |
| fixed `d=5` | 1 | 60 | 84,753 | 0.7253 | 1,413 | 1,484 |
| fixed `d=5` | 2 | 82,009 | 84,753 | 0.0033 | 2 | 5 |
| fixed `d=5` | 3 | 84,753 | 84,753 | 0.0000 | 1 | 1 |

Immediate consequences:

- **Bottom at `W_1=A_5` is incompatible with subexponential `N_glob`.** The
  word-growth gap is `~0.72-0.76` already at `R=10`, so `N_{D,1}` is
  necessarily exponential in the window (and asymptotically whenever top
  word growth is exponential and `A_5` stays bounded). This kills the fixed-
  bottom P3'' route for the actual tower.
- **Bottom at `W_{D-1}` or `W_{D-2}` passes the necessary rate matching.**
  `W_{D-1}` has `N=1` on the computed balls (projection injective), so RB23
  transfers density losslessly—but only shifts the required bottom-density
  theorem one level down. `W_{D-2}` has small `N_glob` in the window
  (`32/5` alternating/fixed at `R=10`) and word-rate gap `<0.04`, making it the
  best current moving-bottom candidate.
- **Rate matching is not sufficient.** At `W_{D-2}`, `N_glob` still grows in
  the computed sequence for fixed `W_4`: alternating `2,5,11,32` at
  `R=4,6,8,10`; fixed `1,2,2,5`. Kernel/collision multiplicity can grow even
  when total ball sizes nearly match. **GOAL:** prove subexponential
  `N_{D,D-2}^{glob}` along moving `D`, or directly prove density at the moving
  `W_{D-2}` level.

---

## RB44 — Structural alternatives for uniform subexponential `F_Q^{max}` — PROVED obstruction / GOAL

From RB39/RB42, a group with exponential word growth can have subexponential
maximum class fibers only if for every fixed short element `x` the centralizer
ball is almost as large as the whole ball:
\[
\boxed{\
F_H^{max}(B_R)=e^{o(R)}
\quad\Longrightarrow\quad
\log|C_H(x)\cap B_{2t}|\ \ge\ \log|B_t(H)|-o(t)
\quad
\Bigl(\text{for every fixed }x\in H,\ t\sim R/2\Bigr).
\ }
\tag{RB44.1}
\]
(The contrapositive of RB39.2: if
`|C_H(x)cap B_{2t}| <= |B_t| e^{-c t}` for some fixed short `x`, then
`F_H^{max}` is exponential.) This is a proved necessary condition, not a
sufficiency.

Known cases:

| family | finite-state? | word growth | max class fiber `F^max` | short centralizer ball |
|---|---|---|---|---|
| abelian odometer | yes (2-state) | polynomial (procyclic; linear balls) | 1 (singletons) | whole group |
| `F_2` | no | exponential `3^R` | exponential `exp((log3/2)R-O(logR))` | cyclic `O(t)` |
| `C2*C2*C2` (Bellaterra) | yes | exponential `2^R` | exponential `exp((log2/2)R-O(1))` | factor `C2` |
| `W_3,W_4` actual | finite quotients / finite-state levels | exponential in window | growing: `W_3` 44,152,362,690 at R6..10; `W_4` 44,152,310,610 | `4t+1` through R8 (RB42) |
| fixed-degree `d=5` tower | yes | exponential in window | `W_3` 72,502,2906 at R6,8,10; `W_2` 102,676,4946 | not computed |

The odometer meets (RB44.1) because all elements commute, but its conjugacy
classes are singletons and its class growth is polynomial; it does not solve
T/B-G1. The free/free-product groups violate (RB44.1) and have exponential
max fibers; they do satisfy typical FC density, showing typical density and
uniform max-fiber control are genuinely different requirements. The actual
tower's short centralizer counts are small through radius 8-10, so if that
persists it violates (RB44.1) and forces exponential max fibers.

**GOAL (structural alternative):** prove either

1. **centralizer explosion:** for some short generator `X` in the moving tower,
   `|C_{W_D}(X) cap B_{2t}| >= |B_t| e^{-o(t)}` (then uniform subexp `F^max` is
   still possible, but must be checked), or
2. **small centralizer:** `|C_{W_D}(X) cap B_{2t}| = exp(o(t))` (then RB39
   proves exponential max fibers, ruling out the uniform-max hypothesis and
   making any B-G4 route need an average/M-specific argument instead of
   `F_Q^{max}`).

Finite-state structure alone proves neither; the odometer and fixed-degree
tower realize the two opposite short-window behaviors.

## Status mapping

| Route B gate | B8 progress | Remaining GOAL |
|---|---|---|
| B-G1 actual shell bound including M2 | Extended `W_3` mechanisms; exact M2<=r_old and `(r_old-U)/F_shell` bound; m=4 M2=1,208 from 52,502 new quotient points with M1=0 | Prove positive-density `M2+M3` or bound `U` and local fibers; at m>=4 kernel lifts absent |
| B-G2 moving-bottom density / `N_glob` | RB43 rate matching: `W_1` excluded by word-rate gap; `W_{D-1}` gives N=1 but shifts density; `W_{D-2}` has small N and matching rate in window | Asymptotic subexp `N_{D,D-2}` or density at moving bottom; rate matching necessary not sufficient |
| B-G4 uniform max fiber / moving M | Exact short centralizer balls; RB44 necessary centralizer-explosion condition; proven lower bounds on actual `F^max` in small balls | Decide centralizer explosion vs small-centralizer; or bound moving M without worst-case `F_Q^{max}` |
| B-G3 residual/centralizer | Short centralizer counts provide exact inputs to RB39; no centralizer-genericity claim | Uniform centralizer/addressing control remains open |

**Audit conclusion.** RB41.1 counting, RB42.1 application, RB43.1, and
RB44.1 are finite algebra/counting. All extended shell mechanism identities,
RB39 lower-bound recomputations, and rate-matching checks pass
(`output/routeB8_audit.json`). Short centralizer counts use exact permutation
equality in the enumerated balls. No numerical or conditional package is
promoted to a proof of B-G1..B-G4, T, or F8.
