# Route B4 report: point-fiber refinement, global class lifts, moving-level obstructions, and free-conjugacy density benchmarks

Date: 2026-12-17. Scope: Route B after Route B3. No shared docs were edited.
New files only:

- `scripts/routeB4_tower_structure.py` and `output/routeB4_tower_structure.json`
- `scripts/routeB4_fixed_degree_tower.py` and `output/routeB4_fixed_degree_tower.json`
- `scripts/routeB4_kernel_splitting.py` and `output/routeB4_kernel_splitting.json`
- `scripts/routeB4_free_benchmark.py` and `output/routeB4_free_benchmark.json`
- `scripts/routeB4_counterexamples.py` and `output/routeB4_counterexamples.json`

Labels: **PROVED** (finite algebra/counting only), **PROVED UNDER HYPOTHESES**,
**COMPUTATIONAL**, **GOAL**.

## Executive summary

1. **A sharper ball-local refinement inequality removes the residual-loss
   factor from density transfer (RB23, PROVED).** For `pi:H -> Q`, ball
   `B` with image `B'`, and point fibers `n(q)=|B cap pi^{-1}(q)|`, let
   `N=max_q n(q)`. Then `F_H(g,B) <= min(r_g,N) F_Q(pi g,B')` and, more
   importantly, `D_H(N P) >= D_Q(P)/N` for densities in class-function
   fibers of size at most `P`. If `N=1` (projection injective on the ball),
   `F_H <= F_Q` and density is preserved with no threshold loss regardless
   of how large the centralizer residual loss `r_g` is. The same transfer
   holds along a tower with product `prod N_i`. RB18's `r_g` product is
   strictly weaker than this `min(r_g,N)` statement.

2. **The exact object in P2 is the global lift maximum, not the product of
   per-step maxima (RB24, PROVED).** Define `M_{0,s}=max_D N_D`, where
   `N_D` is the number of top classes over bottom class `D`. Then
   `f_0 = sum_D N_D`, `f_0/f_s` is the average of `N_D`, and
   `f_0 <= M_{0,s} f_s <= (prod Lambda_i) f_s`. In alternating data at
   `R=10`, `prod Lambda = 549,780`, `M_{W_4,W_1}=2,270`, and average
   `f_4/5=1,333`; the product overcounts the tight global bound by 242x.
   P2 with global `M` is strictly weaker than the `prod Λ_i` version; it
   implies rate preservation/SD, while the average ratio `f_0/f_s` is
   the exact average rate-preservation quantity (audit clarification).

3. **Finite-state constraints do not force subexponential `prod Lambda_i` or
   `M` (RB25, COMPUTATIONAL + PROVED obstruction).** The fixed-local-degree
   `d=5` recursion is a genuine two-state finite-state automaton tower and
   reproduces the alternating pattern: at `R=10`, `N=1` for
   `W_4 -> W_3` while `Lambda=16`, global `M=701`, product `42,880`.
   Target ratios and RB16 diagnostics match the alternating tower. Moving
   bottom levels with a lower class rate make the ratio and `M` grow
   exponentially; controlling `M` is therefore equivalent to proving rate
   preservation/SD, not a consequence of bounded degree or finite states.

4. **A direct shell proof must account for both new quotient classes and
   splitting over old quotient classes (RB26, PROVED bookkeeping).** At
   target `m=2` (`W_2`, R=4->6), the quotient `W_1=A_5` is saturated
   (`Delta_Q=0`), and all 39 new top invariants are splitting over old
   quotient classes. At `m=3`, `Delta_Q=100`, 355 new classes split over
   old quotient classes; at `m=4`, `Delta_Q=3644`, 1,208 split over old
   classes. No fixed short suffix gives an injection on canonical class
   representatives (best ratio 0.915 at `m=4`), so a direct construction
   must use the wreath/local invariant, not a fixed multiplication map.
   Positive-density level sets suffice; sparse `m_j=j^2` gives only
   `exp(O(sqrt R_j))`, so density-zero subsequences are provably
   insufficient for the RB8 bootstrap.

