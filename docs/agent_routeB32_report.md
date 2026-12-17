# Route B32 report: a universal length-18 relator, exact first-failure tests, and class increments

Date: 2026-12-17. Scope: Route B after Route B31. No shared docs were edited.
New files only:

- `scripts/routeB32_law18.py` and `output/routeB32_law18.json`
- `scripts/routeB32_first_failure.py` and `output/routeB32_first_failure.json`
- `scripts/routeB32_class_increment.py` and `output/routeB32_class_increment.json`
- `scripts/routeB32_audit.py` and `output/routeB32_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **GOAL**.

## Executive summary

1. **RB113 (PROVED): the alternating tower has a nontrivial universal
   length-18 relator.** Put
   \[
   u:=YXYXY^{-2},\qquad
   r_0:=[X^3,u]=X^3\,u\,X^{-3}u^{-1}
   =X^3YXYXY^{-2}X^{-3}Y^2X^{-1}Y^{-1}X^{-1}Y^{-1},
   \tag{RB113.1}
   \]
   a reduced word of length 18. Then `r_0(X_j,Y_j)=1` in `W_j` for
   **every** `j>=1`. Consequently
   \[
   \boxed{\ R_{\rm def}(W_j)\le 18\quad\text{for all }j\ge1,\ }
   \tag{RB113.2}
   \]
   and the inverse system `W_j` does not separate the free group: the
   intersection `∩_j Rel(W_j)` is nontrivial. The 18 reduced length-18
   relators of `W_3` found from the radius-9 collisions are exactly the
   cyclic conjugates of `r_0` and `r_0^{-1}`; hence all of them are
   universal laws as well. This removes a possible route to a lower bound
   on the kernel girth `g_j`: relator girth of `W_j` cannot grow, no matter
   how `g_j` behaves.

2. **RB114 (PROVED algorithmic lemma + COMPUTATIONAL CERTIFICATE): exact
   first-failure level and transition-level disjointness.** Every reduced
   word `w` is trivial in `W_j` for an initial segment of levels
   `{1,...,J(w)}` (or all `j`), and if `J(w)=j-1<∞` then `w` is a kernel
   word at level `j` and at no other level. Hence for every `L`,
   \[
   \sum_{j\ge2}\bigl(|K_j\cap B_L|-1\bigr)\le 2\cdot3^L-2,
   \tag{RB114.1}
   \]
   and the same for `K_j^α`. Moreover, assuming `w=1` in `W_{j-1}`, the
   question `w=1` in `W_j` is decided exactly by evaluating at most
   `#X(w)` single hit blocks in `Ω_{j-1}` and local words in `A_{m_j}`,
   without constructing `W_j`. This gives a very fast exact
   first-failure test. It validates `X^3→j=2`, `Y^5→j=3`, `X^9→j=3`,
   `Y^35→j=5`, and `r_0` as a law; it scans `r_0` through level 60 and
   all 18 relators through level 20.

3. **RB115 (PROVED): sharpened class increment from support sizes.** At a
   prime-power level `j`, products of `k` RB108 commuting single-block
   splits on distinct fixed points of one `Y`-orbit are nonidentity in
   `K_j^α`, have word length `<=k(2L_j+2)`, and have support size exactly
   `k`. Since wreath conjugacy preserves support size, different `k` give
   distinct `W_j`-conjugacy classes, all new over `W_{j-1}`. Therefore
   \[
   \boxed{\ f_{W_j}(R)-f_{W_{j-1}}(R)
   \ge \min\!\left(\frac{2L_j}{5},\left\lfloor\frac{R}{2L_j+2}\right\rfloor\right)
   \quad(R\ge 2L_j+2),\ }
   \tag{RB115.1}
   \]
   improving RB112.4's `+1`. The total over levels is only
   `Theta(sqrt R)` (e.g. lower bound `157` new classes at `R=10^5`
   versus `5` levels in the template comparison). This is still
   `o(R)` and far below the free diagonal shell; it does not prove
   `D_f(R)=o(R)`, RB53.2, or give a finite-state shell counterexample.

