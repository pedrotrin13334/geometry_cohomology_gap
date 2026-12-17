# Route A5 report: ball-local Step-1 type supply and branch-group Cover replacement (2026-12-17)

Scope: advance Route A after Route A3 on the two open obligations
**O1** (ball-local lower bound on cycle types) and **O2** (ball-local
replacement for Cover in regular branch groups with branch-kernel
growth **(BK)**), and audit the mechanisms proposed in RA14/RA15:
disjoint localized sections, depth markers, multiset multiplication,
and branch/support structure.

Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs were edited.

New files:
- `scripts/routeA5_common.py`
- `scripts/routeA5_group_audit.py` -> `output/routeA5_group_audit.json`
- `scripts/routeA5_ball_audit.py` -> `output/routeA5_ball_audit.json`
- `scripts/routeA5_lemma_checks.py` -> `output/routeA5_lemma_checks.json`
- this report.

---

## 0. Summary of findings

1. **RA23 (PROVED):** RA14's raw pure-root-layer-swap hypothesis can be
   replaced by a strictly weaker **level-localized** condition: at
   incomparable vertices of distinct depths, level-`n` localized
   elements that are merely **fixed-point-free on their subtrees**
   encode all subsets by the **number of moved leaves**
   `sum d^{n-j_i}` (base-`d` digits). No pure root swap, no uniform
   cycle length, no actual support in `G` (only modulo level `n`), and
   no commuting in `G` are needed.
2. **RA24 + arithmetic audit (PROVED / PROVED UNDER HYPOTHESES):**
   level-`n` localized multiset multiplication is valid, but the
   threshold claimed in Route A3 (RA15) that `t=R^alpha` or
   `t=cR/log R` gives `tau >= exp(cR)` is **FALSE**: with `k=R`
   vertices, `t` must be `Omega(R)` (positive density, constant
   depending on the target rate). If `t=o(R)`, `log C(t+R-1,R)=o(R)`.
   This weakens the needed Step-1 input compared with the A3 text and
   makes the type-supply bottleneck harder.
3. **RA25 (PROVED):** for a `C`-bounded-activity automaton, a word of
   length `R` at level `k` has **total canonical section-word length**
   `<= C R` across all `d^k` vertices. Activity constants: Grigorchuk
   `C=2`, Basilica `C=1`, GS3 `C=3`, Bellaterra `C=infinity`
   (`supp_k=2^k`). Audit caveat: bounded activity bounds nontrivial
   *sections*, not moved leaves (Basilica's generator `b` moves all
   `2^{n-1}` leaves of one subtree at every level with activity 1).
4. **RA26 (PROVED):** all four families have prime alphabet `d=2` or
   `3`, and every local action lies in `Aut(T_r)`, a `p`-group.
   In a `p`-group on `p^r` points every cycle length is
   `1,p,...,p^r`, so any family of cycle types with pairwise disjoint
   non-1 spectra has size `<= r`. This caps the RA15 disjoint-spectrum
   mechanism at `t<=r` on a depth-`r` subtree; exact quotient data
   attain the cap (Bellaterra levels 2..6: `2,3,4,5,6`;
   Basilica level 4: `4`; Grigorchuk level 3: `3`), while **localized**
   depth-1 type families are much smaller (`t<=3`).
5. **RA27 (PROVED UNDER HYPOTHESES + COMPUTATIONAL):** if the local
   root projection of fixed-subtree elements is trivial `(LS)`, no
   pure root-layer swap exists at that vertex; at depth `n-1` no
   nontrivial localized element exists, and localized types factor
   through first-level sections. Exact small-level checks: Grigorchuk
   level 4 has **zero** nontrivial local root projections at all
   vertices (pure swaps exist only at target levels 2 and 3 with
   length 1, and disappear at level 4); Bellaterra has none for
   `n>=3`; GS3 none at `n=2,3`; Basilica retains depth-1 root actions
   at `n=4` (so `(LS)` fails at depth 1) but has no pure swaps at
   `n=4` and none at depth `>=2`.
6. **RA28 (PROVED UNDER HYPOTHESES):** in a regular branch group over
   finitely generated `K <= St_G(1)` with branching embedding constant
   `A`, a `K`-word of length `s` can be localized at depth `m` in word
   length `<= L_X A^m s`. Thus naive branching localization is
   affordable at depth `m` only if `A^m` fits the radius; if `A>1`,
   `m=O(log_A R)`. Separately, local Cover of a remaining-depth-`r`
   quotient by ball sections requires `R >= c' d^r` under `(BK)`.
   Therefore linear-radius cover of deep levels (or of deep local
   quotients) is impossible; a ball-local replacement must supply
   types from a shallow window or via `A=1`-type uniform placement.
7. **Computational result for O1:** GS3 level 6 ball types grow
   `3,4,4,7,7,11,11,19` for `R=1..8` and reach 90 at `R=14` (atlas),
   so ball-local type richness really occurs despite Cover failure.
   But the tested mechanisms do not prove it: localized
   fixed-point-free elements at depth `>=2` are absent from balls of
   radius 12-13 in the deeper-level runs, and localized spectrum
   families stay small (`t=1..3`). O1 and O2 remain **GOAL/OPEN**.

