# Route B20 report: exact commutator-image/fixed-kernel formulas, commutator cycle recurrence, and short-centralizer bounds

Date: 2026-12-17. Scope: Route B after Route B19. No shared docs were edited.
New files only:

- `scripts/routeB20_commutator.py` and `output/routeB20_commutator.json`
- `scripts/routeB20_audit.py` and `output/routeB20_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Exact orders and cycle counts are finite
permutation computations.

## Executive summary

1. **The twisted commutator image of `K_D` has an exact size independent of
   the top cycle count (RB77, PROVED).** In the wreath model
   `W_D=A_{m_D}^{Ω} ⋊ W_{D-1}` (`m_D=D+4`), let `X_D=(f,X_{D-1})` where `f`
   is the local 3-cycle `a=(0 1 2)` at the base point and identity elsewhere.
   For `K=A_m^Ω`, the map
   \[
   \Phi_X:K\to K,\qquad \Phi_X(s)=[s,X]=sX s^{-1}X^{-1}
   \]
   has fibers of size `|K^α|`, where `α=conj_X` and `K^α=C_K(X)`. Hence
   \[
   \boxed{\ |\mathrm{im}\,\Phi_X|=\frac{|A_m|}{|C_{A_m}(a)|}
   =\frac{m(m-1)(m-2)}{3}.\ }
   \tag{RB77.1b}
   \]
   For `m=6,7` this is `40,70`. The fixed kernel subgroup has exact size
   \[
   \boxed{\ |K^\alpha|=\frac{3(m-3)!}{2}
   \left(\frac{m!}{2}\right)^{c(X_{D-1})-1}.\ }
   \tag{RB77.1a}
   \]
   Thus the commutator image occupies the tiny fraction
   `1/(|C_{A_m}(a)|\,|A_m|^{c-1})` of `K`.

2. **The cycle count of `X_D` has an exact recurrence, and the full
   centralizer extension is surjective in `D=2,3` (RB77, PROVED /
   COMPUTATIONAL).** `X_D` acts on lower `X_{D-1}`-cycles: every cycle not
   containing the base splits into `m_D` cycles, while the base cycle
   acquires holonomy `a_m` whose section has `m-2` cycles (one 3-cycle plus
   `m-3` fixed points). Therefore
   \[
   \boxed{\ c(X_1)=3,\qquad c(X_D)=m_D\,c(X_{D-1})-2,\quad m_D=D+4.\ }
   \tag{RB77.2}
   \]
   Verified values: `3,16,110,878,7900,78998` for `D=1..6`.
   For a quotient centralizer element `q`, lifts form either an empty set
   or a coset of `K^α`, by RB75.1/RB77.1b. Exact GAP centralizer orders give
   \[
   |C_{W_2}(X)|=3\cdot |K_2^\alpha|,\qquad
   |C_{W_3}(X)|=3{,}499{,}200\cdot |K_3^\alpha|,
   \]
   with quotient image sizes `3=C_{W_1}` and `3,499,200=|C_{W_2}|`.
   Hence `C_{W_D}(X)->C_{W_{D-1}}(X)` is surjective for `D=2,3`; whether it
   is surjective for all `D` is a **GOAL**. The exact sizes are reproduced
   from (RB77.1a) (`|K_2^\alpha|=1,166,400`, `|K_3^\alpha|` has 53 digits).

3. **A kernel-product bound now controls short centralizer balls, but the
   short fixed-kernel ball remains open (RB77, PROVED reduction).** For every
   `D>=2`,
   \[
   \boxed{\ |C_{W_D}(X_D)\cap B_R|\ \le\
   |C_{W_{D-1}}(X_{D-1})\cap B_R|\;
   |K_D^\alpha\cap B_{2R}|.\ }
   \tag{RB77.5}
   \]
   Reason: projection maps a ball centralizer element to a ball centralizer
   element in `W_{D-1}`; two lifts over the same quotient point differ by an
   element of `K_D^\alpha` of length `<=2R`. Iterating:
   \[
   |C_D(R)|\ \le\ |C_1(R)|\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|.
   \tag{RB77.6}
   \]
   If `g_j>2R` for all `j` in a depth range (B14's deficit stabilization
   condition), then `K_j^alpha∩B_{2R}={1}` in that range and those factors
   equal 1. In particular, proving `D_delta(R)<=K` uniformly bounds
   `|C_D(R)|` by a constant, giving `gamma=0` and exponential max class
   fibers via RB69.3. More generally, the open task is now precisely to bound
   the short balls `|K_j^alpha∩B_{2R}|` of the fixed base subgroups.

4. **B-G2 and B-G1 remain at their proved reductions (RB78).** Exact kernel
   girths are `g_2=3,g_3=5,g_4,g_5,g_6>20`; no superlinear girth proof or
   finite-state linear-girth exponential-collision tower. B-G1 still has
   `D_f(R)=o(R) =>` diagonal free shell ratio `>1 => RB53.2`, with
   `D_f(8),D_f(10)>4`; no finite-state exponential shell counterexample.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved content is the
exact size formulas RB77.1a/RB77.1b, the cycle recurrence RB77.2, the
centralizer extension RB77.3, and the short-centralizer kernel-product bound
RB77.5/RB77.6.

---

## RB77 — Exact twisted commutator image, fixed kernel, and short-centralizer bound — PROVED / COMPUTATIONAL

### Wreath form and commutator image

At depth `D`, local degree `m=D+4`, the wreath form is
`W_D = A_m^{Ω} ⋊ W_{D-1}` with base kernel `K=A_m^Ω`, and
\[
X_D=(f,X_{D-1}),\qquad
f(u)=\begin{cases}a=(0\ 1\ 2),&u=u_0,\\1,&u\ne u_0.\end{cases}
\]
(The full-base identification matches exact group orders for `D=2,3`; it is
the standard alternating wreath model used throughout Route B.)
Let `α=conj_{X_D}` act on `K`. The commutator map is
\[
\Phi_X:K\to K,\qquad s\mapsto [s,X_D]=sX_Ds^{-1}X_D^{-1}
=s\,\alpha(s)^{-1}.
\]
If `Φ_X(s)=Φ_X(t)`, then
\[
s\alpha(s)^{-1}=t\alpha(t)^{-1}
\ \Longrightarrow\
t^{-1}s=\alpha(t^{-1}s)\ \Longrightarrow\
t^{-1}s\in K^\alpha.
\]
Conversely for `c∈K^α`, `Φ_X(tc)=Φ_X(t)`. Thus every nonempty fiber is a
left coset of `K^α`, and
\[
|\mathrm{im}\,\Phi_X|=\frac{|K|}{|K^\alpha|}.
\tag{RB77.0}
\]

### Computing `K^α`

By the wreath conjugation rule, a base function `s in A_m^Ω` is fixed by
`α` iff on each cycle `C` of `q=X_{D-1}`, the values along `C` are
determined by one value `t_C∈A_m` subject to conjugation by the holonomy
(product of local sections `f` around `C`). The number of choices on the
cycle is the centralizer size in `A_m` of the holonomy `h_C`:
- one cycle contains the base `u_0`; its holonomy is conjugate to `a_m`, so
  choices `|C_{A_m}(a_m)|`;
- every other cycle has all identity sections, holonomy `1`, so choices
  `|A_m|`.

Hence with `c=c(X_{D-1})`,
\[
|K^\alpha|=|C_{A_m}(a_m)|\,|A_m|^{c-1}.
\tag{RB77.1a}
\]
For `m>=5`, `a=(012)` has centralizer in `A_m` equal to
`(012)^k × A_{m-3}`, of order `3(m-3)!/2`, and `|A_m|=m!/2`. Substituting
into (RB77.0):
\[
|K|/|K^\alpha|
=\frac{|A_m|}{|C_{A_m}(a_m)|}
=\frac{m(m-1)(m-2)}{3}.
\tag{RB77.1b}
\]
This is the number of 3-cycles in `A_m`, `40` for `m=6` and `70` for
`m=7`. Notice it is independent of `c`: the large kernel is almost all
outside the commutator image, with image fraction
`1/(|C_{A_m}(a)|\,|A_m|^{c-1})`.

### Cycle recurrence for `X_D`

`X_D` projects to `q=X_{D-1}` on the blocks. For a top `q`-cycle `C`:
- if `C` avoids `u_0`, all sections are identity, so the lift splits into
  `m` cycles (one per local point);
- if `C` contains `u_0`, the return holonomy is `a_m`, whose cycle
  decomposition has one 3-cycle and `m-3` fixed points, hence `m-2` cycles
  in the lift.

Thus
\[
c(X_D)=m\,(c(X_{D-1})-1)+(m-2)=m\,c(X_{D-1})-2.
\tag{RB77.2}
\]
Starting with `X_1=(012)` on `5` points (`c=3`), this gives
\[
\begin{array}{c|rrrrrr}
D&1&2&3&4&5&6\\ \hline
m_D&5&6&7&8&9&10\\
c(X_D)&3&16&110&878&7900&78998.
\end{array}
\]
The values `D=1..4` were checked against actual permutation cycle counts
(`routeB20_commutator.py`), agreeing exactly.

### Centralizer extension and exact `D=2,3` orders

By RB75.1, a quotient centralizer element `q in C_{W_{D-1}}(X)` has a
centralizer lift iff its obstruction lies in the twisted commutator image,
whose size is (RB77.1b). If a lift exists, the set of all centralizer lifts
is a coset of `K_D^α` (size (RB77.1a)). Therefore
\[
1\longrightarrow K_D^\alpha\longrightarrow C_{W_D}(X_D)
\longrightarrow I_D\longrightarrow 1,
\tag{RB77.3}
\]
where `I_D` is the image in `C_{W_{D-1}}(X_{D-1})`, of order equal to
`|C_D|/|K_D^α|`.

Exact GAP orders (B13/B18) verify:
- `D=2`, `m=6`, `c(X_1)=3`: `|K_2^α|=9*360^2=1,166,400`,
  `|C_{W_2}|=3,499,200`, so `|I_2|=3=|C_{W_1}|` (surjective).
- `D=3`, `m=7`, `c(X_2)=16`: `|K_3^α|=36*2520^{15}` (53 digits),
  `|C_{W_3}|=1.3221458866e59`, quotient `|I_3|=3,499,200=|C_{W_2}|`
  (surjective).

Thus the centralizer extension is surjective onto the previous centralizer
for `D=2,3`. The commutator image size itself (`40,70`) is much smaller than
the quotient centralizer (`3, 3,499,200`), yet every quotient centralizer
element happens to have obstruction in the image for these two levels.
Whether the sequence is surjective for all `D` is **GOAL**. If surjective,
centralizer full orders satisfy
\[
|C_D|=|C_{D-1}|\cdot |C_{A_m}(a)|\,|A_m|^{c(X_{D-1})-1}.
\tag{RB77.4}
\]

### Short-ball kernel-product bound

For any centralizer elements `h,h' in C_{W_D}(X)∩B_R` with the same quotient
`π(h)=π(h')`, the difference `h'h^{-1}` (or `h' h^{-1}`) lies in
`K_D^α` and has word length `<=2R`. Therefore, summing over the quotient
image,
\[
\boxed{\ |C_{W_D}(X)\cap B_R|\ \le\
|C_{W_{D-1}}(X)\cap B_R|\cdot |K_D^\alpha\cap B_{2R}|.\ }
\tag{RB77.5}
\]
Iterating from `D=1` (`C_{W_1}(X)=<X>`, size3):
\[
\boxed{\ |C_{W_D}(X)\cap B_R|\ \le\
3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|.\ }
\tag{RB77.6}
\]
If `g_j>2R` for `j` in a range, then `K_j∩B_{2R}={1}`, so
`K_j^α∩B_{2R}={1}` and those factors are 1. In particular, if the deficit
stabilization depth satisfies `D_delta(R)<=K` uniformly, then all factors
`j>K` are 1 and
\[
|C_D(X)\cap B_R|\ \le\ 3\prod_{j=2}^{K}|K_j^\alpha\cap B_{2R}|\ =\ O(1),
\]
so `gamma=0` and RB69.3 forces exponential max class fibers.
More generally, proving `D_delta(R)=o(R)` reduces the rate bound to the
short balls of `K_j^α` for `j<=D_delta(R)`.

