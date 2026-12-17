# Route A8 report: derived congruence depth delta(k), D'-NF, branch vs virtually free (2026-12-17)

Scope: attack Route A gate **A-O3 / D'-NF**, i.e. the derived
congruence depth
\[
\delta(k)=\min\{n\ge1:(G_n)^{(k)}\ne1\}
\]
for finite-state automaton groups, and the claimed quadratic bound
`delta(k) <= C k^2` along a subsequence. Labels: **PROVED**,
**PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL / OPEN**.
No shared docs were edited.

New files:
- `scripts/routeA8_derived_depth.py` -> `output/routeA8_derived_depth.json`
- this report.

CPU discipline: all computations in the script are light and
single-threaded (tiny GAP groups of order <= 12288 and degree <= 729;
recorded larger exact levels are loaded from earlier Route A3/A4 outputs
or recorded with provenance, not recomputed).

---

## 0. Summary of findings

1. **RA29 (PROVED):** the level kernel gives the exact local derived-length
   increment bound `ell_{n-1} <= ell_n <= ell_{n-1} + M_d`, with
   `M_2=1`, `M_3=2`, `M_4=3` (`M_d=ell(S_d)` when `S_d` is solvable).
   For binary towers `ell_n` rises by `0` or `1` per level; for ternary
   towers it can rise by `2`, so consecutive values of `delta(k)` may be
   equal (exact Hanoi3 example: `delta(2)=delta(3)=2`).
2. **RA30 (PROVED):** order growth gives necessary conditions on
   `delta(k)`:
   - general solvable level quotients: `log_2|G_n| >= ell_n`, hence
     `delta(k) >= min{n : log_2|G_n| >= k+1}`;
   - `p`-group level towers: RA21 gives
     `log_p|G_n| >= 2^k` whenever `(G_n)^{(k)} != 1`, hence
     `delta(k) >= min{n : log_p|G_n| >= 2^k}`.
   In particular a binary (2-group) tower satisfying D'-NF must have
   `log_2|G_n| >= 2^{c sqrt(n)}` along a subsequence (double-exponential
   order in `sqrt(n)`). Any binary tower with polynomial-in-`n` order
   bits fails D'-NF.
3. **RA31 (PROVED under regular-branch hypotheses):** for a regular
   branch group over finite-index normal `K <= St(1)` with `K^d <= psi(K)`,
   the level images satisfy
   \[
   (K_{n-1})^d \le K_n \le (G_{n-1})^d,\qquad
   [(G_{n-1})^d:K_n]\le [G:K]^d,
   \]
   and after taking derived series,
   `((K_{n-1})^{(t)})^d <= K_n^{(t)} <= ((G_{n-1})^{(t)})^d`.
   This gives exact bounded-defect recurrences and comparability of
   `ell(K_n)` and `ell(G_n)` up to an additive constant, but **does not
   by itself give a rate** (an abstract extension could have constant
   derived length). Basilica is only weakly regular branch over `B'`
   (not regular branch), so RA31 does not apply to it directly.