---

## 1. Setup

Let `G <= Aut(T_d)` be a finite-state automaton group (self-similar,
faithful), `L_n=A^n`, `d` prime in the audited families (`d=2`:
Grigorchuk, Basilica, Bellaterra; `d=3`: GS3). For a vertex
`v in L_j`, let `T_v` be its subtree and `L_n(v)={vw : w in A^{n-j}}`.

**Definitions (level local).**
- `g in G` is **level-`n` localized at `v`** if `g` fixes every leaf
  of `L_n \ L_n(v)`. It is **fixed-point-free (fpf) localized at `v`**
  if in addition `g(x)!=x` for every `x in L_n(v)` (equivalently the
  moved set of `g` on `L_n` is exactly `L_n(v)`).
- A **pure root-layer swap/cycle at `v`** is a level-`n` localized
  element whose action on `L_n(v)` is `v w u -> v rho(w) u` for a
  fixed nontrivial permutation `rho` of `A` and every `w,u`.
- For a vertex `v in L_j`, let
  `H_v^{(n)} = {g in G : g fixes L_n outside L_n(v)}` and let
  `rho_v : H_v^{(n)} -> Sym(A)` be the local root action on the
  children of `v` (well-defined on level `n`).
- A word of length `R` in the symmetric state alphabet gives the ball
  `B_R`; `tau_n(R)=|{lambda_n(g): g in B_R}|`, where `lambda_n` is the
  cycle type on `L_n`.

---

## 2. Lemma RA23 (level-localized moved-point depth encoding) — PROVED

**Statement.** Let `n>=1`, let `v_1,...,v_k in L_{j_1},...,L_{j_k}` be
pairwise incomparable vertices with pairwise distinct depths
`1<=j_1<...<j_k<=n-1`. Suppose for each `i` there is a word `w_i` of
length `L_i` whose action on `L_n` is fpf localized at `v_i`. Then for
every subset `I subset {1,...,k}` with `sum_{i in I} L_i <= R`, the
product `prod_{i in I} w_i` lies in `B_R` and has exactly
\[
M(I)=\sum_{i\in I} d^{\,n-j_i}
\]
moved leaves on `L_n`. Since the `d^{n-j_i}` are distinct powers of
`d`, the map `I -> M(I)` is injective (base-`d` expansion with digits
`0/1`). Therefore the subset products give `>= #{I: sum_{i in I} L_i <= R}`
distinct cycle types on `L_n`. In particular, if `sum_{i=1}^k L_i <= R`,
then `tau_n(R) >= 2^k`.

**Proof.** Distinct depths imply distinct exponents, and pairwise
incomparable vertices have disjoint leaf sets `L_n(v_i)`. On `L_n` the
permutations induced by the factors have disjoint supports, hence
commute as permutations of `L_n`; the product has support exactly the
union of the supports of the selected factors, and each selected
factor is fixed-point-free on its whole subtree. Thus the moved set is
the disjoint union and the moved count is the displayed sum. Cycle
type determines the number of fixed/moved points, so distinct moved
counts give distinct cycle types. No statement about commutation in
`G`, about the action below level `n`, or about the local cycle shape
is needed. QED.

**Comparison with RA14.** RA14 assumed elements actually supported in
`T_{v_i}` in `G` and acting as pure root-layer swaps, giving
`N_2(I)=sum d^{n-j_i-1}` 2-cycles. RA23 weakens the hypothesis to
level-`n` localization plus fpf (any cycle lengths allowed), and uses
moved points instead of 2-cycles; pure root swaps are a special case.
If `L_j <= A j+B`, the same budget calculation as RA14 gives
`k=Theta(sqrt(R/A))` and `exp(Theta(sqrt R))` types when `A>0`, and
`exp(cR)` only when `A=0` (constant cost per depth). If only subsets
of bounded cost are used, the count is
`|{I: sum_{i in I} L_i <= R}|`.

**Computational witnesses.** Exact finite-level quotients
(`routeA5_lemma_checks.json`):
- Grigorchuk `n=4`: depth-1 vertex `1` (local type `[4,4]`, length 8)
  and depth-2 vertex `00` (type `[2,2]`, length 16). The four subset
  products have moved counts `0,4,8,12` and 4 distinct cycle types
  (cost bound 24).
- Basilica `n=4`: depth-1 vertex `1` (`[2,2,4]`, length 1) and depth-2
  vertex `00` (`[2,2]`, length 10); moved counts `0,4,8,12`, 4
  distinct cycle types (cost bound 11).
- Base-`d` subset sums verified injective for `(d,k)=(2,8),(3,5)`.

---

## 3. Lemma RA24 (level-localized multiset multiplication) and
## correction of the RA15 threshold — PROVED / PROVED UNDER HYPOTHESES

