# Route A3 report: Step-1 encoding, Cover obstruction, and S'/D' audits (2026-12-17)

Scope: rigorous progress on the exact remaining Route A gaps after Route A2:
(i) Step-1 support/cycle-type encoding and hypotheses;
(ii) Cover `B_R(G) -> G_n`, section-support stability/non-collision;
(iii) unconditional versus conditional content of S' and D'.

Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**.

New files (no shared docs edited):
- `scripts/routeA3_step1_audit.py` -> `output/routeA3_step1_audit.json`
- `scripts/routeA3_cover_audit.py` -> `output/routeA3_cover_audit.json`
- `scripts/routeA3_finite_group_audit.py` -> `output/routeA3_finite_group_audit.json`
- this report.

---

## 0. Setup and summary of findings

Let an automaton have finite state set `S`, alphabet `A` with `|A|=d>=2`,
rooted `d`-ary tree `T_d`, and self-similar group `G=<S>` acting faithfully
on `T_d`. Let `Sigma=S union S^{-1}`, `r=|S|` (so `|B_R| <= (2r)^R` when
every length-R word is counted with multiplicity, hence
`|B_R(G)| <= (2r+1)^R`; we use `(2r)^R` up to constants).
Let `B_R=B_R(G)` be the symmetric word ball, `pi_n:G->G_n=G/St_G(n)` the
level quotient, and `lambda_n(g)` the cycle type of `g` on `L_n=A^n`.
Write `tau_n(R)=|{lambda_n(g): g in pi_n(B_R)}|`, `tau(G_n)` for all
cycle types of `G_n`, and `ell_n=ell(G_n)` for the derived length when
`G_n` is solvable (`ell_n=infinity` otherwise).

Main new results:
- **PROVED RA13-RAl3.2:** exact wreath cycle-type formula; base-block
  multiset collapse; exact criterion for multiset injectivity; explicit
  collision of "ordered support patterns".
- **PROVED UNDER HYPOTHESES RA14-RA15:** depth-marked ordered encoding
  and quantitative multiset type multiplication, with explicit
  realization/separating hypotheses and thresholds.
- **PROVED RA16a-c:** counterexamples to the literal `|B_R|/R` bound and
  to the literal `O(R)` section-support bound; a correct bounded-activity
  support lemma.
- **PROVED RA17, RA19:** exact Cover basics and section stability /
  non-collision statements.
- **PROVED UNDER HYPOTHESES RA18:** Cover obstruction under branch-kernel
  order growth; linear Cover is impossible for the hard branch families
  (Grigorchuk, GS3, Basilica, Hanoi 3 order data).
- **PROVED RA20:** exact reformulation of D' through derived congruence
  depth `delta(k)`.
- **PROVED RA21-RA22:** p-group derived-length bound
  `ell(H) <= 1 + floor(log2(log_p |H|))` and linear degree bound for
  solvable subgroups of `Aut(T_n)`.
- **Audit correction:** the extrapolated Bellaterra claim
  `ell_n = Theta(sqrt n)` is incompatible with an `O(n)` bound on
  `log2|G_n|`; exact GAP data give order bits `3n-5` and `ell_n`
  `= [1,2,2,2,3,3,3,3,3,4,4,4]` for `n=1..12`. Unqualified D' is false
  for virtually free Bellaterra if that bit pattern persists; D' must
  exclude virtually free groups (or be weakened).

---

## 1. Step-1: exact cycle-type algebra, encoding, and counterexamples

### Lemma RA13 (wreath cycle-type formula) — PROVED

Let `g in Aut(T_n)` have root permutation `sigma in S_d` and sections
`g_i in Aut(T_{n-1})`, with convention `g(iw)=sigma(i) g_i(w)`.
For a cycle `C=(i_1 ... i_ell)` of `sigma`, let
`h_C = g_{i_ell} ... g_{i_1} in Aut(T_{n-1})` be the return product.
Then the cycle type of `g` on `L_n` is
\[
\lambda_n(g)\;=\;\biguplus_{C\text{ cycle of }\sigma}
\{\, \ell(C)\, m \ \text{ with multiplicity } c_m(h_C): m\ge 1\,\},
\]
where `c_m(h)` is the number of `m`-cycles of `h` on `L_{n-1}`.
Equivalently, the incidence vector of `lambda_n(g)` is determined by the
unordered multiset over cycles `C` of `sigma` of the pair
`(ell(C), lambda_{n-1}(h_C))`.

Proof. On a `sigma`-cycle of length `ell`, `g^ell` returns to the initial
block and acts as the product `h_C` of the sections around the cycle in
order. Each `h_C`-cycle of length `m` gives one `g`-cycle of length
`ell*m` visiting the `ell` blocks, and conversely every `g`-cycle arises
from one `sigma`-cycle and one return-product cycle. The cycle lengths
sum to `ell*d^{n-1}` per `sigma`-cycle, hence total `d^n`. QED.

Audit: verified exhaustively for `d=2` (26 cases incl. depth 3) and
`d=3` (1296 cases) in `routeA3_step1_audit.py` with 0 violations.

### Corollary RA13.1 (base-block collapse and ordered-pattern collision) — PROVED

