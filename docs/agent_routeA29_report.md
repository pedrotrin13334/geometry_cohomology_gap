# Route A29 report: binary candidates infinite order, Z^2 and non-virtual-freeness proved; Basilica level 8 and projection reduction; D′-NF status (2026-12-17)

Scope: follow-up to Route A28.
Priorities:
(1) classify binary candidates `a3_b6433869c4`, `a3_cc0577ec6c`
(infinite order, solvability, virtual freeness, all-`n` `ell_n`,
branching);
(2) Basilica WB-R rate `ell_{n+3} >= ell_n + 2`;
(3) all-`n` D′-NF general `delta(k)=O(k^2)` along non-virtual-free
subsequences / remaining gate A-O3.

Labels used: **PROVED**, **PROVED (COMPUTATIONAL CERTIFICATE)**,
**COMPUTATIONAL**, **PROVED UNDER HYPOTHESES**, **GOAL / OPEN**.
No shared docs edited. All computations single-threaded, `nice -n 10`,
short timeouts.

New files (under `/home/pedro/Documents/code/geometry_cohomology_gap`):
- `scripts/routeA29_candidates.py` -> `output/routeA29_candidates.json`
- `scripts/routeA29_basilica.py` -> `output/routeA29_basilica.json`
- `scripts/routeA29_dnf.py` -> `output/routeA29_dnf.json`
- this report.

---

## 0. Summary

1. **`a3_cc0577ec6c`: exact order recurrences, infinite-order
   elements, `Z^2` subgroup, NOT virtually free — PROVED.**
   The element `S = B C^{-1}` is the *pure root swap* (root swap and
   trivial sections), so `S^2=1` exactly.  With `h=CA^{-1}` and
   `p=AB^{-1}`, exact symbolic sections give
   \[
   h=(S,p)\quad(\text{no root swap}),\qquad
   p\ \text{root swap},\quad s_1s_0=h .
   \]
   Hence with `E_n(x)=log_2 ord_n(x)`:
   `E_n(h)=E_{n-1}(p)` (`n>=2`) and `E_n(p)=1+E_{n-1}(h)`, with
   `E_1(h)=0,E_2(h)=1`.  Therefore
   \[
   \boxed{\ord_n(h)=2^{\lfloor n/2\rfloor},\qquad
   \ord_n(p)=2^{\lceil n/2\rceil}\quad(n\ge1),}
   \]
   so `h` and `p` have **infinite order**.  The word
   `w = A S C^{-1} S = A B C^{-2} B C^{-1}` has sections `(h,1)`, so
   `ord_n(w)=2^{floor((n-1)/2)}` and `S w S` has sections `(1,h)`.
   The subgroup `<w, S w S>` is isomorphic to `Z^2`; hence
   **`a3_cc0577ec6c` is NOT virtually free (PROVED)**.
   The projection of `St(1)` onto branch 0 contains `C` (from `A`),
   `B` (from `C`) and `A` (from `B^2 C^{-1}`), hence equals `G`;
   thus `G` is self-replicating and **level-transitive on every
   level (PROVED)**.
   Solvability and all-`n` `ell_n` remain **OPEN**.

2. **`a3_b6433869c4`: generalised full-cycle theorem, exact orders,
   `Z^2` subgroup, NOT virtually free — PROVED.**
   Route A28's parity/full-cycle argument applies to **every word**
   whose mod-2 exponent vector is `(1,1,0)` or `(1,0,1)`, not just
   `AB,AC`.  In particular `p=BA^{-1}` (parity `(1,1,0)`) and
   `q=CA^{-1}` (parity `(1,0,1)`) are single `2^n`-cycles all `n`.
   The supported word `wb = A B^{-1} A C^{-1}` has sections `(hb,1)`
   with `hb=BC^{-1}`, and `hb=(p,q)` (root no swap).  Hence
   \[
   \ord_n(hb)=2^{n-1}\ (n\ge2),\qquad
   \ord_n(wb)=2^{\max(n-2,0)}\quad\text{for all }n,
   \]
   so `hb,wb` have **infinite order (PROVED)**.  Conjugating `wb` by
   the root-swap generator `B` gives an infinite-order element
   supported on the other subtree, and `<wb, B wb B^{-1}> ~= Z^2`.
   Hence **`a3_b6433869c4` is NOT virtually free (PROVED)**.
   Self-replicating/level-transitive on all levels is proved as for
   `a3_cc`.  Solvability and all-`n` `ell_n` remain **OPEN**.

