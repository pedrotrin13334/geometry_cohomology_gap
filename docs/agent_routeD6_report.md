# Route D6 report: sphere increments in GS3/Hanoi, assignment-multiplicity audit, just-infinite reduction, and local transitivity criterion (2026-12-17)

Scope: Route D6 follow-up to D5.  Priorities: (1) D-C via D5-1
sphere increments and assignment multiplicity, including Basilica's
weak-branch obstruction; (2) D-A′ for just-infinite finite-rigid-
stabilizer diagonal subdirect groups; (3) D-intrans beyond
section-closure loops.  Labels: **PROVED**, **CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**.  No shared doc was modified.

New artifacts (only these were written):
- `scripts/routeD6_audit.py` -> `output/routeD6_audit.json`
- `docs/agent_routeD6_report.md` (this file)

All computations were light and single-threaded.

---

## 1. D-C: new sphere types, assignment multiplicity, and Basilica

### Claim D6-1 (finite-window new-sphere increments for GS3 and Hanoi3) — COMPUTATIONAL

Using the D5-1 invariant `s_R` (new cycle types first appearing at
exact word length `R`), exact BFS on level-4 actions (`output/routeD6_audit.json`):

- **GS3, level 4, R≤10** (ball 2+4+8+16+32+64+128+256+512+1020+2020):
  new sphere types per R: `2,1,0,3,0,3,0,5,0,3`; cumulative types
  `2,3,3,6,6,9,9,14,14,17`.  New types occur only at even radii in
  this window (`log s_R/R` up to 0.275 at R=4, 0.201 at R=8, 0.110 at
  R=10).
- **Hanoi3, level 4, R≤10**: new sphere types per R:
  `1,1,1,1,1,3,2,2,3,9`; cumulative `1,2,3,4,5,8,10,12,15,24`; at R=10
  `log s_10/10 = 0.220`.

These are finite-level/finite-radius illustrations only.  They do not
prove exponential new-sphere growth `s_R≥e^{cR}` for all large R;
level-4 quotients also have finite type sets.  Direct all-R proofs for
GS3/Hanoi remain **OPEN (GOAL)**.

### Claim D6-2 (assignment multiplicity cannot give a contradiction) — PROVED / COMPUTATIONAL

D4-3 left a caveat: with a fixed top permutation cycle type having `q`
distinct cycle lengths, freely decorating cycles can contribute a
factor like `binom(q+R, R)`.  The audit:
1. For `d=2`, cycle lengths of any element of `Aut(T_h)` are
   2-smooth powers of 2; the number of possible cycle lengths at level
   `h` is `h+1`.  For `d=3`, cycle lengths are `{2,3}`-smooth numbers
   `≤3^h`; counts at `h=2,4,6,8,10` are `7,19,37,62,93`
   (`output/routeD6_audit.json`), i.e. polynomial in `h`.
2. The free decoration count `binom(q+5,5)` grows with `h` (e.g. at
   `d=3,h=10`, `binom(98,5)=67,910,864`, `log/5=3.61`), so a naive
   assignment count can look exponentially large at fixed small `R`
   when `h` is large.
3. However this is **not** a lower bound on realized cycle types.  A
   word of length `R` has a fixed section-word representation with
   total section budget `≤KR` (D4-1); its sections along a top
   permutation cycle are products forced by the word, not freely
   assignable, and realizing arbitrary placements at depth `h` would
   require the Cover/routing property, which fails for `(BK)` branch
   families (RA18).  The free count ignores realizability and cannot
   produce a type-poorness contradiction.

Conclusion: the D4-3 assignment caveat is real as an artefact of free
counting but is **unusable** for a D-C proof; closing D-C requires an
explicit realizable sphere-type lower bound (D5-1) or a finite-group/
derived-length contradiction, not free assignment counts.

### Claim D6-3 (Basilica weak-branch obstruction clarified) — PROVED OBSTRUCTION

Basilica is weakly regular branch over `B'` with `B/B' ≅ Z²` infinite.
D3-5 requires a **finite-index** branching subgroup `K` so that
`K`-word length and `G`-word length are linearly equivalent and the
branching inclusion `K^d ≤ ψ(K∩St(1))` yields uniform linear depth-1
localization.  For `K=B'` infinite index this equivalence fails:
`k∈B'` of small `B`-word length may have arbitrarily large `B'`-word
length, and localization bounds read in `B'`-word length do not
transfer to `G`-balls of comparable radius.  Therefore even the
depth-1 localization step is not available for Basilica; H1 alone
(Basilica is a bounded automaton, `K=1` support constant) plus the
multiset wall D3-6/D4-3 does not supply local type variety.  A
weak-branch localization lemma for `B'` (e.g. control of the
distortion/word metric of `B'` and its generated local sections) is a
separate missing input.

### D-C status — GOAL

