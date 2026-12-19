# Route C29 report: three attempts on C-MH2a (localization budget, finite calibration, low-distance leaf subset)

Date: 2026-12-17. Scope: single-gate C-MH2a follow-up to C25/C26. Read only
`docs/agent_routeC26_report.md`, `docs/agent_routeC25_report.md`,
`docs/agent_routeC23_report.md`, and the C-MH2a row of `docs/proof_ledger.md`.
No shared docs edited; no scripts written; light arithmetic only.
Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** / **GOAL** / **FAILED ATTEMPT**.

## 1. Summary

1. **Attempt 1 (mean upper bound and ancestor-localization budget): REDUCED TO AN EXPLICIT BUDGET, NOT CLOSED.** The register-scheduling form of the C23/C26 section transition is proved: every level-`n` letter appends one generator to one child register, with `a/A` switching register orientation. The C26 local-cost heuristic is rechecked exactly as `1/6`; added to the C26 zero-excess lower bound gives `0.8902995`, leaving only `0.1097005` of `R=2^n` for all localization/even-level excess. Per-node overhead linear in embedding depth is fatal (it contributes `O(nR)`), so any proof must share ancestor traversal or pay only `o(1)` average per node.
2. **Attempt 2 (finite-level calibration/excess recurrence): NEW SHARPENED LEVEL-5 LOWER BOUND, NO ALL-`n` INPUT.** Using C23's exact `A4^2 -> A5` mean excess `2.58056640625` in the C26 two-coset recursion gives
   \[
   \mu_5^0=\frac{(2\mu_4^0+e_5^{00})+(2\mu_4^1+e_5^{11})}{2}
          =24.446533203125+\frac{e_5^{11}}2
   \ge 24.446533203125,
   \]
   hence `mu_5^0/32 >= 0.76395416`, strictly stronger than C26's `0.7236328`. A geometric sensitivity check shows the all-`n` average budget is delicate: if future terms `e_k/2^k` decay by `2^{-1/2}` per level from the exact `e_5/32`, the `A4`-leaf mean ratio is `0.9960<1`; decay by `3/4` exceeds `1`.
3. **Attempt 3 (low-distance leaf subset + entropy/Markov): NEW PROVED SUFFICIENT CONDITION.** Restricting every `A4` leaf to a subset `S` lowers the zero-excess mean ratio while preserving enough elements of `C^N_n`. For `S={d_{A4}\le12}` (`|S|=39`, mean `370/39`), the relative density loss in `C^N_n` is
   `epsilon_S = 1/24 + (1/16)log_2(64/39) = 0.086329 < 1/8` (margin `0.03867`),
   and the zero-excess mean ratio is `370/(39*16)=0.592949`, leaving excess budget `0.407051` per `R`. A proved average-excess bound below this budget plus Markov would close C-MH2a; no such lift bound is proved.

No attempt closes C-MH2a unconditionally. No positive-density obstruction was found.

## 2. Attempt 1: register scheduling and localization budget

**Register-scheduling lemma (PROVED from the C23 transition graph / C26 wreath recursion).**
For root-fixing lifts in `G_n`, discard the root bit and track the two child-section
registers `(X,Y)`:
- `b/B` appends `a/A` to the current second register without swap;
- `a` appends `b` to the first register and swaps;
- `A` appends `B` to the second register and swaps.
Equivalently every level-`n` letter appends exactly one generator letter to one of two
registers, and only `a/A` switches orientation. Thus a level-`n` word `W` of length `L`
produces section words `P,Q` with `|P|+|Q|=L` before reduction, and
`d_{G_n}(g)-d_{G_{n-1}}(u)-d_{G_{n-1}}(v)` measures navigation/cancellation waste.
For example `A b a` maps `(1,1)` to `(a,1)`, attaining the C21/C23 length `3` for the
one-coordinate target `(a,1)`. This model explains why one-coordinate lifts can have
large excess, but it gives lower bounds, not an all-`n` upper bound.