4. **RB116 (COMPUTATIONAL / NEGATIVE): no new short kernel words in
   natural commutator families.** Exhaustive exact first-failure searches
   over `[X^3,v]` (all 4372 reduced `v` of length `<=7`) and over
   `[P,v]` for `P=Y^5,X^9,Y^35,X^27` (all 1456 reduced `v` of length
   `<=6` each) found no finite first failure at level `>=4` in the
   `[X^3,v]` family, and in the power families only the immediate
   power-level failures (`j=3` for `Y^5,X^9`, `j=4` for `X^27`, `j=5` for
   `Y^35`). All late survivors through the tested cutoffs (`j=30` and
   `j=12`) are consequences of RB113. In particular the law rigidity is
   strong; these families do not produce short kernel words at high
   levels and do not by themselves obstruct `D_δ(R)=O(log R)`.

5. **Priorities still open.** No subexponential/sub-`cR` bound on arbitrary
   `|K_j^α∩B_{2R}|` (RB100 remains; RB114.1 is only a global `2·3^L`
   packing bound); no `g_j>=c^j`, no `D_δ(R)=O(log R)` or `D_δ(R)=o(R)`;
   no `D_f(R)=o(R)` or RB53.2; no finite-state exponential shell
   counterexample. B-G1..B-G4, T, and F8 remain open.

---

## RB113 — The universal length-18 relator `[X^3,YXYXY^{-2}]` — PROVED

### Coordinate action rules

Write `m_i=i+4` and represent a point of `Ω_d` by the mixed-radix tuple
`c=(c_1,...,c_d)` with `c_i∈Z/m_i`, where the index is
`(((c_1 m_2+c_2)m_3+... )m_d+c_d)`. From the compatible recursion
(build_gens in `routeB3_target_radii`), induction on `d` gives the exact
coordinate actions
\[
(X_d c)_1=a_5(c_1),\qquad
(X_d c)_i=\begin{cases}a_{m_i}(c_i),&c_1=\cdots=c_{i-1}=0,\\ c_i,&\text{otherwise},\end{cases}
\]
and
\[
(Y_d c)_i=b_{m_i}(c_i)\quad(1\le i\le d),
\tag{RB113.3}
\]
where `a_m=(0\,1\,2)` and `b_m` is the `alt_gens` generator. In
particular `X_d` fixes every tuple with `c_1∈{3,4}`. Also `X_d(0^d)=1^d`
(all coordinates `1`). For `b_m`:
\[
b_m(m-1)=0,\qquad b_m(m-2)=m-1
\quad(m\ge5),
\]
and, on small values,
\[
\begin{array}{c|ccc}
 &0&1&2\\ \hline
m\text{ odd}&1&2&3\\
m\text{ even}&2&1&3
\end{array}
\]
(`b_m(1)=1` for even `m`, and `b_m(c)=c+1\bmod m` for `c\ge2` when `m`
is even). For odd `m`, `b_m(c)=c+1\bmod m` for every `c`.

### The ten hit blocks

Let `r_0` be the 18-letter word (letters numbered `0..17`)
\[
\begin{array}{c|cccccccccccccccccc}
t&0&1&2&3&4&5&6&7&8&9&10&11&12&13&14&15&16&17\\
\hline
&X&X&X&Y&X&Y&X&Y^{-1}&Y^{-1}&X^{-1}&X^{-1}&X^{-1}&Y&Y&X^{-1}&Y^{-1}&X^{-1}&Y^{-1}.
\end{array}
\]
There are ten `X`-type letters, indexed as bits `0..9`. When `r_0` acts
on `Ω_d`, the `X` letters apply local `a` at block `0^d` and the `X^{-1}`
letters apply local `a^{-1}` at block `X_d(0^d)=1^d`. Thus the only points
whose local section can differ from the pure `Y`-word are the hit blocks
`H_t=P_t^{-1}(0^d)` for an `X` letter and `P_t^{-1}(1^d)` for an `X^{-1}`
letter, where `P_t` is the prefix permutation before that letter.

