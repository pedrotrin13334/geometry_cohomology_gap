# Route D3 report: D-A′ obstructions/tame cases, H-local support audit, and section-closure reduction (2026-12-17)

Scope: continuation of Route D2 on the three corrected Route D gates:
(1) D-A′ after the `H wr Z` obstruction, (2) D-C using the D2
support facts, and (3) D-intrans section quotients.  Labels: **PROVED**,
**PROVED UNDER HYPOTHESES / CONDITIONAL**, **COMPUTATIONAL**, **GOAL**.
No shared doc was modified.

New artifacts (only these were written):
- `scripts/routeD3_localization.py` -> `output/routeD3_localization.json`
- `scripts/routeD3_intransitive.py` -> `output/routeD3_intransitive.json`
- `docs/agent_routeD3_report.md` (this file)

All computations were run sequentially with small caps (CPU kept light).

---

## 1. Gate D-A′: structural obstructions and tame cases

### Claim D3-1 (nonabelian lamp/wreath obstruction, general form) — PROVED

Let `H` be a finite nonabelian group and `B` an infinite group.  The
restricted wreath product `H wr B = (⊕_{b∈B} H_b) ⋊ B` is not
residually finite: `N′ = ⊕_b H_b′` is contained in every finite-index
subgroup of `H wr B`, and every residually finite quotient of `H wr B`
is metabelian when `B` is abelian.  (Proof is the D2-1 shift-lamp
argument; the only properties used are that `B` acts freely by left
translation on its index set and that a homomorphism from infinite `B`
to a finite group has nontrivial kernel.)

Consequences:
- No faithful action on a rooted tree (level-transitive or not,
  finite-state or not) of `H wr Z`, `H wr Z^k`, `H wr F_n`, or `H wr B`
  for any infinite `B`, with `H` finite nonabelian.  In particular the
  `A_5 wr Z`/`d ≥ 5` test is impossible, and so are non-solvable
  lamplighter mechanisms using *nonabelian* finite lamp groups.
- This is also an obstruction to the "lamp mechanism" in the original
  trichotomy (B): the only finite lamp groups that can act faithfully on
  a rooted tree as wreath products over `Z` are abelian ones.  Solvable
  lamp mechanisms with abelian lamps (lamplighter `C_2 wr Z`) remain
  possible and are already accounted for by VS.

### Claim D3-2 (normal form of finite rigid stabilizers) — PROVED

Let `G ≤ Aut(T_d)` be level-transitive self-similar with finite rigid
stabilizers.  By D2-3 there is `m` with `rist_G(v)=1` for every
`v ∈ L_m`.  Put `K = St_G(m) = ker(G → Sym(L_m))` (finite index).
Because every `k ∈ K` fixes `L_m` pointwise, the section maps give a
group homomorphism
\[
  \theta : K \longrightarrow \prod_{v\in L_m} G,\qquad
  k \longmapsto (k|_v)_{v\in L_m}.
\]
Then:
1. `θ` is injective (trivial sections at all level-`m` vertices and
   trivial action on `L_m` force `k = 1`);
2. **coordinate kernels are trivial:** if `k ∈ K` has `k|_u = 1` for
   all `u ≠ v` and arbitrary `k|_v`, then `k` acts trivially outside
   `T_v`, so `k ∈ rist_G(v) = 1`.  The same holds for `K′` and every
   characteristic subgroup of `K`.

Thus every finite-rigid-stabilizer level-transitive self-similar group
has a finite-index subgroup that is a **diagonal subdirect product**
inside a finite power of `G` with all coordinate kernels trivial.
This is the clean structural setting for D-A′; it does not by itself
force virtual freeness or virtual solvability (diagonal copies of an
arbitrary group satisfy it inside `G × G`, without being self-similar
as tree automorphisms).

### Claim D3-3 (tame cases) — PROVED

Let `G` be finitely generated level-transitive finite-state self-similar.
D-A′ holds in each of the following cases:
1. `G` is finite (trivial).
2. `G` has polynomial word growth: Gromov's theorem gives virtually
   nilpotent, hence virtually solvable.
3. The derived lengths `ℓ(G_n)` of the level quotients are uniformly
   bounded by `D`: `G^{(D)}` maps to `1` in every level quotient and
   `∩_n ker(G → G_n) = 1`, so `G^{(D)} = 1` and `G` is solvable,
   hence virtually solvable.  In particular, if every level quotient is
   metabelian with the same bound (or residually solvable with uniform
   derived length bound), then `G` is virtually solvable.