Let `g in St_G(1)` (root permutation `sigma=id`). Then
\[
\lambda_n(g)\;=\;\biguplus_{i\in A}\lambda_{n-1}(g_i).
\]
Consequently, if all local section types lie in a set `T` of `t` cycle
types, the number of global cycle types of base elements is at most the
number of multisets of size `d` from `T`:
\[
\tau_{\text{base}}\;\le\;\binom{t+d-1}{d}\;<\;t^d
\quad\text{for }t\ge2,\ d\ge2.
\]
In particular, distinct assignments of local types to distinct first-level
blocks do **not** give distinct cycle types. Explicit collision: for
`d=2,n=2`, the base elements `(a,1)` and `(1,a)` (with `a` the root swap
on a depth-1 binary subtree) both have cycle type `(1^2,2^1)`; the two
distinct support patterns `{block 0}` and `{block 1}` collide.
Computationally for `A=S_3` acting on depth-1 (3 local types): d=2:
9 ordered tuples map to 6 distinct global types (= all multisets); d=3:
27 ordered tuples map to 10 distinct types (= all multisets).

For general `sigma`, RA13 shows the global cycle type depends only on the
unordered multiset of return-product types over equal-length cycles, so
positions of cycles of `sigma` are also lost. Hence the "collision-free
ordered support-pattern encoding" proposed in Route A2 is false as a bare
support-pattern statement; it needs additional structure (see RA14/RA15).

### Lemma RA13.2 (exact multiset injectivity criterion) — PROVED

Let `tau_1,...,tau_t` be partitions of `d^{n-1}` and let
`v_i in N^{L}` be the incidence vector of `tau_i` (cycle lengths `L` up
to `d^{n-1}`, including length 1). Then the map
`(c_1,...,c_t) with sum c_i=d` (or `sum c_i<=d`) to the union partition
with incidence vector `sum c_i v_i` is injective iff there is no
nontrivial integer relation `sum z_i v_i=0` among the `v_i` with
`sum |z_i|<=2d` (equivalently no two distinct count vectors with total
`<=d` have the same sum).
A sufficient (easily checkable) condition is that the supports of non-1
cycle lengths of the `tau_i` are pairwise disjoint: then each nonzero
length multiplicity identifies the count of the unique `tau_i` using that
length. Proof is immediate from the definitions. QED.

### Lemma RA14 (depth-marked ordered encoding) — PROVED UNDER HYPOTHESES

Let `d>=2`, target level `n`. Suppose `v_1,...,v_k in L_n` are pairwise
incomparable vertices of distinct depths `j_1,...,j_k in {0,...,n-1}`.
Assume:
(DM0) (Rigid locality) For each `i` there is `h_i in G` supported inside
the subtree `T_{v_i}` (i.e. acting as identity outside `T_{v_i}`) which
acts on the first-level children of `v_i` as a transposition and acts
trivially below that level ("pure root-layer swap").
(DM1) (Addressing/length) There are words of length `<=L_i` in `Sigma`
representing the `h_i`, and the product over a subset `S` of indices is
realized by a word of length `<=R` whenever `sum_{i in S} L_i<=R`
(disjoint supports give commuting products; if a single product word is
required, the sum of localized word lengths is the natural sufficient
bound).
Then for every subset `I subset {1..k}`, the product `g_I=prod_{i in I} h_i`
has cycle type consisting of
\[
N_2(I)=\sum_{i\in I} d^{\,n-j_i-1}
\]
cycles of length 2 and `d^n-2 N_2(I)` fixed points. Since the exponents
`n-j_i-1` are distinct nonnegative integers, `N_2(I)` is the base-`d`
integer with digits `1` in positions `n-j_i-1` and `0` elsewhere; hence
`I -> N_2(I)` is injective. Therefore the ball meets at least `2^k`
distinct cycle types at level `n` (as long as the product word length is
`<=R`).
Proof: pure root swaps on incomparable subtree supports commute, and on
level `n` each swaps pairs of leaf-suffixes inside its subtree, giving
exactly `d^{n-j_i-1}` two-cycles; outside all supports everything is
fixed. The base-`d` digit argument gives injectivity. QED.

Quantitative addressing consequence (also PROVED):
- If `L_i <= A j_i + B` and we take depths `1..k`, the total cost is
  `<= A k(k+1)/2 + Bk`. With budget `R`, `k = Theta(sqrt(R/A))` when
  `A>0`, yielding `2^k = exp(Theta(sqrt R))` cycle types: the
  Fink-stretch-exponential rate, **not** exponential in `R`.
- If `A=0` (constant cost per depth) with `B>0`, `k=B^{-1}R` gives
  `exp(cR)` types. Thus constant addressing, not just finite-state
  structure, is the exact hypothesis needed to convert depth encoding
  into linear-radius type-richness.

Audit: verified in full `Aut(T_5)` for `d=2` with pure swaps at the
antichain depths `1,2,3,4`: all `2^4=16` subsets give 16 distinct cycle
types, with two-cycle counts exactly the base-2 numbers `0..15`
(`routeA3_step1_audit.json`). The lemma is conditional because (DM0)-(DM1)
are not automatic in a general self-similar group.

### Lemma RA15 (quantitative multiset type multiplication) — PROVED UNDER HYPOTHESES