**Local heuristic arithmetic — COMPUTATIONAL ARITHMETIC CHECK (C26 eq. (9)).**
For odd `m=2j+1` (`j>=2`), the C26 flip `tau_m` has `d(tau_m)<=2^j+2` and fair nodes
count `2^{n-m}`. Averaging the fair bit gives
\[
 \sum_{j\ge2}\frac{2^{n-(2j+1)}}{2^n}\cdot\frac{2^j+2}{2}
 =\sum_{j\ge2}(2^{-j-2}+2^{-2j-1})=\frac18+\frac1{24}=\frac16.
\tag{1}
\]
This confirms C26's `1/6`. Adding it to the C26 zero-excess lower bound gives
\[
 0.7236328125+\frac16=0.8902994792<1,\qquad
 1-0.8902994792=0.1097005208.
\tag{2}
\]
Thus, **PROVED UNDER HYPOTHESES:** if one has constructed lifts for uniform `C^N_n`
whose total weighted excess beyond (1) is `<0.1097005 R - delta R` (uniform `delta>0`),
then `mu_n^0/R <=1-delta` and Markov gives a constant fraction of `C^N_n` inside `L_R`.
The missing step is exactly ancestor localization of the node flips.

**Why independent localization cannot work.** If embedding a node bit at depth `d` costs
additive overhead `gamma d`, summing over `2^{n-m}` nodes at fixed odd `m` gives normalized
contribution `~ sum_{m odd} 2^{-m} gamma(n-m)/2 ~ gamma n/48`, unbounded in `n`. Hence
localization must be shared across sibling nodes (tree traversal) or have `o(1)` average
per node, neither proved. **GOAL / FAILED attempt to prove this bound.**

## 3. Attempt 2: finite-level calibration and sharpened lower bound

C26 eq. (2) gives the exact two-coset mean recursion
\[
 \mu_k^0=2\mu_{k-1}^0+e_k^{00}\ (k\ {\rm even}),\quad
 \mu_k^0=\mu_{k-1}^0+\mu_{k-1}^1+e_k^{\rm same}\ (k\ {\rm odd}),
\tag{3}
\]
with analogous `mu_k^1` and nonnegative excesses by C22-5.

**Sharpened level-5 lower bound — PROVED using C23/C26 base data.**
At `n=5`, `U_5^0` has equiprobable section branches `(U_4^0)^2=A_4^2` and
`(U_4^1)^2`. C23's exact `A_4^2 -> A_5` lift has mean excess
`e_5^{00}=2.58056640625`, while `e_5^{11}>=0`. Therefore
\[
 \mu_5^0=\frac{(2\cdot11.53125+2.58056640625)+(2\cdot11.625+e_5^{11})}{2}
 =24.446533203125+\frac{e_5^{11}}2,
\tag{4}
\]
so `mu_5^0/32 >= 0.76395416`. C26's `0.7236328` corresponds to setting both `e_5`
terms to zero; the exact C23 term raises the lower bound by `0.0403213`. This does not
assume anything about `e_5^{11}` beyond nonnegativity.

**Sensitivity of the all-`n` budget — COMPUTATIONAL CALIBRATION.**
Using `A_4` leaves, `m_n/2^n = mu_4^0/16 + sum_{k>=5} e_k/2^k`, with
`mu_4^0/16=0.720703125`. Starting from the exact term `e_5/32=0.0806427`:
if `e_k/2^k` decays geometrically with ratio `r`, the tail is `0.0806427/(1-r)`.
At `r=2^{-1/2}` the total is `0.720703+0.27532=0.99602<1`; at `r=1/2` it is
`0.88199`; at `r=3/4` it is `1.0433>1`. Thus a proof needs average excess growing
no faster than about `2^{k/2}` (with a very small margin), or faster decay. C23's
`e_6>=16` is one sparse extremal pair, not an average; exact `e_6` and the even-level
average recurrence remain uncomputed. **GOAL.**

## 4. Attempt 3: low-distance leaf subset, entropy budget, Markov condition

By C25, `A_n` is isomorphic to `A_4^{2^{n-4}}` via the lift `L_n`. For any nonempty
`S subset A_4`, let `S_n` be the corresponding Cartesian power inside `A_n`. Then
\[
 \frac{|S_n|}{|C^N_n|}
 =\frac{|S_n|}{|A_n|}\frac{|A_n|}{|C^N_n|}
 =(|S|/64)^{2^{n-4}}\,2^{-F_n}.
\tag{5}
\]
Since `F_n/2^n -> 1/24`, the relative-density exponent loss is
\[
 \varepsilon_S=\frac{1}{24}+\frac{1}{16}\log_2\frac{64}{|S|}.
\tag{6}
\]
If uniform `S_n` admits constructed words with mean length `<R=2^n` by a uniform gap
(equivalently if lifts of pairs from `S_{k-1}` have average excess `e_k^S` satisfying
`m_4^S/16 + limsup sum_{k>=5} e_k^S/2^k <1`), Markov gives a constant positive fraction
of `S_n` inside `L_R`. If `epsilon_S<1/8`, this closes C-MH2a with `epsilon` chosen
between `epsilon_S` and `1/8`, because the constant fraction is absorbed into the
`o(1)` exponent. **PROVED UNDER HYPOTHESES.**