3. **Binary candidates finite data extended to `n=8,9` — COMPUTATIONAL.**
   Exact GAP degree-256/512 computations now give
   `ell_n = 1+floor(n/2)` through `n=9` for both candidates
   (logs at `n=8`: `[90,87,77,56,16,0]` for b and
   `[92,87,76,51,16,0]` for cc; at `n=9`: `[176,173,161,136,80,0]`
   and `[178,173,160,127,68,0]`).  This is a finite extension to
   `n=9`, not an all-`n` proof.  If the pattern persisted, both groups
   would have `delta(k)=2k` and be D′-NF-compatible.

4. **Basilica WB-R: exact level 8 data + new projection reduction;
   rate still GOAL.**
   Exact GAP level-8 derived series:
   `[174,166,156,134,96,16,0]`, so `ell_8=6`, giving
   `ell = 1,2,2,3,4,4,5,6` for `n=1..8` and confirming WB-R on
   `n=1..5` (the new instance `n=5 -> 8` is `4+2=6`).  The data match
   the exact candidate formula `ell_n=ceil(2n/3)` (COMPUTATIONAL).
   **Exact reduction (PROVED implication):** let `P_n=pi_0(B_n')` be
   the first-branch section projection of `B_n'`.  Since
   `B_n' <= St(1)`, `P_n` is a quotient of `B_n'`, so
   `ell_n = 1+ell(B_n') >= 1+ell(P_n)`.  If one proves
   \[
   \ell(P_n)\ \ge\ \Big\lceil\frac{2n-3}{3}\Big\rceil
   \quad\text{for all }n\ge4,
   \]
   then `ell_n >= ceil(2n/3)` (in fact equality) and WB-R follows.
   The finite values `n=4..7` satisfy this bound (`ell(P_n)=2,3,3,4`),
   but the all-`n` bound is **GOAL / OPEN**.

5. **All-`n` D′-NF general / remaining A-O3 — GOAL.**
   No new proof.  Exact reductions RA29/RA30/RA36 remain; new Route
   A29 input: both binary candidates are now proved non-virtually-free,
   so if non-solvable they lie in the D′-NF target class; finite
   `ell_n=1+floor(n/2)` through `n=9` gives `delta=2k` only
   piecewise.  Basilica WB-R reduction above is recorded.  General
   D′-NF remains **OPEN**.

---

## 1. Binary candidates

### 1.1 `a3_cc0577ec6c` exact proof

Automaton: `A=(C,B)`, `B=(B,A)sigma`, `C=(B,A)` (sections at inputs
0,1; multiplication convention as in A28, `(gh)_i = g_{sigma_h(i)} h_i`).

**Pure root swap.** Let `S = B C^{-1}`.  Symbolic decomposition gives

| word | root | sections |
|---|---|---|
| `S=Bc` | swap | `1 , 1` |
| `S^2` | trivial | `1 , 1` |
| `h=Ca` | trivial | `S , p` (`p=Ab=AB^{-1}`) |
| `p=Ab` | swap | `s_0=Ba`, `s_1=Cb`, with `s_1 s_0=Ca=h` |
| `w=ABccBc` | trivial | `h , 1` |
| `S w S` | trivial | `1 , h` |

(Here lowercase denotes inverse.)  `S` is therefore the pure root swap
and `S^2=1` is an exact identity in `Aut(T)` (both sections reduce to
the identity).  All assertions are checked with exact free-word section
recursion in `scripts/routeA29_candidates.py`.