**Statement (multiset bound).** Let `m<n`, let `v_1,...,v_k` be
distinct vertices of `L_m`, and let `T={tau_1,...,tau_t}` be cycle
types of permutations of `d^{n-m}` points (local types on a depth-`r`
subtree, `r=n-m`). Assume:

(ML1) For every multiset `{i_1,...,i_k}` of size `k` from `{1..t}`
there is a word `w in B_R` whose level-`n` action fixes all leaves
outside `cup_v L_n(v)` and has local type `tau_{i_s}` on `T_{v_s}`
(for one ordering of the multiset); equivalently, under independent
localized realization with costs `L_tau`, that
`sum_{s=1}^k L_{tau_{i_s}} <= R`.

(ML2) The map from multisets of size `k` from `T` to union partitions
is injective (RA13.2; in particular this holds if the non-1 spectra of
the `tau_i` are pairwise disjoint).

Then
\[
\tau_n(R)\;\ge\;\binom{t+k-1}{k}.
\]

**Proof.** Disjoint leaf supports make the global cycle type the
multiset union of the local types plus fixed points outside. By (ML2)
distinct multisets give distinct global cycle types; the number of
multisets of size `k` from `t` types is `C(t+k-1,k)`. QED.

**Correction to the RA15 quantitative threshold (PROVED).** Route A3
states (RA15) that with `k=R`, `t=R^alpha` or `t=cR/log R` suffices
for `exp(epsilon R)`. This is false. The exact product formula is
\[
\binom{t+R-1}{R}=\binom{t+R-1}{t-1}
=\prod_{i=1}^{t-1}\frac{R+i}{i}
\]
and, using Stirling,
\[
\log\binom{t+R-1}{R}\;\asymp\;
\begin{cases}
(t-1)\log(Re/(t-1)), & 2\le t\le R,\\
R\log(et/R), & t\ge R
\end{cases}
\]
(up to `O(log R)` terms). Consequences for `k=R`:
- `t=cR` (positive density, `c` constant): exponential, rate
  `~ R H(c/(1+c))>0`; to force `exp(epsilon R)` one needs
  `t/R >= alpha(epsilon)>0` solving `H(alpha/(1+alpha))>=epsilon`.
  For small `alpha`, rate `~ alpha log(1/alpha)`.
- `t=R/log R`: `log C ~ (R/log R) log log R = o(R)` — **not**
  exponential.
- `t=R^alpha` (`0<alpha<1`): `log C=O(R^alpha log R)=o(R)` — **not**
  exponential.
- `t=O(log R)`: `log C=O((log R)^2)` — subexponential (correct in A3).
- bounded `t`: `C(t+R-1,R)=O(R^{t-1})` — polynomial (correct in A3).

The `lgamma` table in `routeA5_lemma_checks.json` shows rates for
`R=10^3,10^6,10^9`: `t=2` decays like `log R/R`; `t=sqrt(R)` decays;
`t=R/log R` decays slowly to 0; `t=0.01R,0.05R,0.1R` converge to
positive constants `0.0561,0.2010,0.3351`. Thus the correct Step-1
target for exponential ball types via multisets with `k=Theta(R)` is
a **positive-density local type supply `t=Omega(R)`**, not
sublinear. If `k=o(R)`, the exact criterion is
`log C(t+k-1,k) >= cR`; e.g. `k=sqrt(R)` requires
`t >= k exp(c sqrt R)`-type super-exponential local supply, which is
not realistic from a fixed ball. This correction makes O1 harder than
stated in Route A3.

**Audit of multiset injection in exact localized data.** Excluding
identity local type (`routeA5_group_audit.json`):
- Grigorchuk `n=3`, depth 1: `t=3` types `[2,2],[1,1,2],[4]`,
  `k=2`: all 6 pair unions distinct (injective).
- Grigorchuk `n=4`, depth 1: `t=4` types
  `[1,1,2,2,2] (len 3)`, `[4,4] (8)`, `[1,1,1,1,2,2] (16)`,
  `[2,2,2,2] (16)`. `k=2` gives only 9 distinct unions for 10
  multisets: collision
  `2*[1,1,2,2,2]` vs `[1,1,1,1,2,2]+[2,2,2,2]`, both union `1^4 2^6`.
- Basilica `n=4`, depth 1: `t=4`; `k=2` gives 9/10: collision
  `2*[2,2,4]` vs `[2,2,2,2]+[4,4]`, both union `2^4 4^2`.
- Bellaterra `n=5`, depth 1: `t=3` types `[2^8],[4^4],[8,8]`
  (spectra pairwise disjoint), all 6 pair unions distinct, realized by
  products of two length-10 words (cost 20); exact witness verified.
Thus overlapping spectra do produce real collisions, and spectrum
separation is sharp on these small localized sets.

---

## 4. Lemma RA25 (bounded-activity section-mass lemma) — PROVED