4. **RA32 (PROVED UNDER HYPOTHESES):** the clean sufficient analytic
   mechanism for linear `delta` is a commutator-depth recurrence:
   if `G' ⊇ St(m_0)` and `St(m)' ⊇ St(m+c)` for all `m >= m_0`, plus
   strict stabilization `St(r) > St(r+1)`, then
   `G^{(t)} ⊇ St(m_0+(t-1)c)` and hence
   `delta(t) <= m_0+(t-1)c+1 = O(t)` (stronger than D'-NF), so
   `ell_n >= c' n`. Finite-quotient computation confirms the `c=2`
   containment for Grigorchuk at level 4; it fails for Basilica and
   Bellaterra at the tested truncations (and is not a proof in `G`).
5. **Exact computations (COMPUTATIONAL):**
   - Grigorchuk: `ell_n = 1,2,3,3,4,4,5,5` (`n=1..8`),
     `delta = {1:2, 2:3, 3:5, 4:7}` (linear slope `1/2` pattern);
   - Basilica: `ell_n = 1,2,2,3,4,4,5,6` (`n=1..8`),
     `delta = {1:2, 2:4, 3:5, 4:7, 5:8}` (slope `2/3` pattern);
   - GS3: `ell_n = 1,2,3,4` (`n=1..4`), `delta={1:2,2:3,3:4}`;
   - Fabrykowski-Gupta: `ell_n = 1,2,3` (`n=1..3`);
   - Hanoi3: `ell_1=2`, `ell_2=4` (jump 2; `delta(1)=1`,
     `delta(2)=2`, `delta(3)=2`);
   - Bellaterra: `ell_n=1,2,2,2,3^5,4^6` through `n=15`,
     order bits `3n-5` for `n>=4`; observed `delta(1..3)=2,5,10`,
     `delta(4)>=16`. The small-k `k^2+1` pattern is a mirage: RA21 with
     linear bits forces `delta(k) >= (2^k+5)/3` asymptotically
     (e.g. `delta(8)>=87`, not `65`), so `ell_n=O(log n)` if the bit
     pattern persists and D'-NF fails for Bellaterra.
   - Tiny exact a2t/a3t tables (orders <= 12288): e.g.
     `a2t_0a03c6c6c6` has linear-type order growth and growing
     `|G_n''|=4^{n-1}` yet bounded `ell=2,3,3,3,3` through level 5
     (a solvable-like control), while `a2t_a15d2e5ada` has
     `ell=2,3,3,4,4` through level 5 (unresolved).
6. **Refined D'-NF:** exclude solvable groups (RA1: bounded `ell_n`,
   handled by Breuillard-de Cornulier), virtually free groups
   (Bellaterra; handled by RA4 free-product conjugacy growth), and
   finite groups; if some level quotient is non-solvable, D' is trivial.
   The gate is exactly about non-solvable, non-virtually-free,
   residually solvable towers. For `d<=4` every level quotient is
   solvable (RA3), so all binary/ternary/quaternary towers lie in this
   case.

---

## 1. General lemmas on delta(k) and level increments

### RA20 recap (PROVED)

For a faithful infinite tower with all `G_n` solvable, `delta(k)` is
nondecreasing, finite, tends to infinity iff `G` is non-solvable, and
\[
\ell_n = 1+\max\{k\ge0:\delta(k)\le n\},\qquad
G_n^{(k)}\ne1 \iff \ell_n>k \iff n\ge\delta(k).
\]
Moreover `delta(k)<=C k^2` for all large `k` implies
`ell_n>=c sqrt(n)` for all large `n` (`c=(2C)^{-1/2}`), and
`ell_{n_j}>=c' sqrt(n_j)` infinitely often is equivalent to
`delta(k_j)<=C k_j^2` along a subsequence `k_j -> infinity`.
If some level quotient `G_m` is non-solvable, then all deeper level
quotients are non-solvable and `ell_n=infinity` for `n>=m`, so D'
holds automatically and the open content is only the residually
solvable case.

### RA29 (level-kernel derived-length increment) — PROVED

Let `K_n = ker(G_n -> G_{n-1})`. Then
`K_n <= (S_d)^{d^{n-1}}`, so `ell(K_n) <= M_d` where
`M_d = ell(S_d)` for `d<=4` (`S_2=C_2`, `M_2=1`; `S_3` solvable,
`M_3=2`; `S_4` solvable, `M_4=3`; for `d>=5`, `S_d` is non-solvable
and this kernel bound is trivial/infinite). Hence for solvable tower
levels
\[
\ell_{n-1}\le \ell_n \le \ell_{n-1}+M_d.
\]
Proof. `G_{n-1}` is a quotient of `G_n`, giving the left inequality.
The extension inequality `ell(H)<=ell(N)+ell(H/N)` applied to
`1->K_n->G_n->G_{n-1}->1` gives the right inequality. QED.

Consequences (PROVED):
- `ell_n` is nondecreasing and increases by at most `M_d` per level.
- `delta(k)` is nondecreasing. For binary towers (`M_2=1`) it is
  strictly increasing whenever finite; for ternary towers (`M_3=2`)
  consecutive `delta(k)` may tie.
- Together with RA1, uniformly bounded `ell_n` is equivalent to
  solvability of `G`.

### RA30 (order-bit constraints on delta) — PROVED