**Order recurrence (PROVED).** For a binary tree automorphism `g` on
level `n`:
- if `g` has trivial root permutation with sections `s_0,s_1`, then
  `ord_n(g)=lcm(ord_{n-1}(s_0),ord_{n-1}(s_1))`;
- if `g` has root swap, then `ord_n(g)=2*ord_{n-1}(s_1 s_0)`
  (since `g^2` has sections `s_1s_0, s_0s_1`, which are conjugate).

For `h=(S,p)` and `p` root-swap with `s_1s_0=h`, put
`E_n(x)=log_2 ord_n(x)`.  Since `S` has order 2 on every `n>=1`,
`E_m(S)=1` for `m>=1`; and `E_1(p)=1`,
`E_{m}(p)=1+E_{m-1}(h)` for `m>=2`.  Then for `n>=2`,
\[
E_n(h)=\max(E_{n-1}(S),E_{n-1}(p))=E_{n-1}(p)=1+E_{n-2}(h)
\]
(the middle equality uses `E_{n-1}(p)>=1`).  Base values
`E_1(h)=0`, `E_2(h)=1` solve to
\[
E_n(h)=\lfloor n/2\rfloor,\qquad
E_n(p)=1+\lfloor (n-1)/2\rfloor=\lceil n/2\rceil
\quad(n\ge1).
\]
Hence `ord_n(h)=2^{floor(n/2)}`, `ord_n(p)=2^{ceil(n/2)}`.
In particular level orders are unbounded, so **`h` and `p` have
infinite order (PROVED)**.

**Supported infinite-order element and `Z^2` (PROVED).**
`w = A S C^{-1} S = A B C^{-2} B C^{-1}` has sections `(h,1)` and
trivial root.  Thus `ord_n(w)=ord_{n-1}(h)=2^{floor((n-1)/2)}` for
`n>=2` (and `1` at `n=1`).  Conjugating by the pure swap `S` gives
`S w S` with sections `(1,h)`.  Both elements are in `G`, commute
(supported on disjoint subtrees) and if `w^a (S w S)^b=1`, restriction
to branch 0 gives `h^a=1` and branch 1 gives `h^b=1`; as `h` is
infinite order, `a=b=0`.  Therefore
\[
\langle w,\ S w S\rangle\ \cong\ \mathbb Z^2 \le G.
\]
A virtually free group has a finite-index free subgroup; if it
contained `Z^2`, the intersection with that free subgroup would be a
finite-index (rank 2) free abelian subgroup of a free group, which is
impossible.  Hence **`a3_cc0577ec6c` is NOT virtually free (PROVED)**.

**Self-replicating and level-transitive all `n` (PROVED).**
Let `pi_0: St_G(1) -> G` be the section homomorphism at branch 0.
The elements `A,C,B^2` lie in `St_G(1)` and have branch-0 sections
`C`, `B`, `AB` respectively (`B^2=(AB,BA)`).  Hence `pi_0(St_G(1))`
contains `C`, `B`, and `AB*B^{-1}=A` (from `B^2 C^{-1}`); therefore
`pi_0(St_G(1))=G`.  Since `G` is transitive on level 1 (via the root
swap `B`) and `pi_0(St(1))=G`, induction gives transitivity on every
level: to map `0u` to `0v` use a lift in `St(1)` of an element sending
`u` to `v`; then use a root-swap element to reach branch 1.  Thus
`G` is **level-transitive on all levels**.  Together with the
non-virtually-free proof this matches the finite-level observations
and strengthens them to all `n`.

**Finite-level order check (COMPUTATIONAL).** The script checks the
formulas against exact permutation orders through level 10:
`ord_n(h)=2^{floor(n/2)}`, `ord_n(p)=2^{ceil(n/2)}`,
`ord_n(w)=ord_n(SwS)=2^{floor((n-1)/2)}` all pass.  The all-`n`
statement rests on the symbolic proof, not on the finite check.

