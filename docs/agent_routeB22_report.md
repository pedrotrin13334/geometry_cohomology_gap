# Route B22 report: fixed-kernel short-ball sparsity, `D=5` lift probe, and B-G2/B-G1 status

Date: 2026-12-17. Scope: Route B after Route B21. No shared docs were edited.
New files only:

- `scripts/routeB22_K3_ball.py` and `output/routeB22_K3_ball.json`
- `scripts/routeB22_lift_D5_probe.py` and `output/routeB22_lift_D5_probe.json`
- `scripts/routeB22_audit.py` and `output/routeB22_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Exact ball enumerations and lift-obstruction
tests are finite computations.

## Executive summary

1. **The fixed-kernel short balls become sparser with depth in the
   computed range (RB82, COMPUTATIONAL).**
   - `K_2^α` (`W_2->W_1` kernel, order `1,166,400`) has ball counts
     `1,1,1,3,3,3,3,3,3,3,5,5,7` for `R=0..12`.
   - `K_3^α` (`W_3->W_2` kernel) has counts
     `1,1,1,1,1,1,1,1,1,3,3` for `R=0..10`: trivial through `R=8`, then
     `X^{±9}` appear at `R=9`.
   - `K_4^α` is trivial through `R=10` automatically because `g_4>20`
     (no nonidentity kernel element of length `<=20`).
   Thus successive fixed kernels require longer minimal words: first
   nontrivial at `R>=3`, `R=9`, and `R>=11` respectively. Against the
   centralizer kernel-product bound
   \[
   |C_{W_D}(X)\cap B_R|\le
   3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|,
   \tag{RB82.1}
   \]
   this is strong finite evidence that short fixed-kernel balls stay small,
   e.g. for `D<=6,R=5` only `K_2^α` count `5` and `K_3^α` count `3` can be
   nonidentity at `2R=10`, giving
   \[
   |C_{W_D}(X)\cap B_5|\ \le\ 3\cdot5\cdot3=45
   \quad(2\le D\le6,\ \text{using }g_4,g_5,g_6>20).
   \tag{RB82.2}
   \]
   No asymptotic bound on `|K_j^α∩B_{2R}|` is yet proved.

2. **The simplest `W_5` kernel powers lift, giving no `D=5` surjectivity
   failure (RB83, COMPUTATIONAL / GOAL).** The kernel `K_4^α` contains
   `X_4^{27}` and `X_4^{54}=X_4^{-27}` (since `ord(X_4)=81` and its
   projection to `W_3` has order 27). Embedding these as base-identity
   lifts into `W_5` and applying the exact `A_9` cycle-coboundary test:
   - both lift to centralizing elements of `W_5` (`bad_cycles=0`);
   - no failure of `C_{W_5}(X)->C_{W_4}(X)` surjectivity is detected.
   Surjectivity remains proved only for `D=2,3,4`. A full `D=5` proof would
   need lift tests for generators of `C_{W_4}(X)`: lifts of the 128
   `C_{W_3}` generators (B21) plus generators of
   `K_4^α ≅ C_{A_8}(a_8)×A_8^{109}` (at most `1+2·109=219` generators).
   This is a concrete finite target, not yet completed.

3. **B-G2 and B-G1 remain at their proved reductions (RB84).**
   Exact kernel girths `g_2=3,g_3=5,g_4,g_5,g_6>20`; B-G2 needs superlinear
   asymptotic girth/deficit stabilization or a finite-state linear-girth
   exponential-collision tower. B-G1 conditional criterion `D_f(R)=o(R) =>
   free diagonal shell ratio>1 => RB53.2` remains; exact data still give
   `D_f(8),D_f(10)>4`. No finite-state exponential shell counterexample is
   found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new results are the exact
`K_3^α` short-ball profile, the `K_2/3/4` sparsity comparison, and the
successful `D=5` kernel-power lift probe.

---

## RB82 — Exact fixed-kernel short balls and centralizer finite-radius bound — COMPUTATIONAL / PROVED BOUND

### `K_2^α`, `K_3^α`, `K_4^α`

`K_j^α = ker(W_j->W_{j-1}) ∩ C_{W_j}(X_j)`.

`K_2^α`: B21's exact BFS through R12 gives
\[
\begin{array}{c|rrrrrrrrrrrrr}
R&0&1&2&3&4&5&6&7&8&9&10&11&12\\ \hline
|K_2^\alpha\cap B_R|&1&1&1&3&3&3&3&3&3&3&5&5&7.
\end{array}
\]
New elements: `X^{±3}` at R3, `W^{±1}` at R10, two further kernel
commuters at R12. Full `|K_2^α|=1,166,400`.

`K_3^α`: exact BFS in `W_3` (degree 210) through R10 gives
\[
\begin{array}{c|rrrrrrrrrrr}
R&0&1&2&3&4&5&6&7&8&9&10\\ \hline
|K_3^\alpha\cap B_R|&1&1&1&1&1&1&1&1&1&3&3.
\end{array}
\]
Nonidentity elements first appear at `R=9`: `X_3^{±9}` (since
`ord(X_3)=27` and projection to `W_2` has order 9). Through `R=8` the
fixed kernel contains only the identity.

`K_4^α`: since `g_4>20` (B14/B16, no nonidentity kernel word of length
`<=20`; the nearest tested radius 10), `K_4^α∩B_R={1}` for `R<=10`.
Similarly `K_5^α,K_6^α` are trivial through R10 from `g_5,g_6>20`.

### Finite-radius upper bound on centralizer balls

RB77.6 gives, for every `D>=2`,
\[
|C_{W_D}(X)\cap B_R|\le
3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|.
\]
Using the exact data at `R=5` (`2R=10`: `K_2` count5, `K_3` count3,
`K_4..K_6` count1):
\[
\boxed{\ |C_{W_D}(X)\cap B_5|\le 45
\quad\text{for }D=2,3,4,5,6.\ }
\tag{RB82.1}
\]
More generally for `D<=6` in the verified range:
- `R=4` (`2R=8`): `K_2` count3, `K_3` count1 -> bound `3*3=9`;
- `R=5` (`2R=10`): `K_2` count5, `K_3` count3 -> bound `3*5*3=45`.
The `R=6` case would require `K_3^α` at radius 12, not computed here.
The sparsity hierarchy `3 -> 9 -> >10` for first nontrivial `K_j^α` balls
supports the conjecture that `|K_j^α∩B_{2R}|` does not grow rapidly along
moving levels, but only finite data are known.

**GOAL:** prove an upper bound on `|K_j^α∩B_{2R}|` from the cycle-product
description `K_j^α ≅ C_{A_m}(a_m)×A_m^{c(X_{j-1})-1}` and section word
length, or prove `g_j>2R` for all but boundedly many `j` (RB61/RB71).

**Audit.** BFS counts are exact in the stated balls (`K2` R12 ball 669,457;
`K3` R10 ball 117,961); the centralizer bound is RB77.6 plus exact counts.

---

## RB83 — `D=5` lift probe for kernel powers — COMPUTATIONAL / GOAL

At `D=4`, `ord(X_4)=81` and projection to `W_3` has order 27, so
`X_4^{27}` and `X_4^{54}` lie in `K_4^α` (they project to identity in `W_3`
and commute with `X_4`). To test whether the centralizer extension
`C_{W_5}(X_5)->C_{W_4}(X_4)` could fail at `D=5`, embed each `q` as the
base-identity lift `h=(1,q)\in W_5`, compute `t=h^{-1}c(h)^{-1}h`, and
test `t∈im Φ_{X_5}` exactly on the `X_4`-cycles in `A_9`:
- nonbase cycle: ordered product condition `1`;
- base cycle: affine equation solved over all `181,440` elements of `A_9`.

Result (`output/routeB22_lift_D5_probe.json`):
\[
X_4^{27}:\ \text{liftable}=\text{true},\qquad
X_4^{54}:\ \text{liftable}=\text{true}
\]
(`bad_cycles=0` for both).

Thus the most obvious kernel powers lift; no `D=5` failure is found.

### What would be needed for full `D=5` surjectivity

Since `C_{W_4}(X)` is an extension of `C_{W_3}(X)` by
`K_4^α ≅ C_{A_8}(a_8)×A_8^{109}`:
- lifts of the 128 generators of `C_{W_3}` are available from B21;
- a generating set of `K_4^α` needs at most `1 + 2·109 = 219` elements
  (cyclic `C_{A_8}(a_8)` plus two generators for each of the 109 `A_8`
  cycle factors; `A_8` is 2-generated).
Testing those 219 lifts in `W_5` (same `A_9` cycle test) together with the
128 quotient lifts would prove (or refute) full `D=5` surjectivity. This was
not run in B22 to keep computation light; it is the explicit next finite
target.

**GOAL:** complete the `D=5` generator lift test and/or find a uniform
section-recursion proof of surjectivity for all `D>=5`. All-`D` surjectivity
would make the full centralizer order recursion
`|C_D|=|C_{D-1}|·|K_D^α|` exact for all `D`; short-ball rate still requires
the `K_j^α` bounds.

---

## RB84 — B-G2 and B-G1 status after B22 — PROVED reductions / GOAL

### B-G2

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\tag{RB84.1}
\]
with exact small values `g_2=3,g_3=5,g_4,g_5,g_6>20`, relator intervals
`r(W_1)∈[2,4]`, `r(W_2)∈[3,6]`, `r(W_3..W_6)∈[9,18]`, fixed-degree
`g_3^fix∈(8,10]`, `g_4^fix>20`. The sparse `K_j^α` ball data
(`K2` first nontrivial R3, `K3` R9, `K4` >10) are consistent with growing
kernel girths but do not prove asymptotic growth.

No superlinear girth proof or finite-state linear-girth
exponential-collision tower is found. **GOAL (B-G2):** prove
`D_delta(R)=O(1)`/`o(R)` or construct the counterexample.

### B-G1

The conditional diagonal class-stabilization criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\tag{RB84.2}
\]
No new fixed-radius class counts beyond D4; exact data give `D_f(8)>4`
(`1107<1387`) and `D_f(10)>4` (`6665<9519`). Finite-state shell tests
unchanged; no finite-state exponential-growth shell counterexample found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal RB53.2 directly, or
construct a finite-state exponential shell counterexample.

## Status mapping after B22

| Gate | B22 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Exact `K_2^α,K_3^α` short balls and `K_4^α` triviality through R10; first nontrivial radii `3,9,>10`; finite bound `|C_D∩B5|<=45` for D<=6; `D=5` kernel powers `X4^27,X4^54` lift | Bound `|K_j^α∩B_{2R}|` asymptotically; complete D5 generator lift test (128+≤219 gens); all-D surjectivity; `gamma<beta/2` |
| B-G2 / kernel fibers | Exact girths/data unchanged; sparse K balls support slow growth | Prove superlinear girth growth / `D_delta(R)=O(1)/o(R)` or finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` remains; no new class counts beyond D4 | `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | More exact kernel-ball and lift data | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** `K_3^α` ball counts and the two `D=5` lift tests are
exact finite computations; the finite-radius centralizer bound follows from
RB77.6 and exact counts. All B22 audit checks pass
(`output/routeB22_audit.json`). No result closes B-G1..B-G4, T, or F8.
