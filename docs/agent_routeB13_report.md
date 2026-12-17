# Route B13 report: exact `W_2` centralizer structure, free-deficit stabilization, and remaining diagonal obstructions

Date: 2026-12-17. Scope: Route B after Route B12. No shared docs were edited.
New files only:

- `scripts/routeB13_centralizer_gap.py` and `output/routeB13_centralizer_gap.json`
- `scripts/routeB13_free_deficit.py` and `output/routeB13_free_deficit.json`
- `scripts/routeB13_audit.py` and `output/routeB13_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant counts retain the B4-B12
caveat. Permutation/ball counts, centralizer subgroup closures, free deficits,
and bounded GAP group-order queries are exact at the stated groups.

## Executive summary

1. **`<X,W,V,Z>` is not the full `W_2` centralizer; the exact centralizer is
   much larger and structurally non-solvable (RB57, PROVED FINITE / GAP).**
   Bounded GAP queries give:
   \[
   |W_2|=362,797,056,000,000,\qquad
   |C_{W_2}(X)|=3,499,200.
   \]
   The centralizer has derived subgroup order `129,600`, abelianization
   invariants `[3,9]` (order 27), exponent `180`, is neither nilpotent nor
   solvable, and has minimum generating number 2. The explicit universal
   four-word subgroup `<X,W,V,Z>` has order `32,400`, so it has index
   `108` in `C_{W_2}(X)`. Hence any finite list of short universal
   commuters that permanently generates the centralizer must include words
   outside `<X,W,V,Z>` (necessarily of word length >12 in the computed ball,
   since the four words already cover all 27 commuters through R12).
   This refutes `<X,W,V,Z>=C(X)` but does not yet exhibit the missing
   all-depth commuters or prove a finite generating family.

2. **Free deficits are monotone in depth and eventually stabilize at each
   fixed radius, giving a sharp reformulation of B-G2 (RB58, PROVED +
   COMPUTATIONAL).** Let
   \[
   \delta_D(R)=|B_R(F_2)|-|B_R(W_D)|.
   \]
   Ball projections `W_D->W_{D-1}` are surjective on balls, so
   `|B_R(W_D)|` is nondecreasing in `D` and therefore `delta_D(R)` is
   **nonincreasing** in `D`, bounded below by 0. For each fixed `R` it
   eventually stabilizes at a depth `D_delta(R)`. Once `D>=D_delta(R)+1`,
   all adjacent projections from `W_D` down to `W_{D_delta(R)}` are injective
   on `B_R` (equal ball sizes), so every composite point fiber
   `N_{D,j}^{glob}(R)=1` for `D_delta(R)<=j<D`. In particular, if the moving
   bottom satisfies `D-2>=D_delta(R)`, then `N_{D,D-2}^{glob}=1`. Exact data
   for `R=4,6,8,10` give
   `D_delta(R)=3` (using B4 `W_5,W_6` injectivity flags). Thus proving
   `D_delta(R)=o(R)` would solve the moving-level point-fiber problem in
   B-G2 completely (all moving `N_glob=1`), leaving only bottom class density.

3. **Immediate two-level fibers are bounded by the consecutive deficit
   drop (RB58, PROVED).** From RB23.8 and monotonicity,
   \[
   \boxed{\ N_{m,m-1}^{glob}(R)\ \le\
   \delta_{m-1}(R)-\delta_m(R)+1\ \in\ \{1,2,\dots\}. \ }
   \tag{RB58.1}
   \]
   For fixed `R`, the deficits are positive integers and their consecutive
   drops sum to at most `delta_1(R)`. In the exact R10 row:
   `delta_1=118037, delta_2=35956, delta_3=delta_4=delta_5=delta_6=136`.
   The drops are `82081, 35820, 0, 0, 0`, giving upper bounds
   `82081, 35820, 1, 1, 1` on immediate fibers; the actual `W_4->W_3` and
   deeper fibers are `1`. The remaining GOAL is uniform control on
   `delta_{m-1}(2m)-delta_m(2m)` or equivalently sublinear
   `D_delta(R)` along moving radii. No finite-state exponential
   kernel-collision counterexample was found.

4. **Diagonal shell bound and finite-state shell counterexample remain open
   (RB59, PROVED CLARIFICATION / GOAL).** At fixed `R>=3`,
   `Delta f_D(R)=sum_{m=2}^D S_m(R)` remains the exact cumulative identity.
   Class counts `f_{W_D}(R)` are likewise nondecreasing in `D` and bounded
   above by the free conjugacy class count, hence stabilize for fixed `R`
   at a depth `D_f(R)`. Exact data for `R=8,10` confirm monotonicity
   (`155<913<1107<free1387`; `312<4557<6665<free9519`), but `D_f(R)` is
   not yet observed to stabilize; `f_D` has not reached the free value by
   D4. Along the diagonal `R=2D`, radius and depth vary together, so
   fixed-radius stabilization does not directly give RB53.2. The only
   finite-state polynomial shell counterexample remains the odometer; no
   finite-state exponential-growth shell counterexample was found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new rigorous results are the
exact GAP centralizer structure (finite group computation) and the
monotonicity/stabilization theorem RB58.

---

## RB57 — Exact `W_2` centralizer structure and failure of four-word generation — PROVED FINITE / COMPUTATIONAL

The bounded GAP script (`routeB13_centralizer_gap.py`) constructs the exact
`W_2` permutations on 30 points and runs only `Size`, `Centralizer`,
`DerivedSubgroup`, `AbelianInvariants`, `Exponent`, `IsNilpotentGroup`,
`IsSolvableGroup`, and `MinimalGeneratingSet` queries, with a 40-second
timeout. It returns (`routeB13_centralizer_gap.json`):

| quantity | value |
|---|---:|
| `|W_2|` | `362,797,056,000,000` |
| `|C_{W_2}(X)|` | `3,499,200` |
| `|C'|` (derived subgroup) | `129,600` |
| abelianization invariants | `[3, 9]` (order `27`) |
| exponent | `180` |
| nilpotent? | `false` |
| solvable? | `false` |
| minimum generators of centralizer | `2` |
| `|<X,W,V,Z>|` (B12) | `32,400` |
| `[C(X):<X,W,V,Z>]` | `108` |

