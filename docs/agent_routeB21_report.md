# Route B21 report: corrected commutator-image size, `W_4` centralizer surjectivity, and short fixed-kernel balls

Date: 2026-12-17. Scope: Route B after Route B20. No shared docs were edited.
New files only:

- `scripts/routeB21_lift_D4.py` and `output/routeB21_lift_D4.json`
- `scripts/routeB21_commutator_correction.py` and `output/routeB21_commutator_correction.json`
- `scripts/routeB21_K2_ball.py` and `output/routeB21_K2_ball.json`
- `scripts/routeB21_audit.py` and `output/routeB21_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Exact orders, cycle counts, coboundary
membership tests, and ball enumerations are finite computations.

## Correction to B20 RB77.1b

B20 incorrectly reported `|im(s|->[s,X_D])| = m(m-1)(m-2)/3`. The quotient
identity `|K|=|K^α|·|im Φ|` gives instead, with `N=|Ω|` lower-tower points
and `c=c(X_{D-1})`,
\[
\boxed{\ |\mathrm{im}\,\Phi_X|
=\frac{|A_m|^{N-c+1}}{|C_{A_m}(a_m)|}
=\frac{2\,|A_m|^{N-c+1}}{3(m-3)!}.\ }
\tag{RB79.1}
\]
The fixed-kernel formula `|K^α|=|C_{A_m}(a_m)|\,|A_m|^{c-1}` from B20 was
correct. The old `m(m-1)(m-2)/3` is only the number of local 3-cycles and is
not the global image size. Correct values:
- `D=2` (`m=6,N=5,c=3`): `|A_6|=360`, `|C|=9`,
  `|im Φ|=360^3/9=5,184,000`, not `40`; product
  `|K^α|·|im Φ|=1,166,400·5,184,000=360^5=|K|`.
- `D=3` (`m=7,N=30,c=16`): `|im Φ|=2520^{15}/36` (50 digits), fixed
  kernel `36·2520^15` (53 digits); product `2520^30=|K|`.
- `D=4` (`m=8,N=210,c=110`): `|im Φ|=20160^{101}/180` (433 digits), fixed
  kernel `180·20160^{109}` (472 digits); product `20160^210=|K|`.

All product identities are exact (`output/routeB21_commutator_correction.json`).

## Executive summary

1. **The centralizer extension is surjective at `D=4` as well (RB80,
   PROVED / COMPUTATIONAL).** GAP returns 128 stored generators of
   `C_{W_3}(X)`. For each generator `q`, embed `h=(1,q)` as the base-identity
   lift into `W_4`, compute
   `t=h^{-1} c(h)^{-1} h` with `c(h)=h X h^{-1}X^{-1}∈K_4`, and test
   `t∈im Φ_{X_4}`. The test solves the cycle recurrence
   \[
   s_{q(u)}=t_{q(u)}\,f_u\,s_u\,f_u^{-1}
   \tag{RB79.2}
   \]
   on each `X_3`-cycle in `A_8`; nonbase cycles require product `1`, and
   the single base cycle requires `T=[s,F]` with `F=a_8`, checked over all
   `20,160` elements of `A_8`. **All 128 generators pass.** Since their
   lifts lie in `C_{W_4}(X)` and project onto a generating set of
   `C_{W_3}(X)`, the map `C_{W_4}(X)->C_{W_3}(X)` is surjective. Together
   with B20's exact `D=2,3` orders, surjectivity is now proved for
   `D=2,3,4`. Consequently the exact full order is
   \[
   |C_{W_4}(X)|=|C_{W_3}(X)|\cdot 180\cdot 20160^{109}
   \quad\text{(531 decimal digits),}
   \]
   and similarly at lower levels. Whether surjectivity persists for all
   `D>=5` remains **GOAL**.

2. **The first short fixed-kernel ball is exact and extremely sparse
   (RB79, COMPUTATIONAL).** In `W_2`, `K_2^α={h∈K_2:hX_2=X_2h}` has full
   order `1,166,400`, but its ball counts through R12 are
   \[
   \bigl(|K_2^\alpha\cap B_R|\bigr)_{R=0}^{12}
   =(1,1,1,3,3,3,3,3,3,3,5,5,7).
   \]
   New elements appear at `R=3` (`X^{±3}` kernel words), `R=10` (`W,W^{-1}`),
   and `R=12` (two further universal-kernel elements), while only `7` of
   `1,166,400` fixed-kernel elements lie in the radius-12 ball. This is
   direct evidence that the fixed-kernel short balls can be very small
   compared with the full kernel order.

3. **The kernel-product bound now reads**
   \[
   |C_{W_D}(X)\cap B_R|\ \le\
   3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|,\qquad
   K_j^\alpha\cong C_{A_{j+4}}(a_{j+4})\times A_{j+4}^{c(X_{j-1})-1},
   \tag{RB79.3}
   \]
   with `c(X_{j-1})` satisfying the proved recurrence
   `c_1=3, c_D=m_D c_{D-1}-2` (`3,16,110,878,7900,78998` for D1..6).
   Bounding the short balls of these explicit product groups is now the
   precise centralizer upper-rate task. The `K_2^α` profile shows they are
   sparse at small radius; no asymptotic upper bound is yet proved.

4. **B-G2 and B-G1 remain at their proved reductions (RB81, GOAL).**
   Exact kernel girths `g_2=3,g_3=5,g_4,g_5,g_6>20`; B-G1
   `D_f(R)=o(R) =>` free diagonal shell ratio `>1 => RB53.2`, with
   `D_f(8),D_f(10)>4`. No superlinear girth proof, finite-state
   linear-girth exponential-collision example, or finite-state exponential
   shell counterexample is found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved content is the
corrected commutator-image size (RB79.1), the `D=4` centralizer surjectivity
(RB80) and the exact `K_2^α` ball profile.

---

## RB79 — Corrected commutator image and exact `K_2^α` short ball — PROVED / COMPUTATIONAL

### Corrected image size

For `K=A_m^Ω`, `Φ_X(s)=sα(s)^{-1}`, fibers are cosets of `K^α`, hence
`|im Φ_X|=|K|/|K^α|`. With `|K|=|A_m|^N`, `|K^α|=C_a|A_m|^{c-1}`
(B20), this is
\[
|im Φ_X|=|A_m|^{N-c+1}/C_a,
\qquad C_a=|C_{A_m}(a_m)|=3(m-3)!/2.
\tag{RB79.1}
\]
Checks (all exact integers, product recovers `|K|`):

| D | m | N | c | `|K^α|` digits | `|im Φ|` digits | image at D2 |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 6 | 5 | 3 | 7 | 7 | `5,184,000` |
| 3 | 7 | 30 | 16 | 53 | 50 | — |
| 4 | 8 | 210 | 110 | 472 | 433 | — |

The `|im Φ|` at `D=2,3` is large (same order of magnitude as `√|K|`),
so the commutator cocycle occupies a non-negligible exponential share of
the kernel, even though its fraction of `K` is tiny
(`1/|K^α|`).

### Exact `K_2^α` short ball

`K_2^α` is the centralizing kernel of `X_2` inside
`K_2=ker(W_2->W_1)=A_6^5`; equivalently the set of ball elements whose
block projection to `W_1=A_5` is identity and which commute with `X_2`.
BFS in `W_2` through R12 (`output/routeB21_K2_ball.json`) gives:

| R | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| count | 1 | 1 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | 5 | 7 |

The newly appearing elements:
- at `R=3`: `X^3` and `X^{-3}` (kernel relation of `W_2->W_1`, `ord X=9`);
- at `R=10`: `W` and `W^{-1}` (identity in `W_1`, commuting with `X`);
- at `R=12`: two further universal kernel elements.
Only `7` of `|K_2^α|=1,166,400` are in the radius-12 ball. This confirms
that fixed-kernel elements can require long words despite the full group
being large, and supports the possibility that
`|K_j^α∩B_{2R}|` grows slowly along moving levels.

**GOAL:** bound `|K_j^α∩B_{2R}|` for general `j` and `R`. Structurally,
an element of `K_j^α` is determined by one `A_m` value on each cycle of
`X_{j-1}` (with the base cycle constrained to `C_{A_m}(a_m)`); a word of
length `L` in ambient generators must create those values subject to the
section recursion. No general upper bound is yet proved.

---

## RB80 — Centralizer extension surjectivity at `D=4` — PROVED / COMPUTATIONAL

### Lift-obstruction test

GAP returns `128` stored generators `q_1,...,q_{128}` of
`C_{W_3}(X_3)`. For each `q`, form its base-identity lift `h=(1,q)` in
`W_4` and compute
\[
c(h)=hX_4h^{-1}X_4^{-1}\in K_4,\qquad
t=h^{-1}c(h)^{-1}h.
\]
By RB75.1, `q` has a centralizer lift to `W_4` iff `t∈im Φ_{X_4}` where
`Φ_{X_4}(s)=sX_4s^{-1}X_4^{-1}`.

Write `X_4=(f,X_3)` with `f_0=a_8=(0 1 2)` and `f_u=1` for `u!=0`.
For `s∈K_4` with block values `s_u∈A_8`, direct composition gives
\[
t_u=s_{q_X(u)}\,f_{q_X^{-1}(u)}\,s_{q_X^{-1}(u)}^{-1}
f_{q_X^{-1}(u)}^{-1}.
\tag{RB80.1}
\]
Setting `v=q_X^{-1}(u)` gives the recurrence
`t_u=s_u f_v s_v^{-1}f_v^{-1}`; equivalently
`s_u=t_u f_v s_v f_v^{-1}`. On a `q_X`-cycle:
- if the cycle avoids block `0`, all `f_v=1`; consistency requires the
  ordered product of `t` around the cycle to be `1`;
- on the base cycle containing `0`, one `f` equals `a_8`; the recurrence
  composes to an affine equation `s_0=L s_0 R`, tested by brute force over
  all `20,160` elements of `A_8`.

`routeB21_lift_D4.py` applies this exact test to all 128 generators:
- `pass_count=128`, `fail_count=0`.

Therefore every generator of `C_{W_3}(X)` lifts to an element of
`C_{W_4}(X)`. The subgroup generated by these lifts lies in
`C_{W_4}(X)` and projects onto `C_{W_3}(X)`, so
\[
\boxed{\ \pi_{4,3}:\ C_{W_4}(X_4)\twoheadrightarrow C_{W_3}(X_3)\ }
\tag{RB80.2}
\]
is surjective.

Combined with B20's surjectivity at `D=2,3`, surjectivity holds for
`D=2,3,4`. Using the exact kernel size
`|K_4^α|=180·20160^{109}` (472 digits):
\[
|C_{W_4}(X)|=|C_{W_3}(X)|\,|K_4^α|
\]
has **531 decimal digits** (computed directly from the exact integer
product `C3 × 180 × 20160^{109}`; leading log estimate gives
`(136.13+5.19+109·9.91)/ln(10)+1 ≈ 531`). This is the first centralizer
order beyond the GAP B18 values.

**GOAL:** prove surjectivity for all `D>=5`. A possible route is to show
every `C_{W_{D-1}}(X)` is generated by elements lifted via the affine
cycle recurrence; the obstruction map is a nonabelian 1-cocycle into
`K/[K,X]`. No uniform all-`D` proof is yet available.

**Audit.** The 128 generators and all permutation images are exact finite
GAP/Python computations; the coboundary membership test is exhaustive over
the `A_8` choices on the single base cycle and deterministic on all other
cycles. No random or numerical test is used.

---

## RB81 — B-G2 and B-G1 status after B21 — PROVED reductions / GOAL

### B-G2

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\tag{RB81.1}
\]
with exact small values `g_2=3`, `g_3=5`, `g_4,g_5,g_6>20`. B21's
`K_j^α` short-ball formulation adds a complementary target: proving
`|K_j^α∩B_{2R}|=e^{o(R)}` along the relevant depth range (or
`D_delta(R)=O(1)`) would bound the centralizer ball rate and, via RB69.3,
force exponential max class fibers.

No superlinear girth proof or finite-state linear-girth
exponential-collision example is found. **GOAL (B-G2):** prove superlinear
girth/deficit stabilization or construct the counterexample.

### B-G1

The conditional diagonal criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\tag{RB81.2}
\]
No new fixed-radius class counts beyond D4; `D_f(8)>4`, `D_f(10)>4`.
Finite-state shell tests unchanged; no finite-state exponential-growth
shell counterexample found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal RB53.2 directly, or
construct a finite-state exponential shell counterexample.

## Status mapping after B21

| Gate | B21 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Corrected exact commutator image size `|A_m|^{N-c+1}/C_a`; exact sparse `K_2^α` ball `1,1,1,3,3,3,3,3,3,3,5,5,7`; centralizer surjectivity proved for D=2,3,4 (all 128 generators lift); exact W4 order 531 digits | Bound `|K_j^α∩B_{2R}|` for moving j/R or prove `D_delta(R)=O(1)/o(R)`; prove surjectivity D>=5; get `gamma<beta/2` |
| B-G2 / kernel fibers | Exact girths `g_2=3,g_3=5,g_4..g_6>20`; girth chain unchanged | Prove superlinear girth growth / finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` remains; no new class counts beyond D4 | Prove `D_f(R)=o(R)` / RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Exact surjective extension D2-4, corrected kernel formulas, K2 short-ball data | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB79.1 corrects B20 and is proved by quotient
counting; RB80.2 is proved by exhaustive exact lift test on a generating
set; `K_2^α` ball counts are exact BFS. All B21 audit checks pass
(`output/routeB21_audit.json`). No result closes B-G1..B-G4, T, or F8.
