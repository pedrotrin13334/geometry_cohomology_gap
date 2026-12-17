# Route D18 report: `a2t_a15` extra kernel relation `u²=1` and corrected amalgam quotient `S₃ *_<z> V₄`; `a3_094aa47880` all-`n` `q_n` support depth and infinite rigid stabilizers; D-C status (2026-12-17)

Scope: Route D18 continuing D17. Priorities:
1. `a2t_a15`: HNN injectivity or extra kernel relation beyond `z²=1`, `[z,y]³=1`; direct classification if stalled.
2. `a3_094aa47880`: all-`n` proof of `q_n` support depth/order pattern; rigid stabilizer infinitude; unbounded orders/solvability/VF.
3. `D-C`: realizable exponential sphere-type family or locality obstruction beyond multiset wall / `B/B′`; honest GOAL if open.

Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **GOAL/OPEN**. Only Route D18 files were written; no shared doc was edited.

New artifacts (only these):
- `scripts/routeD18_a2t.py` -> `output/routeD18_a2t.json`
- `scripts/routeD18_a3.py` -> `output/routeD18_a3.json`
- `scripts/routeD18_dc.py` -> `output/routeD18_dc.json`
- `docs/agent_routeD18_report.md` (this file)

All computations light, single-threaded, `nice`, short timeouts.

---

## 1. `a2t_a15`: D17's HNN quotient is not injective; corrected amalgam quotient

Keep D17/D16 notation:
\[
  z=(z,z,z)\tau_z,\quad \tau_z=(0\,2),\qquad
  y=(y,y,zy)\tau_y,\quad \tau_y=(1\,2),
\]
with `z²=1` (D16-6) and, setting `s=yzy^{-1}`,
`c=[z,y]=zs` of exact order 3 (D17-1).

### Claim D18-1 (`u=c⁻¹y` is an exact involution in G; `[z,u]=c³`) — PROVED

Define the word
\[
  u:=c^{-1}y = y\,z\,y^{-1}\,z\,y .
\]
Exact formal-section computation gives:

- root: `root(u)=τ_z=(0 2)`;
- sections: `u|₀=u`, `u|₁=zu`, `u|₂=u`;
- literal reduced-word identity:
  \[
    [z,u]=zuz^{-1}u^{-1}
      =z(yzy^{-1}zy)z(y^{-1}zyzy^{-1})
      =(zyzy^{-1})^3=c^3 .
  \]
  (Here `z⁻¹=z` and `u⁻¹=y⁻¹zyzy⁻¹`; the free reduction is exact,
  checked in `output/routeD18_a2t.json`.)

By D17-1, `c³=1` in `G`; hence `[z,u]=1`, so `zu=uz`. Since `z²=1`,
\[
  (zu)^2=zuzu=z^2u^2=u^2 .
\]
The exact formal sections of `u²` are
\[
  (u^2)|_0=u^2,\qquad (u^2)|_1=(zu)^2,\qquad (u^2)|_2=u^2,
  \qquad \operatorname{root}(u^2)=\mathrm{id}.
\]
In `G`, `(zu)²=u²`, so all three sections of `u²` equal `u²` as tree
automorphisms. If `u²≠1`, let `n≥2` be the least level on which `u²`
acts nontrivially. Since its root permutation is trivial, its action on
level `n` is determined by its three level-`n−1` sections; by minimality
each of these (equal to `u²`) acts trivially on level `n−1`. Hence `u²`
acts trivially on level `n`, contradiction. Faithfulness of the tree
action gives **`u²=1`**.

Since `root(u)=τ_z≠id`, `u≠1`; therefore **`u` has exact order 2 in G**
(all levels; finite-level orders of `u` at levels 1–7 are all 2,
corroborating check).

### Claim D18-2 (`H → G` is not injective; `G` is a quotient of `A=S₃ *_<z> V₄`) — PROVED (non-injectivity/structure) / OPEN (injectivity of `A→G`)

Let `H=<S₃,y | yzy^{-1}=s>` be D17's HNN extension
(`S₃=<z,s | z²=s²=(zs)³=1>`). In `H`:

1. `c=zs` satisfies `czc^{-1}=s` (using `z²=s²=(zs)³=1`).
2. `u=c^{-1}y` commutes with `z`:
   `uzu^{-1}=c^{-1}yzy^{-1}c=c^{-1}sc=z`.
