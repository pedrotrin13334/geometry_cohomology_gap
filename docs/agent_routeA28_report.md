# Route A28 report: Grigorchuk `St(4)<=G''` and `St(5)<=K'` proved; binary candidate full-cycle result (2026-12-17)

Scope: follow-up to Route A27.
Priorities:
(1) tighten the Grigorchuk metabelian upper bound and settle `St(4)<=G''`
and the original `St(r)<=K'` CSP;
(2) all-`n` structural results for `a3_b6433869c4`, `a3_cc0577ec6c`;
(3) Basilica WB-R rate / remaining Route A gate A-O3 structural gaps.

Labels used: **PROVED**, **PROVED (COMPUTATIONAL CERTIFICATE)**,
**COMPUTATIONAL**, **PROVED UNDER HYPOTHESES**, **GOAL / OPEN**.
No shared docs edited; all computations single-threaded and light.

New files (all under `/home/pedro/Documents/code/geometry_cohomology_gap`):
- `scripts/routeA28_grig.py` -> `output/routeA28_grig.json`
- `scripts/routeA28_kprime.py` -> `output/routeA28_kprime.json`
- `scripts/routeA28_candidates.py` -> `output/routeA28_candidates.json`
- this report.

---

## 0. Summary

1. **Grigorchuk `G/G''` and `St(4)<=G''` — PROVED (computational
   certificate + exact finite lower bound).**
   Using the exact Lyndon relation module `K=ker(Z[C2^3]^3 -> Z[C2^3])`
   (rank 17) and the full Fox-derivative module of 10 true relators
   (base FR relators plus first sigma-images, deduplicated), the quotient
   `K/J` has SNF invariants `[1^14,2,2,4]`, order **16**.  Hence
   `|G'/G''|<=16`, so `|G/G''|<=8*16=128`.  The exact level-4 quotient
   has `|G_4/G_4''|=2^(12-5)=128`, forcing
   \[
   |G/G''|=128,\qquad |G'/G''|=16,\qquad St_G(4)\le G''.
   \]
   Since `|G_3/G_3''|=2^(7-1)=64`, `St(3)` is not `<=G''`; **r=4 is
   optimal**.  This corrects A27's looser upper bound 32 (see audit 1).
2. **Original Grigorchuk CSP `St(r)<=K'` (`K` branching index 16) —
   PROVED at optimal r=5.**
   A Reidemeister-Schreier abelianization of `U=Khat/R` (preimage of `K`
   in the 14-relator presentation of `G`, using base + sigma + sigma^2
   true relators) gives 33 nontrivial Schreier generators and SNF rank 33
   with invariants `[1^30,2,4,8]`, order **64**.  Thus `|K/K'|<=64`.
   Exact level-5 data give `|K_5/K_5'|=2^(18-12)=64`, so
   \[
   |K/K'|=64,\qquad |G/K'|=16\cdot 64=1024.
   \]
   Also `|G_5/K_5'|=2^(22-12)=1024`, so the natural surjection
   `G/K' -> G_5/K_5'` is an isomorphism and **`St_G(5)<=K'`**.
   GAP checks show `St(4)` is **not** `<=K_5'` (so `St(4)` is not `<=K'`)
   and `St(3)` is **not** `<=K_4'` (hence all `r<=3` fail).  This is
   distinct from `St(4)<=G''` (which holds) — `St(4)` is not `<=K'`.
3. **Binary candidate `a3_b6433869c4` — PROVED all-`n` infinite order
   of `AB` and `AC` (full `2^n`-cycles for all n).**
   For a binary tree automorphism `g` with root swap and sections
   `(s0,s1)`, `g` is a full `2^n`-cycle on level n iff `phi(g)=s1 s0`
   is a full `2^(n-1)`-cycle.  The mod-2 exponent vector of `phi(w)` is
   `M*(exp(w) mod 2)` for an explicit linear map `M` over `F2^3`
   (summing the two section exponent vectors is invariant under swapping
   sections).  For `a3_b`, the only `v` whose entire `M`-orbit has
   root-swap parity are `(1,1,0)=exp(AB)` and `(1,0,1)=exp(AC)`.
   Hence `ord_n(AB)=ord_n(AC)=2^n` for all n, and both elements have
   **infinite order**.  Finite-level orders/cycles are also computed
   exactly through level 12 (computational).  Solvability / virtual
   freeness / all-`n` `ell_n` / branching remain **OPEN**.