4. `G` has bounded exponent: the level quotients are `r`-generated
   finite groups of bounded exponent (`r` = number of states), so the
   restricted Burnside theorem bounds their orders uniformly; faithful
   residual finiteness then forces `G` finite.  Hence every infinite
   finite-state self-similar group has unbounded exponents along the
   level quotients.
5. `G` is virtually free: already covered by the VF branch.

Adversarial audit of finite-quotient tests.  The finite quotient
outside-block stabilizers do **not** detect infinite rigid stabilizers,
and can be nontrivial even when the infinite rigid stabilizer is
trivial.  Example (`output/routeD3_localization.json`): Bellaterra
(`C_2*C_2*C_2`, trivial rigid stabilizers by D9) has at level 4 an
outside-first-block stabilizer of order 4 and a shortest nontrivial
such word of length 6.  Hence finite-level rigid-stabilizer scans in
the small sweeps cannot decide D-A′ (they can only refute candidates
when they find a persistent liftable element).  D-A′ remains
**OPEN (GOAL)**; no new counterexample was found, and the `H wr Z`
family is removed by D3-1.

---

## 2. Gate D-C: H1, regular-branch localization, and the multiset wall

### Claim D3-4 (D2 support facts used here) — PROVED

For `g,h ∈ Aut(T_d)` and `k ≥ 1`,
`|supp_k(gh)| ≤ |supp_k(g)| + |supp_k(h)|`.  Hence a bounded automaton
state set with support constant `K` gives `|supp_k(w)| ≤ K |w|` for
every word, i.e. H1 with explicit constant.  Standard branch families
satisfy this: Grigorchuk `K=2`, Basilica `K=1`, GS3 `K=3`, Hanoi3
`K=1` (`output/routeD2_support_routing.json`).

### Claim D3-5 (depth-1 localization is linear in regular branch groups) — PROVED UNDER HYPOTHESES

Let `G ≤ Aut(T_d)` be a regular branch group over a finite-index
subgroup `K`: every section of a first-level vertex map gives
`K^d ≤ ψ(K ∩ St_G(1))`, and assume `K` is finitely generated by
`k_1,…,k_s` with fixed bounded localization words: for every first-level
vertex `v` and every `i` there is `w_{v,i} ∈ K ∩ St_G(1)` with sections
`(k_i at v, 1 elsewhere)` and `|w_{v,i}|_G ≤ L`.  (This is the standard
branching inclusion; `L` is a fixed constant depending only on the
branch structure.)

Then for every `k ∈ K` and every first-level vertex `v` there exists
`k^{(v)} ∈ rist_G(v)` whose section at `v` is exactly `k` (identified
with its action on `T_d`) and
\[
  |k^{(v)}|_G \le L |k|_K \le L C_K |k|_G,
\]
since finite-index subgroups have linearly equivalent word metrics.
Consequently:
- every cycle type realized by an element of the `K`-ball of radius
  `r` on a level `n` is realized as the **local** cycle type at a fixed
  first-level vertex by an element of `G` in the ball of radius
  `O(r)`, acting rigidly inside `T_v`;
- in particular, if `K` has exponential cycle-type variety (at any
  sequence of levels) then H-local holds for `G` at **depth 1**, with no
  addressing/depth cost;
- if `G` is level-type-poor then `K` is level-type-poor (the `K`-ball
  is contained in a fixed-radius rescaling of the `G`-ball); so D-C for
  a regular branch group is equivalent to ruling out type-poorness of
  the branching subgroup `K`.

Adversarial audit.  Depth 1 only: iterating the localization to depth
`h` multiplies word length by a factor `L` per level (or incurs the
superlinear addressing cost measured by RA18/Cover).  Hence D3-5 does
not make deep multi-vertex routing linear and does not prove H5.  The
exact shallow rigid data (`output/routeD3_localization.json`) are
consistent with short depth-1 rigid words: Grigorchuk and Basilica have
shortest nontrivial rigid word length 3 at their computed quotients,
GS3 length 12 at level 3, Hanoi3 length 8 at level 2.  But the finite
quotient local-type counts saturate at the small degrees (Grigorchuk
1→4 types, Basilica 1→4, GS3 1, Hanoi 1 by the closure radius) and the
Bellaterra fake-rigid phenomenon (D3-3 audit) shows finite-level
quotients are not asymptotic evidence.