**Statement.** Assume the automaton has bounded activity `C`: for
every state `s in S union S^{-1}` and every level `k`,
`supp_k(s)={v in L_k : s|_v != 1}` has size `<=C`. Let `w=l_1...l_R`
be a word of length `R`. At any level `k`, write the canonical section
word at `v` using the product decomposition of `w`; let `|w|_v` be
the number of nonidentity single-state factors. Then
\[
\sum_{v\in L_k} |w|_v \;\le\; C R,
\]
and hence at most `C R` vertices of `L_k` have nontrivial section as an
element of `G`.

**Proof.** For a product `w=l_1...l_R`, the section at `v` is a
subproduct of the single-letter sections `l_j|_{u_j(v)}`, where for
each fixed `j`, `v -> u_j(v)` is a bijection of `L_k` (because the
partial products of the remaining letters are tree automorphisms).
Summing over `v`, letter `j` contributes exactly
`|supp_k(l_j)| <= C` nonidentity factors. Summing over `j` gives
`<= C R`. QED.

**Activity constants (`routeA5_lemma_checks.json`).**
| family | `supp_k` profile (k=1..5) | uniform C |
|---|---|---|
| Grigorchuk | max over states `2,2,2,2,2` | `C=2` |
| Basilica | every state `1,1,1,1,1` | `C=1` |
| GS3 | max over states `3,3,3,3,3` | `C=3` |
| Bellaterra | `2,4,8,16,32` growing | `C=infinity` |

Random-word checks (6 words per family, levels 1..4) verified
`sum_v |w|_v = sum_{letters} supp_k(letter)` exactly, hence `<=CR` for
the three bounded-activity families. For Bellaterra the observed
`C=32` at level 5 is not uniform; the profile grows as `2^k`, matching
RA16b.

**Audit caveat (important).** RA16c bounds nontrivial sections at
level `k`, **not moved leaves at level `n`**. Basilica generator
`b=(1,a)` has activity `C=1` (`supp_k(b)=1` for every `k`) yet on
`L_n` it is localized at depth-1 vertex `1` and moves all `2^{n-1}`
leaves of its subtree (root swap of the local section `a`). Therefore
any "support mass" obstruction to moved-point depth markers must not
use RA16c; only statement RA25 (sum of section word lengths) is valid.

**Use for RA24.** If a single word `w in St_G(m)` of length `R`
realizes local sections at level `m` (so its global cycle type is the
multiset union of all `m`-level section types), RA25 caps the number
of active `m`-level vertices by `CR` and the sum of their local
section word lengths by `CR`. In particular, if each nontrivial local
type requires section word length `>=s`, at most `CR/s` such vertices
can carry types. Combined with RA24: to force `tau >= exp(cR)` from
`k` active vertices and `t(s)` local types of length `<=s`, one needs
the exact multiset condition plus mass budget; e.g. with `k=Theta(R/s)`
and `t` of order `k`, `s` must stay bounded and `t` order `R`, which
is a strong unproved local type supply statement (GOAL).

---

## 5. Lemma RA26 (p-group spectrum cap) — PROVED

**Statement.** Let `p` be prime and `H` any `p`-group acting on a set
of size `p^r`. Every element of `H` has order a power of `p`, so all
its cycles have lengths in `{1,p,p^2,...,p^r}`. Hence a family of
cycle types of `H` with pairwise disjoint non-1 length spectra has
cardinality at most `r`. In particular, for any subgroup of
`Aut(T_r)` with `d=p` prime (for `d=2`, `Aut(T_r)` is a 2-group for
all `r`), the RA15 disjoint-spectrum hypothesis can supply at most
`r` types on a depth-`r` subtree.

**Proof.** There are exactly `r` possible nontrivial cycle lengths;
each type in a disjoint-spectrum family must use at least one
distinct length. QED.

**Exact full-quotient audit vs. local supply.**
Full quotient `G_n` max disjoint non-1 spectrum family size / cap `r=n`
(from `routeA5_group_audit.json`):
| family | n=2 | n=3 | n=4 | n=5 | n=6 |
|---|---|---|---|---|---|
| Grigorchuk | 2/2 | 3/3 | 3/4 | - | - |
| Basilica | 2/2 | 3/3 | 4/4 | - | - |
| Bellaterra | 2/2 | 3/3 | 4/4 | 5/5 | 6/6 |
| GS3 | 1/2 | 2/3 | - | - | - |

Bellaterra attains the cap at every computed level via pure-cycle
types `[64],[32,32],[16^4],[8^8],[4^16],[2^32]` at `n=6`. By contrast,
**localized** depth-1 nontrivial type sets in the same quotients have
much smaller max disjoint-spectrum families:
- Grigorchuk n4: `t=4` types, max disjoint size 2 (types `[4,4]` and
  a `2`-only type);
- Basilica n4: `t=4`, max disjoint size 2;
- Bellaterra n5: `t=3` (`[2^8],[4^4],[8,8]`), max size 3, and at n6
  still `t=3` (`[2^16],[4^8],[8^4]`);
- GS3 n3: `t=1` (`[3,3,3]`), max size 1.
So global quotient spectra attaining the `r`-cap do **not** give
localized type supply; localization is the bottleneck.