Use `Z=(0,...,0)`, `J=(1,...,1)`, and the five points
\[
\begin{aligned}
A_1&=(2,0,\ldots,0),& A_2&=(1,0,\ldots,0),\\
B_0&=(3,4,5,\ldots,d+2),&
B_1&=(4,5,6,\ldots,d+3).
\end{aligned}
\]
The ten hit blocks are as follows (all coordinates understood at depth
`d`):

| bit | letter | prefix `P_t` | hit block | target `H_t·P_t` |
|---:|---|---|---|---|
| 0 | `X` | `ε` | `Z` | `Z` |
| 1 | `X` | `X` | `A_1` | `Z` |
| 2 | `X` | `X^2` | `A_2` | `Z` |
| 3 | `X` | `X^3Y` | `B_1` | `Z` |
| 4 | `X` | `X^3YXY` | `B_0` | `Z` |
| 5 | `X^{-1}` | `P_9=X^3YXYXY^{-2}` | `Z` | `J` |
| 6 | `X^{-1}` | `P_9X^{-1}` | `A_1` | `J` |
| 7 | `X^{-1}` | `P_9X^{-2}` | `A_2` | `J` |
| 8 | `X^{-1}` | `P_9X^{-3}Y^2` | `B_0` | `J` |
| 9 | `X^{-1}` | `P_9X^{-3}Y^2X^{-1}Y^{-1}` | `B_1` | `J` |

All ten identities follow from (RB113.3); the key coordinate checks are:

- `X` fixes `B_0` and `B_1` since their first coordinate is `3` or `4`.
  `Y(B_1)=Z` since `b_{m_i}(m_i-1)=0`; `Y(B_0)=B_1` since
  `b_{m_i}(m_i-2)=m_i-1`. Hence bits 0-4 give `Z`, and also
  `B_1·(X^3Y)=Z`.
- `X(Z)=J`, `X(J)=(2,1,...,1)`, `X(2,1,...,1)=(0,1,...,1)`.
  Starting from `Z`, the successive tuple patterns under `P_9` are
  \[
  Z \xrightarrow{X} J\to(2,1,\ldots,1)\to(0,1,\ldots,1)
  \xrightarrow{Y}(0;1_{\rm even},2_{\rm odd})
  \xrightarrow{X}(2;1_{\rm even},2_{\rm odd})
  \xrightarrow{Y}(3;1_{\rm even},3_{\rm odd})
  \xrightarrow{Y^{-2}}J,
  \]
  where `(1_{\rm even},2_{\rm odd})` means value `1` on even coordinates
  and `2` on odd coordinates. The last step uses `b_{m_i}^{-2}(3)=1` for
  odd `m_i>=7` and `b_{m_i}^{-2}(1)=1` for even `m_i`. This proves bit 5.
- Starting from `A_1`, the same word `P_9` gives
  `A_1·P_9=(2,1,...,1)=J·X`; hence bit 6. Starting from `A_2` gives
  `A_2·P_9=(0,1,...,1)=J·X^2`; hence bit 7. The intermediate patterns are
  `(2;1even,2odd)`, `(3;1even,2odd)`, `(4;1even,3odd)`, etc., all read
  directly from (RB113.3).
- For bit 8: the first six letters of `r_0` are `P_6=X^3YXY`, and
  `B_0·P_6=Z`. Since `P_9=P_6 X Y^{-2}`, `B_0·P_9=JY^{-2}=:H`, where
  `H_1=4`; `X` fixes `H`, so `H X^{-3}=H`, and `H Y^2=J`.