### Claim D3-6 (multiset/type-locality wall) — PROVED

Let
`t_l = sup_{m≥0} #{ct_m(g) : g has word length exactly l}` be the
number of level-`m` cycle types of sphere words of length `l`,
maximized over levels `m`.  Assume `log t_l = o(l)`.  This holds in
particular if `G` is level-type-poor: for every `ε>0` and all large `l`
one has `t_l ≤ sup_m tau_m(l) ≤ e^{ε l}`, uniformly in `m`, so
`log t_l / l → 0`.  Then the number of distinct cycle types obtainable
as multiset unions of independent rigid local sections (evaluated at a
common target level) with total word-length budget `R` is `exp(o(R))`.

Proof sketch.  The cycle type of an element fixing a level with sections
`(g_i)` on disjoint subtrees is the multiset union of the local cycle
types of the `g_i` (D13).  The generating function for multisets of
colored parts of weight `l` with `t_l` colors is
\[
  F(x)=\prod_{l\ge1}(1-x^l)^{-t_l}.
\]
For fixed `ε > 0`, choose `L` so that `t_l≤e^{ε l}` for `l≥L`.  Parts
with `l<L` have finitely many types and contribute only a polynomial
factor in the budget; for parts with `l≥L`, standard colored-partition
estimates give `log [x^{≤R}]F ≤ C(ε R + √R) + o(R)` (using the weight
bound `Σ m_l l ≤ R` and the multiplicity bound
`binom(t_l+m_l-1,m_l)`).  Since `ε` is arbitrary, `log count = o(R)`.
QED.

Consequence (negative meta-theorem for D-C).  The old support-pattern
program cannot prove D-C by contradiction from type-poorness: once the
group is type-poor, local sphere type variety is subexponential, and
forgetting positions (which cycle types must do) leaves only a
multiset count of size `e^{o(R)}`.  To prove D-C one must use a
mechanism that is **not** a multiset of local types (for example,
products around cycles of a nontrivial top permutation, or a
finite-group/derived-length obstruction to type-poorness), or prove a
direct lower bound on sphere type variety.

The finite-window multiset table in `output/routeD3_localization.json`
(`bounded_2`, `subexp_sqrt_l`, `exp_0.25_l`, `exp_0.5_l` at
`R≤40`) is only illustrative: at these radii the partition factor still
dominates and the `log/R` columns have not separated; the proved
statement is asymptotic.

### D-C status — GOAL

- Standard branch families are bounded automata and satisfy H1 with
  explicit `K`; H1 is available there.
- H2 linear routing is false/impossible for `(BK)` branch families by
  RA18 and the product-packing cost; depth-1 localization is linear
  only in regular branch groups (D3-5).
- Since `type-poor ⇒ sphere types t_l=e^{o(l)}` and any independent
  multiset construction is `e^{o(R)}` (D3-6), the only surviving
  analytic core is exponential local/sphere type variety (H-local/H5)
  or a non-multiset mechanism.  D-C remains open.

---

## 3. Gate D-intrans: section closure and intransitive candidates

### Claim D3-7 (root-action lemma) — PROVED

Let `G ≤ Aut(T_d)` be a nontrivial self-similar group.  Then `G` acts
nontrivially on `L_1`.  Equivalently, if `G` fixes `L_1` pointwise then
`G = 1`.

Proof.  Suppose every element fixes `L_1`.  We show by induction that
every element fixes `L_n` pointwise for all `n`.  Assume every element
of `G` fixes `L_n` pointwise.  Take `g ∈ G`; it fixes `L_1`, and for
each first-level vertex `v` its section `g|_v` belongs to `G` by
self-similarity, hence fixes `L_{n-1}` of the subtree pointwise.  Since
`g` fixes `v` and acts inside `T_v` by `g|_v`, it fixes all level
`n+1` descendants below `v`; all `v` are covered, so `g` fixes
`L_{n+1}` pointwise.  By induction `g` fixes every finite level; the
action is faithful, so `g = 1`.  QED.

Thus genuine intransitivity requires either a nontrivial root action
that is not transitive (e.g. a fixed letter), or root transitivity with
orbit splitting at a deeper level (as in D3-9).

