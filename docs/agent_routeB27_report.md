# Route B27 report: maximal-cycle segment analysis, cycle spectrum, and remaining short-kernel bounds

Date: 2026-12-17. Scope: Route B after Route B26. No shared docs were edited.
New files only:

- `scripts/routeB27_cycle_spectrum.py` and `output/routeB27_cycle_spectrum.json`
- `scripts/routeB27_audit.py` and `output/routeB27_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Cycle spectra are exact finite permutation
computations.

## Executive summary

1. **Segment analysis on the unique maximal `X_{j-1}`-cycle gives a sharp
   dichotomy for short fixed-kernel words (RB97, PROVED).** Let
   `w∈K_j^α` have length `L`, let `E(w)` be the at-most-`L` exceptional
   blocks where `X^{±1}` letters contribute local `a`-sections (RB94), and
   let `β=b_m^{e(w)}` be the common section outside `E(w)`. Let `C_0` be
   the unique maximal cycle of `p=X_{j-1}`, of length `M=3^{j-1}`, with
   base point `0`, and let `f_0=a`, `f_u=1` (`u≠0`) be the local sections
   of `X_j`. Fixedness under conjugation by `X_j` gives
   \[
   s_{p(v)}=f_v s_v f_v^{-1}\quad(v\in C_0).
   \tag{RB97.1}
   \]
   In particular:
   - if both `0` and `p(0)` are outside `E(w)` (the twist edge is
     untouched), then `β=aβa^{-1}`; since `<b_m>∩C_{A_m}(a_m)={1}`,
     this forces `β=1`, i.e. `e(w)≡0 mod ord(b_m)`;
   - if the twist edge meets `E(w)`, no such force applies; this can be
     compensated by at most `L` exceptional blocks.
   Because `|E(w)|≤L`, when `L<3^{j-1}` the maximal cycle cannot be
   entirely exceptional; at least one untouched segment exists, and all
   untouched segments carry the same `β`. A nonidentity word of length
   `L<min(3^{j-1},ord(b_m))` in `K_j^α` must therefore contain at least one
   `X^{±1}` letter (pure-`Y` reduced words have nonzero exponent and cannot
   vanish modulo `ord b`). This is a genuine structural restriction, but
   words with the twist edge touched remain; no asymptotic upper bound on
   `|K_j^α∩B_{2R}|` or lower bound on `h_j` is completed.

2. **The full `X_D` cycle spectrum is exact through `D=6` and shows a strict
   power-of-3 hierarchy (RB98, COMPUTATIONAL).**
   \[
   \begin{array}{c|r|r|r}
   D & \text{degree} & \max\text{ cycle} & \text{second max}\\ \hline
   1&5&3&1\\
   2&30&9&3\\
   3&210&27&9\\
   4&1,680&81&27\\
   5&15,120&243&81\\
   6&151,200&729&243
   \end{array}
   \]
   At `D=6` the cycle histogram is
   \[
   729:1,\quad 243:7,\quad 81:60,\quad 27:450,\quad
   9:2,880,\quad 3:15,120,\quad 1:60,480.
   \]
   Each `X_D` has a unique maximal cycle of length `3^D` containing point
   0, and every other cycle has length at most `3^{D-1}`. This confirms and
   extends the B25 cycle-uniqueness proof and quantifies the exceptional
   cycle-count landscape used in RB97.

3. **Consequences for `gamma<beta/2` and B-G2 remain conditional (RB99,
   GOAL).** The centralizer bound is
   \[
   |C_{W_D}(X_D)\cap B_R|\le
   3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|,
   \]
   and all-D centralizer surjectivity/order recursion are proved (B25).
   The missing step is an upper bound on the short fixed-kernel balls
   `|K_j^\alpha∩B_{2R}|` or a lower bound on the first centralizing-kernel
   lengths `h_j`:
   \[
   h_2=3,\quad h_3=9,\quad
   h_4\in[21,27],\quad h_5\in[21,81],\quad h_6\in[21,243].
   \]
   RB97 only restricts the form of short `K_j^α` words; it does not yet
   count them. B-G1 remains at the conditional `D_f(R)=o(R) => RB53.2`
   criterion, with `D_f(8),D_f(10)>4`; no finite-state exponential shell
   counterexample is found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new results are the
segment dichotomy RB97 and the exact cycle spectrum through D6; the
asymptotic bounds remain open GOALs.

---

## RB97 — Maximal-cycle segment dichotomy — PROVED

Let `w` be a word of length `L` in `{X,Y,X^{-1},Y^{-1}}` representing an
element of `K_j^α`, i.e. projecting to identity in `W_{j-1}` and commuting
with `X_j`. Set:
- `p=X_{j-1}` on `Ω_{j-1}`, with unique maximal cycle `C_0` of length
  `M=3^{j-1}` containing `0` (B25);
- `E(w)⊂Ω_{j-1}` blocks where some `X^{±1}` occurrence contributes local
  `a` (so `|E(w)|≤L`, RB94);
- `β(w)=b_m^{e(w)}` the common local section at every block outside
  `E(w)`, where `e(w)=#Y-#Y^{-1}`.

At the level of `X_j`, local sections are `f_0=a`, `f_u=1` for `u≠0`.
Fixedness of the base element represented by `w` under conjugation by
`X_j` gives, on `C_0`,
\[
s_{p(v)}=f_v\,s_v\,f_v^{-1}.
\tag{RB97.1}
\]
For `v∈C_0\cap E(w)`, `s_v` may differ from `β(w)`; for `v∉E(w)`,
`s_v=β(w)`.