Let `b_n = log_2 |G_n|`.
1. (General solvable level groups) Since each derived series factor
   `G_n^{(i)}/G_n^{(i+1)}` is nontrivial of order `>=2`, one has
   `|G_n| >= 2^{ell_n}`, i.e. `b_n >= ell_n`. Therefore
   \[
   (G_n)^{(k)}\ne1 \implies b_n\ge k+1
   \implies \delta(k)\ge \min\{n:b_n\ge k+1\}.
   \]
   If `b_n = O(log n)` (i.e. `|G_n|` polynomial in `n`), then
   `delta(k) >= exp(Omega(k))`, so D'-NF fails.
2. (`p`-group level towers) Suppose all `G_n` are `p`-groups and set
   `b_n = log_p |G_n|`. By RA21,
   `ell_n <= 1+floor(log_2 b_n)`. Since `(G_n)^{(k)}\ne1` means
   `ell_n >= k+1`, we get `k+1 <= 1+floor(log_2 b_n)`, hence
   `b_n >= 2^k`. Therefore
   \[
   \delta(k)\ge \min\{n:\log_p|G_n|\ge 2^k\}.
   \]
   In particular, for binary towers (all level quotients are 2-groups),
   D'-NF forces `log_2|G_n| >= 2^{c sqrt(n)}` along a subsequence
   (where `n ~ C k^2`): the level order must be double-exponential in
   `sqrt(n)`. Any binary tower with `log_2|G_n| = O(n^alpha)` for any
   fixed `alpha > 0` contradicts D'-NF.
3. The same `p`-group constraint applies to pure `3`-group towers
   (e.g. GS3, FG, `a3t_0dd18b985d`), but **not** to mixed `{2,3}`-group
   towers of degree 3. For those only the weaker general bound (1) is
   available in this ledger.

### Bellaterra forced lower bound (PROVED conditional on linear bits; COMPUTED through n=15)

For Bellaterra the observed order bits are `1,3,5,7,10,13,16,19,...,40`
for `n=1..15`, exactly `3n-5` for `n>=4`; levels are 2-groups. If this
pattern persists, RA30(2) forces
`delta(k) >= ceil((2^k+5)/3)` for `k` large enough (and `>=7` at `k=4`,
`>=13` at `k=5`, `>=23` at `k=6`, `>=45` at `k=7`, `>=87` at `k=8`).
Since `ell_n <= 1+floor(log_2(3n-5)) = O(log n)`, `delta(k)` is
exponential in `k`, and D'-NF fails for Bellaterra (which is virtually
free `C_2*C_2*C_2`, already outside D'-NF). Note the observed
`delta(1),delta(2),delta(3)=2,5,10` matches `k^2+1` only for `k<=3`;
RA21 shows this pattern cannot persist to `k=8`.

---

## 2. Branching mechanisms and their limits

### RA31 (branching section inclusions) — PROVED UNDER REGULAR-BRANCH HYPOTHESES

Let `G` act faithfully and self-similarly on `T_d`, with section map
`psi: St_G(1) -> G^d`. Suppose `K` is a normal finite-index subgroup
of `G` with `K <= St_G(1)` and `K^d <= psi(K)` (regular branch over
`K`). Let `K_n = pi_n(K) <= G_n`. Since `K <= St_G(1)`, the section map
identifies `K_n` with a subgroup of `(G_{n-1})^d`. Then for `n>=2`:
\[
(K_{n-1})^d \le K_n \le (G_{n-1})^d,\qquad
[(G_{n-1})^d:K_n]\le [G:K]^d.
\]
Consequently, for every `t>=0`,
\[
((K_{n-1})^{(t)})^d \le K_n^{(t)} \le ((G_{n-1})^{(t)})^d.
\]
Proof. The upper inclusion is `psi(K) <= G^d`. For the lower
inclusion, given any tuple of elements of `K` (modulo level `n-1`),
the branching inclusion `K^d <= psi(K)` gives an element of `K` with
those sections, hence its image in `K_n` realizes the tuple. The index
bound follows because `K_n >= (K_{n-1})^d` and
`[(G_{n-1})^d:(K_{n-1})^d] = [G_{n-1}:K_{n-1}]^d <= [G:K]^d` (as
`K` is normal, `G_{n-1}/K_{n-1}` is a quotient of `G/K`). Derived
series is monotone under subgroup inclusion. QED.

