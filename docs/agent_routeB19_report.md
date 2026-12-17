# Route B19 report: exact small kernel girths, centralizer lift obstruction, and B-G1/B-G2 status

Date: 2026-12-17. Scope: Route B after Route B18. No shared docs were edited.
New files only:

- `scripts/routeB19_kernel_exact.py` and `output/routeB19_kernel_exact.json`
- `scripts/routeB19_audit.py` and `output/routeB19_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Exact permutation computations are at the stated
finite groups; universal-product costs are exact within cost 40 in `W_2`.

## Executive summary

1. **The first two kernel girths are now exact: `g_2=3` and `g_3=5`
   (RB74, PROVED / COMPUTATIONAL).**
   - `g_2=3`: `X^3` is nontrivial in `W_2` (`ord(X_{W_2})=9`) and
     trivial in `W_1=A_5` (`ord(X)=3`), so `g_2<=3`; ball equality
     `|B_1(W_2)|=|B_1(W_1)|=5` gives `g_2>2`. Hence `g_2=3`.
   - `g_3=5`: shortening `W_2` to radius 3 yields exactly two reduced
     relators, `Y^5` and `Y^{-5}` (because `ord(Y_{W_2})=5`). Both evaluate
     nontrivially in `W_3` (where `ord(Y_{W_3})=35`, as `b_7` in `A_7` adds
     factor 7), so `g_3<=5`; B14 ball equality
     `|B_2(W_3)|=|B_2(W_2)|=17` gives `g_3>4`. Hence `g_3=5`.
   Together with B14/B16 bounds `g_4,g_5,g_6>20`, the computed kernel
   girths are `3, 5, >20, >20, >20`. This sharpens the previous intervals
   `{3,4}`, `{5,6}` and confirms a factor at least four jump by depth 4.

2. **The centralizer lifting obstruction has an exact commutator formula,
   and the R14 short-lift census shows length expansion is real (RB75,
   PROVED obstruction / COMPUTATIONAL).** For a surjection `pi:H->Q`, lift
   `h` of `q in C_Q(bar X)`, and `k in K=ker pi`,
   \[
   (hk)X(hk)^{-1}X^{-1}
   = {}^h[k,X]\cdot hXh^{-1}X^{-1},
   \qquad {}^h a:=hah^{-1}.
   \tag{RB75.1}
   \]
   Thus a centralizer lift `hk` exists iff the obstruction
   `c(h)=hXh^{-1}X^{-1}` lies in the inverse of the twisted commutator image
   `{}^{h}\{[k,X]:k\in K\}`. This is an exact nonabelian 1-cocycle criterion.
   For the tower kernel `K_D=A_{D+4}^{\Omega}`, the map `k|->[k,X_D]` is
   constrained by the cycle structure of `X_{D-1}` and the single nontrivial
   section of `X_D`; no quantitative size bound on its image is proved.
   On the computational side:
   - at R13 all four new outside words lift universally;
   - at R14, `74` of the `119` distinct `W_2` commuter words commute with
     `X` in `W_3..W_6`, and `45` fail in every one;
   - nevertheless all `119` **elements** lie in the universal subgroup
     `H_2=<X,W,V,Z,u_0,u_2>` of size `1,166,400`, so each has a lift that
     commutes in all `W_D` via a universal product—but the product may be
     much longer than 14.
   Weighted universal-generator Dijkstra finds only `23` of the `119`
   elements within universal cost `40` (histogram: `0:1, 10:2, 11:2, 12:2,
   13:4, 21:2, 22:2, 26:2, 32:2, 33:2, 39:2`, and `96` require cost >40).
   Thus short `W_2` commuters can require long universal lifts; `74/119`
   is the same-length word-lift fraction at R14, but this does not translate
   into a multiplicative centralizer-ball upper bound yet.

3. **B-G2 and B-G1 remain at their proved reductions (RB76).**
   - B-G2: exact small kernel girths `3,5,>20,...` fit the girth chain
     `R_def(W_{D-1})<=r(W_{D-1})<=g_D<=2R_D^inc`; proving bounded/sublinear
     `D_delta(R)` still requires superlinear asymptotic kernel/relator girth
     growth, or a finite-state linear-girth exponential-collision
     counterexample. Neither is proved/found.
   - B-G1: conditional `D_f(R)=o(R) =>` free shell ratio `>1 => RB53.2`
     remains; exact class data still give `D_f(8),D_f(10)>4`. No finite-state
     exponential shell counterexample is found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved algebra is
RB75.1; the exact `g_2=3,g_3=5` and lift-cost census are finite
computations.

---

## RB74 — Exact kernel girths `g_2=3`, `g_3=5` — PROVED / COMPUTATIONAL

Recall `g_D` is the minimal word length of a nonidentity element in
`ker(W_D->W_{D-1})`, and `|B_R(W_D)|>|B_R(W_{D-1})| iff g_D<=2R`
(RB61.2).

### `g_2=3`

`ord(X_{W_1})=3` in `A_5` and `ord(X_{W_2})=9` (exact order computed in
B12 via a full power check). Hence `X^3` is identity in `W_1` and
nonidentity in `W_2`, giving `g_2<=3`. On the other hand,
`|B_1(W_2)|=|B_1(W_1)|=5` (B15/B7 data), so by RB61.2 `g_2>2`. Therefore
\[
\boxed{\ g_2=3.\ }
\tag{RB74.1}
\]

### `g_3=5`

BFS of `W_2` to radius 3 produces all short collision relators: exactly two
reduced words,
\[
Y^5=[1,1,1,1,1],\qquad Y^{-5}=[3,3,3,3,3],
\]
reflecting `ord(Y_{W_2})=5`. Evaluated in `W_3`, both are nontrivial
(`ord(Y_{W_3})=35`: the top local `b_7` in `A_7` has order 7 and adds a
factor 7 to the lower order 5). Hence `g_3<=5`. B14/B15 ball equality
`|B_2(W_3)|=|B_2(W_2)|=17` implies `g_3>4`. Therefore
\[
\boxed{\ g_3=5.\ }
\tag{RB74.2}
\]
Combining with B14's observed `g_4,g_5,g_6>20` (no ball difference through
R10):
\[
\boxed{\ (g_2,g_3,g_4,g_5,g_6)=(3,\,5,\,>20,\,>20,\,>20).\ }
\tag{RB74.3}
\]
The comparison with relator girths: `r(W_1)=3` (X^3; no shorter), and
`r(W_2)` is at most 5 from `Y^5`; in fact `Y^5` is a nontrivial relator of
length 5 in `W_2`, while ball equality through R2 says `r(W_2)>=3`.
The exact small values are consistent with the chain
`R_def(W_{D-1})<=r(W_{D-1})<=g_D`.

**Audit.** Exact permutation powers/relations in `W_1,W_2,W_3`; `g_2>2`
and `g_3>4` follow from exact ball equalities at R1/R2 via RB61.2. No
asymptotic extrapolation is made.

---

## RB75 — Centralizer lift obstruction and short-lift length census — PROVED / COMPUTATIONAL / GOAL

### Exact lifting criterion

Let `pi:H->Q`, `X in H`, `bar X=pi(X)`, `q in C_Q(bar X)`, `K=ker pi`.
Choose any lift `h` of `q`. For `k in K`, writing
`c(g)=gXg^{-1}X^{-1}`:
\[
c(hk)
=h k X k^{-1} h^{-1} X^{-1}
=\bigl(h (kXk^{-1})h^{-1}\bigr)\bigl(hXh^{-1}\bigr)X^{-1}
={}^h c(k)\cdot c(h),
\]
where `{}^h c(k)=h(kXk^{-1}X^{-1})h^{-1}`. Hence
\[
\boxed{\ c(hk)=1
\quad\Longleftrightarrow\quad
c(h)^{-1}\in {}^{h}\bigl\{[k,X]:k\in K\bigr\}.\ }
\tag{RB75.1}
\]
This is an exact criterion for a quotient centralizer element to lift to the
centralizer of `X` in `H`. It is a nonabelian 1-cocycle/twisted commutator
obstruction.

For the tower `H=W_D`, `Q=W_{D-1}`, `K_D=A_{D+4}^{Ω}` is a direct product
of local `A_{D+4}` factors indexed by lower-tower points. Conjugation by
`X_D` permutes coordinates via `X_{D-1}` and twists by its local section
`a_{D+4}` at the base point; therefore the twisted commutator image is
governed by the `X_{D-1}`-cycle decomposition and the `a`-commutators. No
quantitative estimate of the fraction of `c(h)` classes hit by this image is
proved. **GOAL:** bound the image size (or cohomology kernel) to quantify
what fraction of quotient centralizer elements lift in a bounded word
length.

### R13/R14 lift and universal-cost data — COMPUTATIONAL

- B16 proved the four outside R13 words commute with `X` in all `W_D`.
- B17 tested the `119` distinct R14 `W_2` commuter words in `W_3..W_6`:
  `74` commute in all tested levels and `45` fail in every one.
- B15 showed all `119` **permutations** lie in the universal subgroup
  `H_2=<X,W,V,Z,u_0,u_2>` of order `1,166,400`. Thus each of the `119`
  elements has some word in the universal commuters that commutes in all
  `W_D`, but that word need not have length 14.

To measure the length gap, `routeB19_kernel_exact.py` runs weighted Dijkstra
on `W_2` using the five universal non-`X` generators with costs
`10,11,12,13,13` (and inverses), up to total cost 40. For the 119 R14
commuter permutations, the minimum costs found are:

| minimum universal cost | 0 | 10 | 11 | 12 | 13 | 21 | 22 | 26 | 32 | 33 | 39 | not found <=40 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| count | 1 | 2 | 2 | 2 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 96 |

Thus only `23/119` elements have universal expressions within cost 40; `96`
require cost `>40`. Together with the `74/119` same-length word lifts, this
shows that short `W_2` commuters can require substantially longer universal
lifts. However, this is a distribution over the 119 short words, not a
uniform bound on centralizer fibers or on the rate of `C_D`.

### Why this does not yet give `gamma<beta/2`

The centralizer ball bound (`RB71.1`) is
`|C_D(R)|<=|C_2∩B_R| N_{D,2}(R)`. The lift fraction at R14 (`74/119` word
lift, `119/119` element lift at potentially longer cost) does not bound
`N_{D,2}` or the number of centralizer elements per quotient point. A
quantitative upper bound on the twisted commutator image/cosets in RB75.1
would be needed. **GOAL:** prove a uniform bound on the number of centralizer
lifts per quotient centralizer point of ambient length `<=R`, or on the
fraction of quotient centralizer ball elements with bounded-length lifts.

---

## RB76 — B-G2 and B-G1 status after B19 — PROVED reductions / GOAL

### B-G2

The proved chain remains
\[
R_{\rm def}(W_{D-1})\ \le\ r(W_{D-1})\ \le\ g_D\
\le\ 2R_D^{\rm inc},
\tag{RB76.1}
\]
now with exact small values
\[
g_2=3,\qquad g_3=5,\qquad g_4,g_5,g_6>20.
\]
The corresponding relator/ball bounds and fixed-degree comparison
(`g_3^fix in (8,10]`, `g_4^fix>20`) are unchanged. RB71.2 links bounded or
sublinear `D_delta(R)` to centralizer short-ball upper bounds as well as
point fibers.

No superlinear asymptotic girth proof or finite-state linear-girth
exponential-collision tower was found. **GOAL (B-G2):** prove
`D_delta(R)=o(R)` (or bounded), e.g. by a section-recursion lower bound on
`g_D` or `r(W_{D-1})`, or construct the counterexample.

### B-G1

The class-stabilization criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\ f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\tag{RB76.2}
\]
No new fixed-radius class counts beyond D4 were computed; `D_f(8)>4`,
`D_f(10)>4` (`1107<1387`, `6665<9519`). The finite-state shell tests remain
as before (odometer polynomial counterexample; Bellaterra/free products
positive; fixed-degree/alternating positive local `S`; lamplighter small
point/two-level fibers); no finite-state exponential shell counterexample is
found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal RB53.2 directly, or
construct a finite-state exponential-growth shell counterexample.

## Status mapping after B19

| Gate | B19 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Exact lift obstruction RB75.1; R14 short-lift census 74/119 same-length, all 119 elements in universal subgroup but 96/119 require universal cost >40 | Quantify twisted commutator image/fiber count to bound centralizer ball rate `gamma<beta/2`; or prove `D_delta(R)=O(1)/o(R)` and use RB71.2 |
| B-G2 / kernel fibers | Exact kernel girths `g_2=3`, `g_3=5`; `g_4..g_6>20`; girth chain unchanged | Prove superlinear girth growth / `D_delta(R)=o(R)` or finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Class-stabilization criterion unchanged; exact data `D_f(8),D_f(10)>4` | Prove `D_f(R)=o(R)` / RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Exact nonabelian lift obstruction and short-lift cost distribution | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB75.1 is proved group algebra; `g_2=3,g_3=5` and the
119-element lift-cost census are exact finite permutation computations. All
B19 audit checks pass (`output/routeB19_audit.json`). No result closes
B-G1..B-G4, T, or F8.