Using the exact C22/C26 `A_4` histogram `{0:1,6:4,8:9,10:13,12:12,14:16,16:9}`:

| subset choice | `|S|` | mean `m_4^S` | base `m_4^S/16` | loss `epsilon_S` | margin `1/8-epsilon_S` | excess budget `1-m_4^S/16` |
|---|---:|---:|---:|---:|---:|---:|
| cheapest 27 (`d<=10`) | 27 | 8.37037 | 0.523148 | 0.119486 | 0.005514 | 0.476852 |
| cheapest 32 | 32 | 8.93750 | 0.558594 | 0.104167 | 0.020833 | 0.441406 |
| `d<=12` | 39 | 9.48718 | 0.592949 | 0.086329 | 0.038671 | 0.407051 |
| all `A_4` | 64 | 11.53125 | 0.720703 | 0.041667 | 0.083333 | 0.279297 |

For example, the `d<=12` subset gives a safe density margin `0.03867` bits/R and still
allows weighted average lift excess up to `0.40705 R`; this is more than twice the
local heuristic `1/6=0.16667` of (1). It also absorbs ancestor overhead more generously
than the C26 routing, but only if an all-`n` average bound for the true lift excess
`e_k^S` is proved. The cheapest-27 row has the largest raw excess budget but a very
small density margin and is less robust.

**Chebyshev/Chernoff alternative — FAILED TO IMPROVE THE BOTTLENECK.** Chebyshev still
needs mean `<R+o(R)` plus `Var=o(R^2)`; it does not relax the mean threshold here.
Chernoff on independent quotient bits could in principle tolerate mean `>R` if node
costs were independent and bounded, but the C23 one-coordinate excess shows section
costs are not independent of ancestor/localization effects; no independence or
quasi-independence estimate is available. No positive-density obstruction to ball
access was found.

## 5. Status and adversarial audit

- **PROVED:** register-scheduling lemma for lifts; exact entropy-density formula (6);
  general conditional Markov reduction of Attempt 3; exact local-sum evaluation (1);
  sharpened level-5 lower bound (4) using C23's exact `e_5^{00}` and `e_5^{11}>=0`.
- **PROVED UNDER HYPOTHESES:** any all-`n` constructed-lift average bound below the
  row budget in Attempt 3 (with uniform gap) closes C-MH2a with `epsilon_S<1/8`.
  Attempt 1 likewise closes if localization overhead is `<0.1097005 R-delta R` beyond
  the C26 local heuristic.
- **COMPUTATIONAL/BASE INPUTS:** exact `A_4` histogram and `e_5^{00}=2.58056640625`
  from C23/C26; table arithmetic checked by a short single-threaded calculation.
- **GOAL / NOT CLOSED:** all-`n` average lift excess (including even-level localization);
  shared ancestor-traversal construction; positive-density obstruction; closure of
  C-MH2a.
- **Audit caveats:** (i) Eq. (4) uses C23 data for the `A_4^2` branch only; the unknown
  `e_5^{11}>=0` is kept, so no equality is assumed. (ii) Do not add the full `1/6`
  heuristic to the sharpened bound (4) without removing the level-5 piece, since the
  exact `e_5^{00}` is already included. (iii) The subset `S_n` uses C25's isomorphism and
  includes the quotient entropy loss `F_n/2^n ->1/24`; the density exponent is relative
  to `C^N_n`, matching C25/C26. (iv) Markov needs a genuine uniform gap `1-mean/R >=
  delta>0`; merely `mean<R` with gap tending to zero would require a separate
  lower-bound on `1-mean/R` to keep the `o(1)` exponent honest, and all table budgets
  have room for such a gap. (v) No claim is made that the local `2^{k/2}` scaling is
  proved, or that C-MH2a fails.
