# Route B14 report: length-13 commuters, kernel-girth stabilization, and diagonal class-stabilization criterion

Date: 2026-12-17. Scope: Route B after Route B13. No shared docs were edited.
New files only:

- `scripts/routeB14_search_R13.py` and `output/routeB14_search_R13.json`
- `scripts/routeB14_R13_sections.py` and `output/routeB14_R13_sections.json`
- `scripts/routeB14_R13_subgroups.py` and `output/routeB14_R13_subgroups.json`
- `scripts/routeB14_kernel_girth.py` and `output/routeB14_kernel_girth.json`
- `scripts/routeB14_audit.py` and `output/routeB14_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant/ball data retain the
B4-B13 caveat. Permutation DFS, section computations, subgroup GAP size
queries, and kernel-girth intervals are exact finite computations.

## Executive summary

1. **New length-13 commuters exist and are universal through `W_6`
   (RB60, COMPUTATIONAL/CONDITIONAL).** A memory-light DFS over all
   `4*3^12=2,125,764` reduced length-13 words in `W_2` finds:
   - `804` commuter word instances with `X`;
   - `49` distinct commuting permutations represented at length 13;
   - `4` words outside `<X,W,V,Z>`, forming two inverse pairs of distinct
     permutations.
   All four direct-commute with `X` in `W_1..W_6`; their commutator
   `[X,w]` has stable freely-cancelling local sections through `D=40`
   (special counts stabilize at 8). Thus they are all-depth candidates
   (proved conditional on the same finite transducer stability that held
   for `W,V,Z`).

2. **Length-13 commuters cut the centralizer subgroup index from 108 to 3,
   showing that new directions continue beyond length 12 (RB60,
   COMPUTATIONAL / GAP).** In `W_2`, bounded GAP size queries give:
   \[
   |\langle X,W,V,Z\rangle|=32,400\quad(\text{index }108\text{ in }C),
   \]
   \[
   |\langle X,W,V,Z,R_{13}^{(1)}\rangle|=194,400\quad(\text{index }18),
   \]
   \[
   |\langle X,W,V,Z,R_{13}^{(1)},\ldots,R_{13}^{(4)}\rangle|
   =1,166,400\quad(\text{index }3).
   \]
   The full centralizer has order `3,499,200`. Since all reduced words of
   length `<=13` have been enumerated, any further independent direction
   filling the remaining index-3 gap requires word length `>=14` in `W_2`.
   Centralizer ball growth is still unresolved: short directions now appear
   at consecutive lengths 10, 11, 12, 13; if a bounded number continue per
   length, collective growth is subexponential and RB45.3 forces exponential
   max class fibers. Proving such a bound or finding exponential centralizer
   growth remains **GOAL**.

3. **Deficit stabilization is exactly controlled by kernel girths
   (RB61, PROVED + COMPUTATIONAL).** Let `g_D` be the minimal word length of
   a nonidentity element in `ker(W_D -> W_{D-1})`. Then for every `R>=1`,
   \[
   \boxed{\ |B_R(W_D)|>|B_R(W_{D-1})|\quad\Longleftrightarrow\quad g_D\le 2R.\ }
   \tag{RB61.1}
   \]
   Consequently the free-deficit stabilization depth `D_delta(R)` is the
   last depth `D` with `g_D<=2R`. Exact ball comparisons for `R<=10` give
   `g_2 in {3,4}`, `g_3 in {5,6}`, and `g_4,g_5,g_6>20`. Thus stabilization
   at depth 3 for `R<=10` is explained precisely: `g_D>20>=2R` for
   `D=4,5,6`. A structural lower bound `g_D` growing faster than linearly in
   `D` (for example exponentially) would prove `D_delta(R)=o(R)` and solve
   the moving point-fiber problem B-G2. No such lower bound is yet proved.

4. **A diagonal class-stabilization hypothesis implies the B-G1 shell bound
   (RB62, PROVED UNDER HYPOTHESES).** Class counts `f_{W_D}(R)` are
   nondecreasing in `D` and bounded by the free class count `c_R(F_2)`, so
   they stabilize at a depth `D_f(R)`. If
   `D_f(R)=o(R)` along even radii, then for large `D`,
   `f_{W_D}(2D)=c_{2D}` and `f_{W_D}(2D+2)=c_{2D+2}`; the free shell ratio
   theorem RB34 then gives
   \[
   \frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}
   =\frac{c_{2D+2}}{c_{2D}}\ge 1+c_0>1,
   \]
   proving diagonal shell growth RB53.2. Exact class data at R8/R10 show
   stabilization has not occurred by D4 (`1107<1387`, `6665<9519`), so
   `D_f(8),D_f(10)>4`. Proving `D_f(R)=o(R)`, or finding a finite-state
   exponential-growth shell counterexample, remains **GOAL**.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved statements are
the kernel-girth equivalence RB61.1 and the conditional diagonal criterion
RB62; the R13 commuters and subgroup sizes are exact finite computations.

---

## RB60 — Length-13 commuters and centralizer subgroup indices — COMPUTATIONAL / CONDITIONAL / GOAL

### Exact length-13 DFS

`routeB14_search_R13.py` performs a memory-light DFS over all freely reduced
words of exact length 13 in the symmetric generating set
`{X,Y,X^{-1},Y^{-1}}` of `W_2` (2,125,764 words). For each word it tests
exact commutation with `X`, records unique commuting permutations, and
checks membership in the subgroup `<X,W,V,Z>` (order 32,400).

Results:

| quantity | value |
|---|---:|
| reduced length-13 words checked | 2,125,764 |
| commuter word instances | 804 |
| distinct commuting permutations represented | 49 |
| words outside `<X,W,V,Z>` | 4 |
| distinct outside permutations | 4 (two inverse pairs) |
| runtime (single nice'd process) | 12.5 s |

The four outside words are
\[
\begin{aligned}
u_1&=[1,0,1,2,2,3,2,2,1,2,2,3,3],\\
u_2&=[1,1,0,0,3,0,0,1,0,0,3,2,3],\\
u_3&=[1,1,0,0,3,2,1,0,0,3,0,0,3],\\
u_4&=[1,2,2,1,2,2,3,0,1,2,2,3,3].
\end{aligned}
\]
The earlier BFS to radius 12 found 27 commuters; all words of length `<=12`
were already covered. Length 13 is therefore the first level adding
independent directions beyond `X,W,V,Z`.

### Cross-depth commutation and sections

Direct exact permutation tests for all four words give commutation with `X`
in `W_1,W_2,W_3,W_4,W_5,W_6`. The section verifier
(`routeB14_R13_sections.py`) forms each `U_i=[X,u_i]`, computes the
suffix-preimage special set and local `A_{D+4}` token sequences for
`D=2..40`, and finds:
- special counts `[5,7,8,8,8,...]` for `u_1,u_2` and `[4,8,8,8,...]`
  for `u_3,u_4` (stabilizing at 8 from `D=4` onward);
- every local token word freely reduces to the empty word;
- token schedules are identical to `D=6` for all `D=6..40`.

Thus the same finite-transducer induction pattern applies; the all-`D`
commutation is **PROVED UNDER THE R13 STABILITY INVARIANT** verified to
`D=40` (directly exact in `W_1..W_6`), not yet with explicit symbolic depth
rules as was done for `V,Z`.

### Subgroup indices — bounded GAP queries

Using the exact permutations in `W_2`, bounded GAP size queries
(`routeB14_R13_subgroups.py`, timeout 40 s) give:
\[
\begin{array}{c|r|r}
\text{subgroup} & \text{order} & [C:\text{subgroup}]\\ \hline
\langle X,W,V,Z\rangle & 32,400 & 108\\
\langle X,W,V,Z,u_1\rangle & 194,400 & 18\\
\langle X,W,V,Z,u_1,u_2,u_3,u_4\rangle & 1,166,400 & 3
\end{array}
\]
where `|C|=3,499,200` (B13). A single new length-13 direction reduces the
index by factor 6 (`108 -> 18`); adding the second inverse pair (all four
R13 words) reduces it by another factor 6 (`18 -> 3`). The remaining coset
index 3 cannot be filled by any word of length `<=13`, because all such
commuting permutations have been checked and are contained in the generated
subgroup.

### Centralizer growth status

New independent directions now appear at lengths 10 (`W`), 11 (`V`),
12 (`Z`), and 13 (two inverse pairs). The centralizer ball is clearly
growing faster than finite-rank polynomial from the four initial words, and
the full finite `W_2` centralizer is still not reached by length 13
(index 3 remains).

- If only `O(1)` new directions appear at each length `l` (or `poly(l)`),
  products of distinct high-length directions are constrained by partition
  counts and the centralizer ball is subexponential; RB45.3 then gives
  exponential max class fibers for exponential word growth.
- If the number of new directions proliferates exponentially, the
  centralizer ball can be exponential; only an exponential rate at least
  the full group-ball rate defeats RB45.3.

**GOAL:** run the next finite step (length 14 in `W_2`, likely enough to
resolve index 3) and test all-depth commutation of any new words; then
formulate/prove a growth bound or find exponential proliferation.

**Audit.** The length-13 enumeration is exhaustive over reduced words of
that length; 804 commuter word instances need not be unique permutations
(49 unique). Subgroup sizes are exact GAP finite-group queries with short
timeout; no asymptotic claim is drawn from `W_2`.

---

## RB61 — Kernel-girth characterization of ball/deficit stabilization — PROVED / COMPUTATIONAL / GOAL

Let `pi_D:W_D->W_{D-1}` be the tower projection and define the kernel girth
\[
g_D:=\min\{|w|:w\text{ freely reduced},\ w\ne1,\ \pi_D(w)=1\}
\in\mathbb N\cup\{\infty\}.
\tag{RB61.1}
\]

### Exact equivalence

For every `R>=1`:
\[
\boxed{\ |B_R(W_D)|>|B_R(W_{D-1})|\quad\Longleftrightarrow\quad g_D\le 2R.\ }
\tag{RB61.2}
\]
Proof:
- If `g_D≤2R`, pick a nonidentity kernel word `w` of length `≤2R` and split
  it (allowing the second part to include the inverse) as `w=w_1 w_2` with
  `|w_1|,|w_2|≤R`. Let `x=eval_D(w_1)` and `y=eval_D(w_2^{-1})`. Then
  `x,y in B_R(W_D)`, `x≠y` since `w=xy^{-1}` nonidentity in `W_D`, but
  `pi_D(x)=pi_D(y)` since `pi_D(w)=1`. Thus the surjection
  `B_R(W_D)->B_R(W_{D-1})` is noninjective, so the domain is strictly
  larger.
- Conversely if `|B_R(W_D)|>|B_R(W_{D-1})|`, the surjective ball projection
  is noninjective: there are distinct `x,y in B_R(W_D)` with same image.
  Then `w` representing `x y^{-1}` has length `≤2R`, is nontrivial in
  `W_D`, and lies in `ker pi_D`; so `g_D≤2R`. QED.

Consequently, with `delta_D(R)=|B_R(F_2)|-|B_R(W_D)|`, the deficit drops
strictly at step `D` exactly when `g_D<=2R`:
\[
\delta_D(R)<\delta_{D-1}(R)\quad\Longleftrightarrow\quad g_D\le2R.
\tag{RB61.3}
\]
Hence the stabilization depth `D_delta(R)` (B13) is the last depth `D`
with `g_D<=2R` (switching to the next index in the fixed-radius chain).
If `g_D` grows faster than linearly in `D` — e.g. `g_D >= c D^{1+epsilon}`
or `g_D >= exp(cD)` — then
\[
D_\delta(R)\ =\ o(R)\quad\text{(or }O(\log R)\text{ in the exponential case)},
\]
and RB58.3 gives all moving point fibers `N_{D,D-2}^{glob}=1` beyond that
depth. In the opposite direction, a finite-state tower whose kernel girths
stay linear in `D` at radii `R=2D` can retain nontrivial moving two-level
fibers; constructing such a tower with exponentially many colliding kernel
elements would be a B-G2 counterexample. Currently only exact small bounds
are available.

### Exact kernel-girth bounds — COMPUTATIONAL

Reading ball sizes through `R=10` (`output/routeB14_kernel_girth.json`;
`W_5,W_6` equality from B4 injectivity flags):

| D | first R with `|B_R(W_D)|>|B_R(W_{D-1})|` | kernel-girth interval |
|---:|---:|---|
| 2 | 2 | `2 < g_2 <= 4` (so `g_2 in {3,4}`) |
| 3 | 3 | `4 < g_3 <= 6` (so `g_3 in {5,6}`) |
| 4 | none through R=10 | `g_4 > 20` |
| 5 | none through R=10 | `g_5 > 20` |
| 6 | none through R=10 | `g_6 > 20` |

Examples of ball pairs `(W_D,W_{D-1})`:
`D2,R4`: `(149,51)`; `D3,R4`: `(161,149)`; `D4,D5,D6` at `R=4,6,8,10`
all equal `(161,161)`, `(1457,1457)`, `(13121,13121)`,
`(117961,117961)`.
Thus the observed stabilization `D_delta(R)=3` for `R<=10` is exactly
explained by `g_D>20>=2R` for `D>=4`.

**GOAL (B-G2):** prove a superlinear/exponential lower bound on the moving
kernel girths `g_D` (for example by self-similar section recursion: a
kernel element must be a relation in `W_{D-1}` whose local sections produce
a top-layer nontrivial element), or construct a finite-state tower whose
kernel girth stays linear while kernel balls become exponentially large at
radius `2D`.

**Audit.** RB61.2 is a bidirectional counting argument. The exact intervals
follow from equality/non-equality of computed balls through radius 10; they
are finite-window bounds, not asymptotic claims.

---

## RB62 — Class stabilization depth and diagonal shell bound — CONDITIONAL / GOAL

For fixed `R`, B13 records that `f_{W_D}(R)` is nondecreasing in `D` and
bounded above by the free class count `c_R(F_2)`:
\[
f_{W_1}(R)\le f_{W_2}(R)\le\cdots\le c_R(F_2).
\tag{RB62.1}
\]
Hence there is a finite class-stabilization depth `D_f(R)` such that
`f_{W_D}(R)=f_{W_{D_f(R)}}(R)` for all `D>=D_f(R)`.

### Diagonal implication

Suppose the stabilization depths along even diagonals satisfy
\[
D_f(2D)=o(D)\quad\text{and}\quad D_f(2D+2)=o(D)
\tag{RB62.2}
\]
(or uniformly `D_f(R)=o(R)`). Then for all sufficiently large `D`,
`D>=D_f(2D)` and `D>=D_f(2D+2)`, so
\[
f_{W_D}(2D)=c_{2D}(F_2),\qquad
f_{W_D}(2D+2)=c_{2D+2}(F_2).
\]
The free rank-2 class shell theorem RB34 gives a universal `c_0>0` with
\[
\boxed{\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}
=\frac{c_{2D+2}}{c_{2D}}
\ge 1+c_0
\quad\text{for all large }D.
\ }
\tag{RB62.3}
\]
Equivalently `Delta f_{W_D}(2D:2D+2)>=c_0 f_{W_D}(2D)`, proving the diagonal
shell bound RB53.2 for all large levels (hence positive density). This is
**PROVED UNDER HYPOTHESIS (RB62.2)**.

### Exact class data and remaining gap

B13/B5 class counts at fixed R:

| R | `f_{W_2}` | `f_{W_3}` | `f_{W_4}` | free `c_R(F_2)` | stabilized by D4? |
|---:|---:|---:|---:|---:|---|
| 8 | 155 | 913 | 1,107 | 1,387 | no |
| 10 | 312 | 4,557 | 6,665 | 9,519 | no |

At R8 and R10, `D_f(R)>4`. Thus the favorable sublinear hypothesis is
untested; class counts may continue merging/refining well beyond the levels
computed. The finite-state shell census remains:
- odometer: polynomial shell ratio `->1` (counterexample to growth-free
  uniform bounds);
- `C2*C2*C2`/Bellaterra: free-product shell growth `>1` (positive);
- fixed-degree `d=5`: positive local `S` terms in window;
- lamplighter: small point/two-level fibers; no shell violation found.

No finite-state exponential-growth shell counterexample was found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` (or a direct diagonal bound on
`f_{W_D}(R)`), or construct a finite-state exponential-growth shell
counterexample. The class-stabilization formulation is the clean diagonal
counterpart to the kernel-girth formulation RB61 for point fibers.