4. **Binary candidate `a3_cc0577ec6c` — PROVED negative all-`n`
   full-cycle statement; classification OPEN.**
   The same parity linear algebra has **no** vector with all iterates
   root-swap, so no element of `a3_cc` acts as a full `2^n`-cycle on every
   level n.  Exact finite orders/cycles are computed through level 12
   (COMPUTATIONAL): at even `n=2m` all six tested orders equal `2^m`;
   at odd `n=2m+1`, `A,C,AB,AC` have order `2^m` and `B,BC` order
   `2^{m+1}`.  Infinite order, solvability, virtual freeness, all-`n`
   `ell` and branching remain **OPEN**.
5. **Basilica WB-R and remaining gate A-O3 — GOAL.**
   `ell_{n+3}>=ell_n+2` (WB-R) remains unproved; only the Route C
   weak-branch inclusion and monotone derived length are known.  Route A
   CSP instances are now all settled (GS3/FG in A27; both Grigorchuk CSPs
   here); the remaining A-O3 structural gaps are the all-`n` D'-NF bound
   and the binary candidate classification / all-`n` `ell` / branching.

---

## 1. Grigorchuk `|G/G''|=128`, `St(4)<=G''`

### 1.1 Relators and abelianization

Let `F=F(a,b,c)`.  Consider the 10 relators

- base: `a^2, b^2, c^2, (bc)^2, (abc)^4, (abcacac)^4`;
- first `sigma`-images with `sigma(a)=a^{-1}ca`, `sigma(b)=bc`,
  `sigma(c)=b` (deduplicated: `sigma(b^2)=(bc)^2`, `sigma(c^2)=b^2`).

All 10 were verified to be identities in the infinite FR group
`GrigorchukGroup` (`bad=0`, exact finite-state `IsOne`).  Let
`R=< <10 relators> >`, `H=F/R`; then `H` surjects onto `G`.
All relators have even exponent vectors and `a^2,b^2,c^2` occur, so the
abelianized relation lattice is exactly `2Z^3` and `H_ab=C2^3`.

### 1.2 Lyndon relation module certificate

Put `Q=H_ab=C2^3`, `S=ker(F->Q)=F'R`.  By the Lyndon/Crowell exact
sequence the relation module `S/[S,S]` embeds via the Fox derivative into
\[
K=\ker\big(d:\mathbb Z[Q]^3\to\mathbb Z[Q]\big),\qquad
d(f_a,f_b,f_c)=f_a(a-1)+f_b(b-1)+f_c(c-1).
\]
`K` is a saturated sublattice of `Z^24` of rank `24-7=17`.  Since
`H'=S/R`, `H''=[S,S]R/R`, we have
\[
H'/H'' \;\cong\; S/([S,S]R)\;\cong\; K/J,
\]
where `J` is the `Z[Q]`-submodule of `K` generated by `D_Q(r)` for the
defining relators `r` (all shifts under `Q` account for conjugation).
Each `D_Q(r)` was checked to lie in `K` (`d(D_Q(r))=0`).  All 8 `Q`-shifts
of the 10 relators give 80 rows of length 24.  Smith normal form of this
`80 x 24` matrix has rank 17 and nonzero invariants

\[
[1^{14},2,2,4],
\]

of product **16**.  Because `Z^24/K` is the free abelian group `I_Q` of
rank 7, the torsion subgroup of `Z^24/J` is exactly `K/J`, so
`|K/J|=16`.  Therefore

\[
|H'/H''|=16,\qquad |H/H''|=|H_ab|\cdot|H'/H''|=8\cdot16=128.
\]

Since `H/H''` surjects onto `G/G''`, we get `|G/G''|<=128`.

### 1.3 Exact finite quotient and conclusion

Exact GAP computations in the infinite FR group (degrees 8 and 16) give

| n | `log2|G_n|` | `log2|G_n'|` | `log2|G_n''|` | `log2|G_n/G_n''|` |
|---|---|---|---|---|
| 3 | 7 | 4 | 1 | 6 |
| 4 | 12 | 9 | 5 | 7 |

