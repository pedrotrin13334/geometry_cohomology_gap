# Route A11 report: a2t_a15 root invariant, tame candidates, and branch CSP obstructions (2026-12-17)

Scope: follow-up to Route A10 on D'-NF:
(1) all-k root-permutation invariant for the a2t_a15 return words w_k;
(2) classification of slow-order records `a3_cafed8347d`,
`a3_b6433869c4`, `a3_cc0577ec6c`, `a3t_d50e0cd179`,
`a3t_22a0fb4116`;
(3) small-r CSP checks `St(r)<=K'` for Grigorchuk/GS3/FG and the
Basilica weak-branch recurrence.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; all computations light and
single-threaded.

New files:
- `scripts/routeA11_tame_proofs.py`
- `output/routeA11_tame_proofs.json`
- this report.

---

## 0. Summary

1. **a2t_a15 return-word invariant (COMPUTATIONAL periodicity; GOAL).**
   A compact straight-line-program (SLP) representation of the return
   words `w_k` computes root permutations without materializing the
   length-`2^k` words. Through `k=16` (length `65536`) — and in an
   earlier exploratory run to `k=24` — the root permutations alternate
   between the two transpositions `(0,2,1)` and `(2,1,0)`; no
   counterexample is found. First-level root portraits are also
   parity-periodic from `k>=1` (second-level from `k>=2`), but updating
   depth `d` portraits requires depth `d+1`, so no fixed-depth finite
   invariant closes; the all-`k` root-permutation lemma remains
   unproved. A random-word test gives an explicit counterexample
   (`w=yx`) showing `F` does not preserve root permutations for
   arbitrary transposition-root words, so any proof must use the
   specific y-orbit structure.
2. **a3t_22a0fb4116 — PROVED finite of order 48 (`C2 x S4`).**
   Exact finite-state identities verify
   `x^2=y^2=z^2=(xy)^2=(xz)^4=(yz)^3=(xyz)^6=(xyxz)^3=1`; the presented
   group has order 48 (`C2 x S4`, GAP), and the level-4 quotient of the
   automaton group also has order 48. Hence the infinite group is
   finite of order 48.
3. **a3t_d50e0cd179 — PROVED infinite, solvable of derived length 3.**
   Reduced automaton: `x=(1,1,1)rho` (pure root 3-cycle),
   `y=(y,y,1)tau`. Exact identities show the normal closure of
   `z=y^2`, `w=(xy)^2` has a 6-element conjugation orbit under `x,y`
   consisting of pairwise commuting elements; hence `St(1)` is abelian
   and `G/St(1)~S_3`. Level-2 quotient has derived length 3, so
   `ell(G)=3`. Section recurrence (`y^2` has sections `(y^2,y,y)` after
   simplifying the identity state) gives `ord_n(y)>=2^n`, so `G` is
   infinite.
4. **a3_cafed8347d — exact quotient relation; classification open.**
   Exact identities `A^2=B^2=C^2=(BC)^2=1` prove `G` is a quotient of
   `F=C2*(C2 x C2)` (virtually free). Computed level orders are
   `2,8,64,128,512,1024,2048,4096` (`2^{n+4}` for `n=5..8`) and
   derived lengths are `1,2,2,3,3,3` through `n=6` (suggesting
   solvable length 3); short-word orders (e.g. `AB` order 16 at
   `n=8`) grow. Whether `G` is solvable or a proper non-VF quotient
   (or injective `G=F`, virtually free non-solvable) is open.