- GS3/Hanoi finite windows: new sphere types nonzero, but no rate
  proof.
- Free assignment multiplicity is not realizable and yields no
  contradiction.
- Basilica fails the finite-index localization hypothesis of D3-5.
D-C remains **OPEN (GOAL)**.

---

## 2. D-A′: just-infinite reduction of the diagonal subdirect case

### Claim D6-4 (just-infinite + infinite abelianization => Z) — PROVED

Let `G` be an infinite finitely generated just infinite group with
infinite abelianization `G/G'`.
- If `G'≠1`, just-infiniteness makes `G'` finite index, so `G/G'` is
  finite, contradiction.  Hence `G'=1` and `G` is abelian.
- A finitely generated infinite abelian group is just infinite iff it
  is `Z`: if it has rank `≥2`, a rank-1 direct summand is a nontrivial
  infinite-index subgroup; if it has nonzero finite torsion, the
  torsion subgroup is a proper nontrivial infinite-index subgroup
  (unless the whole group is finite, excluded).  Thus `G≅Z`.

Combined with D5-4 (infinite just-infinite virtually free =>
virtually cyclic), any just-infinite finite-rigid-stabilizer group
that is either virtually cyclic/free or has infinite abelianization is
tame and satisfies D-A′.  **Any counterexample to D-A′ which is just
infinite must therefore have finite abelianization** (and, if it were
solvable of finite derived length, all derived factors finite index).

### Claim D6-5 (diagonal subdirect normal form in the just-infinite case) — PROVED

For level-transitive self-similar `G` with finite rigid stabilizers,
D3-2 gives `m` and `K=St_G(m)` finite-index normal with `K` embedding
diagonally in `G^{L_m}` and trivial coordinate kernels; equivalently
every nontrivial `k∈K` has at least two nontrivial coordinate sections.
For `d=2,m=1`, Goursat (D4-4) makes `K` a graph of an isomorphism
between its two section images.

In the just-infinite case:
- `K` is a nontrivial normal finite-index subgroup (if `K=1` then `G`
  embeds in the finite group `Sym(L_m)`, so `G` is finite).
- Every characteristic subgroup `K^{(i)}` is normal in `G`; hence each
  is either trivial or finite index.  If some `K^{(i)}=1`, `K` is
  solvable and `G` is virtually solvable, satisfying D-A′.
- The open counterexample case is therefore: `K` is non-solvable
  (infinite derived series, every `K^{(i)}` finite index) and diagonal
  subdirect inside `G^{L_m}` with trivial coordinate kernels, while
  `G` is just infinite, non-virtually-free.  No such example is found
  in the small sweeps or named families; constructing one or proving
  its impossibility is the sharp remaining D-A′ gate.

Adversarial audit: D6-5 does not prove that diagonal subdirect
self-similar just infinite groups are branch or solvable.  The
non-graph subdirect relation `{(g,h,k):φ(g)φ(h)φ(k)=1}` for `d≥3`
(D4-4) prevents any purely group-theoretic graph classification from
closing `d≥3`; level-transitivity plus just-infiniteness must be used.

### D-A′ status — GOAL

D-A′ remains open; new reductions: infinite abelianization forces `Z`;
just-infinite finite-rigid-stabilizer counterexamples must have finite
abelianization and non-solvable diagonal `St_G(m)` (all derived terms
finite index).

---

## 3. D-intrans: local transitivity criterion and spine invariant

### Claim D6-6 (local transitivity criterion) — PROVED

Let `G ≤ Aut(T_d)` and suppose `G` is transitive on `L_{n-1}`
(`n≥1`, with `L_0` the root).  Fix a vertex `v∈L_{n-1}`.  Then `G` is
transitive on `L_n` iff the local child action of `St_G(v)` on the
`d` children of `v` is transitive.  More precisely, the image of
`St_G(v)` under the section map at `v`, restricted to the root
permutation on `L_1`, must be transitive on `d` letters.

Proof.  If `G` is transitive on `L_n` and `w,w'` are children of `v`,
choose `g∈G` with `g(w)=w'`; then `g(parent(w))=parent(w')`, i.e.
`g(v)=v`, so `g∈St_G(v)`.  Conversely, if `G` is transitive on
`L_{n-1}` and the local action at one `v` is transitive, for arbitrary
`x,y∈L_n` choose `h∈G` mapping `p=parent(x)` to `q=parent(y)`; then
`h(x)` is a child of `q`, and an element of `St_G(q)` (conjugate of
the one at `v`) maps `h(x)` to `y` by transitivity of the local
action.  QED.

### Claim D6-7 (ternary first split has a spine orbit) — PROVED