5. **Free-group conjugacy balls give a sharp density benchmark and expose
   the exact missing hypothesis (RB27, PROVED/COMPUTATIONAL).** In a free
   group with symmetric rank-2 ball, a `1-o(1)` fraction of ball elements
   has polynomial conjugacy-ball fiber. The proof counts cyclic reduction
   and short conjugators. It applies to a quotient only under a strong
   **free-conjugacy relation** hypothesis (short-conjugator/free
   conjugacy reflection on the ball); girth alone is insufficient because
   long conjugators can relate short words through long relators. Exact
   data: at `R=10` free classes=9,519, max fiber=162, mass in fibers<=40
   is 0.894; `W_4` has 6,665, 610, 0.702. The relation deficit in the ball
   is only 136/118,097, showing that moderate short relations do not
   immediately destroy the T-safe regime.

6. **The algebraically exact residual-loss audit gives an explicit family
   where RB18 is exponentially loose (RB28, PROVED).** For
   `H_d=(F_2)^d semidirect C_q` with fixed-point-free `T` of order `q`,
   `r_t=|K|=2^d` can be arbitrarily large while the radius-1 ball point
   fiber is `N=2` and the actual class fiber of `t` is 1. RB15/RB23 gives
   the exact bound 1, whereas RB18 gives `2^d`. In injective regimes
   (`N=1`) centralizer genericity is unnecessary for density transfer:
   only the ball point multiplicity `N_i` and its kernel-word control
   matter.

No claim below proves B-G1..B-G4, T, or F8. The new rigorous content is
RB23 (refinement/density transfer), RB24 (global lift exact sandwich and
P2 reformulation), the bookkeeping in RB26, conditional free-density
lemma RB27, and the exact obstructions/counterexamples in RB25/RB28.

---

## RB23 — Ball-point fiber reduction and refinement density transfer — PROVED