- For bit 9: `P_{16}=P_4 Q` with `P_4=X^3Y` and
  `Q=XYXY^{-2}X^{-3}Y^2X^{-1}Y^{-1}`. Since `B_1·P_4=Z`, we need
  `Z·Q=J`. Using (RB113.3), the successive tuples are
  \[
  J,\ (2;1_{\rm even},2_{\rm odd}),\ (0;1_{\rm even},2_{\rm odd}),
  \ (4,1,\ldots,1),\ (3;1_{\rm even},0_{\rm odd}),
  \]
  then three `X^{-1}` fix the tuple (its first coordinate is `3`), then
  `Y` gives `(4,1,...,1)`, another `Y` gives
  `(0;1_{\rm even},2_{\rm odd})`, `X^{-1}` gives
  `(2;1_{\rm even},2_{\rm odd})`, and the final `Y^{-1}` gives `J`.

Thus the ten hit blocks coincide in five pairs: bits `(0,5),(1,6),(2,7)`
land on `Z,A_1,A_2`; bits `(3,9)` land on `B_1`; bits `(4,8)` land on
`B_0`. The resulting nonzero masks are
\[
33,\ 66,\ 132,\ 520,\ 272
\]
and all other blocks have mask `0` (no `X` hit).

### Local words vanish freely

For mask `0`, the local word is the sequence of `Y` letters:
`bbBBbbBB`, which reduces freely to `1`. The five nonzero masks give
\[
\begin{array}{c|c|c}
\text{mask}&\text{local word in }a,b& \text{free reduction}\\ \hline
33,66,132 & a\,bbBB\,A\,bbBB & 1\\
272 & bb\,a\,B\,B\,b\,b\,A\,B\,B & 1\\
520 & b\,a\,b\,B\,B\,b\,b\,B\,A\,B & 1
\end{array}
\]
(using `A=a^{-1}`, `B=b^{-1}`). Hence the local section at every block is
the identity in every `A_{m_j}`.

### Induction and consequences

For `j=1`, `W_1=A_5` and `X_1^3=1`, so `r_0=1`. Suppose `r_0=1` in
`W_{j-1}`. Then in `W_j` the block permutation is the identity and the
base section at each block `u∈Ω_{j-1}` is the local word determined by
`u`'s hit set. By the table every hit set is one of the six masks above,
so every local section is `1`; therefore `r_0=1` in `W_j`. Induction
proves RB113 for all `j`.

A reduced word of length 18 cannot be trivial in the free group, so
`r_0` is a genuine relation. Since `r_0` has length 18 and is a relator
in every `W_j`, RB113.2 follows. Any cyclic conjugate of `r_0` or of
`r_0^{-1}` is a consequence of `r_0=1`; the script verifies that the 18
length-18 collision relators of `W_3` form exactly this cyclic class
(compared with the cyclic class computed from `r_0`). Therefore all 18
are universal laws too. In particular no argument proving `g_j→∞` can
use `R_def(W_j)` alone: `R_def(W_j)<=18` for all `j`.

**Audit / computational certificate.** `routeB32_law18.py` checks:
`r_0` reduces to length 18 and equals `[X^3,YXYXY^{-2}]`; all six mask
words (including 0) are freely trivial; exact permutation identity of
`r_0` in `W_1,...,W_6`; all 18 relators are in the cyclic class of
`r_0` and evaluate to identity in `W_2,...,W_6`; the coordinate hit-block
identities for depths `d=1..60`; and the single-point section scan of
`r_0` at levels `j=2..60` with constant mask set
`{33,66,132,272,520}`. All checks pass.

---

## RB114 — First-failure levels, disjointness, and packing bound — PROVED

Let `w` be a reduced word of finite length. The projections
`W_{j+1}→W_j` send `X_{j+1},Y_{j+1}` to `X_j,Y_j`, so the set
`{j>=1:w=1\text{ in }W_j}` is an initial segment `{1,...,J(w)}` or all of
`N`. If `J(w)=j-1` and `w≠1` in `W_j`, then `w` is a nonidentity element
of `K_j=ker(W_j→W_{j-1})`, and for every `m<j` it is trivial in `W_m`, so
it is not in `K_m` (kernel elements must be nontrivial at level `m`); for
`m>j`, its projection to `W_j` is nontrivial, so it cannot lie in
`K_m` (which projects to `1` in `W_{m-1}`, and `W_{m-1}` projects onto
`W_j` for `m-1>=j`). Hence each reduced word is a kernel word at at most
one level.

