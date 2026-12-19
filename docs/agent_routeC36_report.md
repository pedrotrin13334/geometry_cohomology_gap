# Route C36 report: C-MH2b attempts (C12-3 tower obstruction at depth 3, tree-wreath outer-fusion absorption, and `Q_s` lower-central sharpness)

Date: 2026-12-18. Scope: Route C36 on gate C-MH2b. Light single-threaded
computations only (GAP degree <= 27–? permutation groups with no packages;
orders 81, 177147, 512, 2048, 8192). No shared docs edited. Files: only
this report; no scripts or output JSON created (scratch GAP inputs were
under `/tmp`).

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** /
**COMPUTATIONAL CERTIFICATE** / **GOAL**.

Notation as in C12/C13/C33: `G_n` level quotients, `N=Q'`, `N'=Q''`,
lower central series `gamma_1(Q)=Q`, `S_j=gamma_j\gamma_{j+1}`,
`B_j=min(|N'|,|gamma_{j+2}|)`, `o_N=[Q:N C_Q(N)]`.

---

## 1. Attempt 1: all-`e`/tower realization of the C12-3 depth-2 `p=3,m=3` example

### 1.1 Audit correction of the C33 ternary Basilica depth-3 computation — COMPUTATIONAL CERTIFICATE

C33 tested the ternary Basilica recursion
`a=(1,1,b)sigma`, `b=(1,1,a)` with `sigma=(1 2 3)`, and reported depth-3
order `3^11` but derived order `|G_3'|=3^4=81`. Direct GAP computation on
the degree-27 permutation generators (no packages, `gap -q -A`) gives:

| level | `|G_n|` | `|G_n'|` | `|G_n''|` | `G_n` abelian invariants | class | lower-central factor orders |
|---|---|---|---|---|---|---|
| `n=2` | `3^4=81` | `3^2=9` | 1 | `[3,3]` | 3 | `[3^2,3,3]` (wreath `W_2`) |
| `n=3` | `3^11=177147` | `3^8=6561` | `3^3=27` | `[3,9]` | 9 | `[3^3,3,3,3,3,3,3,3,3]` |

For `n=3`, the lower-central size list is
`[3^11,3^8,3^7,3^6,3^5,3^4,3^3,3^2,3,1]`
and `|G_3''|=27 !=1`. Thus the line `|G_3'|=3^4=81` in
`docs/agent_routeC33_report.md` is incorrect; the correct value is
`|G_3'|=3^8=6561`, which **equals** `|(C_3 wr C_9)'|=3^8`. The C33
qualitative conclusion that `G_3` is not `C_3 wr C_9` remains true, but the
obstruction is different: `(C_3 wr C_9)'` is abelian (a subspace of the
abelian base `V`, C33-1), whereas `G_3'` is nonabelian (`G_3''` has order
27).

### 1.2 C36-1 (No extension through the ternary Basilica to C12-3 at `e=2`) — PROVED

The C12-3 group at `p=3,m=9` has `Q=W_3 rtimes C_2`,
`W_3=C_3 wr C_9`, `Q'=W_3`, `Q''=W_3'`, and `W_3''=1` (C33-1). Hence
`Q''` is abelian. For any root-transposition tree automorphism `t`
normalizing `G_3`, the group `<G_3,t>` has derived subgroup at most `G_3`;
if `<G_3,t>'=G_3` then its second derived subgroup is `G_3'`, which is
nonabelian. It therefore cannot be isomorphic to the C12-3 group for
`e=2` (where the second derived subgroup is abelian). In particular the
C33 depth-2 finite-state realization (`p=3,m=3`) does not extend along the
same ternary Basilica automaton to `e=2`, independently of the failure of
the five natural states at depth 3.