Equivalently `|C|=2^6 * 3^7 * 5^2` and
`|C'|/|C|=1/27`, consistent with abelianization order `27`.

Consequences:

- The four explicit universal commuters `X,W,V,Z` generate a proper index-
  108 subgroup of `C_{W_2}(X)`. Because they cover all 27 ball commuters
  through `R=12`, any additional element of `C_{W_2}(X)` requires a word of
  length `>12` in the standard generators.
- The full centralizer is 2-generated as an abstract finite group, but the
  GAP generators need not be short words nor commute with `X` uniformly in
  all higher `W_D`. The four-word subgroup is nonabelian internally
  (`[W,V]!=1` in `W_2`) and index 108 inside a non-solvable centralizer.
- A finite generating classification must therefore explain at least two
  phenomena: (i) longer short-ball commuters (beyond length 12 in `W_2`),
  and (ii) whether lifts of the missing centralizer elements persist
  compatibly through the tower.

### Growth status

The short-ball centralizer counts in `W_2` are `27` at R12, while the full
centralizer has `3,499,200` elements. Thus the ball has reached only a tiny
fraction of the finite centralizer at R12; saturation is far away. Along
moving `D`, centralizer orders and generator word lengths can both grow; the
data do not distinguish:

- finite/low-rank generation along the tower -> polynomial/subexponential
  centralizer ball, hence RB45.3 forces exponential max class fibers when
  word growth is exponential;
- linear/exponential proliferation of independent directions -> possible
  exponential centralizer ball.

**GOAL:** find longer universal commuters (next finite search R13 in `W_2`
or section recursion), test whether they lift all-depth, and bound
centralizer ball growth along moving `D`. Alternatively construct an
exponential centralizer ball at or above the full word-growth rate.

**Audit.** All listed group orders and invariants come from GAP on the exact
degree-30 `W_2` group; no unbounded representative/conjugacy searches were
run. `<X,W,V,Z>` size `32400` and R12 commuter coverage `27` are exact
permutation computations from B11/B12. The index `108` is exact integer
division `3,499,200/32,400`.

---

## RB58 — Free-deficit monotonicity, stabilization depth, and two-level fiber bounds — PROVED / COMPUTATIONAL / GOAL

### Monotonicity and stabilization theorem