Choosing for each nonidentity element of `⋃_{j>=2}K_j∩B_L` one shortest
reduced representative of length `<=L` gives distinct reduced words, each
assigned to a unique level. The number of nonempty reduced words of
length `<=L` is `2·3^L-2`, proving (RB114.1). The same applies to
`K_j^α⊆K_j`. This is a genuine global bound over all levels, but it is
still exponential in `L` and does not give a subexponential or `cR`
product bound.

### Exact single-point first-failure test

Assume by induction that `w=1` in `W_{j-1}`. In `W_j`, `w` has identity
block permutation; its base section at a block `u∈Ω_{j-1}` is the local
word obtained by keeping all `Y`-type letters and keeping an `X`-type
letter at position `t` iff `u` is its unique hit block `H_t` (computed
from the prefix permutation on `Ω_{j-1}` and target `0^d` for `X` or
`1^d` for `X^{-1}`). All blocks outside the hit blocks receive the pure
`Y`-word of exponent `e(w)=#Y-#Y^{-1}`. Therefore `w=1` in `W_j` iff:

1. all local words at the distinct hit blocks evaluate to identity in
   `A_{m_j}` with `m_j=j+4`, and
2. if not all of `Ω_{j-1}` is hit, the untouched mask `0` local word also
   evaluates to identity in `A_{m_j}`.

Because the number of hit blocks is at most `#X(w)`, this test uses only
single-point evaluations in `Ω_{j-1}` and never builds `W_j`. Its cost
per level is `O((#X(w))·|w|·j)` big-integer operations.

**Validation.** `routeB32_first_failure.py` returns
`first_failure(X^3)=2`, `first_failure(Y^5)=3`,
`first_failure(X^9)=3`, `first_failure(Y^35)=5`, and
`first_failure(r_0)=None` through level 15, matching the proved kernel
levels `g_2=3`, `g_3=5`, `Y_3^5`, and RB113. It also scans 4372 reduced
words of the form `[X^3,v]` and four families `[P,v]` (details in RB116).
All checks pass.

---

## RB115 — Support-size sharpening of RB112.4 — PROVED

At a prime-power level `j` (`m_j=j+4` odd prime power), RB108/RB110
provide `C_j:=2L_j/5` commuting single-block splits of length
`G_j:=2L_j+2`, supported on distinct fixed points of one
`Y_{j-1}`-orbit and with nontrivial local commutator values in
`K_j^α`. Every product of a subset of `k` of these splits lies in
`K_j^α`, has word length `<=kG_j`, and has support size exactly `k`.

In the wreath product `W_j=A_{m_j}^{Ω_{j-1}}⋊W_{j-1}`, conjugation by a
base element conjugates each coordinate value and leaves the support set
unchanged; conjugation by a block permutation permutes coordinates.
Therefore **support size is a conjugacy invariant** of kernel elements in
`W_j`. Hence elements of support sizes `k=1,2,...,k_max` give
`k_max` distinct `W_j`-conjugacy classes. These classes are all new
relative to `W_{j-1}`: kernel elements project to the identity class of
`W_{j-1}`, and a nonidentity kernel element cannot be conjugate in `W_j`
to the identity. Therefore
\[
f_{W_j}(R)\ge f_{W_{j-1}}(R)+
k_{\max},\qquad
k_{\max}=\min\!\left(C_j,\left\lfloor\frac{R}{G_j}\right\rfloor\right)
\]
whenever `R>=G_j`, which is (RB115.1).

Iterating over levels gives
\[
f_{W_D}(R)\ge 1+\sum_{\substack{j\le D\\m_j\text{ odd prime power}}}
\min\!\left(\frac{2L_j}{5},
\left\lfloor\frac{R}{2L_j+2}\right\rfloor\right).
\tag{RB115.2}
\]
This strictly sharpens the `+1` per level in RB112.4. Numerically (using
the RB31 prime-power table through `j=61`, which covers all active levels
for these `R`):