---

## 6. Lemma RA27 (local root-action obstruction) — PROVED UNDER HYPOTHESES / COMPUTATIONAL

**Hypothesis (LS).** At level `n` and vertex `v in L_j`, the local
root projection satisfies `rho_v(H_v^{(n)}) = {id}` (every element of
`G` acting trivially on `L_n` outside `T_v` also fixes the children of
`v` as a set with trivial permutation).

**Consequences (PROVED).**
1. No level-`n` pure root-layer swap/cycle exists at `v`.
2. If `j=n-1`, `T_v` has `d` leaves, which are the children of `v`;
   `rho_v=id` makes every element of `H_v^{(n)}` fix all of `T_v`
   pointwise. Hence there is **no nontrivial level-`n` localized
   element at depth `n-1`**.
3. If `j<=n-2`, an element `g in H_v^{(n)}` with `rho_v=id` acts on
   `L_n(v)` blockwise over the `d` children of `v`, with cycle type
   the disjoint union of the `d` section cycle types on remaining
   depth `n-j-1` (RA13.1). In particular, a fpf localized element at
   `v` exists only if all `d` sections are fpf on the remaining
   subtree.

**Proof.** Immediate from the definition of `rho_v`; (3) is the
blockwise wreath formula RA13.1. QED.

**Computational audit (`routeA5_group_audit.json`).** Exact checks of
`rho_v` and pure root-layer `p`-cycles:
- **Pure root-layer witnesses** (witness vertices / total vertices at
  that depth; minimum word length):
  - Grigorchuk: n2 depth1 `2/2` (L=1); n3 depth1 `2/2` (1), depth2
    `4/4` (1); n4 depth1..3 `0/2, 0/4, 0/8`.
  - Basilica: n2 d1 `2/2` (1); n3 d1 `2/2` (1), d2 `0/4`; n4 all
    depths `0`.
  - Bellaterra: n2 d1 `2/2` (1); n3..n6 all depths `0`.
  - GS3: n2 d1 `0/3`; n3 d1,d2 `0/3,0/9`.
- **Local root action `(LS)`**:
  - Grigorchuk n4: no vertex (depth 1..3) has a nontrivial local root
    permutation; `(LS)` holds at all vertices.
  - Bellaterra n3..n6: `(LS)` holds at all vertices (zero nontrivial
    local root projections).
  - GS3 n2,n3: `(LS)` holds at all vertices.
  - Basilica n4: `(LS)` holds at depth 2..3 but **fails at depth 1**
    (vertices 0,1 have local root swap, min lengths 3 and 1). Even
    there, no pure root-layer swap exists on level 4 because the
    deeper sections of the local swap elements are nontrivial.
Thus the exact pure-root-layer witnesses at Grigorchuk n3, Basilica
n3 and Bellaterra n2 are **target-truncation artifacts**: they are
not stable when the target level is increased by 1. Raw RA14
hypothesis cannot be inferred from small-level searches.

---

## 7. Lemma RA28 (regular-branch localization and local-Cover trade-off) — PROVED UNDER HYPOTHESES

**Branching embedding hypothesis (BR).** Let `K <= G` be a finitely
generated subgroup contained in `St_G(1)`, with finite generating set
`X`, and let `psi:G -> G^d` be the section map on `St_G(1)`. Assume
`K^d <= psi(K)` (so for each `x in X` and coordinate `i in {1..d}`
there is `g_{x,i} in K` with
`psi(g_{x,i})=(1,...,x,...,1)`). Define the embedding constant
`A=max_{x,i}|g_{x,i}|_X`, and let `L_X` be the maximum `G`-word
length of an element of `X`.

**(1) Localization cost (PROVED).** For every `m>=1`, every
`h in K` with `X`-word length `s`, and every vertex `v in L_m`, there
is an element `h_v in K` supported in `T_v` (as a tree automorphism)
with section `h` at `v` and `X`-word length `<= A^m s`; its `G`-word
length is `<= L_X A^m s`.
Proof by induction on `m` using the embedding elements `g_{x,i}`:
apply the coordinate embedding iteratively along the path to `v`
(disjoint-support products add lengths). QED.

Consequently, for `k` vertices at depth `m` and local `K`-elements
`h_v` of total `X`-length `S=sum_v |h_v|_X`, all copies can be
realized simultaneously by a product of length `<= L_X A^m S`. This is
an exact sufficient realization hypothesis for RA24 (with local type
set from `K`). If `A=1`, the depth cost is uniform and constant-depth
addressing (RA14/RA23 with constant cost per depth) becomes possible.
If `A>1`, depth `m` copies fit radius `R` only when
`m <= log_A(R/(L_X S))`; for linear radius `R=Cn` this reaches only
`m=O(log n)` levels.