**Dichotomy.**
1. If neither `0` nor `p(0)` lies in `E(w)`, then at the twist edge
   `v=0` both endpoints have section `β(w)`:
   \[
   \beta(w)=s_{p(0)}=a\,s_0\,a^{-1}=a\,\beta(w)\,a^{-1}.
   \]
   Thus `β(w)∈C_{A_m}(a)`. For alternating `a_m=(0 1 2)` and `b_m`, the
   only power of `b_m` commuting with `a_m` is the identity
   (`<b_m>∩C_{A_m}(a_m)={1}`, RB94/B26), so
   \[
   \beta(w)=1,\qquad e(w)\equiv0\pmod{\operatorname{ord}(b_m)}.
   \tag{RB97.2}
   \]
2. If `{0,p(0)}∩E(w)≠∅`, at least one twist endpoint is exceptional; the
   twist conjugation can be absorbed into the exceptional values and no
   direct constraint on `β(w)` follows.

When `L<M=3^{j-1}`, `E(w)` cannot cover `C_0`, so at least one untouched
block (and hence one untouched segment) exists; all untouched segments
carry the same `β(w)`. If also `L<ord(b_m)`, case (1) yields `e(w)=0`.
Pure-`Y/Y^{-1}` reduced words have all letters of one sign and nonzero
exponent, so **a nonidentity short `w∈K_j^α` must contain at least one
`X^{±1}` letter**.

**Limits.** Words with the twist edge touched are not excluded. To obtain a
quantitative count, one must either control the number of words whose
prefix triggers the critical blocks `0,p(0)` or iterate the segment
argument down the remaining cycles. No such count is completed in B27.

**Audit.** RB97 follows from the exact fixed-section equation (also used in
B25) and the local commuting-power identity. The `X`-exception bound
`|E(w)|≤L` is the B94 support count. No quantitative asymptotic claim is
made.

---

## RB98 — Exact `X_D` cycle spectrum through D6 — COMPUTATIONAL

`routeB27_cycle_spectrum.py` computes the complete cycle decomposition of
`X_D` on its `∏_{d=1}^D (d+4)` points for `D=1..6`.

| D | degree | unique max cycle | second max | verify 0 in max |
|---:|---:|---:|---:|---|
| 1 | 5 | 3 | 1 | yes |
| 2 | 30 | 9 | 3 | yes |
| 3 | 210 | 27 | 9 | yes |
| 4 | 1,680 | 81 | 27 | yes |
| 5 | 15,120 | 243 | 81 | yes |
| 6 | 151,200 | 729 | 243 | yes |

At `D=6` the histogram is:
```
{729:1, 243:7, 81:60, 27:450, 9:2880, 3:15120, 1:60480}
```
All arrays satisfy the recurrence `c_D=m_D c_{D-1}-2` check (`1+7+60+450+
2880+15120+60480=78998=c(X_6)`), matching B20.

The spectrum quantifies the segment landscape:
- there is exactly one maximal cycle `C_0` of length `3^D`;
- the next-largest cycles have length `3^{D-1}` (count `2D-5`? for D6:
  7; D5 likely?);
- the numerous fixed points (`60,480` at D6) are untouched by `X_D` action
  but can still be touched by `X`-letters in a word's exception set.
The unique maximal cycle is what forces every lower centralizer element to
preserve it (B25 remaining proof input), and the number of cycles of each
length remains exact for future counting arguments.

**Audit.** Direct cycle enumeration of exact `X_D` arrays; counts sum to
the `c(X_D)` recurrence values (`3,16,110,878,7900,78998`).

---

## RB99 — Status of `gamma<beta/2`, B-G2, and B-G1 — PROVED reduction / GOAL

### Centralizer rate

The proved all-depth centralizer extension and order formula (B25) plus the
short-ball kernel-product bound give
\[
|C_{W_D}(X_D)\cap B_R|\le
3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|.
\tag{RB99.1}
\]
To conclude `gamma<beta/2` via RB69.3 one needs an upper bound on
`|C_{W_D}\cap B_{2R}|` of rate `<(\beta/2)R` in the denominator or
directly `exp(o(R))`. RB97 shows short words in `K_j^α` have localized
sections with at most `L` exceptional blocks and common `b^e` outside, with
a dichotomy at the twist edge; converting this to a count bound remains
**GOAL**. The exact small facts remain:
\[
h_2=3,\ h_3=9,\ h_4\in[21,27],\ h_5\in[21,81],\ h_6\in[21,243].
\]

### B-G2

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\]
with exact `g_2=3,g_3=5,g_4,g_5,g_6>20`. No asymptotic superlinear girth
proof or finite-state fixed-gap exponential-collision tower is obtained
(the lamplighter probe of B26 has linearly growing immediate kernel girth
but small gap-1/gap-2 fibers).

### B-G1

The conditional diagonal criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\]
No new fixed-radius class counts beyond D4; `D_f(8)>4`, `D_f(10)>4`. No
finite-state exponential shell counterexample is found.

## Status mapping after B27

| Gate | B27 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Maximal-cycle segment dichotomy: twist-edge-untouched forces `β=1`; short nonidentity `K_j^α` word needs an `X^{\pm1}` letter; full cycle spectrum through D6 | Count words with twist-edge-touched exception; bound `|K_j^\alpha∩B_{2R}|` or `h_j`; derive `gamma<beta/2` |
| B-G2 / kernel fibers | Exact cycle spectrum/girths unchanged; no superlinear asymptotic or fixed-gap counterexample | Prove superlinear girth/`D_\delta(R)=O(1)/o(R)` or finite-state counterexample |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` unchanged; no class counts beyond D4 | `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Segment/cycle structure refined | Uniform moving centralizer short-ball/addressing control remains open |

**Audit conclusion.** RB97 is a proved algebraic section analysis; RB98 is
an exact cycle enumeration through D6. All B27 audit checks pass
(`output/routeB27_audit.json`). No result closes B-G1..B-G4, T, or F8.