Let `n` be fixed. Suppose there are `k` pairwise incomparable vertices
`v_1,...,v_k in L_m` (some `m<=n`, or in `L_n` with subtrees of fixed
remaining depth; the union formula uses the local cycle type on the
remaining subtree) and a set `T={tau_1,...,tau_t}` of local cycle types
with pairwise disjoint non-1 cycle-length supports (RA13.2). Assume:
(TML1) (Independent realization) For every choice
`phi:{1,...,k}->T` there is an element `g_phi in B_R(G)` whose section at
`v_i` has local cycle type `phi(i)` and which is trivial outside the
disjoint supports of the `v_i`.
(TML2) (Budget) All such products lie in `B_R` (or a worst-case weighted
sum of local word lengths is `<=R`).
Then distinct assignments give distinct moduli multisets, and every
multiset of size `k` from `T` arises, so
\[
\tau_n(R)\;\ge\;\binom{t+k-1}{k}.
\]
Proof: disjoint supports give a union of local cycle types (RA13.1), and
pairwise disjoint length supports allow recovery of multiplicity counts by
RA13.2; the number of multisets of size `k` from `t` types is
`C(t+k-1,k)`. QED.

Threshold calculation (PROVED): for `k=R` and `t=o(R)`,
\[
\log\binom{t+R}{R}\;\ge\; t\log\!\Bigl(\frac{Re}{t}\Bigr).
\]
Thus to force `tau_n(R) >= exp(epsilon R)` for a fixed `epsilon>0` one
needs `t >= c_epsilon R / log(R/t)`; in particular
- `t = c R` (positive density) always suffices (`log C((1+c)R,R) = Theta(R)`);
- `t = R^alpha` for any fixed `alpha>0` suffices;
- `t` bounded gives only `C(t+R,R) = O(R^{t-1}/ (t-1)!)`, polynomial in
  `R` (the type-poor/lamplighter regime);
- `t = O(log R)` gives only `exp(O((log R)^2))`, still subexponential.

Consequently, under (TML1)-(TML2), type-poverty at level `n` forces the
local type supply to satisfy `t(R) = o(R / log R)` (if the multiset
realization holds for density-sized `t`, contradiction). This is the
precise quantitative form of the Step-1 "types multiply" heuristic and
identifies the missing input: a lower bound on local cycle-type supply at
ball-realizable disjoint vertices using total radius `R`.

### Lemma RA16 (audits of two proposed heuristic bounds) — PROVED counterexamples / PROVED corrected lemma

**(a) No universal `tau(B_R) <= C |B_R|/R` bound.**
Take the faithful permutation action of `C_2^m` on disjoint supports of
sizes `2,4,8,...,2^m` (`N=sum_{i=1}^m 2^i=2^{m+1}-2` points), with generators
the disjoint involutions `g_1,...,g_m`. Since supports are disjoint,
`g_i` commute, and the ball `B_R` (with `R<=m`) consists exactly of the
squarefree products of `<=R` generators. The support size of a product
is `2*sum_{i in I} 2^i` (twice the binary value of the subset `I`), so
all products have distinct support sizes, hence distinct cycle types
(`2`-cycles count `= support/2`, fixed points the rest). Thus
`tau(B_R)=|B_R|` for every `R<=m`, whereas `|B_R|/R < |B_R|` for `R>=2`;
the ratio `tau(B_R)/(|B_R|/R)=R` is unbounded even though the group is
abelian (derived length 1). Computed for `m=6` (`routeA3_step1_audit.json`):
`R=1..6`, ball sizes `7,22,42,57,63,64`, all elements have distinct cycle
types, ratio `1,2,3,4,5,6`. Hence the requested `|B_R|/R` bound is false
as a universal inequality; derived length alone does not repair it.

**(b) Literal Fink `O(R)` section-support bound is false.**
For a state `s` and level `k`, let
`supp_k(s)={v in L_k: s|_v != 1}` (section as an element of `G`).
For the Bellaterra automaton `a=(c,c)sigma`, `b=(a,b)`, `c=(b,a)`
(binary, `C_2*C_2*C_2`), every section of any state at any vertex is a
single one of the three nonidentity involutions `a,b,c` (each nontrivial:
`a` acts nontrivially at level 1; `b,c` at level 2). Hence
`supp_k(a)=2^k` for every `k`, while the word length of `a` is 1. So no
bound `supp_k(w)=O(|w|)` can hold for general finite-state automata.
For the Grigorchuk automaton `a=(1,1)sigma`, `b=(a,c)`, `c=(a,d)`,
`d=(1,b)`, the recursion gives `max_s supp_k(s)<=2` for all `k`
(verified to depth 8; the recursion counts are periodic bounded by 2).
Thus the Fink-style support bound requires an activity hypothesis.