| `R` | active levels | RB112.4 template baseline (`+1` each) | sharpened new classes `>=` |
|---:|---:|---:|---:|
| 100 | 2 | 2 | 3 |
| 1,000 | 3 | 3 | 16 |
| 10,000 | 4 | 4 | 32 |
| 100,000 | 5 | 5 | 157 |

The sum is dominated by levels with `L_j≈sqrt R`, so it grows like
`Theta(sqrt R)` (at most polynomially); for fixed `R` it saturates once
`D` exceeds the largest active level. It therefore:
- does **not** prove `D_f(R)=o(R)` (which is a depth-stabilization
  statement, not a class lower bound);
- does **not** prove RB53.2 or positive-density diagonal shell growth,
  since `sqrt R` is negligible compared with the free diagonal class
  count `~λ^R/R`;
- does **not** construct a finite-state shell counterexample.

For context, the B29 lamplighter finite quotients have diagonal shell
increment `0` (ratio `1`) at the available diagonal radii `(n,R)=(5,10),
(6,12),(7,14)`, where the finite quotients are already saturated; for
`n>=8` the diagonal radii exceed the stored B29 cutoff. No counterexample
is present. Nilpotent groups have polynomial word/conjugacy growth, so
they cannot supply an exponential-growth shell counterexample either.

**Audit.** `routeB32_class_increment.py` recomputes (RB115.1)/(RB115.2)
from `output/routeB31_rb108_growth.json` and reads the B29 lamplighter
data; all arithmetic is exact integer work. The argument uses only the
one-orbit lower bound `C_j=2L_j/5` (no orbit-disjointness is assumed).

---

## RB116 — Short commutator searches for new kernel words — COMPUTATIONAL (negative)

Using the exact first-failure test of RB114, we searched:

1. **`w=[X^3,v]` for all 4372 reduced `v` of length `<=7`** (empty
   reductions excluded). Failure distribution through `j=30`:
   - `j=2`: 4320;
   - `j=3`: 28;
   - no finite failure `>=4`: 10 instances, reducing to 6 distinct
     survivor words after duplicates.
   All 6 survivors are consequences of RB113: four are length-18 cyclic
   conjugates of `r_0`/`r_0^{-1}`, and two are length-20 conjugates
   `X r_0 X^{-1}` / `X r_1 X^{-1}` of them.
2. **`w=[P,v]` for `P=Y^5,X^9,Y^35,X^27` and all 1456 reduced `v` of
   length `<=6`** (scanned through `j=12`; 12 empty reductions per family
   when `v` is a pure power of the same generator). Results:

| `P` | empty | failure distribution | survivors | all consequences of RB113? |
|---|---:|---|---:|---|
| `Y^5` | 12 | `{j=3: 1444}` | 0 | yes (vacuous) |
| `X^9` | 12 | `{j=3: 1442, law: 2}` | 2 | yes (`[X^9,u]`, `[X^9,u^{-1}]`) |
| `Y^35` | 12 | `{j=5: 1444}` | 0 | yes (vacuous) |
| `X^27` | 12 | `{j=4: 1442, law: 2}` | 2 | yes (`[X^27,u]`, `[X^27,u^{-1}]`) |

Here `[X^{9},u]` and `[X^{27},u]` are immediate consequences of
`[X^3,u]=1` (since `X^9=(X^3)^3` and `X^{27}=(X^3)^9`). Thus the
searched families yield only known laws and early kernel words (`j=2,3,
4,5`), no new short kernel words at `j>=6`, and no evidence for shorter
`g_j` at high levels. This is a finite negative search, not an asymptotic
statement.

---

## Status after B32