Consequences (PROVED under the hypotheses):
- `ell(K_{n-1}) <= ell(K_n) <= ell(G_{n-1})`.
- Since `G_n/K_n` is a quotient of `G/K`, if `D_K = ell(G/K) < infinity`,
  then `ell(K_n) <= ell(G_n) <= ell(K_n)+D_K`, and hence
  `|ell(G_n)-ell(G_{n-1})| <= D_K`.
- The quotient `C_n = K_n/(K_{n-1})^d` is a bounded-order quotient
  (order dividing a power of `[G:K]`), and
  `K_n^{(D_K)} <= (K_{n-1})^d`.
- **Obstruction / audit:** these inclusions bound the *increment* of
  derived length per level by a constant, but do not force it to occur
  often. An abstract bounded extension of `(K_{n-1})^d` by `C_n` could
  in principle have constant derived length; proving a rate requires
  a non-trivial commutator interaction (e.g. RA32).

Branching status from the extended atlas ledger (read-only):
- Grigorchuk: regular branch over `K=< (ab)^2>^G`, index 16;
- GS3: regular branch over `G'`;
- Fabrykowski-Gupta: regular branch over `[G,G]`;
- Hanoi3: regular branch (not just infinite; maps onto `D_infinity`);
- Basilica: **not** regular branch, only weakly regular branch over
  `B'` (torsion-free); RA31 does not directly apply;
- Bellaterra: virtually free, not branch.

### RA32 (commutator-depth recurrence implies linear delta) — PROVED UNDER HYPOTHESES

Let `G` be an infinite faithful tower. Assume:
- (H1) `G' >= St_G(m_0)` for some `m_0>=1`;
- (H2) `St_G(m)' >= St_G(m+c)` for some fixed `c>=1` and all
  `m >= m_0`;
- (SA) strict level stabilization `St_G(r) > St_G(r+1)` (equivalently
  `|G_{r+1}|>|G_r|`) for all large `r` (satisfied by the infinite
  named families with strictly growing level orders).
Then by induction `G^{(t)} >= St_G(m_0+(t-1)c)` for all `t>=1`:
for `t=1` this is (H1); if `G^{(t)} >= St_G(r)`, then
`G^{(t+1)} = [G^{(t)},G^{(t)}] >= [St_G(r),St_G(r)] >= St_G(r+c)`.
An element of `St_G(r)\St_G(r+1)` acts nontrivially on level `r+1`,
so `G_{r+1}^{(t)} != 1`. Hence
\[
\delta(t) \le m_0+(t-1)c+1 = O(t).
\]
By RA20 this yields `ell_n >= n/c - O(1)` for all large `n`, stronger
than D'-NF. QED.

Status of the hypotheses (COMPUTATIONAL, finite quotients only):
- Grigorchuk at level 4: `[St(1),St(1)]` has order 128 and contains
  `St(3)` (order 32), i.e. `c=2` holds in `G_4`, while `c=1` fails
  (`St(2)` order 512). This matches the observed `ell_n` slope `1/2`
  and `delta(k)=2k-1`. Not a proof in `G`.
- Basilica at level 4: `[St(1),St(1)]` (order 64) does not contain
  `St(2)` (order 512), and does not contain `St(3)` (order 64, equal
  size not containment). Truncation/weak-branch behavior; RA32 not
  verified.
- Bellaterra at level 5: `[St(1),St(1)]` (order 32) does not contain
  `St(2)` or `St(3)` (order 32); virtual freeness gives no bounded
  `c`.
- GS3 at level 3: `[St(1),St(1)]` order 27 vs `St(2)` order 81;
  containment fails at `c=1`; level-4 test not run (CPU limit).

Remark on commutator width: a uniformly bounded commutator width of
`K` (or of `G`) together with branching localization could conceivably
supply (H2)-type depth, but no bounded-width theorem is present in the
ledger for Grigorchuk/GS3/Basilica; this remains a heuristic input.

---

## 3. Exact computed derived lengths and delta tables

All entries are **COMPUTATIONAL** finite-level certificates (not proofs
over all `n` unless explicitly stated). Full data in
`output/routeA8_derived_depth.json`.

### Named families