**(c) Bounded-activity support lemma — PROVED.**
If there is `C` such that for every state `s in S union S^{-1}` and every
level `k`, `|supp_k(s)|<=C`, then every word `w` of length `R` satisfies
\[
|\operatorname{supp}_k(w)|\;\le\;C R\qquad\text{for all }k.
\]
Proof. Write `w=l_1...l_R`. For a vertex `v in L_k`, the section
`w|_v` is a product of the `R` letter sections at the permuted vertices
determined by the prefixes of `l_1,...,l_R`; if `w|_v != 1`, at least
one letter has a nontrivial section at the corresponding vertex. For
each letter position `j`, the map `v ->` its input vertex is a
permutation of `L_k` (tree automorphism), so the set of `v` where letter
`j` contributes a nontrivial section has size `<=C`. Taking the union
over `j=1..R` gives `<=CR`. QED.
This explains exactly the formal Fink support bound used in
`s_prime_proof_attempt.md`: it is valid for bounded-activity automata
(e.g. Grigorchuk with `C=2`), not for all finite-state automata
(Bellaterra has `C=infinity`).

---

## 2. Cover property, section stability, and non-collision

### Lemma RA17 (Cover basics and exact equivalent) — PROVED

Let `Sigma_n=pi_n(Sigma)` generate `G_n`; let
`B_R(G_n)=B_R(G_n,Sigma_n)`. Then:
1. `pi_n(B_R(G)) = B_R(G_n)`.
2. `diam(G_n)` (word diameter with respect to `Sigma_n`) is nondecreasing
   in `n`; the Cover condition `pi_n(B_R)=G_n` is equivalent to
   `diam(G_n)<=R`.
3. If Cover holds at radius `R` at level `n`, then
   `tau_n(R)=tau(G_n)` and
   \[
   |G_n|\le |B_R(G)|\le (2r+1)^R,\qquad
   \log_2|G_n|\le R\log_2(2r+1).
   (Audit correction: the length-$\le R$ word count is
   $\sum_{k=0}^R(2r)^k\le(2r+1)^R$, not $(2r)^R$; for $r=1$,
   $2^{R+1}-1>2^R$.)
   \]
4. Without Cover, `tau_n(R)` may be strictly smaller than `tau(G_n)`:
   the ball sees only the image `B_R(G_n)`. Computed example: Grigorchuk
   level 4 has order 4096, full cycle-type count 28 and diameter 24,
   while the ball types at `R=1,...,7` are `5,8,8,12,12,12,12`
   (`routeA3_cover_audit.json`). Thus type-poverty of a ball at radius
   `R` gives **no** bound on `tau(G_n)` without Cover (or a separate
   ball-local argument).

Proof: (1) a quotient homomorphism maps words length `<=R` onto words
length `<=R` in the image generators, and any word in the image lifts
letterwise. (2) surjection `G_{n+1}->G_n` maps `B_R(G_{n+1})` onto
`B_R(G_n)`, so covering deeper covers shallower; (3) immediate cardinality
and definition. QED.

### Lemma RA18 (Cover obstruction from superlinear/branch-kernel order growth) — PROVED UNDER HYPOTHESES

Let `(OG)` be the hypothesis
\[
\limsup_{n\to\infty}\frac{\log_2|G_n|}{n}=+\infty .
\]
Then no linear-radius sequence `R_n=Cn` can satisfy Cover
`pi_n(B_{Cn})=G_n`.
Proof: Cover implies `log_2|G_n|\le Cn\log_2(2r+1)`, contradicting `(OG)`
along a subsequence. QED.

