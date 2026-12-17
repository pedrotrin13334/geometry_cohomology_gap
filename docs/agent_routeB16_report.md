# Route B16 report: explicit all-depth rules for R13 commuters, light R15 probe, and girth/shell status

Date: 2026-12-17. Scope: Route B after Route B15. No shared docs were edited.
New files only:

- `scripts/routeB16_R13_depth_rules.py` and `output/routeB16_R13_depth_rules.json`
- `scripts/routeB16_R15_probe.py` and `output/routeB16_R15_probe.json`
- `scripts/routeB16_audit.py` and `output/routeB16_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Permutation computations, depth-rule matching,
bounded GAP size queries, and ball sizes are exact at the stated levels.

## Executive summary

1. **The four length-13 commuters now commute with `X` in every `W_D`
   unconditionally, via explicit periodic special-point rules (RB66,
   PROVED).** Their special suffix-preimage families split into four distinct
   periodic sequences `A,B,C,D`. From local degree parity substitution in
   `alt_gens(m)`:
   - the constructed sets equal the actual suffix-preimage sets for every
     `D=4..100`;
   - all local `A_{D+4}` section token sequences freely reduce to the empty
     word;
   - the token schedules are identical to the `D=6` schedules for all
     `D=6..100`.
   Together with base commutation in `W_1` (all four words commute with `X`
   in `A_5`) and induction on `D`, this proves `[X_D,u_i]=1` for all
   `D>=1`, removing the B14/B15 conditional stability caveat for these
   four words.

2. **A light length-15 probe finds no index-3 fill (RB66,
   COMPUTATIONAL / not exhaustive).** One-letter left/right extensions of
   all `119` length-14 commuters produce `185` commuting permutations; all
   are contained in the index-3 subgroup of order `1,166,400`. No increase
   to the full centralizer `3,499,200` occurs (`fills=[]`). Since an
   exhaustive length-15 DFS would inspect about `4*3^14=19,131,876` words
   (roughly 3x the length-14 run), it was not run under the CPU-light
   constraint. Thus the exhaustive statement remains: all commuters of
   length `<=14` generate the index-3 subgroup; the light probe extends the
   non-fill evidence to a subset of length 15, and any shorter representative
   of the missing coset has length `>=15`.

3. **B-G2 remains at the exact relator/kernel girth reduction (RB67,
   PROVED inequalities / COMPUTATIONAL / GOAL).** Combining B15's bounds:
   \[
   R_{\rm def}(W_{D-1})\ \le\ r(W_{D-1})\ \le\ g_D\
   \le\ 2R_D^{\rm inc}
   \tag{RB67.1}
   \]
   where `R_D^inc` is the first radius with `|B_R(W_D)|>|B_R(W_{D-1})|`
   (finite when there is a ball increase). Exact data:
   `g_2 in {3,4}`, `g_3 in {5,6}`, `g_4,g_5,g_6>20`; relator intervals from
   first deficits are `r(W_1) in [2,4]`, `r(W_2) in [3,6]`,
   `r(W_3..W_6) in [9,18]`. Fixed-degree `d=5` comparison:
   `g_3^fix in (8,10]` vs alternating `(4,6]`, with both `g_4>20` in
   computed windows. No superlinear asymptotic girth bound or finite-state
   linear-girth exponential-collision example is proved.

4. **B-G1 remains at the class-stabilization criterion (RB68,
   CONDITIONAL / GOAL).** No new fixed-radius class counts beyond D4 were
   computed; `D_f(8)>4` and `D_f(10)>4`. The conditional implication
   `D_f(R)=o(R) => f_{W_D}(2D)=c_{2D}, f_{W_D}(2D+2)=c_{2D+2} =>` free shell
   ratio `>1` remains the clean diagonal route. No finite-state
   exponential-growth shell counterexample was found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved theorem is
all-depth commutation of the four R13 words (RB66); the R15 probe is
computational evidence only.

---

## RB66 — Explicit periodic rules for the R13 commuters — PROVED

### Rule families

The four length-13 words outside `<X,W,V,Z>` from B14 are
\[
\begin{aligned}
u_0&=[1,0,1,2,2,3,2,2,1,2,2,3,3],\\
u_1&=[1,1,0,0,3,0,0,1,0,0,3,2,3],\\
u_2&=[1,1,0,0,3,2,1,0,0,3,0,0,3],\\
u_3&=[1,2,2,1,2,2,3,0,1,2,2,3,3].
\end{aligned}
\]
For a point tuple of length `n=D-1`, positions are indexed `1..n`; a row
like `(4,3; odd>=3:2, even>=4:3)` means positions 1,2 are `4,3`, odd
positions `>=3` are `2`, and even positions `>=4` are `3`.

**Rule A (for `u_0`):**
1. pos1=`0`; even pos=`1`, odd pos `>=3`=`2`;
2. all `1`;
3. odd pos=`2`, even pos=`1`;
4. `(3,3; odd>=3:2, even>=4:3)`;
5. `(3,4; odd>=3:2, even>=4:3)`;
6. `(4,2; odd>=3:1, even>=4:2)`;
7. `(4,3; odd>=3:2, even>=4:3)`;
8. `(4,3,4,3; odd>=5:2, even>=6:3)`.

**Rule D (for `u_1`):**
1. pos1=`0`; even pos=`1`, odd pos `>=3`=`2`;
2. all `1`;
3. odd pos=`2`, even pos=`1`;
4. odd pos=`3`, even pos=`1`;
5. `(3,4; odd>=3:3, even>=4:1)`;
6. `(4,1; odd>=3:3, even>=4:1)`;
7. `(4,1,4,1; odd>=5:3, even>=6:1)`;
8. `(4,4,2; odd>=5:2, even>=4:1)`.

**Rule B (for `u_2`):**
1. all `1`;
2. odd pos=`1`, even pos=`2`;
3. `(2,2; odd>=3:1, even>=4:2)`;
4. odd pos=`3`, even pos=`1`;
5. `(3,3,2; odd>=5:2, even>=4:1)`;
6. `(3,4; odd>=3:3, even>=4:1)`;
7. `(4,1; odd>=3:3, even>=4:1)`;
8. `(4,4; odd>=3:3, even>=4:1)`.

**Rule C (for `u_3`):**
1. all `1`;
2. odd pos=`1`, even pos=`2`;
3. `(2,2; odd>=3:1, even>=4:2)`;
4. `(3,1; odd>=3:2, even>=4:3)`;
5. `(3,2; odd>=3:1, even>=4:2)`;
6. `(3,4; odd>=3:2, even>=4:3)`;
7. `(4,3; odd>=3:2, even>=4:3)`;
8. `(4,4; odd>=3:2, even>=4:3)`.

At each depth `D`, the constructed set consists of the eight length-`n`
prefix tuples of these infinite sequences (with `n=D-1`).

### Induction

For `U_i=[X,u_i]=X u_i X^{-1}u_i^{-1}`:
1. **Suffix preimages.** Substituting the coordinate rules and the two
   parity forms of `alt_gens(m)` (where the coordinate at position `j` uses
   local degree `m=j+4`) yields exactly the suffix-preimage sets of `0` and
   `X_{D-1}(0)` under `U_i`, for every `D>=4`.
2. **Triggers and sections.** Each of the eight families has the same
   `X/X^{-1}` trigger positions independent of `D`, and its local token
   sequence freely reduces to the empty word. No extra triggers occur.
3. **Base.** Direct permutation evaluation shows `[X,u_i]=1` in `W_1`
   (indeed all four commute with `X` in `W_1..W_6`).

If `U_i=1` in `W_{D-1}`, then in `W_D` the top projection is identity and
every local section is freely trivial; hence `U_i=1` in `W_D`. Induction
proves
\[
\boxed{\ [X_D,u_i]=1\quad\text{for all }D\ge1,\ i=0,1,2,3.\ }
\tag{RB66.1}
\]

`routeB16_R13_depth_rules.py` constructs all four rule sets explicitly and
checks for every `D=4..100` that:
- the constructed set equals the actual suffix-preimage set;
- all sections freely reduce to empty;
- token schedules equal the `D=6` schedule.
All checks pass (`output/routeB16_R13_depth_rules.json`).

**Audit.** The rules involve values in `{0,1,2,3,4}` at coordinate positions
`j` and depend only on position parity/finite prefix; `alt_gens(j+4)` has
the two parity forms used in the induction. The `D=4..100` run audits the
formula; it is not the proof of all `D`.

### Light length-15 probe and centralizer status

The exhaustive length-14 result of B15 stands: all `119` distinct R14
commuter permutations lie in the order-`1,166,400` index-3 subgroup
`G_13`. For a light length-15 check, `routeB16_R15_probe.py` takes all
one-letter reduced left/right extensions of the 119 R14 commuters in `W_2`:
- `185` commuting permutations are found;
- all 185 lie in `G_13`; adding all to it leaves size `1,166,400`;
- no index-3 fill occurs (`fills=[]`).

This is **not** an exhaustive length-15 census (an exhaustive reduced-word
DFS would cover about `19,131,876` words, roughly 3x the R14 run).
Centralizer subgroup growth therefore remains:
- subgroup directions found at lengths 1 (`X`), 10 (`W`), 11 (`V`),
  12 (`Z`), and 13 (`u_i`), giving index `108 -> 18 -> 3`;
- index 3 remains through exhaustive length 14 and the light length-15
  extension probe; any fill has length `>=15`;
- centralizer ball growth along moving levels remains unclassified.

**GOAL:** exhaustive length-15 only if CPU budget permits; otherwise a
structural section-recursion description of the full centralizer. If
centralizer ball growth is subexponential, RB45.3 forces exponential max
class fibers when word growth is exponential.

---

## RB67 — Girth sandwich and B-G2 status — PROVED / COMPUTATIONAL / GOAL

Combining B15's relator-girth and kernel-girth inequalities with RB61.2:
\[
\boxed{\
R_{\rm def}(W_{D-1})\ \le\ r(W_{D-1})\ \le\ g_D\
\ \le\ 2R_D^{\rm inc}
\ }
\tag{RB67.1}
\]
where:
- `R_def(G)` = first radius with `|B_R(G)|<|B_R(F_2)|`;
- `r(W_m)` = shortest nontrivial relator length of `W_m`;
- `g_D` = shortest nonidentity element of `ker(W_D->W_{D-1})`;
- `R_D^{inc}` = first radius with `|B_R(W_D)|>|B_R(W_{D-1})|` (the last
  inequality is RB61.2: `g_D<=2R` iff the ball sizes differ; hence
  `g_D<=2R_D^inc` when the increase radius is finite).

The first two inequalities are RB64.1/RB64.2; the last is RB61.2.

Exact data through computed balls:
- `g_2 in {3,4}`, `g_3 in {5,6}`, `g_4,g_5,g_6>20`;
- relator intervals: `r(W_1) in [2,4]`, `r(W_2) in [3,6]`,
  `r(W_3..W_6) in [9,18]`;
- alternating first-deficit radii `2,3,9,9,9,9`;
- fixed-degree `d=5`: `g_3^fix in (8,10]` (W2/W3 balls equal through R4,
  differ at R5: 431 vs429), and `g_4^fix>20` through R10.

These bounds show the observed stabilization `D_delta(R)=3` for `R<=10`
follows directly from `g_D>20>=2R` for `D>=4`. They do not show asymptotic
growth. **GOAL (B-G2):** prove `R_def(W_m)` or `g_D` grows superlinearly
(or at least that `r(W_{D-1})` does) via wreath section recursion, or build
a finite-state tower with linear kernel girths but exponentially many
kernel elements of length `<=2R`. No finite-state linear-girth
exponential-collision example is known.

**Audit.** RB67.1 is a chain of previously proved inequalities. All numeric
girth intervals are exact finite-window consequences of computed ball sizes;
no asymptotic extrapolation is made.

---

## RB68 — B-G1 diagonal class stabilization status — CONDITIONAL / GOAL

No new fixed-radius class counts beyond D4 were computed in B16.
The B14/B15 conditional theorem remains:
\[
D_f(R)=o(R)\ \text{(even diagonals)}
\implies f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\implies
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}
=\frac{c_{2D+2}}{c_{2D}}\ge 1+c_0>1.
\tag{RB68.1}
\]
Exact non-saturation through D4:
- `R=8`: `155 < 913 < 1107 < 1387`, so `D_f(8)>4`;
- `R=10`: `312 < 4557 < 6665 < 9519`, so `D_f(10)>4`.

Finite-state shell tests remain unchanged: odometer is the polynomial
counterexample to growth-free bounds; `C2*C2*C2`/Bellaterra and free products
are positive; fixed-degree `d=5` and alternating have positive local `S`
terms in computed range; lamplighter has small point/two-level fibers. No
finite-state exponential-growth shell counterexample is found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or the diagonal cumulative shell bound
RB53.2 directly, or construct a finite-state exponential-growth shell
counterexample. Producing such a counterexample would in particular give a
finite-state T-failure, so the finite-state search is bounded by the same
open problem.

## Status mapping after B16

| Gate | B16 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | All four R13 commuters proved all-depth via explicit periodic depth rules (D=4..100 audited); light R15 probe finds 185 commuters all inside index-3 subgroup, no fill | Exhaustive R15 if cheap; structural centralizer classification along moving D; centralizer ball growth subexp vs exponential |
| B-G2 / kernel fibers | Girth sandwich `R_def<=r<=g_D<=2R_inc`; exact data and fixed-degree comparison | Prove superlinear girth growth via sections or finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Class-stabilization criterion unchanged; no new class counts beyond D4 | Prove `D_f(R)=o(R)` / diagonal RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | More explicit depth-rule infrastructure for universal commuters | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB66.1 is proved by explicit periodic section rules
(machine-checked through `D=100`); RB67.1 is a proved inequality chain.
R15 probe is explicitly non-exhaustive. All B16 audit checks pass
(`output/routeB16_audit.json`). No result closes B-G1..B-G4, T, or F8.