When `d=3`, every intransitive subgroup of `S_3` fixes a letter and has
order `≤2` (it is trivial or a single transposition; orbit partition
of the three children is `1+1+1` or `1+2`).  Consider a least level `n`
where `G` is transitive on `L_{n-1}` but not on `L_n`, and let `O` be
an orbit on `L_{n-1}` (if `n=1`, `O=L_0`).  For `v∈O`, the local
child action of `St_G(v)` is intransitive, hence has a fixed child
`c(v)`.  The set `{c(v):v∈O}` is `G`-invariant and contains a
`G`-orbit `O'` of size `|O|`:
- in the `1+2` case the fixed child is unique, so `G` maps `c(v)` to
  `c(gv)`;
- in the `1+1+1` case every child is fixed by `St_G(v)`, so the
  stabilizer of `c(v)` equals `St_G(v)` and the orbit has size `|O|`.
Call `O'` a **spine orbit**: it lies one level above `O` and has the
same cardinality `|O|`.  At deeper levels the spine orbit either
continues to have a fixed child (staying the same size) or its local
action becomes transitive (size triples); no monotonicity beyond the
first split is claimed.
(For general `d≥4` an intransitive subgroup can have orbit partition
`2+2` etc without a fixed letter, so this spine lemma is special to
`d=3` or to odd prime `d` where intransitive subgroups of `S_d` can
still lack fixed points for composite `d`.)

### Claim D6-8 (computed orbit profiles and local quotients) — COMPUTATIONAL

From `output/routeD6_audit.json`:

| group | orbit counts levels 1..4 | orbit sizes at L4 | first-split local quotient |
|---|---|---|---|
| `a2t_0a03c6c6c6` | `1,2,4,8` | `[3,6,6,6,12,12,12,24]` | `St(v)` at L3 order 32, image Q order 4, child action `<id,(23)>` with orbits `[1,2]` |
| `a2t_a15d2e5ada` | `1,2,4,9` | `[3,6,6,6,6,6,12,12,24]` | `St(v)` at L3 order 64, image Q order 16, child action `<id,(23)>` with orbits `[1,2]` |
| `a2t_78170470ab` | `1,1,1,1` | `[81]` | level-transitive |

Both intransitive candidates contain a spine orbit of size 3 at every
computed level (the diagonal words), consistent with D6-7; their first
split is exactly the `1+2` transposition case.  Recall from Route A9
that `a2t_0a03` is solvable of derived length 3 (tame) and that
`a2t_a15`'s derived-length pattern is open.  D4-6 showed their raw
section quotients are 2-groups; D5-7 showed section closure returns
the whole group for `a2t_0a03`.

### Proposed structural dichotomy D6-D (CONDITIONAL / GOAL)

For a finite-state self-similar group `G` on `T_3` (or more generally
where local intransitive child actions always have a fixed child),
define the **orbit-spine profile**: at each level record orbit counts
and local child orbit partitions.  The proposed dichotomy is:

> **D6-D.** Either
> (I) along some orbit branch the local child actions are transitive
> at all levels eventually, so `G` reduces to a level-transitive
> finite-state component (handled by the level-transitive route), or
> (II) there is a persistent split tree with spine orbits; then either
> `G` is tame/solvable (as `a2t_0a03`) or type-rich (D-C), i.e. no
> intransitive finite-state group can be a type-poor non-solvable
> counterexample to T.

Status: **GOAL / CONDITIONAL**.  D6-6/D6-7 give the local mechanism
and spine invariant behind the split case, and D6-8 verifies the two
ternary candidates; no proof of the "tame or type-rich" alternative is
obtained.  Note `a2t_a15` is a concrete test: if it is type-poor and
non-solvable non-VF, it would obstruct D6-D.

### D-intrans status — GOAL

D6-6 gives an exact local test for transitivity and D6-7 a new orbit
spine invariant for ternary groups; D4-6/D5-7 show both raw section
quotients and section closures fail as reductions, and `a2t_0a03` is
classified tame in Route A9.  D-intrans remains **OPEN (GOAL)**.

---

## 4. Adversarial audit summary

1. **D-C:** finite-window new-sphere counts for GS3/Hanoi are nonzero
   but do not prove exponential growth; free assignment multiplicity
   over distinct smooth cycle lengths is not realizable and yields no
   contradiction; Basilica lacks finite-index depth-1 localization.
   D-C remains OPEN.
2. **D-A′:** just-infinite infinite-abelianization groups are `Z`;
   just-infinite virtually free groups are virtually cyclic;
   just-infinite finite-rigid-stabilizer counterexamples must have
   finite abelianization and non-solvable diagonal `St(m)`.  No
   classification or counterexample found; D-A′ remains OPEN.
3. **D-intrans:** local transitivity criterion (D6-6) and ternary
   spine-orbit lemma (D6-7) are proved; orbit profiles verify the
   first split for both candidates; the tame-or-type-rich dichotomy
   D6-D is proposed but unproved.  D-intrans remains OPEN.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD6_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD6_audit.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD6_report.md`