3. `u` has infinite order. Indeed, in the HNN presentation over `S₃`
   with stable letter `y`, the word `u^n=(c^{-1}y)^n` contains no
   `y⁻¹`; no Britton pinch `ywy^{-1}` (`w∈<z>`) or `y^{-1}wy`
   (`w∈<s>`) can occur, so `u^n≠1` for every `n≥1`.

Thus `u²≠1` in `H` but `u²=1` in `G`: **`u²∈ker(H→G)`**, so D17's
HNN map is **not injective**. The kernel contains the normal closure
`<<u²>>`.

Factoring by this relation gives the corrected virtually free group
\[
  A:=H/\langle\!\langle u^2\rangle\!\rangle
   =\langle S_3,u\mid u^2=1,\ [z,u]=1\rangle
   \cong S_3 *_{C_2} V_4,
\]
where `V₄=<z,u>≅C₂×C₂` and the amalgamated `C₂` is `<z>`.
(The equivalence of presentations uses `y=cu` and
`cuzu^{-1}c^{-1}=czc^{-1}=s`; conversely `[z,u]=1` gives
`s=yzy^{-1}`.)

- `A` is virtually free (amalgam of finite groups over a finite group:
  Bass–Serre tree with finite vertex/edge stabilizers and finite
  quotient graph).
- `A` is non-elementary: `<c,u>≅C₃*C₂`, because every alternating word
  in `c^{±1}` and `u` is a reduced amalgam normal form. Hence `A` is
  non-solvable.
- The natural map `A→G` is well defined: in `G` we have `z²=1`,
  `c³=1`, `(zc)²=s²=1`, `u²=1`, `[z,u]=1`. It is surjective because
  `y=cu` in `A`.

**Consequence (PROVED UNDER INJECTIVITY).** If `A→G` is injective, then
`G≅A` is virtually free non-elementary/non-solvable, so `a2t_a15`
satisfies D-A′ and is resolved positively. If `A→G` has a kernel, that
kernel is a normal subgroup of `A`; classification remains open.

### Claim D18-3 (exact finite-state injectivity scan for `A→G`) — COMPUTATIONAL CERTIFICATE up to syllable length 28; all-`n` injectivity GOAL

Choose left-coset representatives of `C=<z>`: `T_S={1,c,c²}` in `S₃`
and `T_V={1,u}` in `V₄` (each `x=rep·z^h`, `h∈{0,1}`). Every element
of `A` has a unique canonical normal form
\[
  t_1t_2\cdots t_k\,z^h ,\qquad
  t_i\in\{c,c^2\}\ \text{or}\ \{u\},\quad \text{factors alternating},\quad h\in\{0,1\}.
\]
Canonical states are indexed by a start factor (`S` or `V`), alternating
syllables, and `h`; counts are `6,8,12,16,24,32,...` for `k=1,2,...`.

From the exact section tables:
\[
\begin{array}{c|ccc}
c & t&r&c\\ c^2&c^2&t&r
\end{array}\qquad
u\mapsto(u,zu,u),
\]
and `t,zc` etc. are non-`C` elements, so every section of every non-`C`
syllable remains non-`C` in the same factor. Consequently taking a
section preserves canonical syllable length `k` and start factor exactly.

For fixed `k`, this gives a finite directed graph on canonical states
with three section maps. A canonical state `w` represents a kernel
element of `A→G` iff every iterated section of `w` has trivial root
permutation (then `w` fixes all levels, so is the identity tree
automorphism). Reverse BFS from states with **nontrivial** root
permutation computes exactly all such "bad" states (states that can
never reach a root-nontrivial section).

Result (`output/routeD18_a2t.json`, `--maxk 28`): all
`k=1..28`, total **229,362** canonical states tested,
**0 bad kernel candidates**. Root-trivial counts and maximum distance
to a root-nontrivial section are recorded per length (e.g. at `k=24`:
2732 root-trivial, max distance 4; at `k=28`: max distance 5). The
script default is `--maxk 24` (57,330 states, ~5 s); the stored JSON was
produced with `--maxk 28`.

This is an exhaustive certificate **for each fixed syllable length
k≤28**, not an all-`n` proof. No nontrivial kernel element of `A→G` of
canonical length ≤28 exists. A longer relation remains possible (cf. the
length-20 relator phenomenon for `a3_cafed` in Route A15). All-`n`
injectivity of `A→G` remains **OPEN/GOAL**.

### Direct classification status for `a2t_a15`