### 1.2 `a3_b6433869c4` exact proof

Automaton: `A=(B,A)`, `B=(C,B)sigma`, `C=(A,A)sigma`.

**Generalised full-cycle theorem (PROVED).**  A28 proved that for a
binary tree word `g` with root swap and sections `s_0,s_1`, `g` is a
full `2^n`-cycle on level `n` iff `s_1s_0` is a full `2^{n-1}`-cycle,
and that the mod-2 exponent vector of the section product satisfies
`exp(s_1s_0) mod 2 = M exp(g) mod 2` for the linear map
`M: F_2^3 -> F_2^3` with columns
`A->(1,1,0), B->(0,1,1), C->(0,0,0)` (the section-sum invariant).
Root-swap parity is the functional `eps(x,y,z)=y+z`.  Therefore the
A28 argument applies to **any word `g`** with exponent parity `v` such
that `eps(M^k v)=1` for all `k>=0`.  Exhausting `F_2^3`, the only such
vectors are `(1,1,0)` and `(1,0,1)`.  Consequently every word of
`G` whose exponent parity is `(1,1,0)` or `(1,0,1)` acts as a single
`2^n`-cycle on every level (hence has infinite order).  In particular:
\[
p=BA^{-1}\quad(\text{parity }(1,1,0)),\qquad
q=CA^{-1}\quad(\text{parity }(1,0,1))
\]
are full `2^n`-cycles all `n`, so `ord_n(p)=ord_n(q)=2^n`.

**Supported element and exact orders (PROVED).**  Set
`wb = A B^{-1} A C^{-1}` and `hb = B C^{-1}`.  Exact symbolic
sections:
\[
wb=(hb,1)\quad(\text{root trivial}),\qquad
hb=(p,q)\quad(\text{root trivial}).
\]
Hence for `n>=2`,
`ord_n(hb)=lcm(ord_{n-1}(p),ord_{n-1}(q))=2^{n-1}` (and `1` at `n=1`),
and `ord_n(wb)=ord_{n-1}(hb)=2^{\max(n-2,0)}` (value `1` at `n<=2`,
`2^{n-2}` for `n>=3`).  Thus `hb` and `wb` have **infinite order
(PROVED)**.

**`Z^2` and non-virtual-freeness (PROVED).**  Conjugating `wb` by the
root-swap generator `B` yields `B wb B^{-1}` with trivial root and
sections `(1,k)` for a nontrivial (indeed infinite-order, conjugate)
section `k`.  It commutes with `wb` and acts on the other subtree.
For the same disjoint-support reason as in Section 1.1,
`<wb, B wb B^{-1}> ~= Z^2`.  Hence **`a3_b6433869c4` is NOT virtually
free (PROVED)**.

**Self-replicating / level-transitivity (PROVED).**  In
`St_G(1)` we have `A`, `wb`, and `BC`.  Their branch-0 sections are
`B`, `B C^{-1}`, and `B A`.  The subgroup generated by these contains
`B`, then `C`, then `A`; so `pi_0(St_G(1))=G`.  As in Section 1.1,
root transitivity (`B` swaps) plus `pi_0(St(1))=G` implies
level-transitivity on every level.

**Finite check (COMPUTATIONAL).**  Exact permutation orders through
level 10 match all displayed formulas; broadened full-cycle words
`BA^{-1}`, `CA^{-1}`, `AB^3` are single cycles on levels 1..10.

### 1.3 New finite `ell_n` data through level 9

Exact GAP computations (degree 256 and 512, `nice -n 10`, per-level
derived series up to trivial) give:

| group | n=8 logs `|G|,|G'|,|G''|,...` | ell_8 | n=9 logs | ell_9 |
|---|---|---|---|---|
| `a3_b6433869c4` | `[90,87,77,56,16,0]` | 5 | `[176,173,161,136,80,0]` | 5 |
| `a3_cc0577ec6c` | `[92,87,76,51,16,0]` | 5 | `[178,173,160,127,68,0]` | 5 |