**(2) Local-Cover obstruction (PROVED).** Suppose at vertex `v` (any
depth) every element of a local quotient `H=pi_r(K)` appears as the
level-`n` section `w|_v` of some `w in B_R(G)`. By RA9, each such
`w|_v` is represented by a word of length `<=R` in `G`; hence the set
of sections at `v` has size `<=|B_R(G)|<=(2r_state+1)^R`. If it covers
`H`, then `|H| <= (2r_state+1)^R`, so
`R >= log|H| / log(2r_state+1)`. Under the branch-kernel growth
hypothesis **(BK)** of RA18 (`log|G_{r+m0}|-log|G_r| >= c d^r` for
large `r`, satisfied by regular branch groups with nontrivial finite
branching quotient, e.g. Grigorchuk/GS3/Basilica-type regular branch)
and assuming `K` is finite-index in `G` so that `|H|=|pi_r(K)|` is
comparable to `|G_r|` (standard regular-branch definition; audit
clarification), one gets `log|H| >= c' d^r`, hence
\[
R \;\ge\; c''\, d^{\,r}.
\]
Thus linear radius `R=Cn` (or `R=2m`) can locally Cover only a
shallow remaining-depth window `r=O(log_d R)`; it cannot Cover local
quotients of depth `r=Theta(n)`. In particular, sections of a
linear-radius ball cannot replace quotient Cover at deep levels.

**(3) Consequence for O2 (PROVED UNDER HYPOTHESES / GOAL).**
Combining (1)-(2) with RA24/RA25: a ball-local replacement for Cover
must either
(a) use a shallow window `r=O(log_d R)` and prove positive-density
local type supply `t=Omega(R)` directly at that window (still the
Step-1 problem at a smaller effective level, not solved by quotient
Cover), or
(b) achieve uniform localization with `A=1` (constant addressing) so
that depth markers or vertex multisets can fill linear-in-`R` depth
levels, or
(c) avoid localized single-subtree support altogether and use
return-product recursion (RA13) with new hypotheses not covered by
RA14/RA15.
Whether any non-solvable non-virtually-free branch family has `A=1`
is open; the tested localization length data (Section 8) show growth
with depth/target, not constant cost.

---

## 8. Computational audit on branch families (COMPUTATIONAL)

### 8.1 Exact finite-level quotients and GS3 validation

Orders/type counts from `routeA5_group_audit.json`:
- Grigorchuk: n2 order8 types4; n3 order128 types10; n4 order4096
  types28.
- Basilica: n2 8/4; n3 64/7; n4 4096/21.
- Bellaterra: n2 8/4; n3 32/6; n4 128/9; n5 1024/16; n6 8192/24
  (order bits `3n-5` for n>=4 as in RA21.1).
- GS3: n2 27/3; n3 2187/7. GS3 uses the correct FR recursion
  `a=(1,1,1)sigma, t=(a,a^-1,t)`; the naive `t=(a,a^-1,1)` collapses
  to order 27 at level 3 and fails atlas orders. Corrected GS3 matches
  `named_gs3_l6` exactly at level 6: `R=8` ball 1021, types 19
  (`routeA5_ball_audit.json`, `matches_atlas=true`).

### 8.2 Ball type counts across levels (`routeA5_ball_audit.json`)

`tau_n(B_R)` selected rows (ball/types):
| family, level | R=4 | R=6 | R=8 | R=10 |
|---|---|---|---|---|
| Grigorchuk n4 | 40/12 | 108/12 | 268/21 | 568/21 |
| Grigorchuk n5 | 40/13 | 108/14 | 271/25 | 643/26 |
| Grigorchuk n6 | 40/13 | 108/14 | 271/25 | 643/28 |
| Basilica n4 | 89/10 | 343/14 | 988/19 | 2060/19 |
| Basilica n5 | 119/10 | 679/21 | 3315/30 | 13519/39 |
| Bellaterra n5 | 46/7 | 165/10 | 458/12 | 896/16 |
| Bellaterra n6 | 46/7 | 190/10 | 731/13 | 2615/19 |
| Bellaterra n7 | 46/7 | 190/10 | 766/13 | 3070/19 |
| GS3 n4 | 61/7 | 253/10 | 1021/15 | - |
| GS3 n5 | 61/7 | 253/11 | 1021/18 | - |
| GS3 n6 (R=8) | - | 253/11 | 1021/19 | - |

Observations:
- Bellaterra saturates in level at n>=6/n7 for R<=10 (types 19 both),
  consistent with its virtually-free finite-state saturation; its type
  rate stays below the non-solvable models (atlas).
- GS3 level 6 matches atlas; the atlas extends to R=14 with 90 types
  (`exp(0.32 R)` ball-local growth), showing **ball-local type
  richness genuinely exists without Cover**.
- Grigorchuk n5 vs n6 has equal ball image size 643 at R10 but
  different type counts 26 vs 28: deeper levels refine cycle types
  even at fixed ball image, so target-level saturation cannot be
  assumed at small n.

### 8.3 Localized fixed-point-free availability (RA23 hypothesis test)