| family | levels `n` | `ell_n` | order data | `delta(k)` |
|---|---|---|---|---|
| Grigorchuk | 1..8 | 1,2,3,3,4,4,5,5 | `log_2|G_n|`=1,3,7,12,22,42,82,162 | 1->2, 2->3, 3->5, 4->7 |
| Basilica | 1..8 | 1,2,2,3,4,4,5,6 | `log_2|G_n|`=1,3,6,12,23,45,88,174 | 1->2, 2->4, 3->5, 4->7, 5->8 |
| GS3 | 1..4 | 1,2,3,4 | `log_3|G_n|`=1,3,7,19 | 1->2, 2->3, 3->4 |
| Fabrykowski-Gupta | 1..3 | 1,2,3 | orders 3,81,59049; `log_3`=1,4,10 | 1->2, 2->3 |
| Hanoi3 | 1..2 | 2,4 | orders 6,648 | 1->1, 2->2, 3->2 |
| Bellaterra (VF) | 1..15 | 1,2,2,2,3,3,3,3,3,4,4,4,4,4,4 | `log_2`=1,3,5,7,10,...,40 (`3n-5`, `n>=4`) | 1->2, 2->5, 3->10, 4->>=16 |

Notes:
- Grigorchuk `ell_n` and Basilica `ell_n` fit simple patterns through
  `n=8`: `ell_n=floor((n+3)/2)` (n>=2) and
  `ell_n=1+floor((2n-1)/3)`, and `delta(k)=2k-1` (k>=2) and
  `delta(k)=floor(3k/2)+1` (k=1..5), respectively. These are
  **COMPUTATIONAL patterns only**, not proved formulas.
- Hanoi3 level 2 has derived series orders `648,324,108,27,1`
  (`ell=4`), jumping by 2 from level 1 (`S_3`, `ell=2`); this is why
  `delta(2)=delta(3)=2`. It is a `{2,3}`-group, not a `p`-group.
- The "GGS slope 1" quote in `agent_routes_ab_report.md` is a
  literature citation not independently verified here; the exact GS3
  data `ell_n=n` for `n=1..4` are consistent with linear growth, but
  no GGS-named entry is present in the atlas.
- Atlas derived2 survey (read-only): 1036 level rows across 446
  presentations have `derived2=|G_n''|>1`, mostly generalized
  Grigorchuk (910 rows), automata3t (36), automata2t (23), etc. This
  certifies `ell_n>=3` at those levels only; it does not measure
  unbounded derived length (see the a2t control below).

### Tiny a2t/a3t exact checks (COMPUTATIONAL; GAP, orders <= 12288)

| record | orders (levels 1..) | `ell_n` | derived series sizes (latest) | delta |
|---|---|---|---|---|
| `a2t_0a03c6c6c6` | 6,24,96,384,1536 | 2,3,3,3,3 | `[1536,768,256,1]` | 1->1, 2->2 |
| `a2t_a15d2e5ada` | 6,48,192,1536,12288 | 2,3,3,4,4 | `[12288,3072,1024,16,1]` | 1->1, 2->2, 3->4 |
| `a2t_f06881dafb` | 6,162 | 2,3 | `[162,27,3,1]` | 1->1, 2->2 |
| `a2t_099bd0649e` | 6,108 | 2,3 | `[108,27,3,1]` | 1->1, 2->2 |
| `a2t_3d40336329` | 6,324 | 2,3 | `[324,81,9,1]` | 1->1, 2->2 |
| `a3t_1b8f9a9b6a` | 6,48,768 | 2,3,3 | `[768,48,16,1]` | 1->1, 2->2 |
| `a3t_0dd18b985d` | 3,27,6561 | 1,2,3 | `[6561,243,3,1]` | 1->2, 2->3 |
| `a3t_b7bfdb3d78` | 6,1296 | 2,4 | `[1296,324,108,27,1]` | 1->1, 2->2, 3->2 |
| `a3t_9cab89e682` | 6,162 | 2,3 | `[162,81,9,1]` | 1->1, 2->2 |