Together with prior levels this gives `ell_n = 1+floor(n/2)` for
`n=1..9` for both groups.  This is **COMPUTATIONAL** (exact finite
quotients), not an all-`n` theorem.  Note `ell_8=5, ell_9=5` matches
the linear pattern `1+floor(n/2)`.

### 1.4 Classification status after Route A29

| item | `a3_b6433869c4` | `a3_cc0577ec6c` |
|---|---|---|
| infinite order | PROVED (A28 AB/AC; broader parity theorem and explicit `p,q,hb,wb` here) | PROVED (`h,p,w` exact orders) |
| not virtually free | PROVED (`Z^2` subgroup) | PROVED (`Z^2` subgroup) |
| level-transitive all `n` | PROVED (self-replicating) | PROVED (self-replicating) |
| all-`n` full-cycle element | PROVED (many parity-admissible words) | PROVED NEGATIVE (A28) |
| solvability | OPEN | OPEN |
| all-`n` `ell_n=1+floor(n/2)` | OPEN (COMPUTATIONAL n<=9) | OPEN (COMPUTATIONAL n<=9) |
| all-`n` branching | OPEN beyond explicit first-level `(h,1),(1,h)` copies | OPEN beyond explicit first-level `(h,1),(1,h)` copies |

**Do not overstate.**  We proved first-level supported copies
`(h,1),(1,h) in psi(G)` and `Z^2`; we did **not** prove rigid vertex
stabilizers are nontrivial at all vertices (full weak branching) or
solvability/non-solvability.  The finite `ell` pattern is not a proof.

---

## 2. Basilica WB-R

### 2.1 Symbolic identities

Using the Basilica recursion `a=(1,b)sigma`, `b=(1,a)` and exact
free-word section calculation, all C12 identities verify:
\[
c=[a,b]=(b a b^{-1}, a^{-1}),\qquad
d=[a^2,b]=(1,c^{-1}),
\]
\[
a^{-1} d a=(c^{-1},1),\qquad
a^{-1} c a=(a^{-1},a),\qquad
a^2=(b,b),\quad b=(1,a).
\]
Recorded in `output/routeA29_basilica.json`
(`c12_identities_verified`).

### 2.2 Exact level 8 derived series (COMPUTATIONAL)

GAP degree-256 derived series (new; prior routes stopped at level 7):

| n | `|B_n|` log and derived logs | ell_n |
|---|---|---|
| 1 | `[1,0]` | 1 |
| 2 | `[3,1,0]` | 2 |
| 3 | `[6,3,0]` | 2 |
| 4 | `[12,8,4,0]` | 3 |
| 5 | `[23,18,12,2,0]` | 4 |
| 6 | `[45,39,32,18,0]` | 4 |
| 7 | `[88,81,72,54,32,0]` | 5 |
| 8 | `[174,166,156,134,96,16,0]` | 6 |

Thus `ell_n = 1,2,2,3,4,4,5,6` for `n=1..8`, matching
`ceil(2n/3)` at every computed level.  WB-R
`ell_{n+3} >= ell_n + 2` is verified for `n=1..5`; the genuinely new
instance is `n=5 -> 8`: `ell_8=6 = ell_5+2 = 4+2`.  This remains
**COMPUTATIONAL** finite evidence; WB-R is **GOAL**.

### 2.3 Projection reduction (PROVED implication; hypothesis OPEN)