Minimal word lengths for level-`n` localized fpf elements found by
ball BFS (`routeA5_ball_audit.json`) and exact closure:
| family, target | depths witnessed | min length by depth |
|---|---|---|
| Grigorchuk n4 (exact) | d1,d2 | 8, 16 |
| Grigorchuk n5, R<=12 | d1 only | 8 (both vertices) |
| Grigorchuk n6, R<=12 | d1 only | 8 (both vertices) |
| Basilica n4 (exact) | d1,d2 | 1, 8-10 |
| Basilica n5, R<=13 | d1,d2,d3 | 1/3, 8-10, 12 |
| Bellaterra n5 (exact) | d1 only | 10 |
| Bellaterra n6, R<=13 | d1 only | 10 |
| Bellaterra n7, R<=12 | none | - |
| GS3 n3 (exact) | d1 only | 12 |
| GS3 n4, R<=11 | none | - |

Thus RA23/RA14 depth-marking lacks markers at enough depths (let alone
constant cost per depth): already at target levels 5-7 and radius
12-13 only depth 1 is witnessed (Grigorchuk/Bellaterra); GS3 has no
fpf localized element at level 4 up to R=11; Basilica achieves
depths 1-3 but costs 1, 8-10, 12, so only small subsets fit radius 12.

### 8.4 Localized type supply and multiset collisions

See Sections 3 and 5. Key facts: localized depth-1 nontrivial type
sets have `t=1..4`; spectrum-separated localized families have size
`<=3`; exact multiset injectivity fails for the full localized type
sets in Grigorchuk n4 and Basilica n4 (`9/10` unions, explicit
collisions), while Bellaterra n5's three spectrum-separated types give
all 6 multiset unions. Even where injective, `t<=3, k<=2` gives only
6 types — far from exponential in `R`.

---

## 9. Answers to the three Route A5 goals

### Goal (1): ball-local lower bound for non-solvable
### non-virtually-free finite-state groups — GOAL

No unconditional proof obtained. What is proved:
- **RA23** reduces depth-marked type supply to level-localized fpf
  elements (strictly weaker than RA14) with exact moved-point
  injection. Exact hypotheses: incomparable vertices at distinct
  depths `j_i`, level-`n` localized fpf words of lengths `L_i`, and
  budget `sum_{i in I}L_i <= R` for subset products.
- **RA24** gives the exact multiset implication under (ML1)-(ML2);
  **RA25** gives the bounded-activity section mass budget; **RA26**
  caps spectrum-separated local families by the subtree depth `r`;
  **RA27/RA28** identify structural obstructions.
What is missing:
- proving `Omega(R)`-density localized types (needed by corrected
  RA24 threshold) or `Omega(R)` distinct depth markers with total
  length `O(R)` (needed by RA23) in the tested non-solvable
  non-virtually-free branch groups;
- all verified mechanism-specific witnesses in the families are far
  below these thresholds (`t<=3` localized; fpf markers only at
  depth 1 for radius 12-13; pure root swaps vanish at level 4 for
  Grigorchuk/Basilica and at level 3+ for Bellaterra);
- GS3 ball data show exponential type growth (atlas R14: 90 types),
  so a proof cannot be purely qualitative type-absence, but the
  mechanism is not captured by naive single-subtree localization
  (level 4 has no fpf localized witness up to R=11).

### Goal (2): ball-local replacement for Cover in regular branch
### groups (BK) — PROVED UNDER HYPOTHESES / GOAL

- **RA18 recap:** linear Cover `pi_n(B_{Cn})=G_n` is impossible under
  **(BK)** since `log|G_n|` grows exponentially in `d^n`.
- **RA28(2):** even local section-Cover of a remaining-depth-`r`
  quotient needs `R >= c'' d^r` under **(BK)**; so radius `R=Cn` or
  `R=2m` cannot see the full deep quotient through sections either.
  Only a shallow window `r=O(log_d R)` can be locally covered.
- **RA28(1):** regular branching localizes words at depth `m` with
  cost multiplier `A^m`. If `A>1`, explicit branching placement
  reaches only `m=O(log_A R)` (a logarithmic depth window), not depth
  linear in level; `A=1` (constant addressing) would remove this
  obstruction but is unproved for any non-solvable family.
- **RA25:** bounded activity gives total section word-length budget
  `CR` at any level, which is the correct budget to combine with
  RA24; no proof of the required local type density at that budget
  is known.
- **GOAL:** a genuine replacement would be a proof of positive-density
  local type supply at a shallow window (`r=O(log_d R)`) with product
  budget controlled by RA24/RA25, or a proof of `A=1` branching
  localization enabling depth-linear markers/multisets. Neither is
  established.

### Goal (3): depth-marked pure root-layer swaps and
### spectrum-separated local types in automated families — answer:
### mostly OBSTRUCTED / NOT SUSTAINED

- **Pure root-layer swaps:** exist at minimal levels only as
  target-truncation artifacts (Grigorchuk n2/n3 length1; Basilica
  n2/n3 length1; Bellaterra n2 length1), and vanish at n=4
  (Grigorchuk/Basilica) or n>=3 (Bellaterra); GS3 has none at
  n=2,3. Under `(LS)` (RA27), absence is proved; `(LS)` is verified
  exactly for all tested vertices in Grigorchuk n4, Bellaterra
  n3..n6, GS3 n2,n3, and at depth>=2 in Basilica (it fails at
  Basilica depth 1, yet pure swaps still vanish at n=4).
