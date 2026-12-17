# Route B34 report: RB118 product-sum is o(R), sharper point stability, and small-X sector bounds

Date: 2026-12-17. Scope: Route B after Route B33. No shared docs were edited.
New files only:

- `scripts/routeB34_rb118_product_sum.py` and
  `output/routeB34_rb118_product_sum.json`
- `scripts/routeB34_girth_structure.py` and
  `output/routeB34_girth_structure.json`
- `scripts/routeB34_arbitrary_k_audit.py` and
  `output/routeB34_arbitrary_k_audit.json`
- `scripts/routeB34_audit.py` and `output/routeB34_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **GOAL**.

## Executive summary

1. **RB120 (PROVED): the RB118 conjugate-family contribution to the
   kernel product-sum is `o(R)`, not linear and not superlinear.**
   Let `T=2R` and let `S_RB118(T)` be the sum over levels of the RB118
   per-level binomial lower-bound expressions (optimised over reachable
   radius `r`). Since the number of fixed points of `X_{j-1}` is exactly
   `N_j(infty)=(j+3)!/60`, the seed cost is `2L_j+2` with
   `L_j=lcm(odd 5..j+3)`, and `L_j >= exp(c0*j)` for an elementary
   constant `c0>0`, one obtains rigorously
   \[
   \boxed{\ S_{\rm RB118}(T)=O\!\left(T e^{-c_0 J_T}\,{\rm poly}(J_T)\right)
   =o(T)=o(R),\qquad J_T\log J_T+c_0J_T=\log T.\ }
   \tag{RB120.1}
   \]
   Thus no positive linear coefficient emerges, so there is no coefficient
   to compare with `beta/2`; the expression is also far below the RB114
   packing `2*3^(2R)`. Numerically, the rigorous upper bound on the RB118
   expression divided by `R` falls from `0.2477` at `R=10^3` to
   `0.000644` at `R=10^{12}`, and the concrete proved lower bound divided
   by `R` falls from `0.1123` to `5.4e-7`. The beta threshold is bounded by
   `beta/2 <= ln(3)/2 = 0.5493` because `W_D` is a 4-letter quotient of
   `F_2`.

2. **RB121 (PROVED local lemma + COMPUTATIONAL diagnostics): sharper
   point-stability threshold and two-X-letter structure; no superlinear
   kernel girth.** The same-parity stability threshold improves from
   `m>2l+4` to `m>l+5` for identity and for mapping `0,1` into `{0,1}`.
   A computational certificate checks all 691,112 same-parity pairs for
   reduced words of length `<=8` above `l+5` (0 failures). Cross-parity
   identity first differs at length 8 (`[X,Y]^2` and 15 other words), so
   parity cannot be dropped. Exact-last-depth BFS in the 14-coordinate
   truncation to radius 30 reproduces `m(d)=1,2,4,7,14,12,-,26` for
   `d=1,2,3,4,5,6,7,8` (depth 7 and depths `>=9` not attained). A new
   structural lemma for kernel words with `h=2` X-type letters forces the
   reduced word itself to be a local identity in `A_5,...,A_{j+3}`; an
   exhaustive `h=2` search to length 48 finds shortest kernels at levels
   `2,3,5` of lengths `6,7,37` (the level-5 word is `X Y^{-35} X^{-1}`),
   with no level 4/6 kernel word `<=48`. None of this improves the linear
   `g_j` lower bound; `g_j>=c^j` and `D_delta=o(R)` remain **GOAL**.

3. **RB122 (PROVED partial + COMPUTATIONAL): small-X sector is globally
   subexponential, but arbitrary `K_j^alpha` remains open.** Every reduced
   word with `h` X-type letters has the unique form
   `Y^{a0} X^{e1} ... Y^{ah}`, giving at most
   `2^{2h+1} C(L,h)` words of length `L`; using RB114 level disjointness,
   the total number of kernel words of length `<=2R` with `<=H` X-type
   letters is at most `exp(O(H log R))`. Taking `H=o(R/log R)` gives a
   global `exp(o(R))` count for the small-X sector. This does **not**
   imply the required `cR` product bound: an `exp(o(R))` global count can
   spread over `O(R)` active levels to give only `o(R^2)` in
   `sum_j log|K_j^alpha cap B_{2R}|`, and the `h=Theta(R)` sector is
   untouched. Exact DP at `L=14` confirms the RB100 obstruction persists:
   `667,058/6,377,292 = 0.1046` of reduced words have zero Y-exponent and
   all have `h>=2`, so the singleton-mask obstruction removes no
   exponential mass. Lamplighter `Q_5..Q_10` diagonal shell ratios remain
   `1`; `D_f(R)=o(R)`, B-G1, and B-G4 remain open.

---

## RB120 — Product-sum of RB118 families across levels is o(R) — PROVED

### Definitions and the RB118 expression

Fix `T=2R`. For `j>=3` let `L_j=lcm{odd integers 5,...,j+3}`, so
`L_j=ord(Y_{j-1})` (RB109), and let
\[
L0_j:=2L_j+2,\qquad N_j^*:=\frac{(j+3)!}{60}=2\prod_{d=2}^{j-1}(d+4)
=N_j(\infty)
\]
be the seed split length and the exact number of fixed points of
`X_{j-1}` in `Omega_{j-1}` (RB110). For `r>=0` let `N_j(r)` be the number
of fixed points reachable from the seed `u_0=Y_{j-1}^3(0)` by a word of
length `<=r`. RB118 gives, whenever `L0_j+2r<=T` and
`k:=floor(T/(L0_j+2r))>=1`,
\[
\log|K_j^\alpha\cap B_T|
\ \ge\ \log\sum_{i=0}^{\min(N_j(r),k)}\binom{N_j(r)}{i}.
\tag{RB120.2}
\]
Define the RB118 product-sum expression
\[
S_{\rm RB118}(T):=
\sum_{\substack{j\ge3\\ m_j=j+4\text{ odd prime power}}}
\max_{\substack{r\ge0\\ L0_j+2r\le T}}
\log\sum_{i=0}^{\min(N_j(r),\lfloor T/(L0_j+2r)\rfloor)}
\binom{N_j(r)}{i}.
\tag{RB120.3}
\]
Restricting to odd prime powers is the proved seed-existence set
(RB108/RB110/RB109); extending the sum to all `j>=3` only enlarges the
expression and is what we upper-bound.

### Rigorous upper bound and asymptotics — PROVED

For every `r>=0`, `N_j(r)<=N_j^*` and `L0_j+2r>=A_j:=2L_j+2`, so with
`K_j(T):=floor(T/A_j)` every summand in (RB120.3) is bounded by
\[
B_j(T):=\log\sum_{i=0}^{\min(N_j^*,K_j)}
\binom{N_j^*}{i}
\le
\begin{cases}
N_j^*\ln 2, & K_j\ge N_j^*,\\[1mm]
\log(K_j+1)+K_j\log\!\bigl(eN_j^*/K_j\bigr), & 1\le K_j<N_j^*,
\end{cases}
\tag{RB120.4}
\]
using `sum_{i=0}^K C(N,i) <= 2^N` in the first case and
`sum_{i=0}^K C(N,i) <= (K+1)(eN/K)^K` (valid for all `1<=K<=N`) in the
second.

**Elementary lower bound for `L_j`.** Let `n=j+3`. For `n>=9`, `L_j` is
the lcm of all odd integers `<=n`: every odd prime power `p^a<=n` is
either `>=5` (included directly) or `3`, which divides `9<=n`. Since
`lcm(1,...,n)` is divisible by every binomial coefficient
`C(n,t)=n!/(t!(n-t)!)` (Kummer: each prime exponent is at most the
corresponding exponent in `lcm`), and
`C(n,floor(n/2)) >= 2^n/(n+1)`, dividing out the 2-part
`2^{floor(log2 n)}` gives
\[
\log L_j\ge n\ln2-\ln(n+1)-(\log_2 n)\ln2 \ge \frac{\ln2}{2}\,n
\]
for all sufficiently large `j`. Thus `L_j >= e^{c0 j}` eventually with
`c0=ln2/2` (the prime number theorem gives the sharper
`log L_j=j+3+o(j)` at prime-power `m_j`, but is not needed).

Now let `J_T` solve `J\log J+c0 J=\log T` (so
`J_T~(log T)/(log log T)`). Using
`N_j^*<=(j+3)^{j+3}=exp(j log j+O(log j))`:

- **Levels `j<=J_T`.** `log N_j^*<=logT-c0j+O(log j)`, hence at the
  endpoint `N_{J_T}^* <= T e^{-c0J_T} poly(J_T)=o(T)` because
  `c0J_T/log T ~ c0/loglog T ->0`. Since
  `N_{j+1}^*/N_j^*=j+4>=7`, the sum of `N_j^*` over `j<=J_T` is at most
  `(7/6)N_{J_T}^*=(1+o(1))N_{J_T}^*`. Thus
  `sum_{j<=J_T} B_j(T) <= ln2 sum N_j^*=o(T)`.

- **Levels `j>J_T`.** `K_j<=T e^{-c0j}` (absorbing the factor 2 into
  `L_j` lower bound) and `log N_j^*=j log j+O(log j)`, while
  `Δ_j:=j log j+c0 j-log T>=0`. Hence
  \[
  B_j(T)\le \log(T/A_j+1)+T e^{-c0j}\bigl(1+(\log N_j^*-\log K_j)\bigr)
  \le \log T + T e^{-c0j}\bigl(\Delta_j+O(\log j)\bigr).
  \]
  The additive `log T` occurs for at most `O(log T)` active levels
  (`L_j<=T/2` and `L_j>=e^{c0j}`), contributing `O((log T)^2)=o(T)`.
  Since `e^{-c0j}` decays geometrically and
  `sum_{j>=J_T}e^{-c0j}j log j=O(e^{-c0J_T}J_T log J_T)`, the main term
  is `O(T e^{-c0J_T}J_T log J_T)=o(T)`.

Therefore `sum_{j>=3} B_j(T)=o(T)`, proving (RB120.1). QED.

### Consequence for the B-G4 product bound — PROVED scope-limited

At the level of its own RB118 lower-bound expression, the conjugate
family contributes `o(R)` to
`sum_j log|K_j^alpha cap B_{2R}|`: there is no linear coefficient `c_0`
and no superlinear growth, hence nothing to compare to `beta/2` and no
tension with the RB114 packing `2*3^{2R}`. **Scope:** this is not an
upper bound on `|K_j^alpha cap B_{2R}|` itself; it only shows that the
explicit RB118 construction does not obstruct `cR` with `c<beta/2`.

### Computational evaluation — COMPUTATIONAL / CERTIFICATE

`routeB34_rb118_product_sum.py` recomputes exact Schreier BFS counts on
`Omega_{j-1}` for all light depths `D=j-1=1,...,6` (largest
`|Omega_6|=151,200`, runtime 0.1 s) and cross-checks `j=3,5,7` against
the B33 certificate (all counts, totals, diameters and sampled radii
match). The factorial formula `N_j^*=(j+3)!/60` matches all rows
`j=2..7`. For the concrete lower-bound sum `S_lb(R)` at `j=3,5,7` it uses
the exact `N_j(r)`; for odd prime-power levels `j>=9` it uses the proved
Y-orbit lower bound (from `Y^a(u_0)` distinct for `0<=a<L_j`, fixed iff
`a mod 5 in {0,1}`)
\[
N_j(r)\ \ge\ \#\{0\le a\le r:\ a\equiv0\text{ or }1\pmod5\}
\]
on a deterministic grid of `r<L_j` (any grid value gives a valid lower
bound). `U(R)` is the rigorous expression upper bound (RB120.4) summed
over **all** `j>=3`.

| `R` | active seed levels `j` | `S_lb(R)` | `S_lb/R` | `U(R)` | `U/R` | `U/(2R)` |
|---:|---|---:|---:|---:|---:|---:|
| `10^3` | 3,5,7 | 112.27 | 0.1123 | 247.75 | 0.2477 | 0.1239 |
| `10^4` | 3,5,7,9 | 641.49 | 0.0641 | 1,123.95 | 0.1124 | 0.0562 |
| `10^5` | +13 | 2,304.13 | 0.0230 | 4,652.25 | 0.0465 | 0.0233 |
| `10^6` | +15 | 12,080.91 | 0.0121 | 25,898.04 | 0.0259 | 0.0129 |
| `10^7` | 3,5,7,9,13,15 | 43,810.08 | 0.00438 | 118,001.57 | 0.0118 | 0.00590 |
| `10^8` | +19 | 48,429.92 | 0.000484 | 505,192.97 | 0.00505 | 0.00253 |
| `10^{10}` | +21,23,25 | 94,725.47 | `9.47e-6` | 16,933,669.1 | 0.00169 | 0.000847 |
| `10^{12}` | +27 | 541,941.97 | `5.4e-7` | 644,236,788.7 | 0.000644 | 0.000322 |

Both `S_lb(R)/R` and `U(R)/R` decrease monotonically on the sample and
are vastly below `beta/2<=ln(3)/2=0.5493` and below
`log(2*3^{2R})/(2R)~ln3`. The ratio `U/(2R)` is the natural coefficient
against `T=2R`; it tends to 0 asymptotically as proved.

**Audit note.** The `j>=9` lower-bound values are conservative (Y-orbit
grid `r<=2000` plus 60 fraction points), and seed existence at those
levels is cited from the algebraic RB108/RB110 construction rather than
re-verified in `W_9`; the o(R) theorem uses only exact counts `N_j^*`,
`L_j` and the RB118 binomial inequality, not the numeric table.

---

## RB121 — Sharper point stability, exact-depth BFS, and h=2 kernel structure

### Improved local stability threshold — PROVED

**Lemma.** Let `v` be a word of length `l` over `a^{±1},b^{±1}`. Let
`m,m'>=5` have the same parity and satisfy `m,m'>l+5`. Then:

1. `v=1` in `A_m` iff `v=1` in `A_{m'}`;
2. for `eps,eta in {0,1}`, `v(eps)=eta` in `A_m` iff `v(eps)=eta` in
   `A_{m'}`.

**Proof sketch.** Scan `v` and let `S_t` be the prefix sum of `b`-steps
(`+1` for `b`, `-1` for `b^{-1}`, `0` for `a^{±1}`), with
`pos=#b`, `neg=#b^{-1}`, `l_b=pos+neg<=l`; the range of `S_t` has width
`<=l_b`. Moving all `b` letters to the right gives
\[
v=\Bigl(\prod_{a\text{-letters}} b^{P_i}a^{ε_i}b^{-P_i}\Bigr)b^E,
\]
where `P_i` are prefix values in an interval of width `<=l_b` and
`E=pos-neg`. In `A_m` the order `o_m` of `b_m` is `m` (odd) or `m-1`
(even), so `m>l+5` gives `o_m>l+1>|E|`; hence `b_m^E=1` iff `E=0`.
In the odd cycle coordinate (and in the even cycle coordinate with the
fixed point `star`), each conjugate `b^{P_i}a^{ε_i}b^{-P_i}` is supported
on `{P_i,P_i+1,P_i+2}` (odd) or `{P_i,star,P_i+1}` (even). The union has
cycle-coordinate diameter `<=l_b+2<=l+2`, smaller than the period (`m`
odd, `m-1` even, both `>l+2` for `m>l+5`), so the supports inject without
wrap and the product identity is the same as in the infinite parity model
`P_odd` or `P_even`, depending only on parity.

For (2), lift the finite trajectory from `ε in {0,1}` to the model. A
`b`-step moves the coordinate by `±1`; an `a`-step is only applied when
the residue is in `{0,1,2}` (or `{0,star,1}`) and moves within that
window. The lifted coordinate therefore remains in
`[-neg, pos+2]` (width `<=l_b+2<=l+2 <` period), which contains no
spurious representative of `0` or `1` modulo the period. Thus final
membership and value in `{0,1}` agree with the infinite parity model and
hence between `m` and `m'`. QED.

**Computational certificate.** `routeB34_girth_structure.py` enumerates
all reduced words of length `<=8` and compares identity and
membership/target of images of `0,1 in {0,1}` for all same-parity pairs
`m,m'` in `[5,28]` with `m,m'>l+5`: `691,112` pairs, `0` failures.
(The B33 threshold `2l+4` is not tight; the observed maximal culprit
modulus grows like `l+1`.)

### Cross-parity identity is genuinely different

Checking opposite-parity moduli `m_odd=2l+9`, `m_even=2l+10` (>2l+4)
finds zero identity differences for lengths `<=7` and 16 differences at
length 8. Examples: `XYXyXYXy` is identity in `A_25` (odd) but not in
`A_26` (even); `XYxyXYxy=[X,Y]^2` is nonidentity odd and identity even.
Thus the same-parity restriction in RB117/RB121 cannot be dropped, and
no cross-parity theorem of this bounded-support type is available.

### Exact-last-depth BFS extension — COMPUTATIONAL

B33 reported minima for exact last depth in a 14-coordinate truncation to
radius 28. Extending to radius 30 (still light; `Omega` truncation only)
gives the same values:

| exact last depth `d` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| shortest word length | 1 | 1 | 2 | 4 | 7 | 14 | 12 | not attained | 26 |

No depths `>=9` are attained within radius 30. The old RB117 bound
`m(d)>=(d-1)/2` holds on all attained values. Constant strengthening of
the stability lemma does not improve the asymptotic `g_j` lower bound:
in the RB117 exact-depth recursion, the strict-refinement case
`m(d)>=1+m(d-2)` still caps any inductively proved linear slope at
`1/2`, and the first-failure bound remains linear (`<=4L+O(1)`).

### Structural lemma for h=2 kernel words — PROVED

**Lemma.** Let `w` be a reduced kernel word in `K_j` (so `w=1` in
`W_1,...,W_{j-1}` and `w!=1` in `W_j`) with exactly `h=2` X-type letters
(`X` or `X^{-1}`). Then at every trivial level `i<=j-1`, the two X-type
letters have the same hit block; consequently the reduced word `w`
itself evaluates to the identity in `A_m` for every `m=5,6,...,j+3`.

**Proof.** At level `i`, the hit-block partition of the two X positions
has either two singleton masks or one size-2 mask. A singleton mask has
local word with exactly one X-type letter, which is never identity in
`A_{m_i}` (`m_i=i+4>=5`) by the RB117 singleton-mask obstruction. Since
`w=1` in `W_i`, singleton masks cannot be realized; hence the two
positions share one mask. Its local word keeps all Y-type letters and
both X-type letters, i.e. equals `w`, and must be identity in `A_{m_i}`.
QED.

**Light exhaustive h=2 search — COMPUTATIONAL.** Every reduced word with
exactly two X-type letters has the form
`Y^{a0} X^{e1} Y^{a1} X^{e2} Y^{a2}` (`a_i in Z`, `e_i=±1`). Using the
exact necessary `A_5`-identity residue prefilter, all such words of
length `<=48` were scanned through level 16:

| kernel level | shortest h=2 length | example |
|---:|---:|---|
| 2 | 6 | `Y^{-2}X^{-1}Y^{-2}X^{-1}` |
| 3 | 7 | `X Y^{-5} X^{-1}` |
| 5 | 37 | `X Y^{-35} X^{-1}` |

All three satisfy the proved local-identity condition in
`A_5,...,A_{j+3}`. There is no h=2 kernel word of level 4 or 6 up to
length 48 and no new improvement of `g_4,g_5,g_6` (`g_5<=37` is not
better than `g_5<=35` from RB109). The level-5 witness is the conjugate
`X Y^{-35}X^{-1}` of the pure Y kernel word; this shows the h=2 local
identity lemma is sharp enough to admit nontrivial kernels and explains
why short h=2 kernels only occur when a Y-exponent can be a multiple of
the relevant local orders.

**Status.** Exact values of `g_4,g_5,g_6` remain open; current intervals
are `g_4 in [21,27]` (upper `X_4^{27}`), `g_5 in [21,35]` (upper
`Y_5^{35}`), `g_6 in [21,243]` (upper `X_6^{243}`). Superlinear or
exponential `m(d)`/`g_j`, `D_delta(R)=o(R)`, and `D_delta=O(log R)`
remain **GOAL**.

---

## RB122 — Arbitrary K_j^alpha upper count: small-X sector partial bound

### Small-X sector is globally subexponential — PROVED partial

**Lemma.** Let `h(w)` be the number of `X`-type letters of a nonempty
reduced word `w`. A reduced word of length `L` with `h(w)=h` has a unique
decomposition
\[
w=Y^{a_0}X^{ε_1}Y^{a_1}\cdots X^{ε_h}Y^{a_h},\qquad
a_i\in\mathbb Z,\ ε_i\in\{\pm1\},\quad
L=h+\sum_{i=0}^h|a_i|.
\]
For fixed `L,h`, choosing signs (`<=2^{2h+1}`) and the nonnegative
absolute values summing to `L-h` into `h+1` parts
(`C(L,h)` compositions) bounds the count by `2^{2h+1}C(L,h)`. Hence the
number of reduced words of length `<=N` with `<=H` X-type letters is at
most
\[
M_H(N)\le 2^{2H+1}\sum_{h=0}^{H}\binom{N+1}{h+1}
\le 2^{2H+1}(H+1)\binom{N+1}{H+1},
\tag{RB122.1}
\]
so `log M_H(N)=O(H log N+H)`. By RB114, every reduced word is a kernel
word at at most one level; therefore the total number of kernel words
(over all levels `j`) of length `<=2R` with `<=H` X-type letters is at
most `M_H(2R)`. Taking `H=o(R/log R)` gives a global `exp(o(R))` count
for the small-X sector.

**Why this does not close B-G4.** The desired bound is on
`sum_j log|K_j^alpha cap B_{2R}|`, not on the total count. RB117 only
gives `O(R)` active levels; a global count `exp(o(R))` with `O(R)`
nonempty levels could in principle contribute `O(R * o(R))=o(R^2)` to
the log-sum (Jensen maximum is spread over all levels), and the
`h=Theta(R)` sector is completely outside (RB122.1). Thus RB122 is a
partial structural bound only; arbitrary `|K_j^alpha cap B_{2R}|` and
the `cR` product bound `c<beta/2` remain **GOAL**.

### Computations — COMPUTATIONAL

- `routeB34_arbitrary_k_audit.py` evaluates (RB122.1) with
  `H=floor(R/(log R)^2)` at `R=10^3,...,10^{12}`: the ratio
  `log M_H/R` decreases `0.1457 -> 0.0127` and `->0`, confirming the
  asymptotic small-X bound.
- Exact dynamic programming over reduced words up to length 14 gives
  `6,377,292` total at `L=14`, with `h<=2` count `2,322`
  (`0.000364`), and `667,058` words with zero Y-exponent (`0.10460`),
  matching RB100's `667,058/6,377,292`. All zero-Y-exponent words at
  length 14 have `h>=2`; the singleton obstruction alone removes no
  exponential mass. This illustrates why local cancellation/identity
  information (not just `h>=2` or exponent balance) is required.
- Pure-Y (`h=0`) kernel levels are checked for `j=2..61`: `Y_j^{L_j}` is
  nontrivial in `K_j` iff `j+4` is an odd prime power (RB109).
- Lamplighter `Q_5..Q_10` diagonal shell data from B33 is reloaded;
  all ratios remain `1` (saturated). No finite-state exponential shell
  counterexample and no `D_f(R)=o(R)` proof are obtained; B-G1 remains
  **GOAL**.

---

## Status after B34

| Gate | B34 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer rate | RB120 PROVED RB118 product-sum expression is `o(R)` (no linear/superlinear contribution; far below packing); RB122 small-X sector globally `exp(o(R))` | Bound arbitrary large-X `K_j^alpha cap B_{2R}` subexponentially or by `cR` with `c<beta/2`; RB100 counting obstruction remains |
| B-G2 / kernel fibers | RB121 sharper same-parity stability `m>l+5`; cross-parity first differs length 8; exact-depth BFS radius 30 same `m(d)`; h=2 structural local-identity lemma + exhaustive search <=48 | Prove superlinear/exponential `m(d)` or `g_j>=c^j`, exact `g_4,g_5,g_6`, `D_delta=o(R)` or `O(log R)` |
| B-G1 / diagonal shell | No new counterexample; lamplighter `Q_5..Q_10` ratios all 1; small-X class data no shell statement | Prove `D_f(R)=o(R)` / RB53.2 or construct finite-state exponential shell counterexample |
| B-G3 / centralizer control | No new uniform centralizer/addressing control; h=2 local-identity structure recorded | Uniform moving centralizer/addressing/residual-loss control |
| T / F8 | No closure | Same open gates |

**Audit conclusion.** All B34 computations are light, single-threaded,
and under 7 s total (largest job: 14-coordinate truncated BFS and 691k
stability pairs, ~6.3 s; RB118 BFS up to `Omega_6` 0.1 s). RB120 and
RB121's lemma and RB122's partial lemma are proved; the stability, BFS,
h=2 and DP tables are exact finite certificates/diagnostics; no shared
docs were edited.

---

## Reproducibility

```
nice -n 10 python3 scripts/routeB34_rb118_product_sum.py
nice -n 10 python3 scripts/routeB34_girth_structure.py
nice -n 10 python3 scripts/routeB34_arbitrary_k_audit.py
nice -n 10 python3 scripts/routeB34_audit.py
```

`output/routeB34_audit.json` has `all_checks_ok: true` (23 checks),
including B33 cross-checks, geometry factorial formula, monotone
`U(R)/R`, stability pairs, cross-parity first difference, exact-depth
values, h=2 witness, RB100 DP ratio, small-X bound decay, and
lamplighter ratio-one.

---

## Adversarial audit and limitations

1. **RB120 upper bound is on the RB118 expression only.** It replaces
   `N_j(r)` by the full fixed-point count `N_j(infty)` and drops the
   `+2r` cost, so it is a rigorous upper bound on the per-level binomial
   lower-bound expression. It does not bound arbitrary elements of
   `K_j^alpha`, does not use non-fixed-point supports, and does not rule
   out other short families. The numerical lower-bound table uses the
   proved Y-orbit bound for `j>=9` (grid `r<=2000`), not exact Schreier
   distances; all listed values are lower bounds, not claimed optimal.
2. **Seed existence at `j>=9` is cited from RB108/RB110 algebra.** The
   proof that `w_{j,a,eps}` is a single-block fixed-point split uses the
   RB108 commutator nonidentity at odd prime-power `m_j`, proved
   algebraically; it was not re-verified as permutations in `W_9`.
   `routeB34_rb118_product_sum.py` cross-checks exact `j=3,5,7` counts
   against B33; the asymptotic theorem does not depend on the `j>=9`
   numerical lower bounds.
3. **`beta/2` comparison.** We use only `beta<=ln3` (so `beta/2<=0.5493`);
   since the proved rate is `0`, the comparison is valid for any
   `beta>0` and does not require knowing the true ball-growth rate.
   `U(R)/R` is not monotone in general, only on the sampled window; the
   proof is asymptotic.
4. **Sharpened stability threshold.** The proof sketch shows `m>l+5`
   using prefix-exponent factorization and bounded trajectory width; the
   computational certificate covers lengths `<=8`, moduli `<=28`. The
   threshold is not claimed optimal (`l+1` culprits observed). It does
   not improve the asymptotic `g_j` lower bound because the RB117
   exact-depth strict-refinement recursion still forces slope `1/2`;
   no claim of superlinear `m(d)` is made.
5. **Cross-parity difference at length 8.** Examples like `[X,Y]^2` are
   identity in the even infinite model and nontrivial in the odd one for
   moduli `>2l+4`. They are finite local identity differences, not
   kernel words of the tower; they merely show same-parity is essential
   in RB117's stability argument.
6. **Exact-depth BFS is truncated.** It uses 14 coordinates and radius
   30; absence of depths 7 and `>=9` is a finite-range statement, not a
   permanent impossibility. The `h=2` search through length 48 is
   exhaustive only for h=2 and the stated max level 16; it is a finite
   negative result for level 4/6 and does not bound `g_4,g_5,g_6`
   asymptotically. Exact girth intervals remain as stated.
7. **RB122 is a partial count, not a product bound.** `exp(o(R))` global
   count does not give `o(R)` in `sum_j log` without per-level control;
   the large-X sector and arbitrary local cancellations are untouched.
   RB100's `~3^L/sqrt L` exponent-zero candidates remain the counting
   obstruction, and the DP ratio confirms it is not reduced by the
   singleton obstruction.
8. **Diagonal shell unchanged.** B33 lamplighter saturation is read
   read-only; no new finite-state data or counterexample is produced.
   B-G1, B-G4, T, F8 remain open.