**Audit.** RB62.1 follows from quotient monotonicity and free-class upper
bound; RB62.3 is RB34 applied at the stabilized radii. The class-count table
is exact from B5/B6/B4 free benchmarks. No asymptotic stabilization is
asserted.

## Status mapping after B14

| Gate | B14 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | Length-13 exhaustive commuter search: 49 unique perms, 4 outside `<X,W,V,Z>`, universal through W6 and sections stable D40; subgroups indices `108 -> 18 -> 3`; full C index3 remains | Length14 search (likely fills index3), all-depth proof for R13 words; centralizer ball growth subexp vs exponential; if subexp RB45.3 gives exp Fmax |
| B-G2 / two-level fibers | Kernel-girth equivalence `|B_D|>|B_{D-1}| iff g_D<=2R`; exact g2∈{3,4}, g3∈{5,6}, g4,g5,g6>20; superlinear g_D would give D_delta=o(R) | Prove kernel-girth growth or finite-state linear-girth exponential-collision counterexample |
| B-G1 / shell cumulative | Diagonal implication: `D_f(R)=o(R)` => free shell ratio >1 => RB53.2; exact data show D_f(8),D_f(10)>4 | Prove class stabilization depth sublinear or finite-state exponential shell counterexample |
| B-G3 / centralizer control | More short centralizer directions and exact index progress | Uniform centralizer/addressing control remains open |

**Audit conclusion.** RB61.2 and RB62.3 are proved finite counting/implication
arguments. R13 enumeration, section checks, GAP subgroup sizes, and
kernel-girth intervals are exact finite computations. All B14 audit checks
pass (`output/routeB14_audit.json`). No result closes B-G1..B-G4, T, or F8.
