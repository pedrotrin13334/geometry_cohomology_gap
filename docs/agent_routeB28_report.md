# Route B28 report: counting obstruction for RB97, lamplighter girth sequence, and status

Date: 2026-12-17. Scope: Route B after Route B27. No shared docs were edited.
New files only:

- `scripts/routeB28_obstructions.py` and `output/routeB28_obstructions.json`
- `scripts/routeB28_audit.py` and `output/routeB28_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Counting DP and finite-level ball layers are
exact finite computations.

## Executive summary

1. **The RB97 length/exponent conditions alone cannot yield a
   subexponential bound on fixed-kernel balls (RB100, PROVED counting
   obstruction / COMPUTATIONAL).** RB97 says that when `L<3^{j-1}` and the
   twist edge is untouched, a short `w∈K_j^α` must have `Y`-exponent
   `e(w)≡0 mod ord(b_m)`. If also `L<ord(b_m)`, this becomes `e(w)=0`.
   However the number of freely reduced words of length `L` with `e=0`
   still has exponential rate `3`:
   \[
   \#\{w\text{ reduced length }L:e(w)=0\}
   \ \sim\ c\,\frac{3^L}{\sqrt L},
   \tag{RB100.1}
   \]
   because the alphabet is `X,X^{-1}` (two exponent-0 letters) plus
   `Y,Y^{-1}` (a 1D recurrent random walk). Exact DP counts confirm the
   linear-exponential scale: at `L=14`, `6,377,292` total reduced words
   and about `10.46%` have exponent 0. Thus a proof of
   `|K_j^α∩B_{2R}|=e^{o(R)}` must use the full kernel identity / fixedness
   constraints (including local `A_m` cancellations at exceptional blocks),
   not merely the length-`L` exception bound and the `b`-power condition.

2. **The finite-state lamplighter immediate kernel girths are piecewise
   small, not a superlinear counterexample (RB101, COMPUTATIONAL).**
   Extending the B26 ball data through `Q_6..Q_10`:
   \[
   \begin{array}{c|rrrr}
   \text{step }Q_n\to Q_{n-1} & n=7 & n=8 & n=9 & n=10\\ \hline
   \text{first ball-increase R} & 4 & 4 & 4 & 8\\
   g_n\text{ interval} & (6,8] & (6,8] & (6,8] & (14,16]
   \end{array}
   \]
   Thus the immediate kernel girth is `7-8` for four consecutive levels and
   `15-16` at `n=10`; it does not behave smoothly linearly or exponentially
   in this window. The deep projection fibers of B26 (`N(Q_{10}->Q_m)`:
   `2,8,16,32,64,208` for `m=9..4`) are driven by the large depth gap and
   bottom-growth mismatch (RB38), not by a fixed-gap exponential collision.
   No finite-state tower with superlinear kernel girth or a fixed-gap
   exponential-collision counterexample is obtained.

3. **No asymptotic bound on `|K_j^α∩B_{2R}|`, no `gamma<beta/2`, and no
   B-G1 closure are proved in B28 (RB102, GOAL).** The proved all-D
   centralizer surjectivity/order formula (B25) and the short-ball bound
   `|C_D(R)|<=3∏_{j=2}^D |K_j^α∩B_{2R}|` remain. Exact small kernel data
   remain
   \[
   g_2=3,\ g_3=5,\ g_4,g_5,g_6>20;\qquad
   h_2=3,\ h_3=9,\ h_4\in[21,27],\ h_5\in[21,81],\ h_6\in[21,243].
   \]
   B-G1 remains at `D_f(R)=o(R) => RB53.2` with
   `D_f(8),D_f(10)>4`; no finite-state exponential shell counterexample.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new content is the RB100
counting obstruction and the extended lamplighter girth data; the
asymptotic goals remain open.

---

## RB100 — Counting obstruction to the naive RB97 route — PROVED / COMPUTATIONAL

Let the alphabet be `{X,X^{-1},Y,Y^{-1}}` with inverses paired, and for a
freely reduced word `w` define `e(w)=#Y-#Y^{-1}` as in RB94/RB97. Words of
length `L` are counted by a 3-state transfer/random-walk model: the two
letters `X,X^{-1}` leave `e` unchanged, while `Y,Y^{-1}` move it by
`±1`, with no immediate inverse transition.

On `Z`, this walk is recurrent with diffusive scaling `e=O(\sqrt L)`;
therefore the probability of returning to `e=0` decays only as
`c L^{-1/2}`, giving (RB100.1) with total reduced count `4·3^{L-1}`. Exact
dynamic-programming counts (`routeB28_obstructions.py`):

| L | total reduced words | `e=0` count | fraction |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 4 | 108 | 22 | 0.2037 |
| 8 | 8,748 | 1,206 | 0.1379 |
| 12 | 708,588 | 79,926 | 0.1128 |
| 14 | 6,377,292 | 667,058 | 0.1046 |

The fraction decays polynomially; the count remains exponential at rate
`log 3`.