- **Spectrum-separated local types:** global quotient families can
  attain the RA26 `p`-group cap `r` (Bellaterra levels 2..6:
  `2,3,4,5,6`; Basilica n4: 4; Grigorchuk n3: 3), but **localized**
  depth-1 type families are much smaller (`<=3` observed, max
  spectrum-separated size `<=3`; GS3 localized family size 1). The
  RA26 cap is a genuine obstruction: `t<=r`, so exponential multiset
  growth via `t=Omega(R)` requires a subtree depth `r=Omega(R)`,
  which in turn requires level linear in `R` and localization/word
  budget not available in the tested balls; moreover the corrected
  RA24 threshold requires `t=Omega(R)`, not `R/log R`.
- **Exact multiset collisions:** non-spectrum-separated localized
  type sets collide (Grigorchuk n4, Basilica n4: explicit 2/4 type
  collisions), so spectrum separation or the exact RA13.2 check is
  necessary.

---

## 10. Adversarial audit

1. **RA15 threshold error corrected.** The A3 statement that
   `t=R^alpha` or `t=cR/log R` suffices for `exp(epsilon R)` with
   `k=R` is false (`log C=o(R)`). Only positive-density
   `t>=alpha(epsilon)R` suffices. This makes any claimed Route A
   closure using sublinear `t` invalid; all Route A5 statements use
   the corrected exact formula.
2. **Pure root-layer searches at small target levels are misleading.**
   Grigorchuk n3 has pure swaps at depths 1,2 with length 1, but
   level-4 quotient has none at any depth; Bellaterra n2 has them,
   n>=3 none. RA14's hypotheses must be checked at the intended
   target level (or in `G`), not at a minimal truncation.
3. **`supp_k` is not moved-leaf support.** Basilica generator `b` has
   activity `C=1` but moves `2^{n-1}` leaves at level `n`. RA16c and
   RA25 constrain sections/canonical section-word mass, not moved
   leaves; depth-marker moved-point counts are not bounded by `CR`.
4. **RA23 is still insufficient quantitatively.** Even replacing pure
   swaps by fpf localized elements, exact ball searches find only
   depth 1 at radius 12-13 for Grigorchuk n5/n6 and Bellaterra n6,
   none for Bellaterra n7 or GS3 n4; Basilica reaches depth 3 but
   with cost `1,8-10,12`, so only small subsets fit.
5. **Localized vs global spectrum supply.** Full quotient disjoint
   spectra attaining the `r`-cap (Bellaterra n6 has 6 types) do not
   imply localized supply: Bellaterra depth-1 localized supply stays
   at `t=3` types for n=5 and n=6. Any proof using full-quotient cycle
   types must first localize them, which is the open cost bottleneck.
6. **Local Cover requires exponential radius under BK.** A section
   from a ball of radius `R` is a word of length `<=R` (RA9), so
   covering a depth-`r` quotient by sections forces
   `|H| <= (2r_state+1)^R`, hence `R >= c'' d^r` under BK. Increasing
   radius to cover deep levels makes type-poorness automatic again
   (RA18 partition bound), so this does not close O2.
7. **Bellaterra is only a control.** Its `2^k` activity, falling type
   rate, and virtually free nature exclude it from S'-NF; its clean
   spectrum-separated types and RA24 witness are mechanism checks,
   not counterexamples to S'-NF.
8. **GS3 recursion validated.** The naive recursion
   `t=(a,a^-1,1)` is finite and wrong; `t=(a,a^-1,t)` matches atlas
   orders `3,27,3^7` and level-6 ball counts `1021/19` at R=8. All GS3
   conclusions use the validated recursion.

---

## 11. Reproducibility pointers

- `scripts/routeA5_common.py`: exact automata
  (Grigorchuk/Basilica/Bellaterra/GS3), cycle types, closure,
  activity recursion, multiset helpers.
- `scripts/routeA5_group_audit.py` ->
  `output/routeA5_group_audit.json`: exact quotient orders, cycle
  types, full max disjoint spectra (RA26), pure root-layer witnesses
  and local root action (RA27), localized types and exact multiset
  injectivity (RA24).
- `scripts/routeA5_ball_audit.py` ->
  `output/routeA5_ball_audit.json`: ball type counts across levels
  (level saturation), localized fpf minimal lengths in balls
  (RA23 hypothesis data), GS3 level-6 atlas validation.
- `scripts/routeA5_lemma_checks.py` ->
  `output/routeA5_lemma_checks.json`: activity constants C and random
  section-mass checks (RA25), exact RA23 witnesses (Grigorchuk n4,
  Basilica n4) and RA24 witness (Bellaterra n5), base-d subset-sum
  checks, RA15 threshold correction table, RA26 cap comparison.