Unconditional facts retained/added:
- `G` infinite (A24); `G^{(4)}≠1`, `ell(G)≥5` (A25);
- `rist_G(v)={1}` for every vertex (D16-7);
- exact relations `z²=1`, `u²=1`, `c=[z,y]³=1` with `[z,u]=c³`;
- `G` is a quotient of the virtually free non-elementary amalgam
  `A=S₃ *_<z> V₄`; no kernel of `A→G` of syllable length ≤28.

Open: all-`n` injectivity of `A→G`; solvable vs non-solvable;
virtually free vs not; D-A′ for this group (positive if `A→G` injective,
otherwise open).

---

## 2. `a3_094aa47880`: all-`n` support depth of `q_n`; infinite rigid stabilizers

Generators: `A=(C,A)`, `B=(B,A)σ`, `C=(B,A)`. Let `w=(g,1)` with
`g=g|_0` the D16/D17 rigid-section word. D17 proved `g` has exact
finite support depth 9 (all depth-9 formal sections reduce to `1`;
depth-8 section set contains the root-swaps `BC⁻¹` and `CB⁻¹`).

### Definition and basic facts

For a word `h` over signed generators, define its **formal support depth**
\[
  \operatorname{sd}(h)=\min\{d\ge 0:\ \text{all }2^d\text{ depth-}d
  \text{ formal sections of }h\text{ freely reduce to }1\},
\]
with `sd(1)=0`. By D17-3, if `sd(h)≤d` then `h` acts trivially below
depth `d`; it is determined by its action on level `d`, and `h` has
finite order (dividing the order of its level-`d` permutation).
Let `Fin_d={h: sd(h)≤d}`.

**Lemma (Fin_d is a subgroup).** If `g,h∈Fin_d`, then for every path `v`
of length `d`, `(gh)|_v=g|_{h(v)}h|_v` is a product of two empty formal
sections, so `gh∈Fin_d`; inverses similarly.

### Claim D18-4 (single-letter conjugation shifts support depth by exactly 2) — PROVED all-`n`

**Lemma.** If `h≠1`, `sd(h)=d`, and `X,Y∈{A,B,C}`, then
\[
  \operatorname{sd}(X h Y^{-1})=d+2.
\]

Proof. Write `k=X h Y^{-1}`. For a binary input path `v`, the tree
section formula gives, with `w=Y^{-1}(v)`,
\[
  k|_v = X|_{h(w)}\cdot h|_w\cdot Y^{-1}|_v. \tag{1}
\]
Single positive letters have single positive-letter sections via the
transition table
\[
  A:(0\mapsto C,\ 1\mapsto A),\quad
  B:(0\mapsto B,\ 1\mapsto A),\quad
  C:(0\mapsto B,\ 1\mapsto A).
\]
Reading a positive path of length ≥2 from left to right, digit `1`
resets the state to `A`, while digit `0` sends `A→C` and `B,C→B`.
Therefore the final section state is independent of the starting
letter and depends only on the last two digits:
\[
  *1\mapsto A,\qquad 10\mapsto C,\qquad 00\mapsto B. \tag{2}
\]
Also `Y^{-1}|_v=(Y|_{Y^{-1}(v)})^{-1}` (from sections of `YY^{-1}=1`).

*Upper bound.* Take `|v|=d+2` and `w=Y^{-1}(v)`. Since
`|w|=d+2>d`, `h|_w=1` in (1). By (2) the two remaining single-letter
states depend only on the last two digits of `h(w)` and `w`. Because
all depth-`d` sections of `h` are empty, `h` permutes level-`d`
prefixes and preserves the last two digits; hence the two states are
equal and cancel:
`k|_v = g(h(w))·g(w)^{-1}=1`. Thus `sd(k)≤d+2`.

*Lower bound.* Since `sd(h)=d` is minimal and `h≠1`, some length-`d`
vertex is moved by `h`, and some depth-`(d−1)` section of `h` has
nontrivial root permutation (otherwise `h` would act trivially on level
`d` and have trivial sections there, so `h=1`). Hence some word `p` of
length `d` has its **last digit changed** by `h`. Put `v=Y(p0)` (so
`w=Y^{-1}(v)=p0`). At length `d+1`, `h` preserves the last digit `0`,
so in (1) the two single-letter states are `g(h(w))` and `g(w)^{-1}`
with last two digits `(h(p)_d,0)` and `(p_d,0)` differing. By (2) one
is `B` and the other is `C`; the section `k|_v` is therefore `BC⁻¹`
or `CB⁻¹`, a nontrivial root swap. Thus `k∉Fin_{d+1}`, so `sd(k)=d+2`.
QED.

### Claim D18-5 (exact support depth `2n+9` of `q_n`; `rist_G(0)` infinite) — PROVED all-`n`