Let `pi:H -> Q` be a surjection of finite groups, let `B subset H` be finite
and nonempty, and put `B'=pi(B)`. For `q in B'` define
\[
n_B(q)=|B\cap\pi^{-1}(q)|,\qquad N_B=\max_{q\in B'} n_B(q).
\]
Write `F_H(g,B)=|B\cap[g]_H|` and
`F_Q(\bar g,B')=|B'\cap[\bar g]_Q|`.

### Pointwise bound

For every `g in H`, with `D=[pi g]_Q` and `r_g` as in RB14,
\[
F_H(g,B)\ \le\
\sum_{q\in D\cap B'}\min(r_g,n_B(q))\ \le\
\min(r_g,N_B)\,F_Q(\pi g,B')\ \le\ N_B\,F_Q(\pi g,B').
\tag{RB23.1}
\]
Proof: RB14 gives `|[g]_H cap pi^{-1}(q)|=r_g` for every `q in D`, and
obviously the number of ball points over `q` is at most `n_B(q)`; summing
over `q in D cap B'` proves the first inequality. The remaining bounds are
immediate because `min(r_g,n_B(q))<=min(r_g,N_B)<=N_B` and there are
`F_Q(pi g,B')` terms. QED.

Thus RB23 strictly sharpens RB18: RB18 retains only `r_g`, while (RB23.1)
uses `min(r_g,N_B)`. In particular, when `pi` is injective on `B`, one has
`n_B(q)=1`, so
\[
\boxed{\ F_H(g,B)\ \le\ F_Q(\pi g,B')\ }
\tag{RB23.2}
\]
with no residual-loss factor at all.

### Density transfer

For a class function invariant on `Q`, let
\[
D_Q(P)=\frac{|\{q\in B': F_Q(\pi q,B')\le P\}|}{|B'|}.
\]
Let `E` be the set of such good quotient points and `S` its preimage in `B`.
Every `x in S` has `F_H(x,B)<=N_B P` by (RB23.1), while
\[
|S|=\sum_{q\in E}n_B(q)\ge |E|,\qquad |B|\le N_B |B'|.
\]
Therefore
\[
\boxed{\ D_H(N_B P)\ \ge\ \frac{D_Q(P)}{N_B}.\ }
\tag{RB23.3}
\]
If `pi` is injective on `B` (`N_B=1`), then
\[
\boxed{\ D_H(P)\ \ge\ D_Q(P)\quad\text{for every }P.}
\tag{RB23.4}
\]
So refinement of conjugacy partitions under an injective ball projection
can only increase the density in fibers of size at most `P`.

### Tower version

For a finite surjection tower
`G_{i-1}->G_i` with balls `B_i=pi_i(B_{i-1})`, put
\[
N_i=\max_{q\in B_i}|B_{i-1}\cap\pi_i^{-1}(q)|.
\]
Iterating (RB23.1) yields, pointwise,
\[
F_{G_0}(g,B_0)\ \le\
\Bigl(\prod_{i=1}^{s}\min(r_{g_i},N_i)\Bigr)
F_{G_s}(\pi g,B_s),
\tag{RB23.5}
\]
and iterating (RB23.3) yields
\[
\boxed{\
D_{G_0}\Bigl(\Bigl(\prod_{i=1}^s N_i\Bigr)P\Bigr)\ \ge\
\frac{D_{G_s}(P)}{\prod_{i=1}^s N_i}.
\ }
\tag{RB23.6}
\]
When every projection is injective on its ball, all `N_i=1` and (RB23.6)
becomes `D_{G_0}(P) >= D_{G_s}(P)`: density at the bottom transfers
upward with the same threshold and no centralizer loss.

### Kernel and ball-size criteria for `N_i`

Let `K=ker pi`. For `q=pi(x_0)` with `x_0 in B_R`, the map
`x |-> x x_0^{-1}` injects `B_R cap pi^{-1}(q)` into
`K cap B_{2R}(H)`. Hence
\[
\boxed{\ N_i(R)\le |K_i\cap B_{2R}(G_{i-1})|.\ }
\tag{RB23.7}
\]
In particular `N_i(R)=1` whenever `K_i` has no nonidentity element of word
length `<= 2R` (kernel girth `>2R`). A purely cardinal bound is
\[
\boxed{\ N_i(r)\le |B_r(G_{i-1})|-|B_r(G_i)|+1,\ }
\tag{RB23.8}
\]
because the `|B_r(G_i)|` nonempty point fibers sum to `|B_r(G_{i-1})|`;
if the maximum is `M`, at least `|B_r(G_i)|-1` other fibers are `>=1`.

### Computational confirmation (`output/routeB4_tower_structure.json`)

Alternating tower, point fibers to the immediate quotient:

| level | R=4: N, mass<=4R | R=6 | R=8 | R=10 |
|---|---:|---:|---:|---:|
| `W_2 -> W_1=A_5` | N=5, .758 | N=27, .452 | N=216, .163 | N=1452, .032 |
| `W_3 -> W_2` | N=2, 1.000 | N=5, .926 | N=11, .690 | N=32, .481 |
| `W_4 -> W_3` | N=1, 1.000 | N=1, .933 | N=1, .803 | N=1, .702 |

At `W_4 -> W_3`, `N=1` through `R=10` (ball sizes both 13,121 at `R=8`
and 117,961 at `R=10`), and the mass in `<=4R` fibers increases monotonically
from the quotient `W_3` to `W_4`: `.690 -> .803` at `R=8`, `.481 -> .702`
at `R=10`, exactly as predicted by (RB23.4). Fixed-degree `d=5` data show
the same: at `R=10`, `W_4 -> W_3` has `N=1` and mass `.243` at `W_3`
vs `.315` at `W_4`.

The kernel-injection certificate `output/routeB4_kernel_splitting.json`
confirms (RB23.7) computationally: BFS on `W_4` through `R=10` gives 82
short collision relators (40 up to cyclic shift; 2 of length 18, 38 of
length 20). All evaluate to the identity in `W_5` and `W_6`. Hence the
projections `W_5->W_4` and `W_6->W_5` are injective on the radius-10 ball,
so the corresponding `N_i` equal 1 through `R=10`.

**Audit.** All inequalities are finite counting. `r_g` is finite because
levels are finite. If a computed invariant is coarser than actual classes,
its fiber contains actual class fibers, so a small invariant fiber still
certifies small actual class fiber (density statements remain sufficient
lower bounds). `N_i` is computed from the exact permutation projection map,
not from class invariants.

---

## RB24 — Global class-lift maximum and the exact content of P2 — PROVED

Let `G_0->G_1->...->G_s` be finite surjections, `B_0` finite with images
`B_i`, and for a bottom class `D` met by `B_s` let `N_D` be the number of
`G_0`-classes meeting `B_0` whose projection is `D`. Put
\[
M_{0,s}(B_0)=\max_{D} N_D,\qquad
\Lambda_i=\max_{E\in\mathrm{Cl}(G_i),\,E\cap B_i\neq\varnothing}
\#\{C\in\mathrm{Cl}(G_{i-1}): C\cap B_{i-1}\neq\varnothing,\ \pi_i(C)=E\}.
\]
Then exactly
\[
\boxed{\ f_{G_0}(B_0)=\sum_{D}N_D,\quad
\frac{f_{G_0}(B_0)}{f_{G_s}(B_s)}=\frac1{f_{G_s}}\sum_D N_D,\quad
f_s\le f_0\le M_{0,s} f_s,\ }
\tag{RB24.1}
\]
and
\[
\boxed{\ M_{0,s}\ \le\ \prod_{i=1}^s\Lambda_i\ \le\ \prod_{i=1}^s L_i.\ }
\tag{RB24.2}
\]
Proof: Every top class over `D` contributes one leaf; `N_D>=1` for every
met `D`; the average identity is immediate; a maximal path down the tree
has at most the product of the per-level maximal branchings. QED.

### Tightened P2

If along moving levels `s=s(R)` one has
`f_{G_0}(B_R)>=e^{cR}` and `M_{0,s(R)}(B_R)<=e^{o(R)}`, then
\[
\boxed{\ f_{G_{s(R)}}(R)\ \ge\ \frac{e^{cR}}{e^{o(R)}}=e^{(c-o(1))R},\ }
\tag{RB24.3}
\]
giving SD(`c/2`) by thinning and RB7/RC2. The hypothesis with
`prod Lambda_i<=e^{o(R)}` implies this because of (RB24.2), so replacing
the product by `M_{0,s}` strictly weakens P2.

**Tautology/obstruction audit.** (i) Since `M_{0,s}>=f_0/f_s`, the
condition `M_{0,s}<=e^{o(R)}` is a worst-case rate-preservation condition;
it is not implied by exponential word growth. (ii) It is stronger than
`f_0/f_s<=e^{o(R)}` because of rare bottom classes carrying many top
classes. (iii) Conversely the average `f_0/f_s` itself is not controlled
by `prod Lambda_i`: per-step maxima may be attained over incompatible
intermediate classes. An explicit two-level partition tree with max
branching `K` at different branches has `M=K` but `prod Lambda=K^2`
(`output/routeB4_counterexamples.json`).

### Computed lift tables — COMPUTATIONAL (invariant-class level)

Alternating tower, fixed segment `W_4 -> W_3 -> W_2 -> W_1`:

| R | f(W4) | f(W3) | f(W2) | f(W1) | step Lambdas 4->1 | product | global M_{4,1} | average f4/f1 |
|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 4 | 37 | 37 | 16 | 5 | 1,8,5 | 40 | 10 | 7.4 |
| 6 | 187 | 174 | 55 | 5 | 2,16,23 | 736 | 62 | 37.4 |
| 8 | 1107 | 913 | 155 | 5 | 7,35,66 | 16,170 | 355 | 221.4 |
| 10 | 6665 | 4557 | 312 | 5 | 35,119,132 | 549,780 | 2,270 | 1,333.0 |

Product/global overcount at `R=10` is `242.19x`; product/average is `412.4x`.
Fixed-degree `d=5` at `R=10`: `f(W4)=1684`, `f(W3)=1375`, `f(W2)=176`,
`f(W1)=5`, step `Lambda=16,40,67`, product `42,880`, global `M=701`,
average `336.8` (overcount `61.2x`).

**Audit on finite-state consequences.** Finite-state/bounded-degree axioms
do not bound `M` or `prod Lambda_i`. In the fixed-degree tower above,
`W_4->W_3` has `N=1` and `Lambda=16`; the class splitting is real despite
injective group ball projection. If a moving bottom level has class rate
`c'<c`, then `M>=f_0/f_s>=e^{(c-c')R}`. Thus subexponential `M` is
literally the assertion that the moving quotient has the same exponential
class rate as the top (up to `o(R)`); finite-state constraints alone do not
supply that. Conversely, if no top rate is assumed, subexponential `M`
cannot manufacture rate either.

---

## RB25 — Moving-level and finite-state obstructions — PROVED / COMPUTATIONAL

### A genuine finite-state bounded-degree tower

For fixed `d`, the recursion used in `routeB4_fixed_degree_tower.py` is a
two-state Mealy automaton on a `d`-ary rooted tree: with root permutations
`a,b in A_d` (`a=(0 1 2)` and `b` a `d`-cycle/long cycle), its states
`X=(X,1,...,1)a` and `Y=(Y,...,Y)b` satisfy at every level exactly the
same level quotients `W_m^{fix}` used in the data. For `d=5`, both root
permutations are even and generate `A_5`. Thus the fixed-degree data are
not merely finite-group data; they come from a finite-state automaton group
of bounded alphabet and finite state set.

### Target-radii data (`d=5` finite-state tower, COMPUTATIONAL)

| m | model | R=2m -> 2m+2 | f ratio | quotient ratio q | Lambda_top(R) | RB16 lower `1+(q-1)/Lambda` |
|---:|---|---|---:|---:|---:|---:|
| 2 | `W_2^{fix}` | 4 -> 6 | 17 -> 44, 2.588 | 1.000 (`W_1` sat.) | 5 | 1.000 |
| 3 | `W_3^{fix}` | 6 -> 8 | 67 -> 314, 4.687 | 2.523 | 4 | 1.381 |
| 4 | `W_4^{fix}` | 8 -> 10 | 337 -> 1684, 4.997 | 4.379 | 4 | 1.845 |

These reproduce the alternating pattern (ratios 3.44, 5.25, 6.02 and RB16
lower bounds 1.114, 1.570 for alternating `m=2,3,4`). In both models the
base `W_1=A_5` is saturated, so the quotient-descent proof dies at `m=2`.

### Moving-bottom rate mismatch

Fixed-degree `d=5`, at R=10: `f(W4)=1684`, `f(W3)=1375`, `f(W2)=176`,
`f(W1)=5`. Rates `(1/R)log f` are `.743, .723, .516, .161`; the top to
`W2` class ratio is 9.57 (it was 2.83 at R=8 and 1.52 at R=6), and the
two-step product `Lambda=16*40=640`. Alternating at R=10: top/`W2` ratio
`6665/312=21.36` vs 7.14 at R=8 and 3.40 at R=6, with two-step product
`35*119=4165`. Thus along moving bottoms the global lift multiplicity is
already numerically exponential in the computed range. This is evidence
against any assertion that finite-state structure forces subexponential
`prod Lambda_i`; it is not a proof for all R.

**Exact obstruction (audit-corrected).** Proving `M_{0,s(R)}(R)<=e^{o(R)}`
for a moving bottom with top rate `c` **implies** (via
`M>=f_0/f_s`) `f_s(R)>=e^{(c-o(1))R}`, i.e. SD/rate preservation. The
converse does not follow: `f_s>=e^{cR}` only controls the average
`f_0/f_s`, not the worst-case `M`. Thus subexponential `M` is a
sufficient worst-case rate-preservation condition, strictly stronger
than average SD; no proof of T from finite-state hypotheses without a
separate rate argument can bypass this.

---

## RB26 — Direct shell decomposition, suffix diagnostics, and positive-density sharpness — PROVED / COMPUTATIONAL / GOAL

### Exact old/new split decomposition

Let `Inv_H` be a class-function invariant refining a projected quotient
invariant `Inv_Q` (e.g. the recursive invariant of `W_m` and its quotient
`W_{m-1}`), and let `B subset B'`. Partition the new `Inv_H`-values met by
`B'` into:

- `A_new`: those whose `Inv_Q` value is new at `B'`;
- `A_split`: those whose `Inv_Q` value was already met at `B`.

Then exactly
\[
\boxed{\ f_H(B')-f_H(B)=A_{\rm new}+A_{\rm split},\qquad
A_{\rm new}\ge f_Q(\pi B')-f_Q(\pi B).\ }
\tag{RB26.1}
\]
RB16 only used the second lower bound on `A_new`; it says nothing about
`A_split`, which is the entire source of growth when the quotient is
saturated.

Alternating target shells (COMPUTATIONAL, invariant classes):

| m | shell | Delta_Q (new quotient classes) | total new top | A_new (over new quotient) | A_split (over old quotient) |
|---:|---|---:|---:|---:|---:|
| 2 | 4 -> 6 | 0 (`W1` saturated) | 39 | 0 | 39 |
| 3 | 6 -> 8 | 100 | 739 | 384 | 355 |
| 4 | 8 -> 10 | 3644 | 5558 | 4350 | 1208 |

Thus:
- at `m=2`, a quotient-descent proof has literally zero input;
- at `m=3,4`, `A_split` is still substantial (48% and 22% of new classes);
- `A_new` exceeds `Delta_Q` because several top classes can lift one new
  quotient class (384 vs 100; 4350 vs 3644), so even for new quotient
  classes the class-lift multiplicity matters.

A direct top-level proof of B-G1 therefore has to prove one of:
\[
A_{\rm split}\ge (p-1)f_H(B_R)
\quad\text{or}\quad
A_{\rm new}+A_{\rm split}\ge (p-1)f_H(B_R)
\tag{RB26.2}
\]
without first descending through saturated small levels. This is the
precise GOAL formulation.

### Fixed-suffix injection diagnostic

Canonical shortest BFS representatives were selected for every old class,
and right-multiplied by fixed two-letter suffixes in `{X,Y,Xi,Yi}^2`.
No fixed suffix gives an injection or even ratio 1 in the data:

| shell | old classes | best single suffix | distinct images | ratio to old |
|---|---:|---|---:|---:|
| `W3`, 6->8 | 174 | `XX` | 154 | .885 |
| `W4`, 8->10 | 1107 | `XX` | 1013 | .915 |

At `W4`, 8->10, `XY` gives 943, `XYi` 921, `YXi` 511. The union of all 16
suffixes gives more than old classes (for `W3` 6->8 it gave 676 distinct
images, new beyond old 502), but the construction depends on the choice of
representative in each class and is not a class-function; it cannot be
turned into a general injection without controlling conjugacy collisions.
This rules out the simplest fixed-suffix proof and localizes the GOAL to
the wreath/local invariant refinement.

### Positive-density sharpness

Suppose a shell/split bound `(RB26.2)` is proved only for a set `M` of levels
with positive lower density `rho>0` (`|M cap [1,N]| >= rho N` eventually).
Then induction with level monotonicity gives
`f_{W_m}(2m)>=p^{rho m}` along `M`, hence exponential diagonal growth at
rate `rho log p / 2`, and RB7/RB8 promotes to all radii. If instead
`M={j^2}`, even though `m_{j+1}<=4m_j`, one obtains only
`p^j = exp(O(sqrt(R_j)))`, which is subexponential in `R_j`. Thus positive
level density is a sharp threshold for this bootstrap; sparse superlog
subsequences cannot suffice.

---

## RB27 — Free conjugacy-ball density benchmark and short-conjugator obstruction — PROVED UNDER HYPOTHESIS / COMPUTATIONAL

### Free group theorem (unconditional in the free group)

Let `F_r` have the standard symmetric rank-`r` generating set (`q=2r`
letters, inverse pairs). For `w in B_R(F_r)` of reduced length `ell`, let
`m` be the length of its cyclic reduction and `t=(ell-m)/2` the removed
prefix/suffix length. The number of reduced words of length `ell=m+2t`
with cyclic-reduction length `m` is at most
`C (2r-1)^t * C' (2r-1)^m` (choose the removed prefix `u` and cyclically
reduced core). Comparing with the shell count `q(2r-1)^{ell-1}` gives a
fraction `O((2r-1)^{-t})`. Hence, for `L=ceil(log_{2r-1} R)`, a
`1-O(1/R)` fraction of the ball has `t<L` and `ell>=R-2L`, so
`m>=R-4L`.

For such an element `x`, every free conjugate in `B_R` has the form
`u c' u^{-1}` with `c'` a cyclic rotation of its cyclically reduced core
(`m<=R` choices) and reduced conjugator length
`|u|<=(R-m)/2<=2L`. There are at most
`C(2r-1)^{2L}=O(R^2)` such conjugators, so
\[
|B_R(F_r)\cap [x]|\ \le\ R\cdot C(2r-1)^{2L}=O(R^3).
\tag{RB27.1}
\]
Thus a `1-O(1/R)` fraction of `B_R(F_r)` lies in conjugacy fibers of size
`poly(R)`.

### Quotient transfer hypothesis

For a quotient `pi:F_r->G`, the above bound transfers to the radius-`R`
ball in `G` if the conjugacy partition of `B_R(G)` is the image of the free
partition, i.e. distinct reduced words of length `<=R` remain distinct and
two ball elements are `G`-conjugate only when their reduced lifts are
`F_r`-conjugate with a short conjugator controlled by the cyclic
reduction. Call this the **free-conjugacy ball hypothesis** at radius `R`.
Under it, free poly-fiber density transfers to `G` and RB27 proves the
required T-density at that radius. This is PROVED UNDER HYPOTHESIS.

**Why girth/injectivity radius alone is insufficient.** A quotient with no
relator of length `<=2R` ensures ball words are distinct, but does not
prevent a long conjugator `h` from relating two short words through a long
relator `h x h^{-1} y^{-1}`. Long conjugators can only enlarge class
fibers. Therefore Route B needs either a conjugacy-reflection/short-
conjugator bound or direct control via RB23's point fibers `N_i`; word
girth alone does not supply it. In the alternating tower the shortest
relations have length 9, so the free-conjugacy hypothesis fails for
`R>=5`; RB22 already shows fixed-radius relation data cannot repair this.

### Computed free-vs-tower benchmark (COMPUTATIONAL)

| R | model | ball | classes/invariants | E[1/F] | max fiber | mass <=4R |
|---:|---|---:|---:|---:|---:|---:|
| 8 | free `F_2` | 13,121 | 1,387 | .1057 | 54 | .934 |
| 8 | `W_4` | 13,121 | 1,107 | .0844 | 152 | .803 |
| 10 | free `F_2` | 118,097 | 9,519 | .0806 | 162 | .894 |
| 10 | `W_4` | 117,961 | 6,665 | .0565 | 610 | .702 |

The actual ball deficit at `R=10` is only 136 elements (the first deficit
appears at `R=9`), yet class merging already raises max fiber from 162 to
610 and lowers mass in `<=40` fibers from .894 to .702. The `W_4` uniform
target still retains 70% mass in fibers `<=4R`, far inside the T-safe
regime, but the trend shows that relation/class merging is the quantity a
direct proof must control.

---

## RB28 — Residual-loss counterexample and corrected density package — PROVED / COMPUTATIONAL

### Exact semidirect counterexample to RB18-only use

Let `K=F_{2^d}` (additive), let `T` be multiplication by an element of
order `q` in `F_{2^d}^*` with `T-I` invertible, and put
`H=K semidirect C_q=<t>`. Then `H` is 2-generated (by `t` and one vector),
`C_K(t)=0`, and for `g=t`,
\[
r_t=\frac{|K|\,|C_{C_q}(1)|}{|C_H(t)|}=\frac{2^d q}{q}=2^d.
\]
On the radius-1 ball with symmetric generators `{t,t^{-1},k,k^{-1}}`,
the point projection to `C_q` has `N=2` and the actual class fiber of `t`
is 1. RB18 gives `r_t F_Q=2^d`; RB15/RB23 gives
`min(r_t,N)F_Q=1`. Exact checks:

| d | q | |K| | |H| | N at R=1 | class fiber of t at R=1/R=2 | RB18 bound | RB23 bound R1/R2 |
|---:|---:|---:|---:|---:|---|---:|---|
| 2 | 3 | 4 | 12 | 2 | 1 / 3 | 4 | 1 / 3 |
| 4 | 5 | 16 | 80 | 2 | 1 / 3 | 16 | 1 / 3 |

(`output/routeB4_counterexamples.json`; `T^q=1`, no nonzero fixed vector
verified exactly.) This shows centralizer residual loss can be arbitrary
while the ball-local bound is tiny. In the injective-ball regime `N=1`,
RB23 discards `r_g` completely.

### Density package P3'

Suppose along moving levels `s=s(R)` there is a density statement at the
bottom quotient:
\[
D_{G_s}(P(R))\ \ge\ e^{-\delta R},\qquad P(R)=\operatorname{poly}(R),
\]
and the ball-point fiber product satisfies
`prod_{i=1}^s N_i(R) <= e^{o(R)}`. Then RB23.6 gives at the top
\[
D_{G_0}\Bigl(P(R)\prod_i N_i(R)\Bigr)\ \ge\
e^{-(\delta+o(1))R}.
\]
The new threshold is still `poly(R)\cdot e^{o(R)}=e^{o(R)}`; to apply RB9
one needs it to be `poly(R)` (or absorb `e^{o(R)}` into `delta`; any
`delta<beta_0` still works if `o(R)` is small compared with the margin
`beta_0-delta`). If
`delta<beta_0=\limsup (\log|B_R(G_0)|/R)`, RB9 yields
`f_{G_0}(B_R)>=e^{(beta_0-delta-o(1))R}`. This is PROVED UNDER HYPOTHESES.

**Comparison.** Compared with RB18's residual-loss product `prod r_{g_i}`,
P3' uses `prod N_i`; comparison is by `min(r_g,N)` and avoids all
centralizer-genericity hypotheses when projections are injective. Compared
with RB3's package P3 (density directly at the top), P3' allows density to
be proved at a moving intermediate level and transferred upward. Exact
obstructions:
- if `N_i` is exponential at some steps, the transfer can lose the entire
  exponential rate;
- if the chosen bottom is fixed/saturated, `beta_s->0` and the bottom
  class rate vanishes, even though `N_i=1` may hold at the top;
- RB22's finite-window obstruction prevents bounding `N_i` beyond the
  computed radius from fixed-radius data.

---

## Explicit obstruction checklist

1. **Base saturation.** `W_1=A_5` has 5 classes for `R>=3`, so quotient
   descent at `m=2` sees `Delta_Q=0`. Any all-level descent hits a saturated
   finite level. Workaround must be split-shell (RB26.2), density (RB23/RB27),
   or direct local invariant construction.
2. **Fixed suffix maps.** No single short right suffix injects old classes
   into the next shell (best ratio .915); maps are representative-dependent.
3. **Product overcount.** Per-level maximum products overcount global lift
   multiplicity by 242x at alternating R=10; global `M` is the exact
   worst-case object and still only gives a rate-preservation criterion.
4. **Finite-state rate mismatch.** Fixed-degree finite-state tower has
   moving top/bottom ratio growing 1.52 -> 2.83 -> 9.57 (W4/W2 at R6/8/10);
   finite-state axioms do not force subexponential `M`.
5. **Residual loss.** `r_t=2^d` while ball point multiplicity `N=2` in the
   exact semidirect family; RB18 is exponentially loose, RB23 is tight.
6. **Girth is not conjugacy reflection.** Free ball at R=10 has max fiber
   162 vs `W_4`'s 610 even though only 136/118,097 words are missing;
   long conjugators can merge classes without short relators.
7. **Sparse levels.** Growth at `m_j=j^2` yields only `e^{O(sqrt R)}`;
   positive density is sharp for the RB8 bootstrap.
8. **Computation scope.** Invariant counts match all published alternating
   rows through R=10 but are exact separator values in the enlarged wreath
   model; if not identified with actual classes, they are lower bounds and
   RB16/Lambda diagnostics are on invariant classes. Kernel-injection and
   point-fiber `N_i` results use exact permutation group elements and do
   not rely on completeness.

## Status mapping

| Route B gap | New rigorous content | New computations | Remaining exact obstruction / GOAL |
|---|---|---|---|
| Direct radius growth `f_{W_m}(2m+2)>=p f_{W_m}(2m)` | RB26 split-shell identity and criterion (RB26.2); positive-density threshold sharpness | Target split table `A_new/A_split`; suffix maps show no fixed-suffix injection; fixed-degree finite-state reproduces growth | No uniform proof of `A_split` or local-refinement shell bound; base saturation persists |
| Moving-level `Lambda_i` / P2 | RB24 global lift `M`, exact average identity, `M<=prod Lambda`, P2_global; finite-state rate-preservation tautology | Alternating and fixed-degree product-vs-global tables; moving-ratio trends; relation-lift W5/W6 injectivity R=10 | Proving subexponential moving `M` is equivalent to rate preservation/SD; bounded degree/finite-state alone insufficient |
| Typical-fiber density / centralizer | RB23 point-fiber `min(r_g,N)` and density transfer; RB27 free conjugacy density lemma; RB28 P3' | Densities increase under `N=1`; free benchmark vs W4; semidirect `r_t` vs `N` counterexample; kernel girth R=10 | Need short-conjugator/free-conjugacy control or subexp `prod N_i` at moving levels; girth/injectivity alone insufficient; RB22 blocks fixed-window transfer |

**Audit conclusion.** RB23, RB24 and the algebraic parts of RB25/RB26/RB28
are finite deterministic counting/algebra. RB27's free-group bound is
proved unconditionally for free groups and transfers only under the stated
free-conjugacy hypothesis. All numerical tower, free, fixed-degree and
relation data are exact computations within the stated models and radii;
none closes B-G1..B-G4, T, or F8.
