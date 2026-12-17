# Route B24 report: `D=6` kernel-power lifts, centralizing-kernel length intervals, and status

Date: 2026-12-17. Scope: Route B after Route B23. No shared docs were edited.
New files only:

- `scripts/routeB24_lift_D6_probe.py` and `output/routeB24_lift_D6_probe.json`
- `scripts/routeB24_kernel_length_bounds.py` and `output/routeB24_kernel_length_bounds.json`
- `scripts/routeB24_audit.py` and `output/routeB24_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Exact lift tests and word-length bounds are
finite computations/algebra.

## Executive summary

1. **No `D=6` failure appears from the simplest kernel powers (RB88,
   COMPUTATIONAL).** In `W_5`, `ord(X_5)=243` and projection to `W_4` has
   order 81, so `X_5^{81}` and `X_5^{162}=X_5^{-81}` lie in `K_5^α`.
   Embedding them as base-identity lifts into `W_6` and applying the exact
   `A_{10}` cycle-conjugacy coboundary test:
   - `X_5^{81}` lifts (`0.25 s`);
   - `X_5^{162}` lifts (`0.41 s`).
   Thus the simplest kernel powers do not refute surjectivity at `D=6`.
   Full `D=6` surjectivity would require testing generators of
   `C_{W_5}`: 349 quotient lifts plus at most
   `1+2·877=1755` generators of `K_5^α ≅ C_{A_9}(a_9)×A_9^{877}`
   (about 2104 tests on degree 151,200 permutations). That full test was
   not run under the CPU-light constraint.

2. **The first centralizing-kernel word lengths have exact intervals
   (RB89, PROVED / COMPUTATIONAL).** Let
   \[
   h_j:=\min\{|w|:1\ne w\in K_j^\alpha\}.
   \]
   - `h_2=3` (`X_2^3`, B21 ball);
   - `h_3=9` (`X_3^9`, B22 ball);
   - `h_4∈[21,27]`: `g_4>20` gives lower bound `21`, and
     `X_4^{27}` lies in `K_4^α` (projection order 27), giving upper `27`;
   - `h_5∈[21,81]` (`g_5>20`, upper `X_5^{81}`);
   - `h_6∈[21,243]` (`g_6>20`, upper `X_6^{243}`).
   Thus `X_j^{3^{j-1}}` always supplies a centralizing-kernel word of
   length `3^{j-1}`, while the computed kernel girths keep all `j≥4`
   nontrivial elements at length `≥21`. The fixed kernels are therefore
   trivial on balls of radius `<h_j/2` (for `j=4..6`, radius `<=10`
   guaranteed from `h_j≥21`, and radius `<=12` for `j=2,3` partially known).
   No asymptotic lower bound on `h_j` beyond the exact small `g_j` data is
   proved.

3. **B-G2 and B-G1 remain at their proved reductions (RB90, GOAL).**
   Exact kernel girths `g_2=3,g_3=5,g_4,g_5,g_6>20`; B-G2 needs
   superlinear girth/deficit stabilization or a finite-state linear-girth
   exponential-collision tower. B-G1 conditional diagonal criterion
   `D_f(R)=o(R) =>` free shell ratio `>1 => RB53.2` remains; exact data
   give `D_f(8),D_f(10)>4`. No finite-state exponential shell
   counterexample found.

No claim closes B-G1, B-G2, B-G4, T, or F8. New results are the `D=6`
kernel-power lift probe and the `h_j` interval table.

---

## RB88 — `D=6` kernel-power lift probe — COMPUTATIONAL / GOAL

For the tower projection `W_6->W_5`, a quotient element `q` in `K_5^α` is
tested via the base-identity lift `h=(1,q)\in W_6`: compute
`t=h^{-1}c(h)^{-1}h` with `c(h)=hX_6h^{-1}X_6^{-1}\in K_6` and check
`t\in im Φ_{X_6}`. The `X_5`-cycles of `t` are solved in `A_{10}` by:
- nonbase cycle: ordered product of `t`-sections equals `1`;
- base cycle: affine closure `s_0=s_L s_0 s_R`, solvable iff `s_L` is
  conjugate to `s_R^{-1}` in `A_{10}` (tested by cycle type and split-class
  parity criterion).

Tested elements:
\[
q_1=X_5^{81},\qquad q_2=X_5^{162}=q_1^{-1}
\]
(since `ord(X_5)=243`, projection `X_4` has order 81). Results
(`output/routeB24_lift_D6_probe.json`):
\[
X_5^{81}:\ \text{liftable}=\text{true};\qquad
X_5^{162}:\ \text{liftable}=\text{true}.
\]
No failure at `D=6` is found for the simplest kernel powers.

For context, B23 proved full surjectivity at `D=5` by testing 349
generators of `C_{W_4}` (128 lifted quotient generators + 221 explicit
`K_4^α` generators), all passing. For `D=6`, one would need:
- lifts of those 349 generators into `W_5` (available in principle from the
  B23 solution construction);
- up to `1+2·877=1755` explicit generators of
  `K_5^α ≅ C_{A_9}(a_9)×A_9^{877}` (same cycle-constant construction);
- about 2104 `A_{10}` coboundary tests on degree 151,200 permutations.
This is a concrete but larger finite computation, not run here.

**Structural all-`D` route (GOAL).** For a quotient centralizer element `q`
with lift `h`, the obstruction class
`c(h) mod h·imΦ_{X_D}·h^{-1}` is independent of the lift `h` (by RB75.1).
One would like to prove every such class vanishes, equivalently that for
every `X_{D-1}`-cycle the `c(h)`-holonomy condition is automatically
satisfied when `q` commutes with `X_{D-1}`. The exact cycle recurrence
provides a concrete setting for such a proof; no all-`D` argument is yet
available.

**Audit.** The `D=6` probe is exact permutation/cycle-conjugacy computation
(`uint32` arrays for 151,200 points). It tests only two kernel powers, not
the full centralizer; no surjectivity claim at `D=6` is made.

---

## RB89 — First centralizing-kernel word lengths `h_j` — PROVED / COMPUTATIONAL

Define
\[
h_j:=\min\{|w|:w\ne1,\ w\in K_j^\alpha\},\qquad
K_j^\alpha=\ker(W_j\to W_{j-1})\cap C_{W_j}(X_j).
\]
Every `X_j` has order `3^j` (B12/B16), and its projection `X_{j-1}` has
order `3^{j-1}`. Hence
\[
X_j^{3^{j-1}}\in K_j\quad\text{and}\quad [X_j^{3^{j-1}},X_j]=1,
\]
so `X_j^{3^{j-1}}∈K_j^α` is a nonidentity kernel-centralizing word of
length `3^{j-1}` whenever its order exceeds `3^{j-1}` (for `j>=2`,
`ord(X_j)=3^j>3^{j-1}`). Therefore
\[
h_j\ \le\ 3^{j-1}.
\tag{RB89.1}
\]
Lower bounds:
- `h_2=3`: exact from B21 (`K_2^α` first nontrivial at R3; `X_2^3`);
- `h_3=9`: exact from B22 (`K_3^α` trivial through R8, first nontrivial
  at R9; `X_3^9`);
- for `j=4,5,6`, `K_j^α⊂K_j`, and the kernel girths satisfy
  `g_4,g_5,g_6>20` (B14/B16), so `h_j>=21`.

Combining:
\[
\boxed{\ h_2=3,\quad h_3=9,\quad
h_4\in[21,27],\quad h_5\in[21,81],\quad h_6\in[21,243].\ }
\tag{RB89.2}
\]
The witnesses for upper bounds are `X_4^{27}`, `X_5^{81}`, `X_6^{243}`.

Consequences:
- `K_j^α∩B_R={1}` whenever `R<h_j`. In particular, for `R<=10`, all
  `K_j^α` with `j=4,5,6` contribute only the identity; for `R<=4`,
  `K_3,K_4,...` contribute only identity (using `h_3=9>R`).
- The fixed-kernel first-radius sequence begins `3,9,>=21,...` and has the
  upper envelope `3^{j-1}`. Whether other non-power centralizing kernel
  elements beat `X_j^{3^{j-1}}` for large `j` is open; whether `h_j`
  grows exponentially faster than linear is precisely the missing input
  for B-G2/centralizer upper bounds.

**GOAL:** prove a lower bound `h_j` or, more strongly,
`|K_j^α∩B_{2R}|=e^{o(R)}` along moving levels; or find a shorter
centralizing kernel family giving a counterexample.

---

## RB90 — B-G2 and B-G1 status after B24 — PROVED reductions / GOAL

### B-G2

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\tag{RB90.1}
\]
with exact small values `g_2=3,g_3=5,g_4,g_5,g_6>20`. The `h_j`
intervals refine the first centralizing-kernel radii but do not supply an
asymptotic lower bound. No superlinear girth proof or finite-state
linear-girth exponential-collision tower is found.

**GOAL (B-G2):** prove `D_delta(R)=O(1)`/`o(R)` or superlinear kernel /
relator girth growth, or construct the counterexample.

### B-G1

The conditional diagonal class-stabilization criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\tag{RB90.2}
\]
No new fixed-radius class counts beyond D4; exact data give `D_f(8)>4`
(`1107<1387`), `D_f(10)>4` (`6665<9519`). No finite-state exponential
shell counterexample is found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal RB53.2 directly, or
construct a finite-state exponential shell counterexample.

## Status mapping after B24

| Gate | B24 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | D=6 kernel powers `X5^81,X5^162` lift; exact intervals `h2=3,h3=9,h4∈[21,27],h5∈[21,81],h6∈[21,243]`; surjectivity still proved D=2..5 | Full D6 generator lift test (~2104 tests) or all-D structural proof; lower/asymptotic bound on `h_j`/`K_j^α` balls; `gamma<beta/2` |
| B-G2 / kernel fibers | Exact girths `g2=3,g3=5,g4..g6>20`; no asymptotic growth proof | Superlinear girth growth / `D_delta(R)=O(1)/o(R)` or finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` unchanged; no class counts beyond D4 | `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | More lift data/kernel length intervals | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB89.1/89.2 are proved/algebraic bounds; the `D=6`
probe uses exact finite permutation and `A_{10}` conjugacy computations.
All B24 audit checks pass (`output/routeB24_audit.json`). No result closes
B-G1..B-G4, T, or F8.