Let `B_n = B/St_B(n)` and `D_n = B_n'`.  Since `B/B' ~= Z^2` is
abelian and the root action map `B -> C_2` factors through `B/B'`,
we have `B' <= St_B(1)`; hence also `D_n <= St_{B_n}(1)`.  The section
map at branch 0,
\[
\pi_0: St_{B_n}(1)\longrightarrow \operatorname{Sym}(2^{n-1}),
\]
is a group homomorphism.  Put `P_n = pi_0(D_n) <= B_{n-1}` (more
precisely its image lies in the level-(n-1) automorphism group).  Then
`P_n` is a **quotient** of `D_n`, so
\[
\ell(D_n) \ge \ell(P_n).
\]
For `n>=2`, `B_n` is a finite nonabelian 2-group, so
`ell_n = ell(D_n)+1`.  Therefore
\[
\ell_n \ \ge\ 1+\ell(P_n).
\]
**Sufficient bound:** if
\[
\ell(P_n)\ \ge\ \left\lceil\frac{2n-3}{3}\right\rceil
\quad\text{for all }n\ge4,
\tag{$\star$}
\]
then `ell_n >= 1+ceil((2n-3)/3)=ceil(2n/3)` for all `n>=4`; using
the already known `n=1..3` values, WB-R `ell_{n+3}>=ell_n+2` follows
for all `n` (and in fact the exact formula `ell_n=ceil(2n/3)` would
hold).

Exact GAP projections `P_n` (degree `<=128`, light) give:

| n | projection derived logs | `ell(P_n)` | `ceil((2n-3)/3)` |
|---|---|---|---|
| 4 | `[5,2,0]` | 2 | 2 |
| 5 | `[10,6,1,0]` | 3 | 3 |
| 6 | `[21,16,9,0]` | 3 | 3 |
| 7 | `[42,36,27,16,0]` | 4 | 4 |

So `(*)` holds at every computed `n=4..7` (COMPUTATIONAL).  Proving
`(*)` for all `n` is the remaining **GOAL**; no structural induction
for it was found.  Note this reduction avoids the A10-RA34 obstruction
(for `[G:G']=infinity` no level stabilizer lies in `B'`): it only needs
the finite-level quotient `P_n` derived length, not an infinite CSP
containment.

---

## 3. All-`n` D′-NF / remaining gate A-O3

### 3.1 Exact definitions and proved reductions (unchanged, restated)

Recall `delta(k)=min{n>=1:(G_n)^{(k)} != 1}`, so
`G_n^{(k)}!=1 iff ell_n>k iff n>=delta(k)`.  The refined gate
D′-NF asks: every non-solvable, non-virtually-free finite-state
automaton group with solvable level quotients satisfies
`delta(k) <= C k^2` along a subsequence `k_j -> infinity`,
equivalently `ell_n >= c sqrt(n)` infinitely often.

Proved reductions (ledger A8/A9, still valid):
- **RA1:** bounded `ell_n` iff `G` solvable (excluded).
- **RA29:** `ell_{n-1} <= ell_n <= ell_{n-1}+M_d` (`M_2=1`,
  `M_3=2`); `ell_n` and `delta(k)` nondecreasing (strict for binary).
- **RA30(1):** `log_2|G_n| >= ell_n`, so
  `delta(k) >= min{n:log_2|G_n|>=k+1}`; polynomial level orders fail
  D′-NF.
- **RA30(2):** for `p`-group level quotients,
  `log_p|G_n| >= 2^k` whenever `ell_n>k`; binary D′-NF forces
  `log_2|G_n| >= 2^{c sqrt(n)}` along a subsequence.
- **RA36:** `delta(k)<=C k^2` along a subsequence iff
  `ell_n>=c sqrt(n)` infinitely often; subsequence statement suffices
  for the Route A RA5 contradiction (type-poorness + Cover yields
  `ell_n=o(sqrt n)` for all large `n`).  All-`k` upgrade needs
  `limsup k_{j+1}/k_j <= A`.
- **CSP closures A27/A28:** named branch density inputs settled
  (`GS3 St(3)<=G''`, `FG St(3)<=K'`, Grigorchuk `St(4)<=G''` and
  `St(5)<=K'`).
- **A10-RA34:** if `[G:G']=infinity`, no `St(r)` lies in `G'`;
  blocks the RA32/RA33 branch mechanism for Basilica (`B/B'=Z^2`).