Let `pi_D:W_D->W_{D-1}` be the tower projection. It maps `B_R(W_D)`
surjectively onto `B_R(W_{D-1})` (generator-compatible recursion). Hence
\[
|B_R(W_D)|\ \ge\ |B_R(W_{D-1})|,
\]
and with `delta_D(R)=|B_R(F_2)|-|B_R(W_D)|>=0`,
\[
\boxed{\ \delta_D(R)\ \le\ \delta_{D-1}(R).\ }
\tag{RB58.1}
\]
Since the deficits are nonnegative integers, for every fixed radius `R`
there is a stabilization depth `D_delta(R)` such that
\[
\delta_D(R)=\delta_{D_delta(R)}(R)\quad\text{for all }D\ge D_\delta(R).
\tag{RB58.2}
\]
For `D>=D_delta(R)+1`, equality `|B_R(W_D)|=|B_R(W_{D-1})|` implies that
`pi_D` is injective on `B_R(W_D)` (a surjection between equal finite sets is
bijective). Therefore
\[
\boxed{\ N_{D,j}^{glob}(R)=1\quad\text{for all }D_\delta(R)\le j<D
\ \text{whenever}\ D\ge D_\delta(R)+1.\ }
\tag{RB58.3}
\]
In particular, along any moving levels with `D-2>=D_delta(R)`, both
`N_{D,D-1}=1` and `N_{D-1,D-2}=1`, so `N_{D,D-2}=1` by the injective collapse
RB46.1.

### Consecutive drop bound on immediate fibers

For any surjection on balls, RB23.8 gives
`N_{m,m-1}(R)<=|B_R(W_m)|-|B_R(W_{m-1})|+1`. Expanding in deficits,
\[
\boxed{\ N_{m,m-1}^{glob}(R)\ \le\
\delta_{m-1}(R)-\delta_m(R)+1\ \le\ \delta_{m-1}(R)+1.\ }
\tag{RB58.4}
\]
For fixed `R`, the first term is a nonnegative integer; it is `1` as soon as
`delta_{m-1}(R)=delta_m(R)`. Summing drops over a finite depth range gives
\[
\sum_{m=L}^{M}\bigl(\delta_{m-1}(R)-\delta_m(R)\bigr)
=\delta_{L-1}(R)-\delta_M(R)\le\delta_{L-1}(R).
\tag{RB58.5}
\]
Thus at fixed `R` the drops are summable; only the moving-radius diagonal can
persist.

### Exact deficit table — COMPUTATIONAL

Alternating tower (`output/routeB13_free_deficit.json`), using exact A5,
`W_2,W_3,W_4` balls and B4 `W_5,W_6` injectivity flags (`W5/W6` equal `W_4`
on `B_10`):

| R | free ball | `delta_1` | `delta_2` | `delta_3` | `delta_4` | `delta_5` | `delta_6` | stabilization |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 161 | 110 | 12 | 0 | 0 | 0 | 0 | 3 |
| 6 | 1,457 | 1,397 | 228 | 0 | 0 | 0 | 0 | 3 |
| 8 | 13,121 | 13,061 | 3,060 | 0 | 0 | 0 | 0 | 3 |
| 10 | 118,097 | 118,037 | 35,956 | 136 | 136 | 136 | 136 | 3 |

Consecutive drops at R10: `82081, 35820, 0, 0, 0`. At R8, R6, R4 the
deficits stabilize at zero by depth 3. In all four rows the observed
stabilization depth is 3.

### Consequences for B-G2

- **Sufficient structural theorem (PROVED UNDER HYPOTHESIS):** if along
  moving radii `D_delta(2D)=o(D)` (equivalently `<=D-2` for all large `D`),
  then all moving immediate and two-level point fibers, in fact all
  `N_{D,j}^{glob}`, equal `1`. Point-fiber loss then disappears from the
  tower density transfer; only bottom class density/free-conjugacy control
  remains.
- **Weaker sufficient condition:** `delta_{m-1}(2m)-delta_m(2m)=e^{o(R)}`
  would make `N_{m,m-1}^{glob}=e^{o(R)}` by (RB58.4), sufficient for RB23
  density transfer with subexponential loss.
- **GOAL:** prove an upper bound on stabilization depth `D_delta(R)` or on
  consecutive drops along the moving tower, or construct a finite-state
  tower with exponentially many short kernel collisions. Current data
  (`D_delta(R)=3<=R/2`) are consistent with the strongest favorable case
  but are finite-window only. The B4 `W_5/W_6` equality at R10 shows no new
  ball growth up to D6; it does not prove stabilization for all D or larger
  R.

**Audit.** RB58.1 is immediate from ball projection; RB58.3 uses equal
finite cardinality; RB58.4 restates RB23.8. The R10 `W_5,W_6` entries use B4
kernel-injectivity flags (`W5/W6_injective_on_radius10_ball=true`) to set
`|B_10(W5)|=|B_10(W6)|=|B_10(W4)|`. No claim of general `D_delta=3` is
made.