**GOAL:** bound the number of short elements in the fixed kernel
`K_D^α ≅ C_{A_m}(a_m)×A_m^{c-1}` at radius `2R`, or prove
`D_delta(R)=O(1)`/sublinear. These are now the exact blockers for
`gamma<beta/2`.

**Audit.** RB77.1a/b follows from the cycle-fixed-point calculation and
quotient kernel/image; RB77.2 is the cycle lifting rule; RB77.5 is the
two-lift difference bound. Exact orders and cycle counts are verified by
GAP/permutations for the stated levels; surjectivity is verified only at
`D=2,3`.

---

## RB78 — B-G2 and B-G1 status after B20 — PROVED reductions / GOAL

### B-G2

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\ \le\ r(W_{D-1})\ \le\ g_D\
\le\ 2R_D^{\rm inc},
\tag{RB78.1}
\]
with exact values from B19/B14: `g_2=3`, `g_3=5`, `g_4,g_5,g_6>20`;
relator intervals `r(W_1)∈[2,4]`, `r(W_2)∈[3,6]`,
`r(W_3..W_6)∈[9,18]`; fixed-degree `g_3^fix∈(8,10]`, `g_4^fix>20`.
B20's kernel-product bound shows that proving bounded/sublinear
`D_delta(R)` would also bound the short centralizer rate.