The map `G/G'' -> G_n/G_n''` is surjective (`pi_n(G'')=G_n''`), so
`|G/G''|>=|G_4/G_4''|=2^7=128`.  Combined with the upper bound,
`|G/G''|=128` and the kernel of `G/G'' -> G_4/G_4''`, namely
`St(4)G''/G''`, is trivial:
\[
\boxed{St_G(4)\le G''.}
\]
At level 3, `|G_3/G_3''|=2^6=64<128`; if `St(3)<=G''` then the kernel
`St(3)G''/G''` would be trivial, forcing `|G/G''|=64`, contradiction.
Thus `St(3)` is not `<=G''`; **r=4 is optimal**.

---

## 2. Original Grigorchuk CSP `St(5)<=K'`

### 2.1 Setup and Reidemeister-Schreier abelianization

Let `K=BranchingSubgroup(GrigorchukGroup)`; FR gives `Index(G,K)=16`
(checked directly in GAP).  At level 4, `K_4` has order `2^8` and
`G_4` order `2^12`, so `[G_4:K_4]=16`.  Since `K` maps onto `K_4` and
both indices are 16, `K` is exactly the full preimage of `K_4`; in
particular `K` is normal in `G` and contains `St(4)` (finite-level check:
`St4` image in `G_5` lies in `K_5`, and `K_4` is normal in `G_4`).
Consequently membership in `K` is decided at level 4, and
`F/Khat ≅ G/K ≅ G_4/K_4` where `Khat` is the preimage of `K` in `F`.

Take 14 true relators: base FR relators of Grigorchuk plus `sigma` and
`sigma^2` images (deduplicated).  All 14 are verified `IsOne` in the
infinite FR group (`bad=0`).  Let `H=F/R`, `R=< <14 relators> >`.
Then `U=Khat/R` is a subgroup of `H` mapping onto `K`, so
`U_ab -> K/K'` is surjective.

A right transversal `T` of `Khat` in `F` (16 coset representatives,
computed from the level-4 action) gives 48 Schreier generators
`s(t,x)=t x rep(tx)^{-1}`.  For this arbitrary transversal exactly 15 of
the 48 reduce to the empty word in the free group (the identity element);
the remaining 33 nontrivial generators generate `Khat`, which has free
rank `1+16*(3-1)=33`, hence they form a free basis of `Khat`.  Rewriting
the `16*14=224` conjugates `t r t^{-1}` in this 33-element basis and
computing SNF gives

\[
\text{rank}=33,\qquad
\text{invariants}=[1^{30},2,4,8],\qquad |U_{ab}|=64.
\]

Therefore `|K/K'|<=64`.

### 2.2 Exact level-5 data and conclusion

GAP computations at levels 4 and 5 (degrees 16 and 32):

| quantity | `log2` order |
|---|---|
| `G_4` | 12 |
| `K_4` | 8 |
| `K_4'` | 4 |
| `St(3)` image in `G_4` | 5 |
| `G_5` | 22 |
| `K_5` | 18 |
| `K_5'` | 12 |
| `St(4)` image in `G_5` | 10 |

Thus `|K_5/K_5'|=2^{18-12}=64`; since `K_5=pi_5(K)` and
`K_5'=pi_5(K')`, `K/K'` surjects onto `K_5/K_5'`, so `|K/K'|>=64`.
Hence