5. **a3_b6433869c4 and a3_cc0577ec6c — linear-ell pattern through n=6.**
   Derived lengths are `1,2,2,3,3,4` through `n=6`, matching
   `1+floor(n/2)`; orders at `n=6` are `2^25` and `2^26`; generator
   orders grow exponentially. Strong evidence for infinite,
   non-logarithmic (D'-NF-compatible) towers; classification open.
6. **Small-r CSP exclusions (PROVED finite-quotient lower bounds).**
   - Grigorchuk: `|K_4'|=16 < 32=|\pi_4(St(3))|`, so `St(3) not<=K'`;
     minimal possible `r>=4`.
   - GS3: `|G_3''|=3 < 81=|\pi_3(St(2))|`, so `St(2) not<=G''`;
     minimal `r>=3`.
   - Fabrykowski-Gupta: `|G_3''|=81 < 729=|\pi_3(St(2))|`;
     minimal `r>=3`.
   No explicit positive `r` found; CSP remains the open input.
7. **Basilica weak-branch status (GOAL).** RA34 blocks any
   `St(r)<=H<=B'` because `B/B'~Z^2`; a different mechanism is
   required. Finite data `ell=(1,2,2,3,4,4,5,6)` for `n=1..8` satisfy
   `ell_{n+3}=ell_n+2` (`n=1..5`), formulated as candidate WB-R; no
   proof from growing finite-level abelianization.

---

## 1. a2t_a15 return words: SLP and transducer analysis

### Setup

`w_0=y`, and `w_{k+1}` is the return product of `w_k` around its
transposition root cycle (section of `w_k^2` at a cycle letter).
If all `w_k` have nontrivial root permutation, RA37 (Route A10) gives
`ord_n(y)>=2^n` for all `n`, proving `y` infinite order and hence `G`
infinite.

### SLP computation — COMPUTATIONAL periodicity

The script represents `w_k` as a DAG of letter/concat nodes and
memoizes `root(node)` and `section(node,a)`. Results:
- root permutations for `k=0..16` alternate between `(0,2,1)` (even k)
  and `(2,1,0)` (odd k), all transpositions;
- word lengths are `2^k`; SLP size grows polynomially-to-exponentially
  but stays light (no word materialization);
- an exploratory run extended the same alternation to `k=24`
  (length `2^24`, root period 2);
- first-level root portraits are parity-periodic (even k vs odd k
  after small k), and second-level portraits likewise; deeper portraits
  depend on k until stabilization.

### Why no fixed-depth finite invariant closes (audit)

Root of `F(w)` is determined by the root permutations of the two
first-level sections of `w`. Updating the first-level portrait of
`F(w)` requires second-level sections of `w`; updating depth `d`
requires depth `d+1`. Thus any finite-depth portrait invariant is
pushed one level deeper at each iteration; there is no obvious closed
finite state space. Moreover `F` is not root-preserving on arbitrary
transposition-root words: the script finds the explicit counterexample
`w=yx` with `root(w)=(1,0,2)`, `root(F(w))=(0,2,1)`,
`root(F^2(w))=(2,1,0) != root(w)`. So a proof of the y-orbit
periodicity needs orbit-specific structure (e.g. a transducer invariant
on the SLP recurrence), not a universal lemma. Status: **GOAL**;
computational evidence supports period 2 through `k=24`.

---

## 2. Classification of slow-order candidates

### a3t_22a0fb4116 — PROVED finite, order 48 (`C2 x S4`)

Automaton generators `x,y,z` (states 0,1,2) were checked with the exact
section-word identity BFS for the relators
\[
x^2,\ y^2,\ z^2,\ (xy)^2,\ (xz)^4,\ (yz)^3,\ (xyz)^6,\ (xyxz)^3.
\]
All eight words are the identity in the infinite group (reachable
section-word sets sizes 2-9; exact). The presented group
\[
\langle x,y,z \mid x^2,y^2,z^2,(xy)^2,(xz)^4,(yz)^3,(xyz)^6,(xyxz)^3\rangle
\]
has order 48 and structure `C2 x S4` (GAP coset enumeration). The
level-4 quotient of the automaton group has order 48 (GAP). Since the
automorphism group is a quotient of a group of order 48 and surjects
onto a group of order 48, it has order 48 and is isomorphic to
`C2 x S4`. Hence the infinite automaton group is finite.

### a3t_d50e0cd179 — PROVED infinite, solvable length 3

After removing the trivial root-identity state, the generators are
\[
x=(1,1,1)\rho\quad(\text{pure root 3-cycle}),\qquad
y=(y,y,1)\tau\quad(\tau=(1\,2)).
\]
- `x^3=1` is immediate (and verified by the word BFS).
- Let `z=y^2`, `w=(xy)^2`. Exact word identities: `[z,w]=1`; the
  conjugation orbit of `{z,w}` under `x,y,x^{-1},y^{-1}` closes at 6
  elements (all equalities checked exactly), and all 15 pairwise
  commutators among these 6 elements are identities. Hence the normal
  closure `N=<z,w>^G` is abelian.
- `N<=St(1)`; `G/N` is generated by `x,y` with `x^3=1`, `y^2=z=1`,
  `(xy)^2=w=1`, so it is a quotient of `S_3`. Root actions generate
  `S_3`, so `|G/St(1)|=6`, forcing `N=St(1)` and `St(1)` abelian.
  Thus `ell(G)<=3`; level-2 quotient has derived series
  `[24,12,4,1]`, so `ell(G)=3`.
- Infiniteness: `y` has root transposition and `y^2=z` fixes the root.
  After treating the trivial state as identity, the sections of `z`
  are `(z,y,y)`. By induction on level, the order of `y^2` on level
  `n` is at least the order of `y` on level `n-1`, and for a root
  transposition with square `h` of power-2 order, the order doubles
  `ord(g)=2 ord(h)`. Hence `ord_n(y)>=2^n`; `y` has infinite order and
  `G` is infinite. (Observed exact orders: `2,4,8,16,32,64` at
  `n=1..6`.)

Exact level data: orders `6,24,96,768,6144` and derived lengths
`2,3,3,3,3` for `n=1..5`.

### a3_cafed8347d — quotient of `C2*(C2 x C2)`, status open

States `A=(C,B)`, `B=(A,A)sigma`, `C=(A,A)` yield exact identities
\[
A^2=B^2=C^2=(BC)^2=1.
\]
Thus the group is a quotient of the virtually free free product
`F=C2*(C2 x C2)`. Finite-level data:
- orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`), equal to
  `2^{n+4}` for `n=5..8` (linear order bits);
- derived lengths `1,2,2,3,3,3` through `n=6`;
- word `AB` has level orders `2,4,4,8,8,8,8,16` (`n=1..8`), so some
  element orders grow, suggesting infiniteness.
Open: the quotient map `F -> G` has nontrivial kernel? If `G=F` it is
non-solvable virtually free (and logarithmic/tame behaviour expected);
if the kernel collapses enough, `G` may be infinite solvable length 3
(consistent with `ell=3` through `n=6`). Both possibilities are open;
exact tests: find an extra relator or prove injectivity, and compute
`ell_7,ell_8`.

### a3_b6433869c4 and a3_cc0577ec6c — linear-ell pattern through n=6

| record | levels | orders | `ell_n` |
|---|---|---|---|
| `a3_b6433869c4` | 1..6 | `2, 8, 32, 256, 16384, 2^25` | `1,2,2,3,3,4` |
| `a3_cc0577ec6c` | 1..6 | `2, 8, 32, 512, 32768, 2^26` | `1,2,2,3,3,4` |

Both match `ell_n=1+floor(n/2)` through `n=6` and have exponentially
growing generator/product orders (e.g. `AB` orders reach 64 and 8
respectively; generator orders double at each level). This is
consistent with infinite non-solvable towers whose derived length
grows linearly, i.e. **D'-NF-compatible**, unlike the logarithmic
tame pattern. No all-`n` proof is obtained; classification remains
COMPUTATIONAL/GOAL.

---

## 3. Small-r CSP checks and Basilica weak-branch status

### CSP `St(r)<=K'` — finite-quotient exclusions (PROVED)

If `St(r)<=K'` in the infinite group, the same containment holds in
every level quotient `G_n` for `n>r` (derived subgroup images commute
with quotient maps: `pi_n(K')=(pi_n(K))'`).

- **Grigorchuk:** at `n=4`, `G_4` has order 4096; `K_4'` (image of
  `K=<(ab)^2>^G`) has order 16; the image of `St(3)` has order
  `|G_4|/|G_3|=4096/128=32`. Since `32>16`, `St(3)` is not contained
  in `K'`; `St(1)`, `St(2)` are excluded a fortiori. If `K'` is
  congruence-dense, the minimal `r>=4`.
- **GS3:** at `n=3`, `|G_3''|=3`; `|pi_3(St(2))|=|G_3|/|G_2|=2187/27=81`.
  Hence `St(2) not<=G''`; minimal `r>=3`.
- **Fabrykowski-Gupta:** at `n=3`, `|G_3''|=81`;
  `|pi_3(St(2))|=59049/81=729`. Hence `St(2) not<=G''`; minimal
  `r>=3`.

No explicit positive `r` was found; these are lower bounds only and
do not contradict CSP. The remaining statement for each of
Grigorchuk/GS3/FG is exactly `exists r: St(r)<=K'` (with `K` the
standard regular branch subgroup), which closes RA33 with linear
`delta`.

### Basilica weak-branch status

- **RA34 obstruction (PROVED):** `[B:B']~Z^2` is infinite, so no
  subgroup of `B'` can contain any finite-index `St_B(r)`. In
  particular `B''` cannot contain a level stabilizer; RA32/RA33 are
  structurally blocked. Any weak-branch recurrence must use the
  increasing finite-level abelianization `|B_n^{ab}|` (observed
  `2^n` for `n=1..4`), not level-stabilizer containment in `B'`.
- Finite-level derived lengths through `n=8` are
  `1,2,2,3,4,4,5,6`, satisfying `ell_{n+3}=ell_n+2` for `n=1..5`
  (equivalently `ell_n=1+floor((2n-1)/3)`).
- Candidate **WB-R**: prove `ell_{n+3}>=ell_n+2` for all `n`, which
  would imply `delta(k)=O(k)` (linear) and hence D'-NF. No proof from
  the branching inclusion `(B_{n-1}')^2<=B_n'` alone is obtained: that
  inclusion is monotone in `ell` and does not force a rate; a
  commutator/abelianization interaction statement is missing.

---

## 4. Adversarial audit

1. **a2t_a15 invariant is not proved.** SLP supports root period 2
   through `k=24`; depth-portrait parity is observed, but no finite
   fixed-depth state space closes under `F` (each iteration needs one
   deeper portrait level). The explicit random counterexample `w=yx`
   rules out a universal root-preservation proof.
2. **a3t_22a finiteness proof is exact.** All relators are verified in
   the infinite group by terminating section-word BFS; GAP's order-48
   presentation plus level-4 order 48 sandwich `|G|`. No finite-level
   approximation is used.
3. **a3t_d50e orbit proof is exact.** Orbit closure and pairwise
   commutators were checked by exact word identities (no random or
   truncated test); the 6-element orbit generates the normal closure
   and commutes, so `St(1)` is abelian. The order recurrence proves
   infinite order directly.
4. **a3_cafed is only a quotient of a virtually free group.** Do not
   conclude virtual freeness from the verified relators alone:
   quotients of virtually free groups need not be virtually free.
   Both solvable and non-solvable alternatives are consistent with
   present data.
5. **a3_b643/a3_cc data stop at level 6.** The `1+floor(n/2)` pattern
   is finite-level evidence only; it could change later. It is
   D'-NF-compatible so far, unlike the a2t_a15 logarithmic pattern.
6. **CSP exclusions are only lower bounds.** `St(3) not<=K'` (etc.) is
   proved at small levels, not an obstruction to any finite `r`;
   `r=4` (Grigorchuk) or `r=3` (GS3/FG) are not ruled out.
7. **Basilica WB-R is a hypothesis.** The recurrence
   `ell_{n+3}=ell_n+2` holds only for `n<=5`; no proof is given. The
   RA34 obstruction is proved and changes the required mechanism.
8. **Heavy orbit-closure attempts were avoided.** All script checks
   have small caps; one exploratory orbit-closure script on a3_cafed
   was killed before completion and is not used in any result.

---

## 5. Reproducibility pointers

- `scripts/routeA11_tame_proofs.py` ->
  `output/routeA11_tame_proofs.json`: SLP root/portrait rows
  (`k=0..16`), random-F counterexample, exact identity certificates
  for `a3t_22a` and `a3t_d50e` and `a3_cafed`, binary candidate
  tables, small-r CSP exclusions, Basilica status.
- Read-only sources: `results/atlas/automata_3_3_sweep.json`,
  `results/atlas/automata2t_sweep.json`,
  `results/atlas/automata3_sweep.json`, plus Route A8/A10 recorded
  tables.
- GAP was used only for tiny groups (orders <=512 or level 4 of the
  binary candidates <=4096 and the order-48 presentation); the
  level-8 a2t_a15 and level-5/6 binary data are recorded exact runs.