### Claim D3-8 (section closure is finite-state self-similar) — PROVED

Let `G` be a finite-state automaton group and `Q ≤ G` finitely
generated.  Let `Q^sat` be the subgroup generated by all sections
`q|_v` (`q ∈ Q`, `v` any vertex; equivalently by the sections of a
finite generating set of `Q`).  Then `Q^sat` is finitely generated and
finite-state self-similar.

Proof.  Write each generator of `Q` as a word of bounded length `L` in
the finite state alphabet `S` of `G`.  Every section of such a word is
again a word of length `≤L` in `S`, and the set `T` of all sections of
the finitely many generators is finite (finitely many words of length
`≤L`).  The sections of an element of `T` lie in `T` by construction
(iterating the section map).  Hence `Q^sat = ⟨T⟩` is generated by the
finite section-closed set `T`, so it is a finite-state self-similar
group.  QED.

Adversarial audit for the reduction.  `Q^sat` contains `Q` and is
self-similar finite-state, but it is **not** a quotient of `Q` or of a
finite-index subgroup of `G`, and its growth/conjugacy properties are
not controlled by `Q`.  Hence D3-8 does not prove that a counterexample
descends to a level-transitive finite-state counterexample.  For the
two intransitive ternary candidates below, the raw section quotients
`Q_x` are proper subgroups of `G_3` (orders 8 inside 96, and 32 inside
192; `output/routeD3_intransitive.json`), so the naive section-quotient
descent shrinks at the computed levels but has no proved termination
or level-transitivity invariant.  **D-intrans remains GOAL.**

### Claim D3-9 (intransitive candidates and derived lengths) — COMPUTATIONAL

For the two root-transitive but not level-transitive non-metabelian
2-state ternary fingerprints:
- `a2t_0a03c6c6c6`: level orders (levels 1..6)
  `6, 24, 96, 384, 1536, 6144`; GAP derived lengths
  `2, 3, 3, 3, 3, 3`.
- `a2t_a15d2e5ada`: level orders `6, 48, 192, 1536, 12288, 98304`;
  GAP derived lengths `2, 3, 3, 4, 4, 4`.

Both act transitively on `L_1` (`S_3` root action) but split at level 2
into orbits `3,6` and at level 3 into `3,6,6,12`; `9 ∤ |G_2|` forces
the level-2 failure.  Their computed derived lengths stabilize through
level 6 (3 and 4 respectively), consistent with solvable (VS) level
quotients, but uniform boundedness of `ℓ(G_n)` for all `n` is not
proved; they are not established counterexample candidates.  Section
quotients at level 4: `a2t_0a03` has `|G_4|=384`, `|St(1)|=64`,
`|Q_x|=8` (proper subgroup of `G_3` of order 96); `a2t_a15d` has
`|G_4|=1536`, `|St(1)|=256`, `|Q_x|=32` (proper subgroup of `G_3` of
order 192).

---

## 4. Adversarial audit summary

1. **D-A′:** nonabelian lamp/wreath products are impossible as tree
   automorphism groups (D3-1); finite rigid stabilizers give an
   eventual diagonal normal form (D3-2); tame cases (finite, polynomial
   growth, uniformly bounded derived length, bounded exponent) close
   (D3-3).  Finite-level rigid stabilizers are unreliable (Bellaterra
   fake order 4 at level 4); D-A′ stays open.
2. **D-C:** H1 is available for bounded standard branch groups;
   depth-1 localization in regular branch groups is linear and reduces
   H-local to sphere type variety in the branching subgroup `K`
   (D3-5); but under type-poorness the multiset mechanism can only
   produce `e^{o(R)}` cycle types (D3-6), so no support/multiset
   counting can prove D-C from type-poorness.  D-C stays open, with
   H5/exponential sphere variety or a non-multiset finite-group
   mechanism as the exact remaining gate.
3. **D-intrans:** nontrivial self-similar groups have nontrivial root
   action (D3-7); section closure is finite-state self-similar (D3-8)
   but uncontrolled and not a quotient, so reduction does not close;
   two genuine root-transitive non-level-transitive non-metabelian
   examples have small stabilized level derived lengths through level 6
   (D3-9).  D-intrans stays open.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD3_localization.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD3_intransitive.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD3_localization.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD3_intransitive.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD3_report.md`