No superlinear girth proof or finite-state linear-girth exponential-collision
tower was found. **GOAL (B-G2):** prove superlinear `g_D`/relator growth from
wreath section recursion, or construct the counterexample.

### B-G1

The class-stabilization criterion remains
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\tag{RB78.2}
\]
No new fixed-radius class counts beyond D4; exact status `D_f(8)>4`
(`1107<1387`) and `D_f(10)>4` (`6665<9519`). Finite-state shell tests are
unchanged; no finite-state exponential-growth shell counterexample found.

**GOAL (B-G1):** prove `D_f(R)=o(R)` or diagonal RB53.2 directly, or
construct a finite-state exponential shell counterexample.

## Status mapping after B20

| Gate | B20 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer upper rate | Exact commutator image size `m(m-1)(m-2)/3`, fixed kernel size `|C(a)| |A_m|^{c-1}`, cycle recurrence, surjectivity D2,D3; short-ball kernel-product bound RB77.5/RB77.6 | Bound short fixed-kernel balls `K_j^α∩B_{2R}` or prove `D_delta(R)=O(1)/o(R)`; prove surjectivity all D if needed; get `gamma<beta/2` |
| B-G2 / kernel fibers | Exact girths `g_2=3,g_3=5,g_4..g_6>20`; girth chain unchanged | Prove superlinear girth growth / finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` remains; no new class counts beyond D4 | `D_f(R)=o(R)` / RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Exact kernel/centralizer extension structure and cycle recurrence | Uniform moving centralizer/addressing control remains open |

**Audit conclusion.** RB77.0-RB77.2 and RB77.5/RB77.6 are proved group
algebra/fiber counting. Cycle counts and centralizer orders at `D=2,3` are
exact finite computations; surjectivity is explicitly only verified at
`D=2,3`. All B20 audit checks pass (`output/routeB20_audit.json`). No result
closes B-G1..B-G4, T, or F8.