\[
\boxed{|K/K'|=64,\qquad |G/K'|=|G/K|\cdot|K/K'|=16\cdot64=1024.}
\]

At level 5, `|G_5/K_5'|=2^{22-12}=1024`.  The natural homomorphism
`G/K' -> G_5/K_5'` is surjective (as `pi_5(K')=K_5'`) between groups of
order 1024, hence an isomorphism.  Its kernel is
`St(5)K'/K'`, so `St(5)K'=K'`, i.e.
\[
\boxed{St_G(5)\le K'.}
\]

GAP subgroup checks in the exact level quotients (no infinite-group
membership test):

- `St(4)` image in `G_5` (order `2^10`) is **not** contained in `K_5'`
  (`IsSubgroup(K5prime,St4)=false`).  Hence `St(4)` is not `<=K'`
  (distinguish from `St(4)<=G''` proved in Section 1).
- `St(3)` image in `G_4` (order `2^5`) is **not** contained in `K_4'`
  (order `2^4`; `IsSubgroup=false`), matching A11.  Since
  `St(3)<=St(r)` for `r<=3`, all `r<=3` fail.

Thus the original CSP holds at **optimal r=5**:
`St(5)<=K'`, `St(4)` not `<=K'`.

---

## 3. Binary candidates

### 3.1 Exact recursions and parity criterion

Automata (same convention as A27):
- `a3_b6433869c4`: `A=(B,A)`, `B=(C,B)sigma`, `C=(A,A)sigma`.
- `a3_cc0577ec6c`: `A=(C,B)`, `B=(B,A)sigma`, `C=(B,A)`.

Symbolic first-level decompositions (exact, from the state recursions):

| word | `a3_b` root / sections | `a3_cc` root / sections |
|---|---|---|
| `A` | id / `B,A` | id / `C,B` |
| `B` | swap / `C,B` | swap / `B,A` |
| `C` | swap / `A,A` | id / `B,A` |
| `AB` | swap / `AC,BB` | swap / `BB,CA` |
| `AC` | swap / `AA,BA` | id / `CB,BA` |
| `BC` | id / `BA,CA` | swap / `BB,AA` |

**Full-cycle criterion (PROVED).**  Let `g` be an automorphism of the
binary rooted tree with root swap and sections `s0,s1`.  Then `g` acts as
a single `2^n`-cycle on level n iff `phi(g)=s1*s0` acts as a single
`2^{n-1}`-cycle on level n-1.  Indeed `g^2` preserves the first-level
branches and its restriction to branch 0 is `s1*s0`; `g` alternates
branches, so its orbit has size `2 *` orbit size of `s1*s0`.

**Parity linear algebra (PROVED).**  Let `v=exp(w) mod 2 in F2^3`.
Because swapping the two sections does not change the sum of their
exponent vectors, `exp(phi(w)) mod 2 = M v` where `M` is the linear map
whose columns are the mod-2 sums of the two section exponent vectors of
the generators.  Root swap of a word depends only on its total exponent
vector mod 2 (parity of letters with root swap).  Hence `w` is a full
cycle on every level iff `epsilon(M^k v)=1` for all `k>=0`, where
`epsilon` is the root-swap functional.  By the criterion, this condition
is both necessary and sufficient.

### 3.2 `a3_b6433869c4`: PROVED infinite order of `AB`, `AC`

For `a3_b`, `epsilon(x,y,z)=y+z` (root swaps B,C) and

\[
M:\quad A\mapsto(1,1,0),\quad B\mapsto(0,1,1),\quad C\mapsto(0,0,0).
\]

Exhausting `F2^3`, the only `v` with `epsilon(M^k v)=1` for all `k>=0`
are `(1,1,0)` and `(1,0,1)`.  These are exactly
`exp(AB) mod 2=(1,1,0)` and `exp(AC) mod 2=(1,0,1)`; moreover
`M(1,1,0)=(1,0,1)` and `M(1,0,1)=(1,1,0)`.  Therefore
`phi^k(AB)` and `phi^k(AC)` have root swap for every `k`, and by
induction on the level criterion:
\[
\ord_n(AB)=\ord_n(AC)=2^n\quad\text{for all }n\ge1.
\]
In particular `AB` and `AC` have **infinite order** (**PROVED**).  This
answers the odometer/infinite-order question affirmatively for `a3_b`
without assuming any finite-level pattern.

Exact finite data through level 12 (COMPUTATIONAL, plain Python
permutations up to degree 4096) extends A27:

| n | `ord A` | `ord B` | `ord C` | `ord AB=AC` | `ord BC` | AB cycles |
|---|---|---|---|---|---|---|
| 6 | 16 | 32 | 8 | 64 | 32 | 1 |
| 8 | 64 | 128 | 32 | 256 | 128 | 1 |
| 10 | 256 | 512 | 128 | 1024 | 512 | 1 |
| 12 | 1024 | 2048 | 512 | 4096 | 2048 | 1 |

Thus the patterns `ord_n(A)=2^{n-2}`, `ord_n(B)=2^{n-1}`,
`ord_n(C)=2^{n-3}`, `ord_n(BC)=2^{n-1}` hold through n=12
(COMPUTATIONAL); only `AB/AC` are proved all-n so far.
Solvability, virtual freeness, all-n `ell_n=1+floor(n/2)` and branching
remain **OPEN**.

### 3.3 `a3_cc0577ec6c`: PROVED no all-n full-cycle element; finite pattern

For `a3_cc`, `epsilon(x,y,z)=y` (only B has root swap) and

\[
M:\quad A\mapsto(0,1,1),\quad B\mapsto(1,1,0),\quad C\mapsto(1,1,0).
\]

Exhausting all 8 vectors in `F2^3`, **no** `v` has
`epsilon(M^k v)=1` for all `k>=0`.  By the full-cycle criterion, no
element of `a3_cc` acts as a single `2^n`-cycle on every level n
(**PROVED**).  This does not by itself settle infinite order or
classification.

Exact finite orders through level 12 (COMPUTATIONAL):

| n | `ord A,C,AB,AC` | `ord B,BC` | AB cycles |
|---|---|---|---|
| 6 | 8 | 8 | 14 |
| 8 | 16 | 16 | 34 |
| 9 | 16 | 32 | 58 |
| 10 | 32 | 32 | 94 |
| 11 | 32 | 64 | 152 |
| 12 | 64 | 64 | 240 |

Pattern (COMPUTATIONAL, n<=12): at even `n=2m` all six tested orders
equal `2^m`; at odd `n=2m+1`, `A,C,AB,AC` have order `2^m` and `B,BC`
order `2^{m+1}`.  Infinite order, solvability, virtual freeness,
all-`n` `ell` and branching are **OPEN**.

### 3.4 D'-NF status

Unchanged from A26/A27: `ell_n=1+floor(n/2)` is exact only through
`n=7` (derived length not computed at n>=8 here).  If the linear pattern
persists, `delta(k)=2k` and both candidates are D'-NF-compatible even if
non-solvable/non-VF.  The verdict remains **PROVED UNDER HYPOTHESES
(linear ell pattern all n)**; all-n `ell` is a **GOAL**.

---

## 4. Basilica WB-R and remaining Route A gaps

- **Basilica WB-R (`ell_{n+3}>=ell_n+2`)** remains **GOAL**.  Route C12
  weak branch (`psi(G' cap St(1)) >= G' x G'`) gives monotone ell only;
  no `+2` per 3-level increment was proved (A26 audit).
- **CSP parts of gate A-O3:** now settled for all explicit groups:
  GS3 `St(3)<=G''` and FG `St(3)<=G''=K'` (A27); Grigorchuk
  `St(4)<=G''` and `St(5)<=K'` (A28, optimal r).
- **Remaining A-O3 structural gaps:** all-n D'-NF `delta(k)=O(k^2)`
  along a subsequence excluding virtually free towers; binary candidate
  classification / all-n `ell` / all-n branching.  Honest **GOAL**.

---

## 5. Adversarial audit

1. **A27's order-32 bound and the exact K/J fix — checked.**
   A27 worked in the free `Z[C2^3]`-module `E` on the three basic
   commutators (rank 24) and used only derived `F'`-relation lifts; its
   `Lmat` had rank 14 and it did not quotient by the Lyndon kernel
   `K subset Z[Q]^3` (rank 17) or include all `D_Q(r)`.  The exact
   relation module formula `H'/H''=K/J` uses all relators directly in
   `K`; with the same 10 relators it gives order 16, not 32.  The formula
   was validated on small groups (`D_infinity=<a,b|a^2,b^2>` gives
   `K/J=Z`; adding `[a,b]^2` gives `C2`; `S3` with subgroup `A3` gives
   `U_ab=C3`).  Direction: `H/H''` surjects onto `G/G''`, so the
   computed order is an **upper** bound; finite level 4 supplies the
   matching lower bound 128.  No circularity.
2. **Relator truth checks — exact.**  All 10 relators in Section 1 and
   all 14 relators in Section 2 were tested with `IsOne` in the infinite
   FR group `GrigorchukGroup` (Mealy/FR exact identity test), `bad=0`.
   Only finite subsets of true relators are used; `H` therefore surjects
   onto `G`.
3. **RS presentation audit — caught and fixed trivial generators.**
   For an arbitrary right transversal `T`, there are 48 Schreier
   generators `s(t,x)`; 15 reduce to the identity word in the free group
   and were removed, leaving 33 nontrivial generators (= free rank of
   `Khat`).  Retaining the trivial columns would add spurious free
   `Z`-summands to the abelianized matrix.  With the 33 nontrivial
   generators the matrix is `224 x 33`, rank 33, invariants `[1^30,2,4,8]`,
   order 64.  The method was tested on `H=S3=<a,b|a^2,b^2,(ab)^3>` with
   subgroup `A3`, yielding `U_ab=C3` (3 nontrivial generators, invariant
   `[1,1,3]`) and on the trivial-rank check.
4. **Subgroup `K` identification — checked.**  `Index(G,K)=16` from FR;
   `|G_4:K_4|=2^{12-8}=16`; `K_4` is normal in `G_4`; hence
   `K=pi_4^{-1}(K_4)` and contains `St(4)`.  Cosets/transversal and
   `K_4` (order 256) are exact finite computations.  The 33 nontrivial
   Schreier generators map into `K_4` and generate it (checked), a sanity
   check that the basis is genuine.
5. **Distinguish `St(4)<=G''` from `St(4)<=K'`.**  Section 1 proves
   `St(4)<=G''` (via `|G/G''|=128`).  Section 2 proves `St(5)<=K'` and
   `St(4)` is **not** `<=K'`: at level 5, `pi_5(St(4))` has order
   `2^10` and is not contained in `K_5'=pi_5(K')` (order `2^12`; GAP
   `IsSubgroup=false`).  Since `K'<=G''`, this is consistent and shows
   the original CSP needs r=5, not r=4.  `St(3)` fails for `K'` too
   (level 4 check `pi_4(St3)` order `2^5` not in `K_4'` order `2^4`),
   so r=5 is optimal.
6. **Infinite order proof for `a3_b` — proof audit.**  The criterion
   `g` full-cycle on level n iff `phi(g)=s1 s0` full-cycle on level n-1
   is exact for root-swap binary automorphisms.  The mod-2 map `M` only
   uses the sum of the two section exponent vectors, which is independent
   of which section is `s0`/`s1`; root-swap parity depends only on total
   exponent vector mod 2.  For `a3_b`, the `M`-orbit of `(1,1,0)` is the
   2-cycle `{(1,1,0),(1,0,1)}`, both with `epsilon=1`; hence all iterates
   have root swap and induction gives `ord_n(AB)=ord_n(AC)=2^n` for all
   n.  Direct finite-level cycle counts through n=12 agree (AB/AC single
   cycles), but the proof does not rely on finite data.
   For `a3_cc`, the same exhaustive check shows no admissible `v`;
   this proves only the negative full-cycle statement, **not** finite
   order of elements or solvability.
7. **Finite data are not all-n theorems.**  The level 10-12 order/cycle
   table and the `a3_cc` even/odd order pattern are COMPUTATIONAL only;
   derived lengths are only known through level 7 (A26/A27).  D'-NF
   compatibility remains conditional on the linear `ell` pattern.
8. **CPU budget.**  `routeA28_grig.py` runs in ~2s (GAP degrees <=16);
   `routeA28_kprime.py` uses GAP degrees <=32 (K5' derived subgroup,
   St4 kernel) and Python SNF on a 224x33 matrix; `routeA28_candidates.py`
   uses plain Python permutations up to degree 4096.  All single-threaded,
   nice, short timeouts; no heavy GAP jobs.

---

## 6. Reproducibility pointers

- `scripts/routeA28_grig.py` -> `output/routeA28_grig.json`:
  10 true-relator verification in infinite FR group; Lyndon relation
  module `K/J` SNF (rank 17, `[1^14,2,2,4]`, order 16); exact levels 3-4;
  `|G/G''|=128`, `St(4)<=G''`, optimal r=4.
- `scripts/routeA28_kprime.py` -> `output/routeA28_kprime.json`:
  14 true-relator verification; `Index(G,K)=16`, level-4 `K_4` normal;
  Reidemeister-Schreier 33-generator abelianization order 64; exact
  level-4/5 checks; `|K/K'|=64`, `|G/K'|=1024`, `St(5)<=K'`, r=4 and
  r<=3 failures.
- `scripts/routeA28_candidates.py` -> `output/routeA28_candidates.json`:
  exact section recursions, parity linear maps, all-n full-cycle proofs
  for `a3_b` AB/AC and negative statement for `a3_cc`; exact element
  order/cycle tables through level 12; open classification labels.
- Read-only inputs: `output/routeA27_grig.json`,
  `output/routeA27_candidates.json`, `output/routeA26_results.json`,
  `docs/agent_routeA27_report.md`, FR package
  `GrigorchukGroup`, `BranchingSubgroup`.
