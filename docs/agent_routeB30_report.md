# Route B30 report: lower bound on `D_delta`, relator-split short `K_j^α` elements, and status

Date: 2026-12-17. Scope: Route B after Route B29. No shared docs were edited.
New files only:

- `scripts/routeB30_structural_checks.py` and
  `output/routeB30_structural_checks.json`
- `scripts/routeB30_audit.py` and `output/routeB30_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**.

## Executive summary

1. **RB107 (PROVED): stabilization depth is at least logarithmic;
   uniform bounded `D_delta` is impossible.** For every `j≥2`,
   `X_j^{3^{j-1}}` is a nonidentity element of `K_j^α`, of ambient word
   length `3^{j-1}`. Hence its kernel girth satisfies
   `g_j≤3^{j-1}`. By B14's ball-increase equivalence, every `j` with
   `3^{j-1}≤2R` produces a strict deficit drop at depth `j`, so
   \[
   \boxed{\ D_\delta(R)\ \ge\ 1+\lfloor\log_3(2R)\rfloor
   \quad (2R\ge3).\ }
   \tag{RB107.1}
   \]
   Thus `D_delta(R)=O(1)` is false for large `R`; the bounded-depth
   branch of RB105 is empty. The only viable favorable rate for the
   product bound is genuinely sublinear `D_delta(R)=o(R)` (or an
   independently small product), not bounded depth. The exact B13 data
   `D_delta(4,6,8,10)=3` are consistent, with lower bounds
   `2,3,3,3`.

2. **RB108 (PROVED construction + COMPUTATIONAL): a relator-splitting
   family gives short nonbase fixed-point `K_j^α` elements, and at
   depth 5 beats the base-cycle threshold `M_5=81`.** Let
   `L_{j-1}=ord(Y_{j-1})=lcm{ord(b_m):5≤m≤j+3}`. For any `a∈Z` and
   `ε=±1`, the word
   \[
   w_{j,a,ε}=Y_j^a\,X_j^ε\,Y_j^{-L_{j-1}}\,X_j^{-ε}\,
   Y_j^{L_{j-1}-a}
   \tag{RB108.1}
   \]
   has length `2L_{j-1}+2` and projects to `1` in `W_{j-1}` because
   `Y_{j-1}^{L_{j-1}}=1`; hence it lies in `ker(W_j→W_{j-1})`.
   At `j=5`, `L_4=35`, all `70` pairs `(a,ε)` give nonidentity kernel
   words of length `72`, and `28` of them commute with `X_5` with
   support on a **single fixed point** of `X_4`. Therefore
   \[
   h_5≤72<81=M_5,\qquad |K_5^α∩B_{72}|\ge 29.
   \tag{RB108.2}
   \]
   This **disproves** any universal lower bound `h_j≥3^{j-1}` for the
   full `K_j^α`: the RB103 threshold `M_j` applies only to the
   base-cycle component, not to nonbase fixed-cycle components. It also
   improves the B24 upper bound `h_5≤81` to `h_5≤72` and gives
   `g_5≤72` for the full kernel.

3. **Explicit shortest `K_2^α/K_3^α` witnesses verified.**
   The B29 radius-12 `K_3^α` fixed-point element is exactly the
   `j=3` relator split
   `Y^2 X Y^{-5} X^{-1} Y^3` (length 12). Witnesses for the
   `K_2^α` nonbase elements at lengths 10 and 12, and the base powers
   `X_2^{±3}`, `X_3^{±9}`, are checked to project to identity,
   commute with `X`, and have the claimed support.

4. **Priorities not closed.** No subexponential upper bound on nonbase
   `|K_j^α∩B_{2R}|` or product-rate `<beta/2` is proved; in fact RB108
   adds genuine short nonbase elements. No superlinear girth or upper
   `D_delta(R)=O(logR)` is proved. B-G1 diagonal class/shell remains
   open (the B29 lamplighter class diagnostic is unchanged); no
   finite-state shell counterexample is found.

---

## RB107 — Logarithmic lower bound for `D_delta` — PROVED

For `j≥2`, let `M_j=3^{j-1}`. As shown in B25/RB103, `X_j^{M_j}`
projects to `X_{j-1}^{M_j}=1` in `W_{j-1}` and has base section
`a_{m_j}` on the whole maximal base cycle `C_0`; it is therefore a
nonidentity element of `K_j^α` with ambient word length `M_j` (the word
`X_j` repeated `M_j` times). Hence the shortest kernel word satisfies
\[
g_j\le h_j\le M_j=3^{j-1}.
\tag{RB107.2}
\]
B14's equivalence (RB61.2) says
\[
|B_R(W_j)|>|B_R(W_{j-1})|
\quad\Longleftrightarrow\quad g_j\le2R
\quad\Longleftrightarrow\quad
\delta_j(R)<\delta_{j-1}(R).
\tag{RB107.3}
\]
Whenever `3^{j-1}≤2R`, (RB107.2) gives `g_j≤2R`, so the deficit drops
at depth `j`. The largest such `j` is
`j=1+floor(log_3(2R))` (for `2R≥3`), proving (RB107.1).

**Consequences.**
- `D_delta(R)` is unbounded and diverges at least as `log_3 R`. Any
  attempt to close B-G2/centralizer rate by proving a uniform bound
  `D_delta(R)≤K` is impossible.
- The observed B13 stabilization `D_delta(R)=3` for `R≤10` is
  consistent: the lower bounds are `2,3,3,3` at `R=4,6,8,10`.
- At the ~`log_3(2R)` active depths, `K_j^α∩B_{2R}` contains at least
  the three distinct elements `1, X_j^{±M_j}` (whenever `M_j≤2R`).
  This is only a polynomial-in-`R` lower contribution and does not
  bound the centralizer product from above or give an exponential
  lower rate beyond the universal-commuter bound RB69.1.
- RB107 does not provide an upper bound on `D_delta`; proving
  `D_delta(R)=O(logR)` would require a lower bound `g_j≥c^j` for all
  large `j`, which is still open.

**Audit.** `routeB30_structural_checks.py` compares the formula
`1+floor(log_3(2R))` with the B13 rows (`R=4,6,8,10`); all satisfy
`lower≤observed`. The formula is also tabulated for `R=1..50` and
audited.

---

## RB108 — Relator-split short `K_j^α` elements — PROVED / COMPUTATIONAL

Let `o_m=ord(b_m)`; from the explicit `alt_gens` cycles,
`o_m=m` for odd `m` and `o_m=m-1` for even `m` (the largest odd `≤m`).
Then
\[
L_D:=ord(Y_D)=\operatorname{lcm}_{5\le m\le D+4} o_m,
\tag{RB108.3}
\]
since `Y_D` has local `b_{D+4}` at every block and lower `Y_{D-1}`,
recursively.

For `j≥2`, `a∈Z`, `ε=±1`, define `w_{j,a,ε}` by (RB108.1) with
`L=L_{j-1}`. It has exactly `2L+2` letters. Its projection to
`W_{j-1}` is
\[
Y_{j-1}^a X_{j-1}^ε Y_{j-1}^{-L} X_{j-1}^{-ε}
Y_{j-1}^{L-a}
=Y_{j-1}^a X_{j-1}^ε 1 X_{j-1}^{-ε}Y_{j-1}^{L-a}
=Y_{j-1}^L=1,
\]
so `w_{j,a,ε}∈ker(W_j→W_{j-1})`. No commutation is used here.

### Exact finite check at `j=3,4,5`

For all `a∈{0,…,L-1}` and both signs:

| `j` | `L=ord(Y_{j-1})` | word length | `M_j=3^{j-1}` | nonidentity kernel words | commuting `K_j^α` words | support |
|---:|---:|---:|---:|---:|---:|---|
| 3 | 5 | 12 | 9 | 10 / 10 | 4 / 10 | one fixed point each |
| 4 | 35 | 72 | 27 | 0 / 70 | 0 | (`Y_4^{35}=1`, all split words collapse) |
| 5 | 35 | 72 | 81 | 70 / 70 | 28 / 70 | one fixed point each |

At `j=5`, `o_9=9` and `9∤35`, so `Y_5^{35}` is nontrivial; all 70
split words are nonidentity. The 28 commuting ones (`a` values
`2,3,4,7,8,9,12,13,14,17,18,19,22,23,24,27,28,29,32,33,34` with the
appropriate signs; see JSON) have support size 1, hence lie in
`K_5^α` with fixed-cycle section. Therefore `h_5≤72`, improving
`h_5≤81` from B24, and `g_5≤72`. Since `72<81=M_5`, this is a direct
counterexample to the conjecture that all short nonidentity elements of
`K_j^α` have length at least the base-cycle threshold `M_j`. Only the
base-cycle *component* obeys RB103's `M_j` lower bound; nonbase
fixed-cycle components can be shorter.

The arithmetic table also flags `j=7` (`L_6=315`, split length 632,
`M_7=729`, `o_11=11∤315`) and `j=8` (`L_7=3465`, length6932,
`M_8=2187`, `o_12=11|3465`); the `j=7` construction is a candidate
short word but was not evaluated as a `W_7` permutation in B30.

### Explicit small witnesses

`routeB30_structural_checks.py` evaluates the B29 witness strings in
`W_2,W_3` and confirms projection identity, commutation with `X`, and
support:

| `D` | word | length | support | cycles |
|---:|---|---:|---:|---|
| 2 | `X^3` | 3 | 3 | base 3-cycle |
| 2 | `Yi Xi Yi Xi Y Xi Yi Xi Y Y` | 10 | 2 | two fixed points |
| 2 | `X Y Y X Yi Yi Xi Yi Yi Xi Y Y` | 12 | 2 | two fixed points |
| 3 | `X^9` | 9 | 9 | maximal 9-cycle |
| 3 | `Y^2 X Y^{-5} X^{-1} Y^3` | 12 | 1 | one fixed point |

The `D=3`, radius-12 witness is precisely the `j=3,a=2,ε=+1`
relator split.
This explains the mechanism: a relator `Y_{j-1}^{L}=1` of the quotient
is split around `X_j` conjugations; in `W_j` its two complementary
`Y` powers and the nontrivial local `Y_j^{-L}` cancel everywhere except
at the blocks hit by the `X` letters, producing an `A_m` section
there.

**Audit.** `routeB30_audit.py` checks B29 audit, B13 lower-bound
consistency, all five witness words, the exact `j=3,4,5` split counts
and supports, the improvement `h_5:81→72`, and the arithmetic
table. All checks pass (`all_checks_ok: true`).

**Limits.** RB108 provides lower-bound/explicit short elements, not an
upper count bound. It shows that any proof of small nonbase
`K_j^α∩B_{2R}` must genuinely use the local `A_m` cancellation and
quotient identity; support localization alone cannot exclude these.

---

## Status after B30

| Gate | B30 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer rate | RB107 kills bounded `D_delta`; RB108 shows short nonbase fixed-point `K_j^α` at `j=5` length72<M81 | Bound nonbase short `K_j^α` balls counting/local cancellation; or product-rate `<beta/2`; bounded-depth route is impossible |
| B-G2 / kernel fibers | `D_delta(R)≥1+floor(log_3(2R))`; `g_5≤72`; bounded `D_delta` ruled out | Prove `D_delta(R)=O(logR)`/superlinear `g_j`, or `o(R)`; or finite-state fixed-gap collision |
| B-G1 / shell cumulative | No new class/shell computation; B29 lamplighter diagnostic remains | Prove `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Explicit nonbase mechanism RB108; no uniform control | Uniform moving centralizer/addressing control |

**Audit conclusion.** All B30 checks pass. RB107 and the projection
identity of RB108 are proved; RB108's finite split/witness tables are
exact. No result closes B-G1..B-G4, T, or F8.