More quantitatively, define the **branch-kernel growth hypothesis (BK)**:
there are `c>0`, `m>=0`, `n_0` such that for all `n>=n_0`,
\[
\log_2|G_{n+m}|-\log_2|G_n|\;\ge\; c\,d^n .
\]
This is satisfied by a regular branch group with branching subgroup `K`
having a nontrivial finite quotient `Q` (standard branch decomposition
places `Q^{d^n}` independent copies in the level-`(n+m_0)` quotient).
Under (BK), summing the increments gives
\[
\log_2|G_N|\;\ge\; c'\,d^{\,N-m}\quad(N\ge N_0),
\]
so (by RA17(3)) any Cover radius satisfies
\[
R_N\;\ge\;\frac{c'}{\log_2(2r+1)}\,d^{\,N-m}
\qquad\text{(exponential in }N\text{)},
\]
and in particular linear Cover is impossible. Proof: telescope the
increments along `n=N-m,N-2m,...`; the geometric series in `d` gives the
lower bound. QED.

Computational illustration (`routeA3_cover_audit.json`; read-only atlas):
- `grig012` order bits levels 1..6: `1,3,7,12,22,42` (bits/n:
  `1,1.5,2.33,3,4.4,7`; known formula `5*2^{n-3}+2` for `n>=3`,
  consistent with all atlas rows). Exact small quotients: level 3 order
  `128`, diameter 8; level 4 order `4096`, diameter 24 (diam violates
  the naive lower bound `ceil(bits/log2(2r))=4` strongly and grows).
- `gs3` bits 1..6: `1,4,11,30,87,258` (bits/n up to 43);
- `basilica` bits 1..6: `1,3,6,12,23,45`;
- `hanoi3` bits 1..4: `2,9,29,90`.
- Contrast Bellaterra (virtually free, 2-group levels): order bits
  `1,3,5,7,10,13,16,19,22,25,28,31` for levels 1..12, exactly `3n-5`
  for `n>=4`; diameters levels 3..7: `5,9,13,16,20` (linear-looking).
- Even the one-state odometer (cyclic `C_{2^n}`) has level diameters
  `4,8,16,32` for `n=3..6` (exponential), so linear Cover is already
  false for that solvable finite-state example (though its word growth is
  linear, so it is outside the exponential-growth hypothesis).

**Audit consequence for Route A.** Linear Cover + type-poorness + the
finite-group type lower bounds of RA10.1/RA11 are designed to control
`G_n`; RA18 shows this cannot apply to regular branch groups satisfying
(BK), precisely the non-solvable non-virtually-free branch candidates
that S' must address. For those groups, Step-1 must be **ball-local**
(RA14/RA15) rather than quotient-Cover based. The cost of nonlinear
Cover should also be noted: at a Cover radius `R_n` large enough that
`|B_{R_n}| >= |G_n|` for a branch group with `log|G_n| ~ d^n`, the
partition upper bound `tau(G_n) <= p(d^n) = exp(O(d^{n/2}))` is
`exp(O(sqrt(R_n))) = exp(o(R_n))`, so type-poorness at such a radius is
automatic even for fully type-rich groups. Thus simply increasing the
Cover radius cannot replace linear-radius analysis.

### Lemma RA19 (section-word stability and collision structure) — PROVED

Let `w in B_R(G)` and `v in L_k` (`k>=0`). Then:
1. (RA9 refinement) `w|_v` is represented by a word of length `<=R`
   in `Sigma`; in particular `w|_v in B_R(G)` and the set of section
   elements at `L_k` met by `B_R` is contained in `B_R(G)`.
2. (Stability in target level) For fixed `w,v`, if `h=w|_v != 1`, let
   `e(h)>=0` be the least level on which `h` acts nontrivially. Then `h`
   acts nontrivially on every level `>= e(h)`. Since `B_R` is finite,
   `E(R,k)=max_{w in B_R, v in L_k} e(w|_v)` is finite (with
   `e(1)=-infinity`). Consequently, for target level `n>=k+E(R,k)`, the
   level-action support indicator
   `{v in L_k : (w|_v)|_{L_{n-k}} != id}` equals the element-support
   indicator `{v: w|_v != 1}`, and the latter is stable (monotone,
   eventually constant) as the target level increases.
3. (Element non-collision) If two elements `g,h in G` induce the same
   permutation on `L_k` and have the same sections `g|_v=h|_v` as
   elements of `G` for every `v in L_k`, then `g=h` (faithfulness): for
   any leaf `vw`, `g(vw)=g(v)(g|_v(w))=h(v)(h|_v(w))=h(vw)`.
   Thus section tuples at level `k` together with the level-`k`
   permutation determine an element; element collisions do not occur.
4. (Cycle-type collisions persist) Even with distinct section tuples,
   global cycle types collide exactly as described in RA13: in the base
   case they depend only on the multiset of section types; distinct
   support placements with the same multiset collide. Non-collision for
   encoding requires either spectrum separation (RA13.2) for multiset
   counting or depth markers/pure swaps (RA14) for ordered recovery.

Audit: random-word section-length check in `routeA3_cover_audit.json`
7200 word-vertex tests each for Grigorchuk and Bellaterra, 0 violations
of the formal length bound. The stability bound `E(R,k)` is finite but
not uniform in `k`; no claim of a level-independent support count is
made (cf. RA16b).

---

## 3. S' and D': what is unconditional vs conditional

Recall the proved reductions already in place:
- RA1: bounded `ell_n` iff `G` solvable.
- RA6: uniform exponent bound on level quotients forces finite; exponents
  unbounded.
- RA7/RA10/RA10.1: fixed-rank/fixed-prime-support finite-group bound:
  `tau(H)<=T => exp(H)|E_S(T), |H|<=|R(r,E_S(T))|`, and
  `ell(H)<=floor(log2|R(r,E_S(T))|)`, `tau(H)>=T_*(r,S,ell(H))`.
- RA8: `tau(G_n)->infinity` for every infinite finite-state automaton
  group.
- RA11: conditional reduction using Cover and type-poor ball.

### Lemma RA20 (exact derived congruence-depth reformulation of D') — PROVED

Assume `G` is infinite, faithful, finitely generated, and **residually
solvable at the level tower** in the sense that every `G_n` is solvable
(if some `G_n` is non-solvable, then every deeper `G_m` is non-solvable
because it surjects onto `G_n`, so `ell_m=infinity` and D' holds
trivially at all `m>=n`). For `k>=1` define
\[
\delta(k)=\min\{n\ge1 : (G_n)^{(k)}\ne1\}.
\]
Then:
1. `delta(k)<infinity` for every `k`. Indeed if `G` is non-solvable,
   `G^{(k)} != 1`; choose `g in G^{(k)}\setminus{1}`; by faithfulness
   there is a level `m` on which `g` acts nontrivially, so its image in
   `G_m`, which lies in `(G_m)^{(k)}`, is nontrivial.
2. `delta(k)` is nondecreasing, finite, and if `G` is non-solvable and
   all `G_n` solvable then `delta(k)->infinity`. If `delta(k)<=N` for
   infinitely many `k` then `(G_N)^{(k)} != 1` for all `k`, so `G_N` is
   non-solvable, contrary to the assumption; the nondecreasing sequence
   therefore tends to infinity.
3. For every level `n` with `G_n` solvable,
   \[
   \ell_n = 1+\max\{k\ge0 : \delta(k)\le n\}
   \]
   (with the convention that `k=0` corresponds to `G_n!=1`; more
   precisely `(G_n)^{(k)} != 1` iff `n>=delta(k)` for `k>=1`, and
   `ell_n>k` iff `n>=delta(k)`).
4. Consequently, for every `p>=1` and `C>0`:
   - if `delta(k)<=C k^p` for all sufficiently large `k`, then
     `ell_n >= c n^{1/p}` for all sufficiently large `n` with
     `c = (2C)^{-1/p}` (choose `k=floor((n/C)^{1/p})`; then
     `delta(k)<=C k^p<=n`, so `ell_n>k`);
   - conversely, if D' holds at rate `c' n^{1/p}` along infinitely many
     solvable levels (`ell_{n_j}>=c' n_j^{1/p}`), then along the
     subsequence `k_j=floor(c' n_j^{1/p})-1` one has
     `delta(k_j)<=n_j<=C k_j^p` for `C=(2/c')^p`.

In particular D' (the `p=2` case) is equivalent, for non-solvable
residually solvable tower groups, to a polynomial derived congruence
depth bound `delta(k)<=C k^2` along a subsequence (or all large `k` for
the all-level rate). The open analytic content is precisely this
tree-depth bound on the derived series; nothing about finite-group order
alone gives it.

### Lemma RA21 (p-group derived-length bound) — PROVED

Let `H` be a finite `p`-group of derived length `ell(H)` (so
`H^{(ell-1)} != 1`, `H^{(ell)}=1`) and nilpotency class `c`. Then
\[
H^{(k)} \subseteq \gamma_{2^k}(H)\qquad(k\ge1),
\]
where `\gamma_i` is the lower central series. Proof by induction:
`H'=gamma_2`; if `H^{(k-1)}<=gamma_{2^{k-1}}` then
`H^{(k)}=[H^{(k-1)},H^{(k-1)}] <= [gamma_i,gamma_i] <= gamma_{2i}`
with `i=2^{k-1}`. Hence `H^{(ell-1)}!=1` implies
`\gamma_{2^{ell-1}}(H)!=1`, so `c>=2^{ell-1}`. On the other hand the
`c` nontrivial factors of the lower central series each have order at
least `p`, so `|H|>=p^c`, i.e. `c<=log_p|H|`. Therefore
\[
\ell(H)\;\le\;1+\left\lfloor \log_2\bigl(\log_p |H|\bigr)\right\rfloor .
\]
QED.

Computational check (`routeA3_finite_group_audit.json`): all p-groups in
the SmallGroups library for `p=2`, order `<=256` (including all 56,092
groups of order 256) and `p=3`, order `<=729`, satisfy the bound; first
occurrences of derived lengths 2 and 3 for 2-groups are at orders
8 (`2^3`, bound 2) and 128 (`2^7`, bound 3).

### Corollary RA21.1 (D' order-growth requirement; Bellaterra audit) — PROVED / COMPUTATIONAL

1. (PROVED) For a binary tree (`d=2`), `Aut(T_n)` is a 2-group
   (`|Aut(T_n)|=2^{2^n-1}`), so every `G_n` is a 2-group and solvable.
   If `G_n` has order bits `b_n=log_2|G_n|` and derived length `ell_n`,
   then
   \[
   \ell_n\;\le\;1+\lfloor\log_2 b_n\rfloor .
   \]
   Equivalently, if `ell_n >= c sqrt(n)` (D' with rate `c`) then
   necessarily
   \[
   b_n\;\ge\;2^{\ell_n-1}\;\ge\;2^{c\sqrt n-1},
   \]
   i.e. the level order must be double-exponential in `sqrt(n)`
   infinitely often. If `log_2|G_n|=O(n)` and `G` is non-solvable, then
   `ell_n=O(log n)`, which contradicts D' for large `n`.
2. (COMPUTATIONAL; Bellaterra) For the 3-state binary Bellaterra
   automaton `a=(c,c)sigma`, `b=(a,b)`, `c=(b,a)` (group
   `C_2*C_2*C_2`, non-solvable virtually free), GAP gives for levels
   `n=1..12`:
   - order bits: `1,3,5,7,10,13,16,19,22,25,28,31`
     (exactly `3n-5` for `n>=4`);
   - derived lengths: `1,2,2,2,3,3,3,3,3,4,4,4`;
   - all satisfy RA21; every level is a 2-group.
   A longer manual run to `n=13,14,15` gave order bits `34,37,40` and
   derived length 4 (same `3n-5` pattern).
3. (PROVED UNDER HYPOTHESIS) If the `O(n)` bit pattern
   `log_2|G_n| <= C n` persists for all `n` (the observed `3n-5`), then
   Bellaterra has `ell_n=O(log n)`. Since `C_2*C_2*C_2` is non-solvable,
   this **refutes the unqualified D'** ("non-solvable =>
   `ell_n >= c sqrt(n)` infinitely often"). D' can only be correct if it
   excludes virtually free groups (or is restricted to non-virtually-free
   / branch settings), where S' already handles the virtually free case
   via free-product conjugacy growth.
4. Audit of the older atlas note: the claim
   `ell_n=1+floor(sqrt(n-1))=Theta(sqrt n)` for Bellaterra was an
   extrapolation from `n<=10`; it is incompatible with an `O(n)` bit
   bound by the proved RA21 inequality already at moderate `n` (for
   `ell=9`, `b_n>=2^8=256`, whereas `3n-5=256` occurs only at `n=87`,
   while `sqrt` extrapolation would predict `ell=9` near `n=65`). The
   `sqrt(n)` sharpness claim for D' should be withdrawn unless the
   Bellaterra order growth is proved to be double-exponential in
   `sqrt(n)` (the data and the 2-group structure strongly contradict it).

### Lemma RA22 (upper derived-length bound for solvable subgroups of `Aut(T_n)`) — PROVED

Let `M_d` be the maximum derived length of a solvable subgroup of
`S_d`. Every finite solvable subgroup `H <= Aut(T_n)` satisfies
\[
\ell(H)\;\le\;n M_d .
\]
Proof by induction on `n`. For `n=1`, `Aut(T_1)=S_d`. For `n>=2`,
`Aut(T_n)=Aut(T_{n-1})^d rtimes S_d` (root permutation and sections).
Let `pi:H->S_d` be the root-permutation image; `pi(H)` is a solvable
subgroup of `S_d`, so `ell(pi(H))<=M_d`. Let
`K=H cap Aut(T_{n-1})^d`. For each coordinate `i`, the projection
`K_i<=Aut(T_{n-1})` is a quotient of the solvable group `K`, hence
solvable, and by induction `ell(K_i)<=(n-1)M_d`. Since
`K <= prod_i K_i`, `K^{((n-1)M_d)}<= prod_i K_i^{((n-1)M_d)}=1`, so
`ell(K)<=(n-1)M_d`. Extensions satisfy
`ell(H)<=ell(K)+ell(pi(H))`, giving `ell(H)<=nM_d`. QED.
Here `M_2=1`, `M_3=2`, `M_4=3`; for `d<=4`, all level groups are
solvable with `ell_n<=n M_d` (consistent with RA3). Combined with RA20:
for non-solvable residually solvable tower groups one always has the
trivial lower bound `delta(k)>=ceil(k/M_d)`, while D' asks for the upper
`delta(k)=O(k^2)` (or polynomial); the gap between linear and quadratic
tree-depth is the precise open content.

### Corrected conditional Route A bridge — PROVED UNDER HYPOTHESES / OPEN

The Route A2 statement (RA11/RA5) used the hypotheses
(Cover at `R=Cn`) + (L1': `tau(G_n)>=exp(c ell_n^2)`) + (D') and
type-poorness. Our audits show two necessary corrections:

1. **D' must be `D'-NF` (non-virtually-free):** either `G` is virtually
   free (then type-poor exponential growth already has exponential
   classes by the free-product theorem, RA4), or if `G` is non-virtually-
   free and non-solvable then `ell_n>=c' sqrt(n)` infinitely often. Without
   the exclusion of virtually free groups, Bellaterra is a conditional
   counterexample (RA21.1).
2. **Linear Cover does not reach branch groups:** by RA18, groups
   satisfying (BK) have Cover radius at least exponential in `n`; at that
   radius the type-poor bound `exp(epsilon R)` is automatically weaker
   than the partition bound `exp(O(sqrt R))`, so the finite-group
   inequality `exp(c ell_n^2) <= exp(epsilon Cn)` cannot be applied to
   them. The branch non-solvable case must be handled by ball-local
   Step-1 (RA14/RA15), not by quotient Cover.

With these corrections, the exact conditional implication is:
\[
\text{type-poor} + (\text{Cover at }R=Cn) + (L1')
+ (D'\text{-NF}) \implies
\begin{cases}
G\text{ virtually free (done by RA4)}, \text{ or}\\
G\text{ solvable (by RA1)}.
\end{cases}
\]
Proof: if not virtually free, RA5's computation gives
`ell_n=o(sqrt n)` at all large levels; D'-NF forces solvability; RA1
gives `G` solvable. If virtually free, RA4 applies (type-poor is not even
needed for exponential classes there; virtually free exponential growth
has exponential conjugacy growth). QED.

What remains open is exactly the conjunction of inputs that are still
unproved:

---

## 4. Exact remaining open obligations

**O1 (Step-1 ball-local type supply; GOAL).**
For a non-solvable, non-virtually-free finite-state automaton group of
exponential word growth, prove a ball-local lower bound on cycle types:
either (a) `TML` (RA15) with `k~R` realizable disjoint local types and
`t(R) >= c R / log R` (or `t>=cR` for a fixed `c`), or (b) a depth-marker
scheme with total word cost linear in the number of markers (constant
addressing `A=0`). Our RA14/RA15 give the exact hypotheses under which
these imply type-richness; RA16a shows `|B_R|/R` is not a free bound, and
RA16c shows bounded activity only controls support size, not type supply.
No proof of (a)/(b) for general non-solvable groups is obtained here.

**O2 (Cover / branch-kernel; GOAL).**
Either prove that the hypothetical type-poor non-solvable group has
subexponential level order (`log|G_n|=O(n)`), where linear Cover can
hold, or prove the ball-local replacement of Cover for branch groups
satisfying (BK). RA18 shows linear Cover is impossible for Grigorchuk/
GS3/Basilica/Hanoi-type regular branch families; nonlinear Cover radii
make type-poorness automatic by the partition bound, so do not close the
gap. The exact finite-group inputs needed at a given radius are RA7/
RA10.1 applied to the ball image (not the full quotient) plus a bound
on the image size.

**O3 (D' / derived congruence depth; GOAL).**
Prove `delta(k) <= C k^2` (or at least polynomial) along a subsequence
for non-virtually-free non-solvable residually solvable automaton groups
(RA20). Unqualified D' is not viable: RA21.1 shows binary p-group towers
with `O(n)` order bits have `ell_n=O(log n)`, and Bellaterra exhibits
this pattern through level 15. Even the order growth of Bellaterra
should be settled: prove or disprove `log_2|G_n|=3n+O(1)` for all `n`,
and similarly determine whether any non-virtually-free non-solvable
group can have polynomial order bits.

**O4 (S' and L1'; GOAL).**
The central structural gap remains:
- `S'-NF`: a type-poor finite-state automaton group of exponential
  growth that is not virtually free is solvable.
- `L1'`: the effective lower bound `tau(G_n) >= exp(c ell_n^2)` for
  solvable level actions (or the automaton-specific replacement). The
  existing RA10.1 bound `T_*(r,S,d)` is valid unconditionally but
  non-explicit (restricted Burnside). Note the regular-action obstruction
  for arbitrary permutation groups is avoided in fixed-rank automaton
  towers by RA6/RA7 (bounded-exponent fixed-rank groups are bounded), but
  unbounded-exponent p-groups such as GS3 remain; our RA21 bounds
  derived length by log order, not by type counts, so does not supply
  L1'.

**O5 (quantitative restricted Burnside / `T_*(r,S,d)`; GOAL).**
Make RA7/RA10.1 effective: explicit lower bounds for `|R(r,E_S(T))|`
or direct combinatorial lower bounds on cycle types in terms of derived
length in the fixed rank/prime-support universe.

---

## 5. Adversarial audit summary

1. **Ordered support-pattern encoding is false** in base actions
   (RA13.1): `(a,1)` and `(1,a)` collide; only multisets (RA15) or
   depth/top-cycle markers (RA14) can encode. The earlier Route A2
   statement "distinct assignments of local types to distinct vertices
   give distinct global cycle types" needs the added hypotheses
   spectrum separation or depth separation.
2. **Literal Fink `O(R)` section-support bound is false** (RA16b):
   Bellaterra's generator has full support `2^k` at level `k`. The
   correct statement needs bounded activity `C` (RA16c), true for
   Grigorchuk `C=2`, false for Bellaterra.
3. **The requested `|B_R|/R` type bound is false** even for abelian
   derived length 1 (RA16a), with ratio `R` growing unboundedly.
4. **Linear Cover is not automatic and fails branch families** (RA18):
   `grig012` order bits double exponentially (`5*2^{n-3}+2`); GS3 bits
   up to `3^6` scale; Basilica/Hanoi too. Cover-based finite-group
   arguments (RA5/RA11) only apply to tame-order towers, not the hard
   branch groups.
5. **Bellaterra `Theta(sqrt n)` derived length is unsupported and
   incompatible with linear order bits** (RA21.1): exact bits to level
   12 (and 15) are `3n-5`; RA21 forces `ell_n=O(log n)` if that
   continues. Unqualified D' must exclude virtually free groups.
6. **Section stability is limited**: RA9 section word length `<=R` and
   eventual stability as target level increases are valid, but support
   size can be `2^k`; non-collision of elements holds, non-collision of
   cycle types does not (RA13/RA19).
7. **Derived-length bounds:** RA21/RA22 are unconditional finite-group
   bounds; RA20 is an exact equivalence reformulating D' as a tree-depth
   problem. None proves the lower rate `sqrt(n)` for non-virtually-free
   non-solvable groups.
8. **S' remains completely open** analytically; the Step-1 lemmas here
   isolate exactly the local-type-supply and realization hypotheses that
   a proof of type-richness for non-solvable non-virtually-free groups
   must establish.

---

## 6. Reproducibility pointers

- Step-1 checks:
  `scripts/routeA3_step1_audit.py`, `output/routeA3_step1_audit.json`
  (wreath formula 0 violations; multiset collapse; depth marking 16/16;
  `|B_R|/R` counterexample rows; bounded vs full section supports).
- Cover/order/diameter checks:
  `scripts/routeA3_cover_audit.py`, `output/routeA3_cover_audit.json`
  (exact small quotients Grigorchuk/Bellaterra/Basilica/Odometer/C2;
  atlas order bits; grig level-4 ball vs full cycle types; RA9 random
  sanity).
- Finite-group and Bellaterra checks:
  `scripts/routeA3_finite_group_audit.py`,
  `output/routeA3_finite_group_audit.json` (GAP SmallGroups p-group and
  exponent-3 searches; Bellaterra levels 1..12 orders/derived lengths;
  regular-action small examples).
