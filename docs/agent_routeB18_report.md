# Route B18 report: centralizer short-ball upper criteria, full `W_2/W_3` centralizer orders, and B-G2/B-G1 status

Date: 2026-12-17. Scope: Route B after Route B17. No shared docs were edited.
New files only:

- `scripts/routeB18_gap_W3.py` and `output/routeB18_gap_W3.json`
- `scripts/routeB18_audit.py` and `output/routeB18_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. GAP group-order queries are bounded exact
finite-group computations.

## Executive summary

1. **Short centralizer balls are bounded by point fibers to fixed levels and,
   under injective stabilization, by the centralizer at the stabilization
   depth (RB71, PROVED).** For `C_D(R):=C_{W_D}(X_D)∩B_R(W_D)`:
   \[
   \boxed{\ |C_D(R)|\ \le\
   |C_2(X_2)\cap B_R(W_2)|\; N_{D,2}^{glob}(R)
   \ \le\ 3{,}499{,}200\; N_{D,2}^{glob}(R).\ }
   \tag{RB71.1}
   \]
   This follows because projection sends centralizer elements to
   centralizer elements (`π(h)X_2=X_2π(h)`) and each point fiber has size at
   most `N_{D,2}^{glob}`. It would give subexponential centralizer growth if
   `N_{D,2}` were subexponential, **but** RB38 forces
   `N_{D,2}>=|B_R(W_D)|/|W_2|`; once `W_2` is saturated in radius and `W_D`
   has exponential word growth, this lower bound itself has rate `beta`,
   so (RB71.1) alone cannot prove `gamma<beta/2`.
   More usefully, if the deficit-stabilization depth satisfies
   `D_delta(R)<D`, then the projection `W_D->W_{D_delta(R)}` is injective on
   `B_R` (RB58.3), so
   \[
   \boxed{\ |C_D(R)|\ \le\
   |C_{D_\delta(R)}(X_{D_\delta(R)})\cap B_R|.\ }
   \tag{RB71.2}
   \]
   In particular, if `D_delta(R)<=K` uniformly (or is bounded along moving
   levels), then `|C_D(R)|<=|C_K(X_K)|` is constant: the centralizer ball
   has rate `gamma=0`, and RB69.3 forces exponential max class fibers. This
   links the centralizer upper rate directly to the B-G2 kernel-girth
   stabilization problem.

2. **Full centralizer orders grow enormously from `W_2` to `W_3`, but the
   centralizer index grows much faster (RB71, GAP/COMPUTATIONAL).** Bounded
   GAP queries give:
   \[
   \begin{array}{c|r|r|r}
   D & |W_D| & |C_{W_D}(X)| & \log(|W_D|/|C|)\\ \hline
   2 & 362{,}797{,}056{,}000{,}000 & 3{,}499{,}200 & 18.46\\
   3 & 117\text{-digit integer} & 60\text{-digit integer} & 132.35
   \end{array}
   \]
   Numerically `\log|W_3|=268.49`, `\log|C_{W_3}(X)|=136.13`,
   `\log[W_3:C]=132.35`, compared with `\log|W_2|=33.52`,
   `\log|C_{W_2}(X)|=15.07`, `\log[W_2:C]=18.46`.
   The full centralizer order grows by a factor `e^{121}` while the group
   grows by `e^{235}`, so the centralizer is an exponentially tiny fraction
   of `W_3` and the index grows by `e^{114}`. These are full-group orders,
   not short-ball bounds; they show that full centralizer orders are far
   above the B17 weighted-product lower counts and cannot substitute for a
   short-ball upper bound.

3. **The B17 lifting-failure census gives a structural obstruction to
   upper-bounding centralizer lifts.** Of the `119` distinct R14 `W_2`
   commuters, `45` fail to commute with `X` in each of `W_3..W_6`; only
   `74` lift at those levels. Thus centralizer fibers `C_D -> C_{D-1}` are
   strictly constrained by section conditions (not all quotient centralizer
   elements lift), but no quantitative upper bound on the lifted fraction is
   proved.

4. **B-G2 and B-G1 remain open on their proved reductions (RB72/RB73).**
   - B-G2: `R_def(W_{D-1})<=r(W_{D-1})<=g_D<=2R_D^inc`, exact small bounds
     `g_2∈{3,4}`, `g_3∈{5,6}`, `g_4,g_5,g_6>20`. Proving `D_delta(R)=O(1)`
     or `o(R)` would simultaneously settle point fibers and (by RB71.2)
     bounded/ subexponential centralizer balls. No superlinear girth proof
     or finite-state linear-girth exponential-collision counterexample.
   - B-G1: the conditional class-stabilization criterion `D_f(R)=o(R) =>
     free shell ratio>1 => RB53.2` remains; exact data still give
     `D_f(8),D_f(10)>4`; no finite-state exponential shell counterexample.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved results are the
short-ball upper bounds (RB71.1)-(RB71.2); the `W_3` orders are exact
bounded GAP computations.

---

## RB71 — Centralizer short-ball upper bounds and exact full orders — PROVED / COMPUTATIONAL

### Bound through a fixed quotient

Let `π_{D,2}:W_D->W_2` be the tower projection and restrict it to
`C_D(R)`. If `h∈C_{W_D}(X_D)` and `π(h)=q`, then
`q X_2 = q π(X_D)=π(q X_D)=π(X_D q)=X_2 q`, so `q∈C_{W_2}(X_2)`, and
`q∈B_R(W_2)` because `π(B_R(W_D))=B_R(W_2)`. Every `q` has at most
`N_{D,2}^{glob}(R)` preimages in `B_R(W_D)`. Hence
\[
\boxed{\ |C_D(R)|\ \le\
|C_{W_2}(X_2)\cap B_R(W_2)|\, N_{D,2}^{glob}(R)\ \le\
3{,}499{,}200\, N_{D,2}^{glob}(R).\ }
\tag{RB71.1}
\]
This is **PROVED**.

Limitation: by RB38, `N_{D,2}(R)>=|B_R(W_D)|/|B_R(W_2)|`. For fixed finite
`W_2`, `|B_R(W_2)|` saturates at `|W_2|=3.63e14`; if `|B_R(W_D)|` has
exponential rate `beta`, then `N_{D,2}` has rate at least `beta` eventually.
Thus RB71.1 gives only `gamma<=beta`, insufficient to prove
`gamma<beta/2`. The bound is nontrivial (and proves `gamma=0`) only if
`N_{D,2}` itself is subexponential, which cannot hold once `W_2` saturates
and `W_D` has positive exponential word growth. In particular a fixed-`W_2`
projection cannot prove the desired centralizer upper rate asymptotically.

### Bound through the deficit-stabilization depth

If `D>=D_delta(R)+1`, RB58.3 says every adjacent projection from `W_D`
down to `W_{D_delta(R)}` is injective on `B_R`. Their composition is
injective on `B_R` and maps `C_D(R)` into
`C_{W_{D_delta}}(X_{D_delta})∩B_R`. Therefore
\[
\boxed{\ |C_D(R)|\ \le\
|C_{D_\delta(R)}(X_{D_\delta(R)})\cap B_R|.\ }
\tag{RB71.2}
\]
Consequences:

- **Bounded stabilization depth.** If `D_delta(R)<=K` for all large `R`
  (for example bounded by a fixed finite depth along the moving tower),
  then `|C_D(R)|<=|C_K(X_K)|` is a fixed constant; `gamma=0`, and RB69.3
  gives exponential max class fibers. The finite data `D_delta(R)=3` for
  `R<=10` are consistent with `K=3`, but do not prove it asymptotically.
- **Sublinear stabilization depth.** If `D_delta(R)=o(R)`, then the upper
  problem reduces to centralizer balls in the moving bottom
  `W_{D_delta(R)}`; one still needs their rate `<beta/2`. If `D_delta(R)`
  grows slowly enough and full centralizer orders in the bottom are
  subexponential in the moving radius, RB71.2 would close the upper bound.
- **Full-injectivity case.** When ball sizes of `W_D` and `W_{D-1}` agree
  through all lower levels to `W_j`, `C_D(R)` injects into `C_j(R)`;
  iterating across one or two levels gives `|C_D(R)|<=|C_{D-2}(R)|`, but
  does not by itself yield a rate unless the recursion reaches a bounded
  depth.

**GOAL:** prove a bound on `D_delta(R)` (B-G2) or directly bound the lift
multiplicity of centralizer elements over each quotient centralizer point.
The 45/119 R14 lifting failures show that not every quotient centralizer
word lifts; a quantitative upper bound on the lifted subset is missing.

### Exact full centralizer orders `W_2, W_3` — COMPUTATIONAL

Bounded GAP queries (`routeB18_gap_W3.py`, 30 s timeout, `SizeScreen` to
avoid wrapping) give exact integers:

| D | `|W_D|` | `|C_{W_D}(X)|` | `\log(|W_D|/|C|)` |
|---:|---|---|---:|
| 2 | `362,797,056,000,000` | `3,499,200` | `18.4568` |
| 3 | `399650147568277068966439001400082266964686556445385075328251567267600636674310144000000000000000000000000000000000000` | `132214588660391176200902794165299510352281600000000000000000` | `132.3535` |

Log comparisons:
- `W_2`: `log|W|=33.5249`, `log|C|=15.0680`, `log index=18.4568`;
- `W_3`: `log|W|=268.4853`, `log|C|=136.1318`, `log index=132.3535`.
- Growth increments `log|W_3|-log|W_2|=234.9604`,
  `log|C_3|-log|C_2|=121.0637`,
  `log index_3-log index_2=113.8967`.

The full centralizer order grows enormously (from 7 to 60 decimal digits),
so any claim that the full centralizer stays small is false. At the same
time the centralizer index grows faster, so the centralizer is a smaller
fraction of `W_3` (`exp(-132)` vs `exp(-18)` in `W_2`). Full orders are far
above the weighted short-product counts (`6,448` by cost 50 in `W_2`), so
full-order data cannot upper-bound short balls; they show why a short-ball
analysis is necessary.

**Audit.** RB71.1/RB71.2 are exact projection/fiber counting. GAP returns
both orders and `|W_3|` is divisible by `|C|`; no unbounded GAP search was
run. Logs are natural logarithms of exact Python integers.

---

## RB72 — B-G2 kernel/relator girth status — PROVED reductions / GOAL

The proved chain from B15/B16 remains:
\[
R_{\rm def}(W_{D-1})\ \le\ r(W_{D-1})\ \le\ g_D\
\le\ 2R_D^{\rm inc},
\tag{RB72.1}
\]
with exact small bounds:
- kernel girths `g_2∈{3,4}`, `g_3∈{5,6}`, `g_4,g_5,g_6>20`;
- relator intervals `r(W_1)∈[2,4]`, `r(W_2)∈[3,6]`,
  `r(W_3..W_6)∈[9,18]`;
- fixed degree `d=5`: `g_3^fix∈(8,10]`, `g_4^fix>20`.

RB71.2 adds a new sufficient target: if the kernel girths are large enough
that `D_delta(R)<=K` uniformly, then not only all moving point fibers
vanish but also the centralizer ball rate is zero (hence exponential
`F^{max}`). No superlinear girth proof is yet obtained. No finite-state
tower with linear kernel girths and exponentially many kernel elements of
length `<=2R` is known.

**GOAL (B-G2):** prove `D_delta(R)=o(R)` (or bounded) from section
recursion, or construct the finite-state linear-girth exponential-collision
counterexample.

**Audit.** RB72.1 is the previously proved inequality chain; no new
asymptotic bound is asserted.

---

## RB73 — B-G1 class/shell status — CONDITIONAL / GOAL

The class-stabilization criterion from B14-B17 remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\tag{RB73.1}
\]
No new fixed-radius class counts beyond D4 were computed; exact data show
`D_f(8)>4` (`1107<1387`) and `D_f(10)>4` (`6665<9519`).
Finite-state shell tests remain: odometer polynomial shell counterexample,
Bellaterra/free-product positive model, fixed-degree/alternating positive
local `S` terms, lamplighter small point/two-level fibers. No finite-state
exponential-growth shell counterexample was found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal cumulative RB53.2, or
construct a finite-state exponential shell counterexample.

**Audit.** RB73.1 is the B14 conditional theorem; class data are exact from
prior outputs. No new claim is made.

## Status mapping after B18

| Gate | B18 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | RB71.1 fixed-quotient bound (insufficient asymptotically); RB71.2 injective-stabilization bound; bounded `D_delta(R)<=K` or sublinear with controlled bottom rate gives `gamma<beta/2`; exact `W_3` full orders | Prove `D_delta(R)=O(1)/o(R)` or a direct short centralizer upper bound; decide `gamma<beta/2` vs `>=`; quantify centralizer lift fraction |
| B-G2 / kernel fibers | Girth chain unchanged; RB71.2 links bounded stabilization depth to centralizer; no counterexample | Prove superlinear girth growth / `D_delta(R)=o(R)` or finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Class-stabilization criterion unchanged; no new class counts beyond D4 | Prove `D_f(R)=o(R)` / RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Full centralizer order and index growth measured at D2,D3; lifting failure census | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB71.1/RB71.2 are proved finite counting/bounds;
`W_3` orders are exact bounded GAP computations. All B18 audit checks pass
(`output/routeB18_audit.json`). No result closes B-G1..B-G4, T, or F8.