**Consequence.** RB97 imposes:
- at most `L` exceptional blocks (a polynomial-size localization);
- when the twist edge is untouched and `L<ord(b_m)`, `e(w)=0` (a
  polynomial-fraction condition).
Neither condition reduces the number of candidate reduced words below
`e^{(log3-o(1))L}`. Any proof of `|K_j^α∩B_{2R}|=e^{o(R)}` must therefore
use the stronger constraints:
- the word must represent identity in `W_{j-1}` (not merely have small
  exponent);
- at every exceptional block, the local section word in `a_m,b_m` must be
  identity in `A_m`;
- global fixedness under `X_j` links the values across all cycles.

Without these, the counting target cannot be met; this rules out the
simplest attempted closure from RB97.

**Audit.** Exact DP over `(last letter, exponent)` states for `L<=14`;
total counts match `4·3^{L-1}` and fractions are empirical finite values.
The asymptotic `c/sqrt L` is the standard recurrent 1D walk scaling (the
zero-step letters do not change the diffusive exponent). No group-theoretic
claim is inferred.

---

## RB101 — Extended lamplighter immediate kernel-girth data — COMPUTATIONAL

Using exact BFS layers for the finite-state lamplighter quotients `Q_n`
through R14 (`output/routeB28_obstructions.json`):

| n | points | ball layers R=4,8,12 | first increase over `Q_{n-1}` | `g_n` interval |
|---:|---:|---|---:|---|
| 6 | 64 | 88, 512, 512 | — | — |
| 7 | 128 | 90, 990, 1024 | 4 | `(6,8]` |
| 8 | 256 | 91, 1440, 2048 | 4 | `(6,8]` |
| 9 | 512 | 92, 1888, 6714 | 4 | `(6,8]` |
| 10 | 1,024 | 92, 1952, 11519 | 8 | `(14,16]` |

(The line for `Q_6` has no previous-level comparison in this table; `Q_7`
already differs from `Q_6` at R4.)

Observations:
- immediate kernel girths are `6-8` for `n=7,8,9`, then jump to `14-16` at
  `n=10`. The sequence is not smoothly linear nor clearly exponential in
  the small window; a piecewise/power-of-2 structure is possible but not
  determined.
- Balls saturate within the window at `Q_6` (512 by R8), `Q_7` (1024
  by R10), and `Q_8` (2048 by R12), while `Q_9` (7883 at R14) and `Q_10`
  (14784 at R14) are still growing. Thus the observed orders of `Q_7,Q_8`
  are only twice the preceding level; the `n=10` girth jump is not
  accompanied by a large-order jump visible at R14.
- In contrast, deep projections with large gap have fibers up to `208`
  (`Q_10->Q_4` at R12), as in B26, but this is explained by the bottom
  word-growth mismatch, not fixed-gap collision.

No finite-state tower with superlinear kernel girth or fixed-gap
exponential fibers is obtained. The lamplighter remains a candidate only
for a **growing-gap** statement, outside the B-G2 fixed/two-level target.

**Audit.** Exact permutations/balls degree `<=1024`; first-increase radii
and order saturation are exact finite computations.

---

## RB102 — Status of `gamma<beta/2`, B-G2, and B-G1 — PROVED reduction / GOAL

### Centralizer rate

The proved bound remains
\[
|C_{W_D}(X_D)\cap B_R|\le
3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|.
\tag{RB102.1}
\]
With B25 all-D centralizer surjectivity, the full centralizer order
recursion is exact, but the short-ball fixed-kernel factors are still
unbounded asymptotically. RB100 shows why RB97 alone cannot bound them.
**GOAL:** combine kernel identity and local `A_m` cancellation to bound
`|K_j^α∩B_{2R}|`, or prove `D_delta(R)=O(1)/o(R)`; then RB69.3 yields
`gamma<beta/2` and exponential `F^{max}`.

### B-G2

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\]
with `g_2=3,g_3=5,g_4,g_5,g_6>20` and `h_j` intervals from B24. No
superlinear girth proof or finite-state fixed-gap counterexample.

### B-G1

The conditional diagonal class criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\]
No new fixed-radius class counts beyond D4; `D_f(8)>4`, `D_f(10)>4`; no
finite-state exponential shell counterexample.

## Status mapping after B28

| Gate | B28 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Counting obstruction RB100: length+exponent constraints leave `~3^L/sqrt L` candidates, so kernel/local constraints must be used; lamplighter girths piecewise small | Bound `K_j^α` short balls using full kernel/A_m constraints, or prove `D_delta(R)=O(1)/o(R)`; get `gamma<beta/2` |
| B-G2 / kernel fibers | Exact girths `g_2=3,g_3=5,g_4..g_6>20`; lamplighter sequence `7-8,7-8,7-8,15-16` for n7-10 | Prove superlinear girth growth or construct fixed-gap exponential-collision finite-state tower |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` unchanged | `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Structural localization/counting limits clarified | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB100 is a proved combinatorial obstruction plus
exact DP counts; RB101 is exact finite BFS. All B28 audit checks pass
(`output/routeB28_audit.json`). No result closes B-G1..B-G4, T, or F8.