Notes on the delta column: `a3t_0dd18b985d` has `ell=[1,2,3]`, so
`delta(1)=2` and `delta(2)=3` (`delta(3)` is not reached by level 3).
`a2t_a15d2e5ada` has `ell=[2,3,3,4,4]`, so `delta(1)=1`,
`delta(2)=2`, `delta(3)=4`. Each table entry is finite-level data
only; no claim is made about the infinite groups' solvability. Also
`a3t_0dd18b985d` is a pure 3-group (`log_3|G_n|=1,3,8`), and RA21
gives `ell_n <= 1+floor(log_2 b_n)=1,2,4`, consistent with
`ell=1,2,3`.

---

## 4. Refined D'-NF statement and exact open obligation

### Refined gate D'-NF

Let `G` be an infinite finitely generated finite-state automaton group
with faithful level tower `G_n=G/St_G(n)`. Assume `G` is
**non-solvable** and **not virtually free**. If some level quotient
`G_n` is non-solvable, D' holds trivially (all deeper `ell_m=infinity`);
otherwise all `G_n` are solvable and we require
\[
\text{(D'-NF)}\qquad
\exists c>0:\ \ell_n\ge c\sqrt n\ \text{for infinitely many }n,
\]
equivalently, by RA20,
\[
\exists C>0,\ \text{infinite }K\subset\mathbb N:\
\delta(k)\le Ck^2\ \text{for }k\in K.
\]
If the bound holds for all sufficiently large `k`, then
`ell_n>=c sqrt(n)` for all large `n`.

Exclusions and trivial cases:
1. **Solvable `G`**: RA1 gives bounded `ell_n`; D'-NF is not asserted
   (Route A handles solvable exponential-growth groups via
   Breuillard-de Cornulier + Gromov).
2. **Virtually free non-solvable `G`**: Bellaterra fails D'-NF
   (RA21.1/RA30); Route A handles virtually free exponential-growth
   groups via RA4 (free-product conjugacy growth).
3. **Finite `G`**: automatically excluded.
4. **Non-solvable level quotient**: D' is trivial at all deeper levels.
   For `d<=4` all `G_n` are solvable (RA3), so the gate is nontrivial
   exactly for `d<=4` towers and for residually solvable `d>=5` towers.

Further sharpenings (PROVED necessary conditions):
- For any non-solvable non-virtually-free tower satisfying D'-NF,
  `log_2|G_n| >= c sqrt(n)` along a subsequence (from `|G_n|>=2^{ell_n}`).
- If all `G_n` are `p`-groups (automatic for binary `d=2`), then
  `log_p|G_n| >= 2^{c sqrt(n)}` along a subsequence.
- Consequently any binary/`p`-group tower with
  `log_p|G_n| = O(n^alpha)` for any fixed `alpha` cannot satisfy D'-NF.
  This makes the order dichotomy explicit but does not prove D'-NF:
  Grigorchuk (`log_2|G_n|~2^n`), Basilica (`~2^n`) and GS3
  (`log_3|G_n|~3^n`) all pass the necessary order condition.

### Exact open obligations

**O3a (branch/regular-branch recurrence; GOAL).** Prove for each
non-solvable branch family (Grigorchuk, GS3, Fabrykowski-Gupta, Hanoi3,
and weak-branch Basilica) a derived-depth recurrence giving
`delta(k)=O(k^2)` or stronger. A sufficient target is RA32:
`G' >= St(m_0)` and `St(m)' >= St(m+c)` for a fixed `c` (with strict
stabilization), which gives the stronger linear `delta(k)=O(k)`. For
Basilica a weak-branch analogue using `B'` (with finite-level images)
must replace RA31/RA32, since `B'` has infinite index in `B`.

**O3b (non-branch / atlas tame towers; GOAL).** Classify the non-branch
towers in the `a2t`/`a3t` sweeps and other atlas records. In
particular settle the infinite-group status of linear-order examples
such as `a2t_a15d2e5ada` (`ell=2,3,3,4,4` through level 5) and
`a2t_0a03c6c6c6` (`ell=2,3,3,3,3`). If any of these is non-solvable,
non-virtually-free, and has slow derived growth, it either refutes
D'-NF or must be added to a proved exclusion list; current finite data
decide neither.

**O3c (slow-order exclusion; GOAL).** Prove that no non-solvable
non-virtually-free finite-state automaton group has level order bits
`log_2|G_n|=O(log n)` (i.e. polynomial level orders), or find a
counterexample. RA30 shows such a tower would automatically violate
D'-NF; no such exclusion is proved in the ledger.

**O3d (subsequence vs all-k / rate; GOAL).** Decide whether the
subsequence in D'-NF can be strengthened to all `k` and whether the
true rate is linear (`delta(k)=O(k)`, `ell_n>=c n`) as observed for the
computed branch examples; all-level quadratic remains sufficient for
Route A through RA20.

---

## 5. Adversarial audit

1. **Finite exact data do not prove asymptotic formulas.** Grigorchuk
   and Basilica patterns (`ell_n~n/2`, `~2n/3`) are computational
   through `n=8`; the Grigorchuk slope `1/2` is also quoted in the
   literature, but no proof is given here. They must not be used as
   proved premises.
2. **Small-level Bellaterra is misleading.** `delta=2,5,10` looks like
   `k^2+1` and could be read as evidence for D'-NF; RA21 with the
   linear 2-group order bits `3n-5` forces `delta(8)>=87`, so the
   quadratic pattern cannot persist. Finite data through `n=15` cannot
   distinguish the regimes without the theorem.
3. **Hanoi3 shows `delta` need not be strictly increasing.** `ell`
   jumps from 2 to 4 at level 2, giving `delta(2)=delta(3)=2`. RA29
   permits this for `d=3` (`M_3=2`).
4. **Derived2 growth does not imply unbounded derived length.**
   `a2t_0a03c6c6c6` has `|G_n''|=4^{n-1}` growing and near-linear order
   bits, yet `ell_n=3` for `n=2..5` (all derived series terminate at
   level 3). Solvability exclusion in D'-NF is essential.
5. **Mixed-prime degree-3 groups evade RA21.** Orders like
   `6*4^{n-1}` or `3*2^{...}` are not `p`-groups; only the weak
   `|G_n|>=2^{ell_n}` bound applies. Do not transfer the binary
   double-exponential order constraint to arbitrary degree-3 towers.
6. **RA31 alone has no rate.** The branching inclusions could a priori
   be compatible with constant derived length; the missing ingredient
   is a commutator interaction such as RA32 (H2), which is unproved
   for the named branch groups.
7. **Finite-quotient containment checks are not infinite-group
   proofs.** The Grigorchuk `c=2` containment holds in `G_4`; truncation
   can create coincidences. Basilica/Bellaterra failures at small `N`
   similarly do not disprove infinite containment (targets shrink with
   `N`), and are reported only as finite diagnostics.
8. **Virtually free exclusion is necessary.** Bellaterra is the explicit
   failing family; unqualified D' is false if its linear bit pattern
   persists (and the virtual-freeness/N.5 structure explains it).
9. **Atlas derived2 is not derived length.** 446 presentations have some
   level with `|G_n''|>1`; this only proves `ell_n>=3` at that level.
   It cannot separate solvable length-3 towers from unbounded derived
   length towers.
10. **Branching classification caveat.** Basilica is only weakly
    regular branch over `B'`, not regular branch; a proof for branch
    groups via RA31/RA32 does not automatically cover Basilica and
    needs a weak-branch finite-level variant.

---

## 6. Reproducibility pointers

- `scripts/routeA8_derived_depth.py` ->
  `output/routeA8_derived_depth.json`: recorded exact tables with
  provenance, `delta(k)` tables, RA21/RA30 checks, tiny GAP recheck of
  the a2t/a3t table (orders <= 12288), Bellaterra forced lower-bound
  table, finite-quotient containment diagnostics, read-only atlas
  derived2 survey.
- Existing exact data reused read-only:
  `output/routeA3_finite_group_audit.json` (Bellaterra),
  `output/routeA4_pgroup_checks.json` (Grigorchuk/GS3 small levels),
  `results/atlas/atlas.sqlite` and
  `results/atlas/information/data/atlas_extended.sqlite`
  (`structural_ledger`).
- Larger exact levels (Grigorchuk `n=6..8`, Basilica `n=5..8`) were
  computed once by GAP `SelfSimilarLevelQuotient` before the CPU-light
  constraint and are recorded with provenance in the JSON; they are
  not recomputed by the script.