Let `θ_n=C^n g C^{-n}` and `q_n=g θ_n` (D17's rigid-section family).

1. `sd(g)=9`, and `g≠1`, so `g` has finite order (exact order 16,
   D17-4).
2. Applying Claim D18-4 repeatedly with `X=Y=C` while the word stays
   nonidentity (conjugation in `G` by invertible `C` preserves
   nonidentity) gives
   \[
     \operatorname{sd}(\theta_n)=9+2n\qquad\text{for every }n\ge 1.
   \]
3. `g∈Fin_9⊆Fin_{2n+9}` and `θ_n∈Fin_{2n+9}`; by Lemma on `Fin_d`,
   `q_n=gθ_n∈Fin_{2n+9}`.
4. For `n≥1`, `2n+8≥10>9`, so `g∈Fin_9⊆Fin_{2n+8}`. If
   `q_n∈Fin_{2n+8}`, then `θ_n=g^{-1}q_n∈Fin_{2n+8}`, contradicting
   `sd(θ_n)=2n+9` (which implies `θ_n∉Fin_{2n+8}`). Hence
   `q_n∉Fin_{2n+8}`.

Therefore
\[
  \boxed{\operatorname{sd}(q_n)=2n+9\quad\text{for all }n\ge 1.}
\]
The `q_n` are pairwise distinct. By D17's lift identity,
\[
  w_n:=w\,(A^n w A^{-n})=(q_n,1)\in \operatorname{rist}_G(0)
  \qquad(n\ge 1),
\]
giving infinitely many distinct elements of `rist_G(0)`. Hence
**`rist_G(0)` is infinite** and **`G` is infinite** (proved all-`n`).

Moreover, each `q_n` has finite support depth `2n+9`, so by D17-3 it is
determined by its level-`(2n+9)` permutation and has **finite order**
all `n`; thus `rist_G(0)` is infinite torsion.

### Claim D18-6 (finite certificates and orders; unbounded orders/VF/solvability) — COMPUTATIONAL / OPEN

Exact formal certificates (`output/routeD18_a3.json`):
- `g`: section-set sizes by depth `[2,4,7,13,21,13,7,3,1]`; depth 9
  empty; deepest root swap at depth 8, witnesses `BC⁻¹`, `CB⁻¹`; `sd(g)=9`.
- `θ_n`, `n=1..4`: computed support depths `11,13,15,17` matching `9+2n`.
- `q_n`, `n=1..6`: exact support depths `11,13,15,17,19,21` matching
  `2n+9`; deepest root swaps at depth `2n+8` with both `BC⁻¹,CB⁻¹`.
- Exact orders of `q_n` (from the all-`n` support bound + level order):
  \[
    n=1,2,3,4,5,6:\qquad 32,\ 64,\ 128,\ 128,\ 512,\ 1024 .
  \]
  (The `n=6` value `1024` is new in D18.)
- Corroboration of the lemma: 405 tests (42 finite section words from
  `P,Q` times 9 pairs `X,Y`, plus `g,q_1,q_2`), 0 counterexamples;
  automaton state independence/last-two-digit rule checked on paths of
  lengths 2–5; section product formula (1) checked on 252 small tests.

Open: orders `q_n` are finite and computed through `n=6`, but
**unboundedness of `ord(q_n)` for all `n` is OPEN**. If unbounded,
`G` is not virtually free (virtually free groups have bounded finite
subgroup order). Also **OPEN**: exact order recurrence all `n`;
solvable vs non-solvable; virtually free vs not; derived length growth
(finite data through level 5: derived lengths 3,3,4).

---

## 3. D-C status

### Claim D18-7 (D-C gate audit) — GOAL / OPEN

No realizable exponential sphere-type family and no new locality
obstruction beyond the known ones were obtained.

1. **Multiset wall** (PROVED obstruction, D3-6/D15-2/D17-6): independent
   rigid decorations on disjoint branches commute and give only the
   disjoint-union multiset of local cycle types; under type-poorness the
   number of such multisets of total cost `≤R` is `exp(o(R))`, so free
   ordered assignments are not realizable.
2. **Basilica `B′` localization** (PROVED obstruction, D6-3/A10-RA34/
   D17-6): `B/B′≅Z²` is infinite while every level stabilizer has
   finite index; no level stabilizer lies in `B′`, blocking D3-5
   finite-index depth-1 localization for `K=B′`. C12-4 gives
   `G′×G′≤ψ(G′∩St(1))` (infinite rigid stabilizers, identities
   rechecked D17-6).
3. **New D-C candidate from D18**: `a3_094aa47880` now has PROVED
   infinite torsion rigid stabilizers (Claim D18-5) and all-`n` pro-2
   structure (D16-1). If it is not virtually solvable, D-C predicts it
   must be type-rich; if it is type-poor and not virtually solvable it
   would refute D-C. Its solvability/virtual freeness is OPEN.

**D-C remains GOAL/OPEN.**

---

## 4. Adversarial audit

1. **`a2t_a15` kernel relation `u²`.** `[z,u]=c³` was checked as a
   literal reduced-word equality; D17's `c³=1` proof is independent of
   `u` (it uses only `z²=1` and the exact `z,y` recursions). The section
   equality `(zu)²=u²` in `G` uses `[z,u]=1` and `z²=1`. `u≠1` because
   its root permutation is `τ_z`. The minimal-level argument uses only
   root triviality of `u²`, equality of its three sections to `u²` in
   `G`, and faithfulness of the tree action; no finite truncation is
   assumed.
2. **Infinite order of `u` in `H`.** In `u^n=(c^{-1}y)^n` no `y⁻¹`
   letter occurs, so no Britton pinch exists; Britton's lemma gives
   `u^n≠1` for all `n≥1`. Thus `u²∈ker(H→G)` is a genuine kernel
   element (not a rewriting artifact). `H→G` is **not** injective;
   D17's conditional VF claim via `H` is withdrawn. The corrected group
   `A=S₃ *_<z> V₄` is still virtually free non-elementary; injectivity
   of `A→G` is a strictly separate OPEN question.
3. **Finite-state scan for `A→G`.** Canonical normal form uniqueness uses
   left-coset reps `{1,c,c²}` and `{1,u}`; section preservation of
   syllable length and start factor was checked/derived from exact
   tables. The scan is exhaustive **for each fixed length k≤28** and
   finds zero bad states among 229,362 states. It does not exclude a
   longer kernel element; no all-`n` injectivity claim is made.
4. **Support-depth lemma for `a3`.** The proof uses `d≥1` for
   nonidentity `h`, and relies on `Fin_d` being a subgroup (not a normal
   subgroup; conjugation can increase depth). The lower bound uses
   minimality of `d` to find a depth-`(d−1)` section with nontrivial
   root permutation, which moves the last digit of some length-`d`
   word. At depth `d+1` the resulting single-letter product is
   `BC⁻¹`/`CB⁻¹`, a root swap; at depth `d+2` the last-two-digit state
   function forces exact cancellation. Product-section orientation was
   verified formally on small tests. No finite truncation is assumed in
   the lemma or the induction for `θ_n`.
5. **`q_n` exact depth lower bound.** `Fin_d⊆Fin_{d+1}` is used; for
   `n≥1`, `9≤2n+8`, so `g∈Fin_{2n+8}`. If `q_n∈Fin_{2n+8}`, then
   `θ_n=g^{-1}q_n∈Fin_{2n+8}` since `Fin_{2n+8}` is a subgroup,
   contradicting `sd(θ_n)=2n+9`. Thus exact depth `2n+9` holds all `n`.
   Distinctness of `q_n` follows from distinct support depths, so
   `rist_G(0)` is infinite. Finite order of each `q_n` follows from
   finite support depth; **orders computed for n≤6 do not prove
   unboundedness all `n`**.
6. **D-C.** Only the known multiset wall and `B/B′` infinite-index
   obstruction are proved; no new realizable exponential family is
   claimed. The new a3 infinite-rigid candidate does not by itself
   prove type-richness or refute D-C.

---

## 5. Reproducibility pointers

- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD18_a2t.py`
  -> `output/routeD18_a2t.json`.
  Run `nice -n 10 python3 scripts/routeD18_a2t.py --maxk 28` to reproduce
  the stored 229,362-state scan (default `--maxk 24` takes ~5 s; `--maxk 28`
  takes ~40 s). Contains exact `u`, `[z,u]=c³`, `u²` section checks,
  canonical normal form relations, and per-length trap-search results.
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD18_a3.py`
  -> `output/routeD18_a3.json`. Contains `g` depth-9 certificate, `θ_n`
  and `q_n` support-depth certificates, `q_n` exact orders through `n=6`,
  lemma corroboration tests, automaton state checks, and section-formula
  verification.
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD18_dc.py`
  -> `output/routeD18_dc.json`. Records D-C gate status, obstructions,
  and the new a3 candidate.
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD18_report.md`
  (this file).