### 3.2 Route A29 input and remaining status

- Both binary candidates are now **PROVED not virtually free** and
  **PROVED infinite/level-transitive**, with explicit `Z^2`.  They are
  therefore genuine members of the non-virtually-free universe.  If
  either is non-solvable, it lies in the D′-NF target class; finite
  `ell_n=1+floor(n/2)` through `n=9` gives `delta(k)=2k` for
  observed `k<=4` (COMPUTATIONAL).  All-`n` `ell` remains **OPEN**;
  this is the exact missing hypothesis for both solvability and
  D′-NF-compatibility.
- Basilica WB-R reduced to `(*)` above; finite verification through
  `n=7` projection / `n=8` ell.  All-`n` `(*)` remains **GOAL**.
- **O3a** weak-branch recurrence without `G'>=St(m0)` remains open
  (Basilica blocked by A10-RA34; binary candidates not proven regular
  branch all `n`).
- **O3b** classify tame non-level-transitive `a2t_a15` (only possible
  general D′-NF counterexample if non-solvable and non-VF; remains
  OPEN).
- **O3c** slow-order exclusion; **O3d** all-`k` vs subsequence rate:
  both **OPEN**.
- No new all-`n` D′-NF theorem is claimed.  Status: **GOAL**.

---

## 4. Adversarial audit

1. **`a3_cc` order proof base cases and section convention — checked.**
   Section formulas were computed with the same left-action convention
   as A28 (`(gh)_i = g_{sigma_h(i)} h_i`).  `h=(S,p)` has trivial
   root; `p` has root swap and `s_1s_0=h` (direct free reduction).
   For root-swap `p`, `ord_n(p)=2 ord_{n-1}(s_1s_0)` because the two
   sections `s_1s_0` and `s_0s_1` of `p^2` are conjugate (same order).
   Checking `n=1,2` separately (`E_1(h)=0,E_2(h)=1`,
   `E_1(p)=E_2(p)=1`) gives `E_n(h)=floor(n/2)` for all `n>=1`; exact
   finite permutation checks through level 10 agree.  `S^2=1` follows
   from sections `(1,1)` at the root (the free word `S^2` is not
   empty, but its automorphism is trivial by exact recursion).

2. **`a3_b` generalized full-cycle theorem — no hidden assumption.**
   The A28 proof only used that the exponent vector mod 2 of the
   section product `s_1s_0` equals `M v` and that root-swap parity is
   `eps(v)`.  Both hold for every word (exponent sum is additive mod 2;
   sections swap at most the two coordinates).  Hence any word with
   `v in {(1,1,0),(1,0,1)}` has all iterated section products root-swap
   and is a full cycle on every level by induction.  We verified
   `BA^{-1}`, `CA^{-1}`, `AB^3` are single cycles on levels 1..10; no
   finite data is used in the proof.

3. **`Z^2` and non-virtual-freeness — both candidates.**
   `w` has trivial root and sections `(h,1)` (exact symbolic
   decomposition); its conjugate by a root-swap element has sections
   `(1,h')` (for `a3_cc` with `S`, exactly `(1,h)`; for `a3_b` with
   `B`, its nontrivial section is a conjugate of `hb` and thus has
   infinite order).  Disjoint-support elements commute, and infinite
   order of the section implies the subgroup they generate is free
   abelian of rank 2: if `w^a (w')^b=1`, restricting to branch 0
   forces `a=0` (for `a3_b` likewise branch 1 forces `b=0` since the
   order of `w'` is infinite).  `Z^2` cannot embed in a virtually free
   group.  **Caveat:** we did not prove full weak branching/Rist(v)
   nontrivial at every vertex; only the explicit first-level copies
   and `Z^2` are proved.