| Gate | B32 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer rate | RB113 universal law `R_def<=18`; RB114 exact first-failure test and global packing bound `∑(|K_j∩B_L|-1)<=2·3^L-2`; RB116 negative commutator search | Bound arbitrary `|K_j^α∩B_{2R}|` subexponentially or by `cR` product with `c<β/2`; RB100 counting obstruction remains |
| B-G2 / kernel fibers | RB113 shows relator-girth lower bounds on `g_j` impossible; RB114 fast exact level test for any word; no new short kernel words in searched families | Prove `g_j>=c^j` all large `j`, `D_δ(R)=O(log R)`, or `D_δ(R)=o(R)`; or construct structural obstruction/counterexample |
| B-G1 / diagonal shell | RB115 sharpened class increments `>=min(2L_j/5,⌊R/(2L_j+2)⌋)` (Theta(sqrt R) total); lamplighter diagonal shells saturated ratio 1 | Prove `D_f(R)=o(R)` / RB53.2 or construct finite-state exponential shell counterexample |
| B-G3 / centralizer control | No new uniform moving centralizer/addressing control; RB113 law is a new structural constraint on the tower | Uniform moving centralizer/addressing/residual-loss control |

**Audit conclusion.** All B32 computations are light, single-threaded
(`routeB32_law18.py` ~2 s, `routeB32_first_failure.py` ~6 s,
`routeB32_class_increment.py` <1 s). The universal law RB113 and the
disjointness/packing and class-increment lemmas RB114/RB115 are proved;
RB116 is an exact finite negative search. No result closes B-G1..B-G4,
T, or F8.

---

## Adversarial audit and limitations

1. **The law proof uses coordinate rules, not only finite scans.** The
   induction in RB113 relies on the coordinate formulas (RB113.3) and the
   ten hit-block identities. The script verifies the coordinate
   identities numerically for depths `d<=60`, and exact permutations only
   for `W_1..W_6`; the all-depth claim rests on the coordinate-rule proof,
   not on the scan. The coordinate conventions (mixed-radix order, `b_m`
   parity behavior, `X^{-1}` twist at `X_d(0)`) were cross-checked against
   exact `build_gens` permutations in `W_1..W_6`.
2. **`R_def(W_j)<=18` does not mean `g_j` is small or bounded.** `r_0`
   is a relation at every level and never becomes a kernel word; kernel
   girth `g_j` is determined by the shortest relator that disappears at
   level `j`, not by `R_def(W_j)`. RB113 only rules out proofs of lower
   `g_j` based on global relator girth.
3. **RB114.1 is an exponential packing bound, not subexponential.**
   `2·3^L-2` is far too large to give `o(R)` or a `cR` product bound; it
   merely shows that a given reduced word cannot be a kernel word at two
   different levels. RB100's counting obstruction is unaffected.
4. **RB115 counts classes conservatively by support size only.** We do
   not claim transitivity on supports of a fixed size or maximality of
   the local values; `C_j=2L_j/5` uses one orbit and avoids the
   unproved all-`j` disjointness of the two `Y`-orbits. The resulting
   bound is polynomial in `R` and does not affect the exponential-scale
   B-G1 estimates.
5. **RB116 is a finite negative search.** It covers only the stated
   commutator families up to the stated lengths and levels. It does not
   rule out short kernel words outside these families, or words of
   length beyond 20/40, and it is not evidence for a lower bound on
   `g_j`.
6. **Lamplighter/nilpotent diagnostics are not a counterexample search.**
   The saturated `Q_5..Q_7` diagonal shell ratios `1` are small-window
   diagnostics; missing data n>=8 and the known polynomial-growth
   obstruction for nilpotent groups mean no conclusion about RB53.2 is
   drawn.
7. **Reproducibility.**
   ```
   nice -n 10 python3 scripts/routeB32_law18.py
   nice -n 10 python3 scripts/routeB32_first_failure.py
   nice -n 10 python3 scripts/routeB32_class_increment.py
   nice -n 10 python3 scripts/routeB32_audit.py
   ```
   `output/routeB32_audit.json` has `all_checks_ok: true` (all 20 checks
   pass), including the law certificate, exact `W_1..W_6` identities,
   coordinate identities through depth 60, scan of `r_0` through level
   60, negative family distributions, and class-bound consistency with
   B31/B29.