---

## RB59 — Diagonal shell bound, class monotonicity, and finite-state counterexamples — PROVED / COMPUTATIONAL / GOAL

### Class-count monotonicity

For fixed `R`, the number `f_{W_D}(R)` of conjugacy classes met by the ball
is nondecreasing in `D`: a quotient map sends classes onto classes, distinct
quotient classes cannot come from the same top class, and every quotient
class is hit because the ball projection is surjective. It is bounded above
by the number `c_R(F_2)` of free conjugacy classes meeting the free ball
(since free-conjugate words map into one quotient class; merging can only
decrease, not create classes):
\[
f_{W_1}(R)\ \le\ f_{W_2}(R)\ \le\ \cdots\ \le\ c_R(F_2).
\tag{RB59.1}
\]
Therefore for fixed `R` there is a class-stabilization depth
`D_f(R)` with `f_{W_D}(R)` constant for `D>=D_f(R)`. Exact data:
- `R=8`: `155 (W2) < 913 (W3) < 1107 (W4) < 1387 (free)`;
- `R=10`: `312 (W2) < 4557 (W3) < 6665 (W4) < 9519 (free)`.
At these radii class counts have not stabilized by D4. No B5+ class counts
at fixed R are available in the roster.

### Shell status

At fixed `R>=3`,
\[
\Delta f_D(R):=f_{W_D}(R+2)-f_{W_D}(R)=\sum_{m=2}^{D}S_m(R),
\tag{RB59.2}
\]
with `S_m=E_lift+M1+M2>=0` (RB53.1). Target rows `D=2,3,4` occur at
`R0=4,6,8`; their local terms (`39`, `639`, `1914`) are not summands of one
fixed-`R` sum. A diagonal proof of RB53.2 needs simultaneous control of
radius `R` and depth `D` (or excess `e=R-2D`), including the class split
mechanism `E_lift+M1+M2`.

Class stabilization at fixed `R` would make `Delta f_D(R)` constant for
`D>=max(D_f(R),D_f(R+2))`, but does not itself bound how large that
constant is or how `D_f(2D)` grows. Thus it does not prove the diagonal
lower bound.

### Finite-state shell census

- **Odometer:** `A_split=0`, class interval growth, shell ratio `->1`;
  polynomial counterexample to any growth-free uniform shell bound.
- **Free product `C2*C2*C2` / Bellaterra:** uniform shell ratios `>1`
  (RB34), positive control.
- **Fixed-degree `d=5` tower:** positive local `S` terms in computed radii.
- **Lamplighter quotients `Q_n`:** small point/two-level fibers (`N<=8`);
  no shell-class violation found.

No finite-state exponential-word-growth shell counterexample was found.
Creating one would in particular give a finite-state group with subexponential
conjugacy growth, i.e. a T-counterexample; so this search is bounded by the
same open problem. **GOAL (B-G1):** prove RB53.2 from the local mechanisms
or produce a finite-state exponential shell counterexample.

**Audit.** RB59.1 monotonicity and boundedness are proved; the data confirm
them in computed levels. RB59.2 is the exact B10/B11 fixed-radius identity.
No finite-window extrapolation is used.

## Status mapping after B13

| Gate | B13 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | Exact `C_{W2}(X)` structure: order3499200, derived129600, abelianization [3,9], exponent180, non-solvable/non-nilpotent, 2-generated; `<X,W,V,Z>` index108. | Find longer universal commuters/lifts; centralizer ball growth subexp vs exponential; if subexp, RB45.3 forces exp Fmax |
| B-G2 / two-level fibers | Free-deficit monotonicity and stabilization depth `D_delta(R)`; if `D_delta(R)=o(R)`, all moving point fibers =1; consecutive drop bound RB58.4 | Prove sublinear stabilization depth/drop along moving radii or finite-state exponential kernel collision |
| B-G1 / shell cumulative | Class-count monotonicity and stabilization at fixed R; fixed-radius cumulative identity retained | Diagonal RB53.2 lower bound or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Exact finite-group centralizer invariants; more evidence of nontrivial centralizer structure | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB58.1/RB58.4 and RB59.1/RB59.2 are proved finite
counting/monotonicity facts. GAP centralizer invariants come from bounded
exact finite-group queries. All B13 audit checks pass
(`output/routeB13_audit.json`). No result closes B-G1..B-G4, T, or F8.