**Scope / audit.** This is a negative result only for the ternary
Basilica automaton (the natural extension of C33's depth-2 example). It is
not an obstruction for all finite-state automata: another finite-state
group could still realize the C12-3 family for all `e`, and the depth-2
order-162 certificate itself is unaffected. All-`e` realization (or a
general finite-state obstruction) remains **GOAL**.

---

## 2. Attempt 2: chief-layer product / class-function tuple controlling collision and outer fusion

### 2.1 C36-2 (Tree-wreath orbit lemma) — PROVED

Let `W_{m,r}=S_m wr ... wr S_m` (`r` factors) act on the `m^r` leaves of a
complete `m`-ary tree of depth `r`. For `q>=2` colors define
\[
A_{m,0}(q)=q,\qquad
A_{m,r+1}(q)=\binom{A_{m,r}(q)+m-1}{m}.
\tag{1}
\]
Then `W_{m,r}` has exactly `A_{m,r}(q)` orbits on `q`-colorings of the
`m^r` leaves. In particular, for `q=2`,
\[
A_{m,1}(2)=m+1,\qquad
\lim_{r\to\infty}\frac{\log A_{m,r}(2)}{m^r}
=c_m:=\frac{1}{m}\left(\log(m+1)-\frac{\log(m!)}{m-1}\right)>0.
\tag{2}
\]
Explicitly `c_m >= log(1+1/m)/m`: `m! <= m^{m-1}` gives
`log(m!)/(m-1) <= log m < log(m+1)`.

For `m=2`, `c_2=(log 3-log 2)/2=0.202733` nats (`0.29248` bits) per
leaf-coordinate; for `m=3`,
`c_3=(log 4-(log 6)/2)/3=0.163471` nats (`0.23584` bits).

Proof. Quotienting by the base `S_m^m` leaves an ordered `m`-tuple of
`W_{m,r-1}`-orbits, and the top `S_m` permutes the `m` tuple entries, so
the number of orbits is the number of multisets of size `m` from
`A_{m,r-1}` types, namely (1). Since
`binom(A+m-1,m)=A^m/m! (1+O(1/A))` and `A_{m,r}->\infty`, writing
`b_r=log A_{m,r}` gives `b_{r+1}=m b_r-\log(m!)+o(1)`; solving the
linear recurrence yields (2). QED.

Any subgroup `T<=W_{m,r}` has at least `A_{m,r}(q)` orbits on the same
coloring set (shrinking the group only refines the orbit partition).

### 2.2 C36-3 (Outer-fusion absorption in a tree-aligned chief layer) — PROVED UNDER HYPOTHESES

Let `Q` be a finite quotient of an `m`-ary tree automorphism group and let
`B` be a ball subset. Suppose a chief layer `K` of `H=Q/N_i` is:

- either `K ~= S^k` for a nonabelian simple `S`, or `K ~= F_p^k`;

- the `k=m^r` coordinates of `K` are identified with the leaves of an
  `r`-level `m`-ary tree so that conjugation by `Q` permutes the
  coordinates through a subgroup `T<=W_{m,r}` (while coordinatewise
  automorphisms may act by `Out(S)` or `F_p^x`);

- with `L_i=pi_{Q/N_i}(B) cap K`, the layer `L_i` contains a product
  subset `prod_{u} A_u` in which each coordinate meets `q=2` colors
  invariant under the coordinatewise automorphism action: for `S^k`, the
  trivial `S`-class plus (some classes of) one fixed nonidentity
  `Out(S)`-orbit; for `F_p^k`, `0` and a nonzero scalar orbit.

Then the number `c_i` of `H`-classes contained in `K` and meeting `L_i`
satisfies
\[
c_i \ge A_{m,r}(2)
=\exp\bigl(c_m m^r+o(m^r)\bigr),
\tag{3}
\]
with `c_m>0` from (2). In particular, if `k=m^r=Omega(R)` along a tower
with ball radius `R`, this yields an exponential chief-layer class term
`E_cl^Q(B) >= 1+(c_i-1) >= e^{cR-o(R)}` **without any estimate on the
outer fusion index `o_i`** (it may be exponential).

Proof. Internal `K`-classes of `S^k` are coordinate `S`-class tuples (the
abelian `F_p^k` case is coordinatewise values). Because the two colors
per coordinate are unions of coordinatewise automorphism orbits, every
`H`-orbit projects in the color abstraction to a `T`-orbit on binary
leaf-colorings. Distinct `T`-orbits remain distinct `H`-classes, so
`c_i` is at least the number of `T`-orbits, which by C36-2 is at least
`A_{m,r}(2)`. The telescoping chief-series bound (Theorem 67/Lemma 35)
then gives the final inequality. QED.

**Sharp reduction.** C36-3 replaces the C3 product criterion's
`log o_i=o(R)` requirement by pure tree structure: even maximal
tree-automorphism fusion (`W_{m,r}`) leaves an exponential number of
orbits on binary colorings. Thus for non-solvable/tree-aligned chief
layers, C-MH2b has only one remaining input: a **ball-addressable product
cube** in some layer with at least two Out-invariant colors per coordinate.

**Audit / limits.**
1. If the coordinate permutation image is the full symmetric group
   `Sym(k)` instead of a tree-wreath subgroup, then binary colorings have
   only `k+1` orbits (polynomial), so tree alignment is essential. No
   general proof that a chief layer of an arbitrary automaton quotient is
   tree-aligned at a single level has been supplied; this remains a
   hypothesis.
2. The named branch towers Basilica/Grigorchuk/GS3 have `2`- or `3`-group
   level quotients. In a finite `p`-group every minimal normal subgroup is
   central of order `p`, so nonabelian `S^k` chief factors do not occur;
   the tree-wreath lemma does not address their nonabelian/collision gap
   (which remains in the commutator / lower-central / collision
   machinery). C36-3 is relevant to the general finite-state theorem
   where non-`p` root groups produce simple sections; no claim is made
   for the branch towers' chief factors.
3. The product subset is a strong addressability hypothesis; no
   construction of it from short words is proved here. Collision moments
   and class-function tuples are not needed once (3) holds, but they also
   cannot manufacture the product cube.

Thus C-MH2b is sharply reduced, not closed.

---

## 3. Attempt 3: deep strata and exponential inner defect with `o_{Q'}=8`

### 3.1 C36-4 (Exact lower-central profile of `Q_s=D_{2^s} wr C_2`) — PROVED; GAP certificate

Let `s>=4`, `H=D_{2^s}=<r,s_0 | r^{2^{s-1}}=1, s_0^2=1, s_0 r s_0=r^{-1}>`,
`Q_s=H wr C_2`, `N=Q_s'`. C33-2 proved
`|Q_s|=2^{2s+1}`, `|N|=2^{2s-2}`, `|N'|=2^{2s-5}`,
`o_N=8`, `max_{x in N}|x^N|=|N'|`. The full lower-central series has
\[
|\gamma_1/\gamma_2|=8,\quad
|\gamma_2/\gamma_3|=4,\quad
|\gamma_3/\gamma_4|=2,\quad
|\gamma_k/\gamma_{k+1}|=2\ (4\le k\le 2s-2),
\tag{4}
\]
with `gamma_{2s-1}=1` and nilpotency class `2s-2`. Equivalently
`|gamma_1|=2^{2s+1}`, `|gamma_2|=2^{2s-2}`, `|gamma_3|=2^{2s-4}`,
`|gamma_4|=2^{2s-5}`, and
`|gamma_k|=2^{2s-1-k}` for `4<=k<=2s-1`. In particular
\[
M_{\rm lc}:=\max_j|\gamma_j/\gamma_{j+1}|=8
\tag{5}
\]
is **independent of `s`**, while `|Q_s''|=|N'|=2^{2s-5}` is exponential
in `s`, and `[Q_s:N']=|Q_s|/|N'|=64` is constant.

Proof sketch. Write `c=r^2` (order `m=2^{s-2}`), `H'=<c>`. Modulo
`H'xH'`, `N` is generated by `A=(r^{-1},r)` and `B=(s_0,s_0)`; direct
commutator computation gives `gamma_3=[Q_s,N]=H'xH'` (order `m^2`),
`gamma_4=[Q_s,gamma_3]={(c^a,c^b):a+b even}` (order `m^2/2`), and each
further commutator with `[Q_s, -]` halves the order: conjugation by
`(s_0,1)` doubles exponents and conjugation by `tau` subtracts swapped
coordinates, so `|gamma_k|=m^2/2^{k-3}=2^{2s-1-k}` for `k>=4` until
`gamma_{2s-1}=1`. GAP (`gap -q -A`) independently gives:
`s=4`: LCS sizes `[2^9,2^6,2^4,2^3,2^2,2^1,1]`;
`s=5`: `[2^11,2^8,2^6,2^5,2^4,2^3,2^2,2,1]`;
`s=6`: `[2^13,2^10,2^8,2^7,2^6,2^5,2^4,2^3,2^2,2,1]`,
matching (4). (C33's order-512 LCS list is consistent with this.)

### 3.2 C36-5 (C12-1 stratified screen is only `O(s)` on `Q_s`) — PROVED

For `Q_s` with `N=Q_s'`, `N'=Q_s''=gamma_4`, the C12-1 stratum bound is
\[
\sum_{j\ge2}\frac{|L\cap S_j|}{B_j},\qquad
B_j=\min(|N'|,|\gamma_{j+2}|).
\]
Using `|L cap S_j| <= |gamma_j|`:
- `j=2`: `B_2=|N'|=2^{2s-5}`, ratio `<=|gamma_2|/B_2=8`;
- `j=3`: `B_3=|\gamma_5|=2^{2s-6}`, ratio `<=|gamma_3|/B_3=4`;
- `4<=j<=2s-3`: `B_j=|\gamma_{j+2}|`, ratio `<=|\gamma_j|/|\gamma_{j+2}|=4`;
- `j=2s-2`: `B_j=1`, ratio `<=|\gamma_{2s-2}|=2`.

Hence for **any** ball subset `L subset N`,
\[
\sum_{j=2}^{2s-2}\frac{|L\cap S_j|}{B_j}\ \le\ 8s-10.
\tag{6}
\]
If `s=Theta(R)` (the critical scale when `log|Q_s|=Theta(R)`), the C12-1
stratified lower bound is at most `O(R)=exp(o(R))`, even though
`|N'|=2^{2s-5}` and the maximum inner class size are exponential in `s`.
This is consistent with C16-2's hypothesis `log M_lc=o(R)` (here
`M_lc=8`), but shows quantitatively that exponential inner defect and
`o_{Q'}=8` do **not** force an exponential stratified C12-1 term.

**Consequence.** Any deep-strata closure of C-MH2b must use strictly more
than global lower-central factor sizes / inner defect: either a single
exponential lower-central factor in an actual tower (not merely
exponential `|N'|`) or finer ball-local class distribution outside the
C12-1 sum. Q_s is an abstract finite-`2`-group family demonstrating that
no global inequality based only on `o_{Q'}`, `[Q:Q'']`, and `M_lc` can
imply exponential stratified classes. Whether Q_s (or C12-3) can occur as
a finite-state level quotient remains **GOAL**.

---

## 4. Status summary, adversarial audit, and open remainder

**PROVED**
- C36-1: ternary Basilica depth-3 quotient cannot be the C12-3
  `p=3,m=9` derived layer (its derived subgroup is nonabelian), so the
  C33 depth-2 automaton does not extend along the same group to `e=2`.
- C36-2: exact orbit counts of iterated symmetric wreath `W_{m,r}` on
  colorings, with positive exponential rate `c_m>0`.
- C36-3 (under hypotheses): a ball-addressable two-color product cube in
  a tree-aligned chief layer yields exponential chief-layer classes with
  **no** outer-fusion estimate; `o_i` may be exponential.
- C36-4/C36-5: exact lower-central profile of `Q_s`; `M_lc=8` constant
  while `|Q_s''|` is exponential; the C12-1 stratified bound is at most
  `8s-10` even on the full layer.

**COMPUTATIONAL CERTIFICATE**
- GAP degree<=81/no-package checks of the ternary Basilica `n=2,3`
  derived/lower-central data (correcting C33's `|G_3'|` value), and of
  `Q_s` lower-central sizes for `s=4,5,6`.

**Audit points**
1. The C33 report's `|G_3'|=3^4` is wrong; `|G_3'|=3^8`, and the
   non-isomorphism with `C_3 wr C_9` uses derived length
   (`G_3''` order 27 vs `W_3''=1`), not derived order. This correction
   does not alter the C33 qualitative conclusion.
2. C36-1 is not a general finite-state obstruction; only the ternary
   Basilica extension is excluded.
3. C36-3 assumes tree alignment and a product cube; neither is proved
   from a generic automaton. Full `Sym(k)` coordinate fusion collapses
   binary colorings to `k+1` orbits, so alignment is essential. For
   `p`-group branch towers the chief factors are central order `p`, so
   C36-3 does not address their nonabelian collision term.
4. C36-5 bounds only the C12-1 lower-bound expression; it does not bound
   the true class number `d_N(L)` from above, which can be larger. It
   refutes any *global-factor-only* attempt to force the C12-1 term to be
   exponential.
5. No heavy computation was used; all exact groups were of degree <=81
   and order <=177147 for a single level-3 group, with lower-central runs
   of order <=8192 for `Q_s`.

**Exact open remainder (C-MH2b)**
1. All-`e` finite-state realization (or general obstruction) for the
   C12-3 `o_{Q'}=2` family and for `Q_s`/C33-2 `o_{Q'}=8` family.
2. For non-`p`/non-solvable tree quotients: prove the tree-aligned chief
   layer hypothesis and a ball-addressable two-color product cube of
   size `m^r=Omega(R)` (C36-3), or construct a counterexample.
3. For `p`-group branch towers (Basilica/Grigorchuk/GS3): prove an
   exponential lower-central factor / deep-stratum ball mass or a
   collision second-moment bound; C36-5 shows inner-defect size alone is
   insufficient. H2/H2-o and C-MH1' remain open as before.

No shared docs edited. C-MH2b remains **OPEN**.
