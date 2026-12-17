# Route B15 report: exhaustive length-14 commuters, index-3 persistence, and relator/kernel girth bounds

Date: 2026-12-17. Scope: Route B after Route B14. No shared docs were edited.
New files only:

- `scripts/routeB15_search_R14.py` and `output/routeB15_search_R14.json`
- `scripts/routeB15_R14_subgroup.py` and `output/routeB15_R14_subgroup.json`
- `scripts/routeB15_girth_bounds.py` and `output/routeB15_girth_bounds.json`
- `scripts/routeB15_audit.py` and `output/routeB15_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Finite permutation enumerations, bounded GAP
size queries, and ball-size comparisons are exact at the stated groups and
radii.

## Executive summary

1. **Length 14 adds many commuter elements but no new subgroup direction
   beyond length 13 (RB63, COMPUTATIONAL / GAP).** An exhaustive memory-light
   DFS over all `4*3^13 = 6,377,292` reduced length-14 words in `W_2` finds
   `1,676` commuter word instances and `119` distinct commuting permutations.
   Adding all `119` permutations to the length-<=13 subgroup
   `<X,W,V,Z,u_1,...,u_4>` of order `1,166,400` produces **no increase**:
   the subgroup remains order `1,166,400`, still index `3` in the full
   `W_2` centralizer of order `3,499,200`. Therefore:
   - every commuter of word length `<=14` lies in this index-3 subgroup;
   - any word filling the remaining index-3 coset has length at least `15`.
   The R13 universal candidates remain valid through `D=40` sections and
   direct `W_1..W_6`, with no failure observed; explicit depth rules like
   those for `V,Z` have not yet been derived, so their all-`D` commutation
   remains conditional on the verified R13 stability invariant.

2. **Relator girths bound kernel girths and provide a structural route to
   `D_delta(R)=o(R)` (RB64, PROVED + COMPUTATIONAL).** Let `r(W_m)` be the
   shortest nontrivial relator length of `W_m`, and `g_D` the minimal
   nonidentity kernel word length for `W_D->W_{D-1}`. Then
   \[
   \boxed{\ g_D\ \ge\ r(W_{D-1}),\qquad
   R_{\rm def}(W_m)\ \le\ r(W_m)\ \le\ 2R_{\rm def}(W_m),\ }
   \tag{RB64.1}
   \]
   where `R_def(W_m)` is the first radius at which `|B_R(W_m)|` is smaller
   than the free rank-2 ball. The first inequality holds because every
   nonidentity kernel element is a nontrivial relator of `W_{D-1}`; the
   second because no relator has length below the first-deficit radius and
   a defect at radius `R` gives a relator of length `<=2R`.
   Exact first-deficit radii for `W_1..W_6` are
   `2,3,9,9,9,9`, giving relator bounds
   `girth(W_1) in [2,4]`, `girth(W_2) in [3,6]`,
   `girth(W_3..W_6) in [9,18]`. Comparing with B14 kernel-girth intervals
   `g_2 in {3,4}`, `g_3 in {5,6}`, `g_4,g_5,g_6>20`, the jump at depth 4
   exceeds the relator upper bound `18`: the shortest low-length relators of
   `W_3` persist in `W_4`, so they do not create kernel elements. In the
   fixed-degree `d=5` tower, `g_3^fix in (8,10]` (first ball increase at
   `R=5`, equal through R4), versus alternating `g_3 in (4,6]`; fixed local
   degree increases the short kernel girth at depth 3 but still leaves
   `g_4^fix>20` in the computed window.

3. **The B-G1 front remains at the class-stabilization criterion (RB65,
   CONDITIONAL / GOAL).** B14 proved that `D_f(R)=o(R)` along even
   diagonals implies `f_{W_D}(2D)=c_{2D}`, `f_{W_D}(2D+2)=c_{2D+2}`, and
   hence the free shell ratio `>1`, proving RB53.2. No new class counts at
   fixed `R` beyond D4 were computed (`R=8`: `1107<1387`; `R=10`:
   `6665<9519`, so `D_f(8),D_f(10)>4`). No finite-state exponential-growth
   shell counterexample was found; the odometer remains the polynomial
   control and Bellaterra/free products the positive ones.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new computational results
are the exhaustive R14 commuter census and index-3 persistence; the new
proved inequalities are RB64.1.

---

## RB63 — Length-14 commuter census and persistent index 3 — COMPUTATIONAL / CONDITIONAL / GOAL

### Exhaustive R14 DFS

`routeB15_search_R14.py` enumerates every freely reduced word of exact
length 14 over `{X,Y,X^{-1},Y^{-1}}` in `W_2` and checks exact commutation
with `X`. Results (`output/routeB15_search_R14.json`):

| quantity | value |
|---|---:|
| reduced length-14 words | 6,377,292 |
| commuter word instances | 1,676 |
| distinct commuting permutations represented | 119 |
| runtime (single nice'd process) | 38.4 s |

Together with B14's length-13 census, all reduced words of length `<=14`
have now been enumerated for commuting with `X`.

### Subgroup membership

`routeB15_R14_subgroup.py` feeds the `119` distinct R14 commuter
permutations to bounded GAP and iteratively adds each to the index-3
subgroup
\[
G_{13}=\langle X,W,V,Z,u_1,u_2,u_3,u_4\rangle,\qquad |G_{13}|=1,166,400.
\]
GAP reports:
- start size `1,166,400`;
- no added `r_i` ever increases the subgroup size (`fills=[]`);
- final size `1,166,400`.

The full centralizer has order `3,499,200`; hence `[C:G_{13}]=3` persists
after adjoining **every** length-14 commuter. Therefore any element of
`C_{W_2}(X)` outside `G_{13}` has word length `>=15` in the generating set
`{X,Y}`.

Consequences:

- Length 14 adds no new centralizer subgroup generator; the 119 permutations
  are products of the length-<=13 directions (inside `G_{13}`).
- The sequence of first subgroup-enlarging lengths in `W_2` is now:
  `1 (X), 10 (W), 11 (V), 12 (Z), 13 (two inverse pairs and G13)`.
  The next possible enlargement is length `>=15`.
- The missed index-3 coset has no short representative `<=14`; recall B13
  also found that GAP's two minimal centralizer generators have no word
  representation of length `<=20` under meet-in-the-middle BFS. (That
  meet-in-the-middle test is exploratory; the exhaustive evidence here is
  the length-14 nonincrease.)

### R13 all-depth status

The four B14 R13 words direct-commute with `X` in `W_1..W_6`, and their
localsection schedules are free/trivial and stable through `D=40`. No failure
was found. Explicit coordinate depth rules analogous to RB51/RB54 have not
yet been extracted for the eight special families; hence all-`D` commutation
of the R13 words is **PROVED UNDER THE R13 STABILITY INVARIANT** verified
to `D=40`, not yet an unconditional parity induction.

### Centralizer growth status

The short centralizer ball continues to grow: 27 permutations at R12, 49
represented at exact length13, 119 at exact length14, while the generated
subgroup saturates at index 3 of `C_{W_2}(X)` by length13. Whether new
subgroup directions continue at lengths >=15 in `W_2`, and how centralizer
ball growth behaves along moving `D`, is unresolved.

- If new independent directions appear only `O(1)` (or polylog) per length,
  products of distinct high-length directions give partition-type
  `exp(O(sqrt R))` or smaller centralizer-ball growth; RB45.3 then forces
  exponential max class fibers when word growth is exponential.
- Only exponential proliferation of directions at rate at least the full
  group-ball rate can avoid that conclusion.

**GOAL:** determine if length 15 fills the index-3 coset; prove all-`D`
commutation of any new universal words via section recursion; and bound
centralizer ball growth along moving levels.

**Audit.** R14 search is exhaustive over reduced words of exact length 14.
GAP subgroup sizes use bounded short-timeout queries on exact degree-30
permutations. The absence of fills is exact for the full set of 119 R14
commuting permutations.

---

## RB64 — Relator girth, kernel girth, and first-deficit bounds — PROVED / COMPUTATIONAL

Let `F_2` denote the standard rank-2 free group on `{X,Y}` with symmetric
generating set. For a quotient `pi:F_2->G`:

- `r(G)` = minimal length of a nonidentity word in `ker pi` (relator
  girth), `infinity` if none;
- `R_def(G)` = minimal `R>=1` with `|B_R(G)|<|B_R(F_2)|`.

**Relator-girth sandwich (PROVED).** If `|B_R(G)|=|B_R(F_2)|`, then the map
from reduced words of length `<=R` to `G` is injective, so no nonidentity
kernel word has length `<=R`; hence `r(G)>R`. If
`|B_{R_def}(G)|<|B_{R_def}(F_2)|`, two distinct reduced words of length
`<=R_def` represent the same element, so their ratio is a nonidentity kernel
word of length `<=2R_def`. Therefore
\[
\boxed{\ R_{\rm def}(G)\ \le\ r(G)\ \le\ 2R_{\rm def}(G).\ }
\tag{RB64.1}
\]

**Kernel/relator relation (PROVED).** For the alternating tower projection
`pi_D:W_D->W_{D-1}`, any nonidentity element `w in ker pi_D` is a nonidentity
word that becomes identity in `W_{D-1}`, i.e. a nontrivial relator of
`W_{D-1}`. Hence
\[
\boxed{\ g_D\ \ge\ r(W_{D-1}).\ }
\tag{RB64.2}
\]
Combining with RB61.2: if relator girths grow superlinearly in depth, then
kernel girths do too, giving `D_delta(R)=o(R)`.

### Exact bounds from computed balls — COMPUTATIONAL

`routeB15_girth_bounds.py` finds the first radius `R_def` where the ball is
strictly below the free ball (`|B_R(F_2)|=2*3^R-1`):

| level | first deficit radius `R_def` | relator girth interval | ball at `R_def` / free |
|---|---:|---|---:|
| `W_1=A_5` | 2 | `2 <= r(W_1) <= 4` | `15 / 17` |
| `W_2` | 3 | `3 <= r(W_2) <= 6` | `51 / 53` |
| `W_3` | 9 | `9 <= r(W_3) <= 18` | `39,347 / 39,365` |
| `W_4` | 9 | `9 <= r(W_4) <= 18` | `39,347 / 39,365` |
| `W_5` | 9 | `9 <= r(W_5) <= 18` | `39,347 / 39,365` |
| `W_6` | 9 | `9 <= r(W_6) <= 18` | `39,347 / 39,365` |

(`W_5,W_6` ball equality through R10 from B4 flags.) By (RB64.2), these give
lower bounds `g_D>=2,3,9,9,9` for `D=2..6`. Compare B14 exact kernel
intervals:
\[
g_2\in\{3,4\},\quad g_3\in\{5,6\},\quad
g_4,g_5,g_6>20.
\]
The `D=4` bound `g_4>20` is stronger than `r(W_3)>=9`, and also exceeds the
relator upper bound `r(W_3)<=18`: the short relators of length `<=18` in
`W_3` do not break in `W_4` (they remain kernel-of-projection relations,
consistent with B4's observation that `W_4` relators vanish in higher
levels).

### Fixed-degree comparison

For the fixed-degree `d=5` tower (`output/routeB5_tower_metrics.json`):
`B_R(W_2)` and `B_R(W_3)` agree through `R=4` (`149`) and first differ at
`R=5` (`431` vs `429`), so `g_3^{fix}` satisfies `8<g_3^{fix}<=10` (word
length `9` or `10`), larger than alternating `g_3 in {5,6}`. At the next
step fixed `W_4` balls equal `W_3` through `R=10`, so `g_4^{fix}>20`. Thus
the local-degree choice changes short kernel girths quantitatively but both
towers show a jump `6/10 -> >20` by depth 4 in computed range.

**GOAL (B-G2):** prove a superlinear/exponential lower bound on `r(W_m)` or
`g_D` from the wreath recursion (for example via local section support
requirements), or build a finite-state tower whose kernel girths stay linear
while kernel balls grow exponentially. No finite-state linear-girth
exponential-collision example is known.

**Audit.** RB64.1 and RB64.2 are immediate first-deficit/kernel counting
arguments. Ball radii and kernel intervals are exact at the computed levels;
`R_def=9` at W3-W6 is finite-window only.

---

## RB65 — Diagonal class stabilization and shell status — CONDITIONAL / GOAL

B14 RB62 proved the conditional implication:
\[
D_f(R)=o(R)\ \text{along even diagonals}
\quad\Longrightarrow\quad
f_{W_D}(2D)=c_{2D},\ f_{W_D}(2D+2)=c_{2D+2}
\quad\Longrightarrow\quad
\text{RB53.2}.
\tag{RB65.1}
\]
No new fixed-radius class counts beyond D4 were computed. Exact status:
- `R=8`: `f_{W_2}=155 < f_{W_3}=913 < f_{W_4}=1107 < c_8(F_2)=1387`;
  so `D_f(8)>4`.
- `R=10`: `f_{W_2}=312 < f_{W_3}=4557 < f_{W_4}=6665 < c_{10}(F_2)=9519`;
  so `D_f(10)>4`.

Thus the observations still do not reach free class saturation by D4.
(A class-count computation at `W_5` is beyond current memory-light ball
storage, and is not attempted here.)

### Counterexample status

Finite-state shell tests remain:
- binary odometer: `A_split=0`, shell ratio `->1`; polynomial counterexample
  to a growth-free uniform bound.
- `C2*C2*C2`/Bellaterra: free-product shell ratio `>1` (positive model).
- fixed-degree `d=5` and alternating tower: positive local `S` terms in
  computed range.
- lamplighter `Q_n`: small point/two-level fibers; no shell-class violation
  found.

No finite-state exponential-word-growth shell counterexample was found.
Constructing one would produce a finite-state group failing T-type positive
conjugacy growth, so the finite-state search is bounded by the same open
problem.

**GOAL (B-G1):** prove `D_f(R)=o(R)` (or a direct diagonal lower bound),
or construct a finite-state exponential-growth shell counterexample.

**Audit.** RB65.1 is the B14 conditional theorem restated. Class counts and
free benchmarks are exact from prior outputs. No asymptotic claim is made.

## Status mapping after B15

| Gate | B15 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | Exhaustive R14: 1676 commuter instances,119 unique perms, all inside index-3 subgroup size1166400; no new subgroup direction <=14; index3 requires length>=15 | Length15 search/identification; explicit all-D rules for R13 words; centralizer ball growth subexp vs exponential |
| B-G2 / kernel fibers | Relator-kernel girth inequalities `R_def<=r(W)<=2R_def`, `g_D>=r(W_{D-1})`; exact girth intervals through D6 and fixed-degree comparison | Prove superlinear relator/kernel girth growth via sections or finite-state linear-girth counterexample |
| B-G1 / shell cumulative | Class stabilization criterion `D_f=o(R)=>RB53.2`; exact non-saturation through D4 at R8,R10 | Prove `D_f(R)=o(R)` or finite-state exponential shell counterexample |
| B-G3 / centralizer control | More short centralizer structure/index progress | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB64.1/RB64.2 are proved counting inequalities. R14
word enumeration, GAP subgroup membership, and girth intervals are exact
finite computations. All B15 audit checks pass
(`output/routeB15_audit.json`). No result closes B-G1..B-G4, T, or F8.