4. **Self-replicating level-transitivity — check branch-1 not needed.**
   `pi_0(St(1))=G` is enough: transitivity on level 1 (root swap `B`)
   plus the ability to act transitively inside the subtree of prefix 0
   implies transitivity on all levels, because a root-swap element
   sends the whole branch-0 orbit bijectively onto branch 1.  For
   `a3_cc` the branch-0 sections used are `sec0(A)=C`, `sec0(C)=B`,
   `sec0(B^2)=AB`; for `a3_b` they are `sec0(A)=B`, `sec0(wb)=BC^{-1}`,
   `sec0(BC)=BA`.  Exact symbolic decompositions verified.

5. **Finite GAP levels 8,9 — exact but finite only.**  Degree-256 and
   degree-512 permutation group derived series were computed with GAP
   (single-threaded, `nice -n 10`; level 9 took roughly 30-37 s per
   candidate).  Derived logs are exact finite quotient data.  They
   confirm `ell_n=1+floor(n/2)` at `n=8,9` but do NOT prove the
   all-`n` pattern or solvability; `ell` is monotone, so even the
   exact value `ell_9=5` only proves `ell(G)>=5`.

6. **Basilica level 8 and projection reduction — audit.**  Level-8
   derived series `[174,166,156,134,96,16,0]` gives
   `ell_8=6`; level 8 is the first level requiring degree 256 and took
   ~27 s nice.  The reduction `ell_n >= 1+ell(P_n)` uses
   `P_n` as a homomorphic image of `B_n'`; this is valid because
   `B_n' <= St(1)` (indeed `B'<=St(1)` and derived subgroups are
   images).  The observed bound `(* )` is verified only `n=4..7`.
   `ell_n=ceil(2n/3)` is an observational formula, **COMPUTATIONAL**;
   WB-R remains **GOAL**.

7. **D′-NF status — no overclaim.**  We did not prove any all-`n`
   D′-NF statement; only exact reductions were recalled/recorded.  The
   finite candidate delta table `delta=2k` is COMPUTATIONAL and
   conditional on the all-`n` ell pattern.  The fact that both
   candidates are non-virtually-free removes one exclusion route and
   makes their solvability/all-`n` ell genuinely relevant to D′-NF-LT.

8. **CPU budget.**  All scripts single-threaded and `nice -n 10`:
   candidate symbolic/Python checks fast; GAP levels 8+9 ~75 s total;
   Basilica GAP levels 1..8 plus projections ~40 s; DNF script instant.
   No parallel heavy jobs.

---

## 5. Reproducibility pointers

- `scripts/routeA29_candidates.py` -> `output/routeA29_candidates.json`:
  exact symbolic identities (`S` pure swap, `h,p,w`, `hb,pb,qb,wb`,
  conjugates, self-replicating section data); generalized parity
  full-cycle admissible vectors; all-`n` proof records (`h,p,w` orders
  and `Z^2` for cc; `p,q,hb,wb` orders and `Z^2` for b); finite order
  formula checks through level 10; exact GAP derived logs at levels
  8,9; classification/open item labels.
- `scripts/routeA29_basilica.py` -> `output/routeA29_basilica.json`:
  exact C12 symbolic identity verification; exact GAP derived series
  levels 1..8 (including level 8 `[174,166,156,134,96,16,0]`);
  `ell_n=ceil(2n/3)` comparison; WB-R checks n=1..5; projection `P_n`
  derived logs n=4..7 and the exact sufficient reduction `(*)`.
- `scripts/routeA29_dnf.py` -> `output/routeA29_dnf.json`:
  D′-NF definitions, proved reductions RA1/RA29/RA30/RA36/CSP/A10-RA34,
  observed `delta` tables (`a3_b`: `2k`, `a3_cc`: `2k`, Basilica
  `floor(3k/2)+1`), remaining O3a-O3d/A-O3 status.
- Read-only inputs: `output/routeA28_candidates.json`,
  `output/routeA26_results.json`, `docs/agent_routeC11_report.md`,
  `docs/agent_routeC12_report.md`, `docs/agent_routeA8_report.md`,
  `docs/agent_routeA9_report.md`, `docs/proof_ledger.md`.
