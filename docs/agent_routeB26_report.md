# Route B26 report: section localization for fixed-kernel balls, lamplighter kernel-girth probe, and status

Date: 2026-12-17. Scope: Route B after Route B25. No shared docs were edited.
New files only:

- `scripts/routeB26_localization_and_lamp.py` and `output/routeB26_localization_and_lamp.json`
- `scripts/routeB26_audit.py` and `output/routeB26_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Exact ball layers and local cycle checks are
finite computations.

## Executive summary

1. **Short words have localized section support (RB94, PROVED).** For a word
   `w` of length `L` in `W_j`, let `E(w)` be the set of lower blocks where
   some `X` or `X^{-1}` occurrence contributes its nonzero local `a`-section
   under the prefix lower action. Then
   \[
   |E(w)|\le \#\{\text{$X^{\pm1}$ letters in }w\}\le L.
   \tag{RB94.1}
   \]
   At every block `u\notin E(w)`, the local section of `w` is the same
   `Y`-projection value
   \[
   b_m^{\,e(w)},\qquad
   e(w)=\#(Y)-\#(Y^{-1}),
   \tag{RB94.2}
   \]
   regardless of `u`. Thus a short word can deviate from a common
   `b`-power on at most `L` cycles of `X_{j-1}` (in fact on cycles meeting
   those at most `L` exceptional blocks). For the alternating local
   generators, the only power of `b_m` commuting with `a_m=(0 1 2)` is the
   identity: `<b_m>∩C_{A_m}(a_m)={1}` (checked `m=5..12`; direct from the
   explicit cycle formulas). This localization is the structural input for
   an upper bound on `|K_j^α∩B_{2R}|`, but no quantitative count bound is
   completed.

2. **A finite-state lamplighter probe shows linearly growing immediate
   kernel girths with small gap-1/2 fibers but growing far-deep fibers
   (RB95, COMPUTATIONAL / candidate only).** For the standard finite-state
   lamplighter quotients `Q_n`:
   - `|B_{12}(Q_8)|=2,048`, `|B_{12}(Q_9)|=6,714`,
     `|B_{12}(Q_{10})|=11,519`; balls of `Q_9,Q_8` first differ at `R=4`,
     so the immediate kernel girth lies in `(6,8]`; balls of `Q_{10},Q_9`
     agree through `R=7` and first differ at `R=8`, so its immediate kernel
     girth lies in `(14,16]` — approximately linear in `n`;
   - immediate point fibers stay tiny: `N(Q_{10}->Q_9)=2` and
     `N(Q_{10}->Q_8)=8` at `R=12`;
   - far-deep projections grow: at `R=12`, `N(Q_{10}->Q_m)` for
     `m=9,8,7,6,5,4` is `2,8,16,32,64,208`.
   Thus this finite-state tower is a concrete example where kernel girths
   grow slowly (linearly) while sufficiently deep (large-gap) point fibers
   grow substantially. It is **not** a counterexample to subexponential
   fixed-gap (e.g. `D-2`) fibers: the gap-1 and gap-2 values are `2` and
   `8`. Whether growing gap gives an exponential-collision counterexample
   for a different moving-bottom statement is open.

3. **B-G2 and B-G1 remain at their proved reductions (RB96, GOAL).**
   Exact kernel girths `g_2=3,g_3=5,g_4,g_5,g_6>20`; first centralizing
   kernel lengths `h_2=3,h_3=9,h_4∈[21,27],h_5∈[21,81],h_6∈[21,243]`.
   No asymptotic lower bound on `h_j`, no upper bound on
   `|K_j^α∩B_{2R}|`, so `gamma<beta/2` is still unproved. B-G1 conditional
   diagonal class criterion `D_f(R)=o(R) => RB53.2` remains; no finite-state
   exponential shell counterexample found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved content is the
section-localization lemma RB94; the lamplighter data are computational
probes.

---

## RB94 — Section localization and local `b`-centralizer check — PROVED / COMPUTATIONAL

Let `w` be a word in the ambient generators
`{X,Y,X^{-1},Y^{-1}}` of `W_j`, of length `L`. Look at its action on blocks
`u∈Ω_{j-1}`. Each `Y` or `Y^{-1}` letter contributes a local `b_m` or
`b_m^{-1}` at every block; each `X` or `X^{-1}` letter contributes a local
`a_m` or `a_m^{-1}` only at the single block whose current lower orbit is the
base target (`0` for `X`, `p^{-1}(0)`-type target for `X^{-1}`).

Define
\[
E(w)=\{\text{blocks }u:\text{ some }X^{\pm1}\text{ occurrence contributes
at }u\}.
\]
A given `X^{\pm1}` occurrence contributes at at most one block, so
\[
|E(w)|\le \#\{\text{$X^{\pm1}$ letters}\}\le L.
\tag{RB94.1}
\]
For `u∉E(w)`, all contributions are powers of `b_m`, so the local section of
`w` at `u` is
\[
\beta(w)=b_m^{e(w)},\qquad
e(w)=\#Y-\#Y^{-1},
\tag{RB94.2}
\]
independent of `u`. (Even if the lower orbit never reaches a base target,
the sequence of `b^{±1}` letters reduces to a single power of `b`.)

Hence a word of length `L` can have sections differing from the common
`β(w)` on at most `L` blocks of `Ω_{j-1}`, and therefore on at most `L`
cycles of `X_{j-1}` (cycles meeting `E(w)`). If `X_{j-1}` has a cycle
disjoint from `E(w)`, every block of that cycle has section `β(w)`.

For `w∈K_j^α`, fixedness under conjugation by `X_j` requires each cycle's
sections to be compatible with the cycle holonomy:
- nonbase cycles: constant section, automatically satisfied by `β(w)` if
  the cycle avoids `E(w)`;
- base cycle: sections conjugated once by `a_m` around the cycle; if the
  whole base cycle avoids `E(w)`, then
  `β(w)∈C_{A_m}(a_m)` is necessary.

**Local centralizer check.** For the alternating generators
`a_m=(0 1 2)` and `b_m` (the `m`-cycle for odd `m`, or the swap-modified
cycle for even `m`, of order `m` or `m-1` respectively), direct power
comparison gives
\[
\langle b_m\rangle\cap C_{A_m}(a_m)=\{1\}\qquad(m=5,\ldots,12).
\tag{RB94.3}
\]
Indeed the computed orders of `b_m` are `5,5,7,7,9,9,11,11` for
`m=5..12`, and only the identity power commutes with `a_m`. The explicit
cycle formulas show this for all `m>=5` (the support `{0,1,2}` of `a_m` is
not preserved by any nonzero power of `b_m`).

Consequences / limits:
- If `L<3^{j-1}` (the length of the unique maximal `X_{j-1}`-cycle), at
  least one block of that cycle lies outside `E(w)`, but the cycle may still
  contain touched blocks; a global `β(w)∈C(a)` conclusion requires that the
  twist edge and its neighboring blocks avoid `E(w)`, which is not
  guaranteed for `L>0`. A refined segment analysis on the maximal cycle is a
  possible route.
- The lemma bounds the number of non-generic cycles by `L`, but counting
  the possible exceptional local `A_m` assignments still requires new input;
  no quantitative upper bound on `|K_j^α∩B_R|` is completed.

**GOAL:** refine the segment analysis on the maximal `3^{j-1}`-cycle and
combine with `\langle b_m\rangle∩C(a_m)=1` to bound short fixed-kernel
elements, or prove many levels have `g_j>2R`.

---

## RB95 — Lamplighter finite-state kernel-girth and deep-fiber probe — COMPUTATIONAL / CANDIDATE

The finite-state lamplighter quotients `Q_n` (`a=(b,a)σ`, `b=(b,a)`) are
generated level by level (`Q_n -> Q_{n-1}`). Exact BFS through `R=12`:

| n | points | `|B_{12}(Q_n)|` | first radius > `Q_{n-1}` |
|---:|---:|---:|---:|
| 8 | 256 | 2,048 | — |
| 9 | 512 | 6,714 | 4 (`92` vs `91`) |
| 10 | 1,024 | 11,519 | 8 (`1952` vs `1888`) |

Using RB61.2 (`ball increase iff g<=2R`):
- `g(Q_9->Q_8) ∈ (6,8]` (word length `7` or `8`);
- `g(Q_{10}->Q_9) ∈ (14,16]` (word length `15` or `16`).

Thus the immediate kernel girth is growing roughly linearly with `n` (the
lamplighter finite-state tower is not a superlinear-girth example in this
window).

However, deeper projections of `Q_{10}` at `R=12` show increasing fibers
with gap:
\[
\begin{array}{c|rrrrrr}
Q_{10}\to Q_m & m=9 & 8 & 7 & 6 & 5 & 4\\ \hline
N_{10,m}^{glob}(12) & 2 & 8 & 16 & 32 & 64 & 208
\end{array}
\]
with quotient ball/distinct point counts `6714,2048,1024,512,256,64`.

Interpretation:
- For fixed small gap (`D-1`, `D-2`), lamplighter point fibers stay tiny
  (`2`, `8` at this radius), consistent with subexponential fixed-gap
  behavior.
- For a large gap (forgetting about half the levels), fibers are large
  (`64` to `208` here). This does not contradict RB38: the bottom `Q_4` is
  saturated and has far smaller word growth than `Q_{10}`, so exponential
  fiber growth is forced by the ball-size gap.
- No finite-state tower with superlinear moving kernel girth or a fixed-gap
  exponential-collision counterexample is obtained.

**Audit.** Exact BFS on `Q_n` degree `2^n<=1024`; `N` computed by exact
prefix projection `index >> (n-m)`. No asymptotic inference from `n<=10`.

---

## RB96 — B-G2 and B-G1 status after B26 — PROVED reductions / GOAL

### B-G2

The proved chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\]
with exact small values `g_2=3,g_3=5,g_4,g_5,g_6>20` and
`h_2=3,h_3=9,h_4∈[21,27],h_5∈[21,81],h_6∈[21,243]`.
RB94 gives a structural localization constraint on short words but no
asymptotic growth proof. The lamplighter tower shows linear immediate
kernel girth with small fixed-gap fibers and large far-gap fibers, but is
not a fixed-gap counterexample.

**GOAL (B-G2):** prove `D_delta(R)=O(1)`/`o(R)` or superlinear
kernel/relator girth growth, or construct a finite-state linear-girth
exponential-collision tower satisfying the relevant moving-bottom scaling.

### B-G1

The conditional class-stabilization criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\]
No new fixed-radius class counts beyond D4; `D_f(8)>4`, `D_f(10)>4`. No
finite-state exponential shell counterexample is found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal RB53.2, or construct a
finite-state exponential shell counterexample.

## Status mapping after B26

| Gate | B26 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Section-localization lemma `|E(w)|<=L`, common `Y`-projection section, `<b_m>∩C(a_m)={1}` for m5-12; all-D surjectivity from B25 retained | Turn segment localization on maximal 3^{j-1}-cycle into a short-ball upper bound on `K_j^α`; prove `D_delta(R)=O(1)/o(R)`; get `gamma<beta/2` |
| B-G2 / kernel fibers | Lamplighter immediate girth (`7-8`, `15-16`) and deep-fiber data; no counterexample | Prove superlinear girth/stabilization or relevant finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` unchanged; no class data beyond D4 | `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Section localization structure | Uniform moving centralizer short-ball/addressing control remains open |

**Audit conclusion.** RB94 is a proved support-counting lemma and the local
commuting-power check is exact algebra; lamplighter layers and fibers are
exact finite BFS. All B26 audit checks pass
(`output/routeB26_audit.json`). No result closes B-G1..B-G4, T, or F8.
