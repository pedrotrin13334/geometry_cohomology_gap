# Route B35 report: low-h kernel structure, exponential h=2 kernel length, and D_f obstructions

Date: 2026-12-17. Scope: Route B after Route B34. No shared docs were edited.
New files only:

- `scripts/routeB35_kernel_structure.py` and
  `output/routeB35_kernel_structure.json`
- `scripts/routeB35_small_h_sector.py` and
  `output/routeB35_small_h_sector.json`
- `scripts/routeB35_large_x_audit.py` and
  `output/routeB35_large_x_audit.json`
- `scripts/routeB35_shell_df.py` and `output/routeB35_shell_df.json`
- `scripts/routeB35_audit.py` and `output/routeB35_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **GOAL**.

## Executive summary

1. **RB123 (PROVED): an h=2 kernel word at level j>=3 has exponential
   length at least `ord(Y_{j-1})+2`.** Write
   \[
   \Lambda_{j-1}:=\operatorname{ord}(Y_{j-1})
   =\operatorname{lcm}_{5\le m\le j+3} o_m,\qquad
   o_m=\begin{cases}m,&m\ \text{odd}\\m-1,&m\ \text{even}.\end{cases}
   \]
   (This is RB108's `L_{j-1}` and RB120's `L_j`; we use the explicit
   `\Lambda` notation below.) We prove an exact local alternating lemma:
   for `m>=5` and opposite X-signs,
   \[
   Y^{a_0}X^{\varepsilon}Y^{a_1}X^{-\varepsilon}Y^{a_2}=1\ \text{in }A_m
   \iff o_m\mid a_1\ \text{and}\ o_m\mid(a_0+a_2).
   \tag{RB123.1}
   \]
   A kernel word `w` with exactly two X-type letters and first failure
   `j>=3` is local identity in `A_5,\ldots,A_{j+3}`; W_2-triviality forces
   opposite X-signs (mod-5 census); (RB123.1) at every `m=5,\ldots,j+3`
   forces `\Lambda_{j-1}\mid a_1` and `\Lambda_{j-1}\mid(a_0+a_2)`;
   reducedness forces `a_1\ne0`. Hence
   \[
   \boxed{\ |w|\ \ge\ \Lambda_{j-1}+2\ }
   \tag{RB123.2}
   \]
   and `\Lambda_{j-1}` grows exponentially in `j` (RB120), so h=2 kernel
   words occupy only `O(\log R)` active levels in `B_R`.

2. **RB124 (PROVED via finite residue certificates + algebra): h=3 and
   h=5 kernel words exist only at level 2; h=4 W_3-trivial words need
   length at least 39.** Triviality in `W_2` (given `W_1`) depends only on
   the exponents modulo 5 and the X-signs. Complete mod-5 censuses give:
   \[
   \begin{array}{c|rrrrrrr}
   h&0&1&2&3&4&5&6\\ \hline
   \#\text{all residue patterns}&5&50&500&5000&50000&500000&5000000\\
   \# W_1\text{-trivial}&1&0&20&80&1040&8320&87360\\
   \# W_2\text{-trivial}&1&0&10&\mathbf0&190&\mathbf0&4420
   \end{array}
   \]
   Consequently every kernel word with `h=3` or `h=5` has first failure
   exactly 2 (`K_2`), and no `K_j` word has `h\in\{3,5\}` for `j>=3`.
   For `h=4`, `W_3`-triviality (given `W_2`) depends on mod-5 patterns for
   the level-3 masks on `\Omega_2` and mod-7 exponents for local `A_7`
   identities. An exact CRT search over all 190 mod-5 patterns and all
   mod-7 residue tuples gives minimum reduced length **39**, attained by
   \[
   X\,X\,Y^{35}X^{-1}X^{-1}
   \]
   (all exponents `0 mod 35`, first failure level 5). Therefore no h=4
   word of length `<=26` is `W_3`-trivial (no h=4 word in `K_4` length
   `<=26`), and no h=4 word of length `<=34` lies in `K_5` or deeper.

3. **RB125 (PROVED): product-sum over the sectors `h\in\{0,1,2,3,5\}` is
   `O((\log R)^2)=o(R)`.** Combining (RB123.2), RB120's exponential
   growth of `\Lambda_{j-1}`, RB122 word counts, and RB124:
   - `h=0` (pure Y): kernel level `j` requires `\Lambda_{j-1}\mid k`, so
     only `O(\log R)` levels and `<=2R/\Lambda_{j-1}` words per level;
   - `h=1`: empty in every `K_j` (`j>=2`) by the singleton obstruction;
   - `h=2`: `O(\log R)` levels by (RB123.2), and at most
     `2^5\binom{2R+1}{3}` reduced h=2 words of length `<=2R` in total;
   - `h=3,5`: only level 2 occurs, contributing `O(\log R)`.
   Summing `\log(1+N_j)` over these sectors gives
   `O((\log R)^2)=o(R)`. This upgrades the RB122 global small-X count to
   a genuine product-sum statement on a bounded set of h-sectors, but
   leaves `h=4` and all large-X sectors `h>=6` untouched.

4. **Priority 2 (D_f): no unconditional linear/o(R) upper bound from
   kernel girth; conditional short-conjugator bound proved; no new shell
   counterexample.** Exact class-count data show `f_{W_4}(8)=1107>913=
   f_{W_3}(8)` even though `g_4>20>16=2\cdot8`, and `D_\delta(8)=3`.
   Thus class splitting at depth 4 occurs at radius 8 without any
   nontrivial `K_4` element of length `<=16`; the naive bound
   `D_f(R)<=max\{j:g_j<=2R\}` is **false**. Under a short-conjugator
   property `SCP(C)` (conjugators of ball-R conjugate pairs have length
   `<=CR`) one gets the conditional linear bound
   \[
   D_f(R)\le D_\delta((1+C)R)\le 8(1+C)R+5
   \tag{RB126.1}
   \]
   by RB117. `D_f(R)=o(R)`, `D_f(R)=O(\log R)`, and a finite-state
   exponential shell counterexample all remain **GOAL**; the lamplighter
   diagonal shell ratios remain 1.

5. **Priority 3 (girth): exact `g_4,g_5,g_6` still open, with sharper
   excluded bulk.** Current intervals remain `g_4 in [21,27]`,
   `g_5 in [21,35]`, `g_6 in [21,243]`. New exclusions: h=0,1,2,3,5 words
   cannot contribute at these lengths except pure X powers already known;
   h=4 requires length `>=39`; hence any `K_4` witness of length `<=26`
   or `K_5` witness of length `<=34` must have `h>=6` (or pure-X factors).
   The h=2 lower bound `\Lambda_{j-1}+2` is exponential in `j`, but does
   not bound general `g_j` because girth witnesses may have large h.

---

## RB123 — h=2 local lemma and exponential kernel-length lower bound — PROVED

### Local alternating lemma (RB123.1)

Let `m>=5`, `a=(0\,1\,2)` and `b=b_m` as in `alt_gens(m)`; `b_m` is the
standard generator of order `o_m` (`m` odd, `m-1` even). For `m` even,
`b_m` fixes exactly the point `1` and acts as an `(m-1)`-cycle on the
remaining points; `a` fixes all points `>=3`. For `m` odd, `b_m` is an
`m`-cycle.

Consider `w=Y^{a_0}X Y^{a_1}X^{-1}Y^{a_2}`. Then
\[
w=1\iff a\,b^{a_1}a^{-1}=b^{-(a_0+a_2)}.
\]
We claim `a b^k a^{-1}\in\langle b\rangle` implies `b^k=1` and the
right-hand power is `1`.
- `m` even: a nonidentity `b^l` fixes exactly `{1}`, while a conjugate of
  a nonidentity `b^k` by `a` has fixed point set `a(\{1\})=\{2\}`;
  equality is impossible. Hence both are identity.
- `m` odd, `m>=7`: if `b^k\ne1` and `a b^k a^{-1}=b^l`, then `l` is
  nonzero mod `m`. For all `x\in\{3,\ldots,m-1\}` (fixed by `a`),
  comparing images shows `l\equiv k\pmod m`: at most three residues
  `x+k` can land in `{0,1,2}`, whereas `m-3>=4` values of `x` occur.
  Thus `a` commutes with `b^k`. Commutation at `0` gives
  `a(k\bmod m)\equiv k+1\pmod m`, forcing `k\equiv1\pmod m`; commutation
  at `2` then gives `3\equiv1\pmod m`, impossible for `m>=5`.
  `m=5` is checked directly (and included in the finite certificate).
- Signs `X^{-1},X` reduce to the same statement with `a` replaced by
  `a^{-1}`; both fix points `>=3` and have the same 3-cycle support.

Hence `o_m\mid a_1` and `o_m\mid(a_0+a_2)`. QED.

**Finite check.** `routeB35_small_h_sector.py` exhaustively checks all
residue triples modulo `o_m` for `m=5,\ldots,13`; the identity set equals
the basic set `\{(r_0,r_1,r_2):r_1=0,\ r_0+r_2\equiv0\bmod o_m\}` for
every modulus (rows `5,5,7,7,9,9,11,11,13` elements).

### Exponential length bound for h=2 kernel words (RB123.2)

Let `w` be reduced with exactly two X-type letters and first failure
`j>=3`. Then `w=1` in `W_1,\ldots,W_{j-1}`.

1. At every trivial level `J=2,\ldots,j-1`, the two X hit blocks in
   `\Omega_{J-1}` cannot be singleton masks (RB117 singleton obstruction),
   so they coincide; the local word is `w` itself, and `w=1` in
   `A_{m_J}=A_{J+4}`. Also `W_1=A_5` triviality gives `w=1` in `A_5`.
   Thus `w=1` in `A_m` for every `m=5,\ldots,j+3`.
2. `W_2`-triviality (given `W_1` triviality) depends only on residues
   modulo 5 and X-signs. The complete h=2 census (500 patterns) has 20
   `W_1`-identity patterns and 10 `W_2`-identity patterns; all 10 have
   opposite X-signs and satisfy `a_1\equiv0`, `a_0+a_2\equiv0\pmod5`.
   Thus `w=Y^{a_0}X^{\varepsilon}Y^{a_1}X^{-\varepsilon}Y^{a_2}`.
3. Applying (RB123.1) for every `m=5,\ldots,j+3` gives
   `\Lambda_{j-1}=\operatorname{lcm}(o_5,\ldots,o_{j+3})\mid a_1` and
   `\Lambda_{j-1}\mid(a_0+a_2)`.
4. Reducedness with opposite X-signs forces `a_1\ne0` (otherwise the two
   X letters cancel). Hence `|a_1|\ge\Lambda_{j-1}` and
   `|w|=2+|a_0|+|a_1|+|a_2|\ge\Lambda_{j-1}+2`.

QED.

**Consistency with data.** The B34 h=2 witnesses attain equality:
level 3 `X Y^{-5}X^{-1}` has length 7 and `\Lambda_2=5`; level 5
`X Y^{-35}X^{-1}` has length 37 and `\Lambda_4=35`. B34's exhaustive h=2
search to length 48 found no level-4 witness, consistent with the bound
`|w|\ge\Lambda_3+2=37` plus additional level-4 mask constraints.

### Parity-model classification for h=2,3 — PROVED

In the infinite odd model `P_odd=\langle a,b\rangle` on `\mathbb Z`
(`b(n)=n+1`, `a=(0\,1\,2)`):
- an identity word with two X-letters has net `b`-exponent 0 and is a
  product of two conjugate interval 3-cycles; identity forces the same
  interval and opposite orientation, i.e. the word is freely trivial;
- an identity word with three X-letters is a product of three interval
  3-cycles. Looking at the leftmost point of the union of supports, only
  cycles starting at the minimal support start can move it; cancellation
  forces all three to share that interval, so the word is conjugate to
  `X^3` or `X^{-3}` (first failure 2).

For a reduced word of length `L` and odd `m>L+5`, identity in `A_m` is
equivalent to identity in `P_odd` (bounded displacement, no wrap, net
`b`-exponent `|E|\le L<m`). Thus a non-free h=2 or h=3 kernel word `w`
at level `j` obeys `j\le |w|+3`; for h=3 the W_2 census in RB124 excludes
`j>=3` entirely. (This sharpens the RB117 constant `4L+4` on these
sectors; it does not affect the general linear bound for large h.)

---

## RB124 — mod-5/mod-7 residue censuses and h=3,5,4 structure

### Why mod-5 residues suffice for W_2

For a fixed h, a reduced word has unique form
`Y^{a_0}X^{\varepsilon_1}\cdots X^{\varepsilon_h}Y^{a_h}`. Evaluation
in `W_1=A_5` depends only on `a_i\bmod5` and the signs `\varepsilon_i`.
Given `W_1` triviality, `W_2` identity is equivalent (RB114 single-point
test) to:
1. every realized level-2 hit-block mask on `\Omega_1` (`|\Omega_1|=5`,
   targets `0` for `X`, `1` for `X^{-1}`) has local word identity in
   `A_6`, and
2. the untouched mask (pure Y word) is identity in `A_6` if some block
   is untouched.

Both `\Omega_1` actions (`a_5` order 3, `b_5` order 5) and local `A_6`
words (`a_6` order 3, `b_6` order 5) depend only on `a_i\bmod5` and
signs. Hence triviality in `W_2` is a finite mod-5 property.

The census in `routeB35_kernel_structure.py` (using exact transition
tables on `A_5` and `A_6`, not approximations) gives the table in the
executive summary. In particular:
- **h=3:** `5,000` patterns, `80` `W_1`-trivial, `0` `W_2`-trivial.
- **h=5:** `500,000` patterns, `8,320` `W_1`-trivial, `0` `W_2`-trivial.
- **h=4:** `190` `W_2`-trivial patterns; **h=6:** `4,420` `W_2`-trivial
  patterns (computed by an optimized DFS over `5\cdot 10^6` patterns).

Therefore any kernel word with `h=3` or `h=5` has first failure at most 2
(it is either trivial in `W_1` and fails `W_2` as `K_2`, or fails `W_1`);
none occurs in `K_j` for `j>=3`.

### h=4 minimum W_3-trivial length = 39 (exact CRT certificate)

Given `W_2` triviality, `W_3` identity is equivalent to:
- level-3 hit-block masks on `\Omega_2` (`30` points) all having
  size `>=2` (automatic for h=4: the 190 `W_2` patterns have no singleton
  masks), and local words at those masks plus the untouched mask (pure Y
  word) being identity in `A_7`.

The level-3 masks depend on prefix action in `W_2`; because `Y_2` has
order 5, they depend only on the mod-5 pattern. The local `A_7` words
depend on exponents modulo `o_7=7` and X-signs. Since `\gcd(5,7)=1`,
residues modulo 5 and 7 combine freely by CRT to residues modulo 35.

`routeB35_kernel_structure.py` groups the 190 mod-5 patterns by
`(signs, required local masks)` (10 groups), checks every mod-7 residue
tuple satisfying the required local `A_7` identities (including the pure
Y identity `\sum r_i\equiv0\pmod7`), and minimizes the reduced length
using the least-absolute CRT representative in `[-17,17]`, adding 35 when
a zero internal exponent sits between opposite X-signs (which would
cancel in a reduced word). The result is:

| quantity | value |
|---|---:|
| `W_2`-trivial h=4 mod-5 patterns | 190 |
| distinct `(signs, mask-requirement)` groups | 10 |
| minimum reduced length of a `W_3`-trivial h=4 word | **39** |
| minimising pattern | signs `(+,+,-,-)`, all exponents `0 mod 35` |
| witness | `X X Y^{35} X^{-1} X^{-1}` |
| first failure of witness | 5 (`K_5`) |

Consequences: no h=4 word of length `<=26` is `W_3`-trivial, so none lies
in `K_4`; no h=4 word of length `<=34` lies in `K_5` or deeper. The
length-39 witness is in `K_5` (not improving the `g_5<=35` upper bound
from `Y^{35}`).

### Exhaustive reduced h=3 scan to length 34 — COMPUTATIONAL CROSS-CHECK

`routeB35_kernel_structure.py` also enumerates all reduced words with
exactly three X-type letters of length `<=34`: `4,939,666` words, of
which `88,000` pass `W_1=A_5`. All have first failure 2, matching the
residue cert in RB124.

---

## RB125 — Product-sum bound for h=0,1,2,3,5 sectors — PROVED

Let `T=2R`. We bound the contribution of the listed h-sectors to
\[
S_{\le 3,5}(T):=\sum_j \log\bigl|K_j^\alpha\cap B_T\bigr|
\quad\text{restricted to }h\in\{0,1,2,3,5\}.
\]
Since `K_j^\alpha\subseteq K_j`, it suffices to bound `K_j` words.
RB114 disjointness assigns each reduced word to at most one kernel level.

- **h=1:** empty for `j>=2` by the RB117 singleton-mask obstruction
  (a local `b^p a^{\pm1}b^q` is never identity in `A_m`, `m>=5`).
- **h=0 (pure Y):** a pure-Y word `Y^k` trivial in `W_{j-1}` satisfies
  `\Lambda_{j-1}\mid k`; if it is a kernel word at level `j`, `k\ne0`, so
  `|k|\ge\Lambda_{j-1}`. Hence active levels satisfy `\Lambda_{j-1}\le T`;
  the number of such `j` is `O(\log T)` (RB120: `\log\Lambda_{j-1}\ge
  c_0 j` eventually). At level `j` there are at most `2\lfloor T/
  \Lambda_{j-1}\rfloor` such words, so the total contribution is at most
  `\sum_{\Lambda_{j-1}\le T}\log(1+2\lfloor T/\Lambda_{j-1}\rfloor)
  =O((\log T)^2)` (in fact dominated by small j).
- **h=2:** by (RB123.2), any kernel level `j>=3` has `\Lambda_{j-1}\le
  T-2`; level 2 adds one more. Hence at most `O(\log T)` active levels.
  The total number of reduced h=2 words of length `<=T` is at most
  \[
  M_2(T)\le 2^{5}\binom{T+1}{3}
  \]
  (unique decomposition, signs and compositions, RB122). Therefore
  \[
  \sum_{j\ \text{h=2}}\log(1+N_j)
  \le O(\log T)\cdot \log\bigl(1+M_2(T)\bigr)=O((\log T)^2).
  \]
- **h=3,5:** by RB124 every such kernel word has level `2`. The total
  count at level 2 is bounded by the RB122 counts
  `M_3(T)\le 2^7\binom{T+1}{4}` and `M_5(T)\le 2^{11}\binom{T+1}{6}`;
  their log contributions are `O(\log T)`.

Adding the four contributions gives `S_{\le3,5}(T)=O((\log T)^2)=o(R)`.
Numerical evaluation (using the rigorous upper bounds, `T=2R`):

| `R` | active h0/h2 levels | total small-h bound | bound`/R` | bound`/T` |
|---:|---:|---:|---:|---:|
| `10^3` | 6 | 253.57 | 0.2536 | 0.1268 |
| `10^6` | 14 | 885.26 | `8.85e-4` | `4.43e-4` |
| `10^9` | 22 | 1,898.09 | `1.90e-6` | `9.49e-7` |
| `10^{12}` | 26 | 2,941.28 | `2.94e-9` | `1.47e-9` |

**Scope.** This resolves only the sectors `h=0,1,2,3,5`; it does not
bound arbitrary large-X `K_j^\alpha`. The remaining open frontier starts
at `h=4` and `h>=6`. Exact DP at length 14 shows `h\ge4` is `99.57\%` of
all reduced words and `99.98\%` of exponent-zero RB100 candidates, so the
dominant counting mass and the RB100 obstruction remain untouched.

---

## RB126 — Priority 2: D_f upper bounds, obstructions, and shell data

### Naive girth bound is false — COMPUTATIONAL CERTIFICATE

From the exact B13 class-count data:
\[
f_{W_3}(8)=913,\qquad f_{W_4}(8)=1107,
\qquad f_{W_3}(10)=4557,\qquad f_{W_4}(10)=6665.
\]
From B14 ball equality through radius 10: `g_4>20` (and RB107 gives
`g_4<=27` via `X_4^{27}`). RB61 gives `D_\delta(8)=3` because at radius
`R=8`, `2R=16`: `g_2=3,g_3=5\le16` but `g_4>20>16`. Yet
`f_{W_4}(8)>f_{W_3}(8)`, so class splitting occurs from depth 3 to
depth 4 at radius 8 even though there is no nontrivial `K_4` element of
length `<=16`. Therefore
\[
D_f(8)\ge4>3=\max\{j:g_j\le16\},
\]
and the natural bound `D_f(R)<=max\{j:g_j<=2R\}` fails. A splitting
relation can use a long conjugator in `W_{D-1}`, producing a kernel word
of length `2|t|+2R` much larger than `2R`.

### Conditional short-conjugator bound — PROVED UNDER HYPOTHESIS

Assume `SCP(C,R,D)`: any two reduced words of length `<=R` conjugate in
`W_D` admit a conjugator `t` in `W_D` of word length `<=CR`. If
`f_{W_D}(R)>f_{W_{D-1}}(R)`, there are words `u,v` of length `<=R` whose
images are conjugate in `W_{D-1}` but whose lifts are not conjugate in
`W_D`. By `SCP` (applied in the quotient `W_{D-1}`), choose a short
conjugator `t` and lift it to `W_D`; then
`t u t^{-1}v^{-1}` is a nontrivial element of `K_D` of word length at
most `(2+2C)R`. Hence splitting is impossible whenever `g_D>(2+2C)R`, so
\[
D_f(R)\le \max\{j:g_j\le(2+2C)R\}=D_\delta((1+C)R)
\le 8(1+C)R+5
\]
using RB117's linear bound `D_\delta(T)\le8T+5`. This is linear in `R`
for fixed `C`, but `SCP(C)` is an unproved independent hypothesis;
`D_f(R)=o(R)`, `D_f(R)=O(\log R)`, and an unconditional linear upper
bound remain **GOAL**.

### Shell diagnostics — no new counterexample

The B33 lamplighter diagonal shell table is reloaded: all `Q_5,\ldots,
Q_{10}` diagnostic ratios remain 1 (saturated). No new finite-state
exponential shell counterexample is constructed; RB53.2 and B-G1 remain
open.

---

## Status after B35

| Gate | B35 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer rate | RB123 PROVED h=2 kernel length `>=ord(Y_{j-1})+2`; RB124 h=3,5 kernel only level 2, h=4 W_3-trivial length `>=39`; RB125 PROVED product-sum `O((\log R)^2)=o(R)` for sectors `h=0,1,2,3,5` | Bound arbitrary large-X `K_j^\alpha` (`h=4`, `h>=6`) subexponentially or by `cR` with `c<\beta/2`; RB100 counting obstruction persists |
| B-G2 / kernel fibers | Sharper excluded bulk for `g_4,g_5,g_6`; h=2 exponential length; h=3,5 level-2 only; h=4 length `>=39` | Exact `g_4,g_5,g_6` (`[21,27]`, `[21,35]`, `[21,243]`); general `g_j>=c^j`; `D_\delta=o(R)` / `O(\log R)` |
| B-G1 / diagonal shell | RB126: naive `2R` girth bound on `D_f` refuted by R=8 data; conditional linear bound under `SCP(C)`; lamplighter ratios still 1 | Unconditional `D_f(R)=o(R)` or explicit upper; finite-state exponential shell counterexample |
| B-G3 / centralizer control | Low-h structure and level-2 obstructions recorded; no uniform moving centralizer/addressing control | Same open gate |
| T / F8 | No closure | Same open gates |

**Audit conclusion.** All B35 computations are light, single-threaded,
and under ~4.5 s combined (largest job: 5M h=6 residue-pattern DFS,
~1 s; all scripts under `nice -n 10`). RB123's local lemma and h=2 length
bound, RB125's product-sum result, and the parity-model classifications
are proved; mod-5/mod-7 censuses and the h=4 CRT minimum are exact finite
computational certificates; the `D_f` data are reloaded exact B13/B14
facts; no shared docs were edited.

---

## Reproducibility

```
nice -n 10 python3 scripts/routeB35_kernel_structure.py
nice -n 10 python3 scripts/routeB35_small_h_sector.py
nice -n 10 python3 scripts/routeB35_large_x_audit.py
nice -n 10 python3 scripts/routeB35_shell_df.py
nice -n 10 python3 scripts/routeB35_audit.py
```

`output/routeB35_audit.json` has `all_checks_ok: true` (28 checks),
including: mod-5 census counts (`h=3:80/0`, `h=5:8320/0`, `h=4:190`,
`h=6:4420`), h=3 exhaustive scan consistency, h=4 minimal length 39 and
witness first failure 5, local h=2 lemma rows, h=2 witness length bounds,
monotone decaying small-h bound, R=8 class splitting and `D_\delta(8)=3`,
conditional label, lamplighter ratio 1, DP length-14 totals matching B34,
and B34 h=2 witness cross-checks.

---

## Adversarial audit and limitations

1. **Finite residue certificates do not prove general large-h claims.**
   RB124's mod-5 censuses are exact for fixed `h` and all lengths (the
   reduction of `W_1`/`W_2` identity to mod-5 residues and signs is
   algebraic and proved), but they cover only `h<=6` explicitly. In
   particular `h=6` still has 4,420 `W_2`-trivial mod-5 patterns, and
   `h>=8` is not enumerated. No asymptotic upper bound on arbitrary
   large-X sectors follows.
2. **RB125 is a sector result, not B-G4.** It bounds
   `sum_j log|K_j^\alpha cap B_{2R}|` only for `h in {0,1,2,3,5}`.
   The remaining sectors (`h=4` and `h>=6`) carry almost all reduced-word
   mass (`99.57%` at length 14) and almost all exponent-zero RB100
   candidates (`99.98%`). Although the sectors cover all `h<4` plus `h=5`,
   the product bound `cR` with `c<beta/2` remains **GOAL**.
3. **h=4 CRT certificate scope.** The minimum length 39 uses the
   reduction of `W_3` identity to mod-5 masks and mod-7 local `A_7`
   identities; this reduction is exact for fixed h=4 (both the `\Omega_2`
   action and local `A_7` evaluation are determined by those residues and
   signs). The minimization assumes reduced representatives; the only
   cancellation edge case is zero internal exponent between opposite
   X-signs, handled by adding 35. It certifies no `W_3`-trivial h=4 word
   shorter than 39, hence no h=4 `K_4` word `<=26` or `K_5` word `<=34`;
   it does not bound `K_j` h=4 words for larger `j` or lengths.
4. **h=2 theorem edge cases.** The statement (RB123.2) applies to reduced
   words with exactly two X-type letters and first failure `j>=3`. Level
   `j=2` h=2 kernel words exist (e.g. length-6 witness in B34) and are
   excluded from the bound. The W_2 census forces opposite X-signs only
   for `W_2`-trivial words; signs-same patterns are killed before local
   identity is used. The local lemma at `m=5` is checked finitely; the
   general proof for odd `m>=7` and even `m` is given in RB123.
5. **Parity-model statements.** The h=2/h=3 `P_odd` classification uses
   support-interval reasoning in the infinite odd model and the
   equivalence between `A_m` identity for odd `m>L+5` and `P_odd`
   identity. It gives only `j\le |w|+3` for these small-h words, not a
   general bound on `g_j`; h=3 is stronger-but-finite-excluded by the W_2
   census.
6. **Small-h product bound uses RB120 growth and RB122 counts.** The
   asymptotic `O((\log T)^2)` bound inherits RB120's elementary
   `\log\Lambda_{j-1}\ge c_0 j` threshold only for large `j`; numerical
   table rows use exact current `\Lambda` values. The RB122 word count
   `M_h(T)` is an upper bound on reduced words, so `\log(1+N_j)` bounds
   via `\log(1+M_h(T))` are rigorous but not tight.
7. **D_f conditional bound is conditional.** `SCP(C)` (short conjugator
   property for ball words in the tower quotients) is unproved and is
   not implied by kernel girth bounds. The R=8 data only refutes the
   naive `D_f(R)<=max\{j:g_j<=2R\}` bound; it does not prove that `D_f`
   grows linearly or that `D_f(R)=o(R)` is false. The qualitative
   finiteness of class stabilization for fixed `R` is unaffected.
8. **Shell data are imported diagnostics.** The lamplighter ratio-1 table
   is read from B33 (`output/routeB33_shell.json`), based on recorded B29
   diameters; no new finite-state shell search is performed. Nilpotent
   lamplighter groups cannot supply an exponential-growth shell
   counterexample anyway, so this is a non-counterexample diagnostic only.
9. **Exact girth values remain open.** The new exclusions narrow possible
   witnesses but do not determine `g_4,g_5,g_6`; the intervals
   `[21,27]`, `[21,35]`, `[21,243]` stand, and no superlinear general
   `g_j` lower bound is proved.
