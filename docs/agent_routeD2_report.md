# Route D2 report: D-A′ obstruction, support/routing audit, and non-level-transitive reduction (2026-12-17)

Scope: follow-up to `docs/agent_routeD_report.md` on the three open
Route D gates D-A′, D-C, and D-intrans.  Labels: **PROVED**,
**PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.  A false
statement is marked **PROVED (REFUTED)** when the refutation is a
theorem, or **COMPUTATIONAL (REFUTED)** when only finite data are used.
No shared doc was modified.

New artifacts (only these files were written):
- `scripts/routeD2_structure_scan.py` -> `output/routeD2_structure_scan.json`
- `scripts/routeD2_support_routing.py` -> `output/routeD2_support_routing.json`
- `scripts/routeD2_reduction_audit.py` -> `output/routeD2_reduction_audit.json`
- `docs/agent_routeD2_report.md` (this file)

---

## 1. Goal 1 — D-A′ and the `H wr Z` test

### Claim D2-1 (nonabelian wreath products are not residually finite) — PROVED

Let `H` be a finite nonabelian group and `B` an infinite group.  Let
`G = H wr B = (⊕_{b∈B} H_b) ⋊ B` be the restricted wreath product (the
only finitely generated wreath product when `B` infinite), with base
`N = ⊕_{b∈B} H_b = [H,B]`.  Then:

1. `G` is not residually finite; in fact `N′ = ⊕_b H_b′` is contained
   in every finite-index subgroup of `G`.
2. Every residually finite quotient of `G` factors through the
   metabelian-base group `H^ab wr B = (⊕_{b∈B} H_b/H_b') ⋊ B`; in
   particular for `B=Z` it is a quotient of the metabelian group
   `H^ab wr Z`, hence is metabelian/solvable. (Audit correction: for
   general nonabelian `B` the quotient need not be metabelian/solvable;
   only `B=Z` or solvable `B` gives solvability.)

Proof.  Let `K ◁ G` be finite index (for residual finiteness it suffices
to consider normal finite-index subgroups; a non-normal finite-index
subgroup contains its normal core).  Put `Q = N/(K∩N)`; it is finite.
Conjugation by `B` on `N` induces a homomorphism `B -> Aut(Q)`; let
`B_0` be its kernel, a finite-index normal subgroup of `B`.  Since `B`
is infinite and `Aut(Q)` is finite, `B_0` contains some `b ≠ 1`.
The left action of `b` on the index set `B` is fixed-point-free:
`b x = x` implies `b = 1`.

Let `φ : N -> Q` be the quotient map and `A = φ(H_x)`.  Because `b`
acts trivially on `Q`, `φ(H_{b x}) = φ(b H_x b^{-1}) = φ(H_x) = A`.
The groups `H_x` and `H_{b x}` commute in `N` (`x ≠ b x`).  For any
`a, a′ ∈ A`, choose `h ∈ H_x`, `h′ ∈ H_{b x}` with `φ(h)=a`,
`φ(h′)=a′`; then `a a′ = φ(h h′) = φ(h′ h) = a′ a`.  Thus `A` is
abelian, so `φ(H_x′) = 1` and `H_x′ ≤ K∩N`.  As `x` is arbitrary,
`N′ ≤ K∩N ≤ K`.  Since `H` is nonabelian, `H′ ≠ 1`, so `N′ ≠ 1`.
Hence no finite-index normal subgroup avoids `N′`, proving (1).
For (2), if `Q_0` is a residually finite quotient of `G` with kernel
`K_0`, then `K_0` is the intersection of finite-index normal subgroups
of `G`, each containing `N′`; so `N′ ≤ K_0` and `Q_0` is a quotient of
`G/N′ = (⊕_b H_b/H_b′) ⋊ B`, which is metabelian when `B` is abelian
(in particular for `B=Z`).  QED.

### Corollary D2-2 (no faithful self-similar `H wr Z`; the A5/d≥5 test is empty) — PROVED

Let `B = Z` and let `H` be finite nonabelian, e.g. `H = A_5 ≤ S_5`.
There is **no** faithful action of `H wr Z` on a rooted tree `T_d`
(level-transitive or not, finite-state or not), hence in particular no
finite-state self-similar realization on any `d ≥ 5`.  In fact every
residually finite quotient of `H wr Z` factors through the solvable
group `H^ab wr Z`.

Proof.  `Aut(T_d)` is the inverse limit of the finite groups
`Aut(T_n)`, hence is residually finite, and every subgroup of a
residually finite group is residually finite.  A faithful action on
`T_d` would embed `H wr Z` in `Aut(T_d)`, contradicting D2-1.  QED.

Adversarial audit.  (i) The hypothesis `H` nonabelian is sharp:
`H = C_2` gives the solvable lamplighter `C_2 wr Z`, which is realized
by the 2-state binary automaton and is residually finite (D12); the
same holds for abelian `H`.  (ii) `B` infinite is sharp: `H wr B` is
finite for finite `B`.  (iii) This removes the `H wr Z` (`H` finite
non-solvable, `d ≥ 5`) family from the D-A′ test list entirely: the
report D-A′ section suggested it as the natural candidate, but it
cannot even act faithfully on a rooted tree.  It does **not** prove
D-A′ for other finite-state self-similar groups.

### Claim D2-3 (finite rigid stabilizers become eventually trivial) — PROVED

Let `G ≤ Aut(T_d)` be level-transitive with all rigid vertex
stabilizers finite.  Then there exists `m ≥ 1` such that
`rist_G(v) = 1` for every vertex `v` at level `m`.

Proof.  For `v` at level `k`, let `N_k = |rist_G(v)|`; level-transitivity
makes this independent of `v` (conjugates have equal order).  If `w` is
a child of `v`, then `rist_G(w) ≤ rist_G(v)`, so `N_{k+1} ≤ N_k`.
The nonincreasing positive integers stabilize: `N_k = N_m = N` for all
`k ≥ m`.  Suppose `N > 1`.  Pick `v ∈ L_m` and a child `w`; then
`rist_G(w) ≤ rist_G(v)` and both have order `N`, hence
`rist_G(w) = rist_G(v)`.  For every child `w_i` of `v`, level
transitivity of `G_v` on children (conjugating by an element sending
one child to another) gives `rist_G(w_i) = rist_G(v)`.  An element
`g ∈ rist_G(v)` therefore fixes every vertex outside `T_{w_i}` for all
children `w_i`, as well as outside `T_v`; since the `T_{w_i}` cover all
descendants of `v`, `g` fixes every vertex of the tree.  Faithfulness
gives `g = 1`, contradicting `N > 1`.  Hence `N_m = 1`.  QED.

Remarks and audit.  This does not say `St_G(m) = ∏ rist(v)` (false, as
recorded in Route D) and does not imply virtual freeness (lamplighter
has `rist = 1` at every vertex).  It says finite-rigid-stabilizer
groups have a finite level beyond which every rigid vertex stabilizer
is trivial.  Finite-state self-similarity was not used.

### Claim D2-4 (partial D-A′ closures) — PROVED

Let `G` be a finitely generated level-transitive finite-state
self-similar group with finite rigid stabilizers.
1. If `G` has polynomial word growth, then `G` is virtually nilpotent
   (Gromov), hence virtually solvable; so D-A′ holds.
2. If `G` is virtually free, D2-1 of the previous report ((VF) =>
   finite rist) is the converse direction; no new case.
3. If the level quotients `G_n` are solvable of uniformly bounded
   derived length `≤ D`, then `G` is solvable (derived length `≤ D`):
   `G^{(D)}` maps to `1` in every `G_n`, and `∩_n ker(G→G_n) = 1`,
   since the tree action is faithful.  Thus `G` is virtually solvable
   and D-A′ holds.  (This argument does not need finite rigid
   stabilizers; it is the standard L3/bounded-derived-length closure.)

Adversarial audit of D-A′ status.  D-A′ remains **OPEN (GOAL)**.
The only proposed non-solvable non-virtually-free test (`H wr Z`) is
killed by D2-1/Corollary D2-2.  A small search of the fully swept
classes (42 a3, 34 a2t, 117 a2t4, 25 a4b fingerprints; see
`output/routeD2_structure_scan.json`) finds many transitive
non-metabelian fingerprints, but finite-level rigid-stabilizer tests
cannot decide their infinite rigid stabilizers, and the finite ones are
trivial for D-A′.  No new candidate refuting D-A′ was found.  In
particular, the A5-root search in
`docs/other_automata_direction_results.md` either stabilizes at a
finite level quotient (true A5-root row `43d44da59b` level-4 order
23040 both at level 3 and 4) or is class-rich at the ball level; it
does not supply an infinite finite-rigid-stabilizer counterexample.

---

## 2. Goal 2 — D-C: support, routing, and the weakened route

### Claim D2-5 (support subadditivity) — PROVED

For `g,h ∈ Aut(T_d)` and `n ≥ 1`, let
`supp_n(g) = {v ∈ L_n : g|_v ≠ 1}`.  Then for every `k ≥ 1` (with
sections at level `k` understood through the action on level `n > k`),
\[
  |\operatorname{supp}_k(gh)| \le |\operatorname{supp}_k(g)|
                               + |\operatorname{supp}_k(h)|.
\]
Proof.  For `v ∈ L_k`, `(gh)|_v = g|_{h(v)} ∘ h|_v` (with the
appropriate left/right section convention; `h` permutes `L_k`
bijectively).  If `h|_v = 1` and `(gh)|_v ≠ 1`, then `g|_{h(v)} ≠ 1`,
and `v ↦ h(v)` is injective on such vertices, giving at most
`|supp_k(g)|` of them; all other nontrivial `v` lie in `supp_k(h)`.
QED.  The randomized check in `output/routeD2_support_routing.json`
(320 random pairs on `T_2` level 4 and `T_3` level 3) has 0 violations.

### Claim D2-6 (bounded automata satisfy H1) — PROVED

If `G` is generated by a finite set `S` of states with a uniform support
bound `K = max_{s∈S, n≥1} |supp_n(s)| < ∞` (a bounded automaton), then
every word of length `R` has `|supp_n(w)| ≤ K R` at every level `n`.
This is immediate from D2-5 by induction on `R`.

Computed constants from `output/routeD2_support_routing.json`
(levels 1..10):

| group | max state activity levels 1..10 | bounded K |
|---|---|---|
| Grigorchuk | 2 | 2 |
| Basilica | 1 | 1 |
| GS3 | 3 | 3 |
| Hanoi 3 | 1 | 1 |
| Bellaterra | `2,4,8,…,1024` (`2^n`) | unbounded |
| lamplighter | `2,4,8,…,1024` (`2^n`) | unbounded |
| combined `<Grig, lamplighter>` state `y` | `2^n` | unbounded |
| ternary 2-state candidate state `b` | `3·2^{n-1}` | unbounded |

Thus the standard named branch families do satisfy H1 with explicit
constants; H1 is not the fatal obstruction for them.  However:

### Claim D2-7 (H1 is not a consequence of finite-state self-similarity, even under D-C hypotheses or VF) — PROVED / COMPUTATIONAL

1. **[PROVED, COMPUTATIONAL check]** Bellaterra (`C_2*C_2*C_2`,
   virtually free, trivial rigid stabilizers by D9) has state
   `a = (c,c)σ` whose sections are all nonidentity states `a,b,c`, so
   its support at level `n` is exactly `2^n`.  This strengthens the
   Route D lamplighter example D8: H1 fails even for virtually free
   groups.
2. **[PROVED]** Let `G = <Grigorchuk group, lamplighter group> ≤
   Aut(T_2)` generated by the six states
   `a,b,c,d` of the Grigorchuk group and `x=(y,x)σ`, `y=(y,x)` of the
   lamplighter.  Then:
   - `G` is finite-state self-similar (the six states are closed under
     sections);
   - `G` is level-transitive (it contains the level-transitive
     Grigorchuk subgroup);
   - `G` has exponential word growth (it contains `C_2 wr Z`);
   - `G` is not virtually solvable (it contains the Grigorchuk group,
     which is not virtually solvable, and subgroups of virtually
     solvable groups are virtually solvable);
   - `G` has infinite rigid vertex stabilizers (it contains the rigid
     stabilizers of the branch Grigorchuk subgroup);
   - the generator `y` has all `2^n` sections at level `n` nonidentity
     (`x` and `y` alternate), so `|supp_n(y)| = 2^n`.

   Therefore H1 fails even with level-transitivity, finite-state,
   exponential growth, infinite rigid stabilizers, and non-virtually-
   solvability all present.  The group is weakly branch (via the
   Grigorchuk subgroup); whether it is branch (`[G:Rist_G(n)] < ∞`) is
   not decided here (GOAL).  Its level-4 quotient order is 32768
   (GAP spot check; level orders 2,8,128,32768), larger than the
   Grigorchuk level-4 order 4096.
3. **[COMPUTATIONAL]** The 2-state ternary group
   `a=(1,1,1)σ`, `b=(b,b,a)` (`output/routeD2_structure_scan.json`)
   has exact
   support `3·2^{n-1}` for `b`, computed levels 1..10 (3,6,12,24,…,
   1536).  Its level actions are transitive at levels 1..5 and its
   level orders are `3, 3^4, 3^9, 3^23, 3^64` at levels 1..5;
   derived lengths of level quotients are `1,2,3,4,5`; outside-block
   pointwise stabilizer orders are `1, 3, 3, 243` at levels 1..4.
   Its level orders 3,81,19683 and level class counts 3,17,99 match
   the atlas fingerprint `a2t_78170470ab` (a different 2-state
   ternary representative; exact group isomorphism is not certified
   here), and the level-5 ball data match the atlas ball census.
   This is another finite-state self-similar level-transitive group
   with unbounded support; its infinite group is strongly branch-like,
   but non-solvability/infinite rigid stabilizers are not proved here
   (GOAL; see also the D-C candidate discussion below).

### Claim D2-8 (H2 / linear Cover failure) — PROVED UNDER HYPOTHESES (restated) + COMPUTATIONAL

The Route A3 obstruction RA18 remains: for a regular branch family with
superlinear branch-kernel level-order growth (`(BK)`, e.g. Grigorchuk,
GS3, Basilica, Hanoi), no linear-radius sequence `R_n = C n` can satisfy
Cover `π_n(B_{R_n}) = G_n`, because Cover implies
`log |G_n| ≤ R_n log(2r+1)`.  Exact small-level data
(`output/routeD2_support_routing.json`; `r` = number of state
generators):

| group | level orders / log₂ | Cover radius lower bound (linear ratio) | exact diameters |
|---|---|---|---|
| Grigorchuk, r=4 | 1, 3, 7, 12, 22 bits | 1, 1, 3, 4, 7 (ratio up to 1.4) | 1,4,8,24 at levels 1–4 |
| Basilica, r=2 | 1, 3, 6, 12, 23 bits | 1, 2, 3, 6, 10 (ratio up to 2.0) | 1,4,8,16 at levels 1–4 |
| GS3, r=2 | 1.585, 4.75, 11.09, 30.11, 87.17 bits | 1, 3, 5, 13, 38 (ratio up to 7.6) | 1,4,12 at levels 1–3 |
| Hanoi 3, r=3 | 2.59, 9.34, 29.60, 90.40 bits | 1, 4, 11, 33 (ratio up to 8.25) | 2,10 at levels 1–2 |

The exact diameters alone (Grigorchuk 1,4,8,24) already show the
addressing cost is not linear in the level.

The product-packing clause of H2 is also incompatible with
`k = Θ(R)` independent local elements at distinct vertices at depth
`h`: one needs `d^h ≥ k`, hence `h ≥ log_d k`, and a per-vertex
routing cost yields `k h ≥ R log_d R`, superlinear in `R`.  The
numerical table in `packing_obstruction_sample` gives
`kh/R = 4,6,…` at `R=16,64,…`.  This is **PROVED UNDER HYPOTHESES**
(assuming a per-placement addressing cost) and is a warning that an
H2-style linear product budget cannot supply the multiset engine of
D14.  It is not by itself a proof that no amortized routing exists.

### Claim D2-9 (sharp surviving local criterion H-local) — PROVED UNDER HYPOTHESES

The support route should be weakened to a single-vertex statement:

> **(H-local)** For some `c > 0`, some sequence `R_j → ∞`, vertices
> `v_j` at depths `h_j ≤ C R_j`, and elements supported in `T_{v_j}`
> inside `B_{C R_j}(G)`, the number of distinct cycle types on `T_{v_j}`
> (or on the relevant levels) is at least `e^{c R_j}`; alternatively,
> the ball's own sphere types grow exponentially at infinitely many
> radii.

If H-local holds, then `G` is type-rich in the sense of Route D
Section 0.1, hence not subexponential in classes by D6.  This removes
the false H1/H2/H3/H4 conjunction and the false ordered support
injection.  Conversely, D14 shows the multiset engine cannot produce
`e^{cR}` types from bounded local type variety; so any proof of D-C
must establish either H-local or an exponentially growing depth-
stratified local variety (H5).  H-local itself remains **GOAL**.

### Candidate data for D-C/H5 — COMPUTATIONAL, not proof

The ternary 2-state group `a=(1,1,1)σ`, `b=(b,b,a)` has ball sizes
`1,5,13,29,61,125,249,477,909,1725,3253,6109,11425` through R=12, and
cycle-type counts on level 5: 1,3,4,6,8,12,13,20 at R=0,2,4,6,8,10,11,
12; the finite-window type rate `h_type = log(types)/R` falls from
0.448 (R=4) to 0.233–0.250 (R=11–12).  This is the same finite-window
caveat as Fabrykowski–Gupta: it does **not** prove type-poorness, nor
even exponential word growth (the ball ratio 1.84 at R=13 could still
decay as in an intermediate-growth group).  It is a concrete
type-poor-window candidate for the exponential sphere-variety question,
not a counterexample.

### D-C status

D-C (infinite rigid stabilizers + not virtually solvable => type-rich)
remains **GOAL**.  What is now clear:

- H1 cannot be derived from finite-state self-similarity, even with
  infinite rigid stabilizers and non-VS, and even fails for VF
  Bellaterra (D2-7).
- Standard named branch groups are bounded automata and satisfy H1
  with explicit `K` (D2-6), so H1 is available there if one assumes
  bounded activity.
- H2 linear Cover is impossible for the `(BK)` regular-branch families
  (RA18/D2-8), and packing costs are superlinear for `Θ(R)` addressed
  local pieces.
- The support-pattern injection is false (D13), bounded local variety
  gives only `exp(O(√R))` multisets (D14), so H5/H-local is the
  unavoidable remaining analytic input.

---

## 3. Goal 3 — Non-level-transitive reduction and candidates

### Claim D2-10 (finite-index and quotient propagation) — PROVED

Let `G` be finitely generated.
1. If `K ≤ G` has finite index, then `G` has exponential word growth iff
   `K` does.  If `K` has exponential conjugacy growth then `G` does
   (Route D Claim D1); contrapositively, if `G` has subexponential
   conjugacy growth then `K` does.  Hence every finite-index subgroup
   of a counterexample (exp word growth, subexp classes) is a
   counterexample.  Conversely, if `G` has exponential word growth and
   `T` holds for `K`, then `K` has exponential classes and D1 gives `T`
   for `G`.
2. If `Q` is a finitely generated quotient of `G` with induced
   generating set, then `c_Q(R) ≤ c_G(R)`: distinct `Q`-conjugacy
   classes in `B_R(Q)` lift to distinct `G`-conjugacy classes in
   `B_R(G)` (choose a word lift; if two lifts were `G`-conjugate,
   their images would be `Q`-conjugate).  Hence every exponential-growth
   quotient of a counterexample is a counterexample; and if `G` has
   exponential growth and `T` holds for an exponential-growth quotient
   `Q`, then `Q` has exponential classes, so `c_G ≥ c_Q` gives `T` for
   `G`.

### Claim D2-11 (root-stabilizer section descent) — PROVED (partial reduction)

Let `G ≤ Aut(T_d)` be finitely generated self-similar and let
`H = St_G(1) = ker(G → Sym(L_1))`, a finite-index subgroup.  For each
`x ∈ L_1`, the section map
\[
  \psi_x : H \to \operatorname{Aut}(T_x) \cong \operatorname{Aut}(T_d),
  \qquad h \mapsto h|_x,
\]
is a group homomorphism because `H` fixes every first-level vertex
(`(h_1 h_2)|_x = h_1|_{h_2(x)} h_2|_x = h_1|_x h_2|_x`).  Let
`Q_x = \psi_x(H)`.  The product map
`H → ∏_{x∈L_1} Q_x` is injective: if all sections at level 1 are
trivial and `h` fixes level 1, then `h` acts trivially on the whole
tree, so `h = 1`.

Consequently, if `G` is a counterexample, then:
- `H` is a counterexample (Claim D2-10(1));
- if `H` has exponential growth (it does, being finite index in `G`),
  at least one `Q_x` has exponential growth: if all `Q_x` had
  subexponential growth, their finite product and hence `H` would have
  subexponential growth;
- that `Q_x` is a quotient of `H`, so by Claim D2-10(2) it is a
  counterexample.

Thus a counterexample survives as an exponential-growth section
quotient at every step of the orbit decomposition.  Iterating produces
an infinite chain of counterexample quotients if no node in the
descent is level-transitive.

Adversarial audit.  The section quotient `Q_x` need **not** be
level-transitive and need **not** be self-similar as a subgroup of
`Aut(T_d)`: its elements' sections lie in `G`, not necessarily in
`Q_x`.  Computation on the two root-transitive but non-level-transitive
ternary candidates (`output/routeD2_reduction_audit.json`, level 3):
- `a2t_0a03c6c6c6`: `|G_3|=96`, `|H|=16`, section image `Q_x` at each
  first-level vertex has order 4 and orbit sizes `[1,2,2,4]` on the 9
  suffix points;
- `a2t_a15d2e5ada`: `|G_3|=192`, `|H|=32`, section image order 8 with
  orbit sizes `[1,1,1,2,4]`.
So `Q_x` is not level-transitive on its subtree, and the reduction does
not close formally.  **D-intrans remains GOAL.**

### Claim D2-12 (genuine non-level-transitive finite-state examples) — COMPUTATIONAL

1. **Root-transitive but not level-transitive, non-metabelian.**  The
   two 2-state ternary fingerprints `a2t_0a03c6c6c6` and
   `a2t_a15d2e5ada` act transitively on `L_1` (root group `S_3`), but
   split at level 2 into orbits of sizes `3,6` and further at level 3
   into `3,6,6,12`.  Their level orders are `6,24,96,384` and
   `6,48,192,1536` (levels 1–4); `9 ∤ 24`, so level-transitivity at
   level 2 is impossible by order divisibility.  GAP derived lengths
   at levels 1–4 are `2,3,3,3` and `2,3,3,4` respectively (both
   non-metabelian).  These are genuine non-level-transitive examples
   with transitive root action, not merely unused-alphabet artifacts.
2. **Unused-letter artifact.**  The binary lamplighter embedded in
   the 2-state ternary sweep (`a2t_cf9be944d3`) has level orbits
   `2` (or sizes `1,2`), `4` (`1,2,2,4`), `8`; a fixed third letter is
   never reached.  It is isomorphic to the level-transitive binary
   lamplighter `C_2 wr Z`.  Here non-level-transitivity is removed by
   restricting to the reachable subtree.
3. **Sweep counts** (`output/routeD2_structure_scan.json`):
   non-level-transitive fingerprints / total checked were
   `4/42` (a3), `16/34` (a2t), `72/117` (a2t4, levels 1–2),
   `4/25` (a4b).  Root-transitive-but-not-level-transitive counts were
   `3, 8, 20, 3`.  Among the a2t exponential-labeled non-level-
   transitive fingerprints, 7 exist; two are the root-transitive
   non-metabelian examples above, and five are unused-letter
   lamplighter/odometer degenerations.  In the a3 and a4b sweeps every
   non-level-transitive fingerprint is finite (growth row `finite`).
   In `a2t4` only level-2 data exist, so non-solvability there is not
   decided.

### D-A′ without level-transitivity: audit warning

It is tempting to combine a non-solvable virtually free group and a
solvable exponential group (e.g. Bellaterra × lamplighter) to refute
D-A′ if level-transitivity is dropped, all factors having finite rigid
stabilizers.  This does **not** give a self-similar subgroup of
`Aut(T_d)` by placing the two actions on separate first-level
subtrees: self-similarity requires the section at depth 1 to be an
element of the same subgroup acting from the root, and the naive
product embedding fails that closure.  No finite-state self-similar
non-level-transitive counterexample to D-A′ was constructed; this
remains GOAL.

---

## 4. Adversarial audit summary

1. **`H wr Z` (`H` finite non-solvable) is impossible, not merely
   open** (D2-1/D2-2): `H wr Z` is not residually finite, while every
   tree automorphism group is residually finite.  The report's earlier
   claim that "there is no obstruction from the fixed-alphabet barrier"
   missed this stronger obstruction.
2. **Finite rigid stabilizers become trivial beyond a finite level**
   (D2-3); this is a clean normal form for D-A′, but does not prove
   virtual freeness or virtual solvability.
3. **H1 linear support is false in every regime**: lamplighter (D8),
   Bellaterra (VF, D2-7), combined Grigorchuk+lamplighter (infinite
   rigid stabilizers, not VS, exponential, D2-7), and the ternary
   2-state candidate (`3·2^{n-1}`, D2-7).  It is true for the standard
   bounded branch automata with explicit constants (D2-6).
4. **H2 linear routing/Cover fails for the `(BK)` branch families**
   (RA18 + D2-8), and packing `Θ(R)` addressed local pieces costs
   `Θ(R log R)` under a per-placement routing hypothesis.  Cover-based
   quotient arguments cannot replace the ball-local route for branch
   groups.
5. **The support route still requires H-local/H5**: the old ordered
   injection is false (D13), bounded local variety cannot multiply to
   exponential types (D14), and no proof of exponential sphere variety
   from finite-state self-similarity alone is obtained.  The ternary
   candidate has a decaying finite-window type rate (`0.448 → 0.233`)
   but its asymptotic growth (exponential vs intermediate) and
   solvability remain unproved, so it is a lead candidate, not a
   counterexample.
6. **Non-level-transitive reduction is only partial** (D2-10/D2-11):
   counterexamples propagate to finite-index subgroups, exponential
   quotients, and at least one first-level section quotient; but
   section quotients need not be level-transitive or self-similar, and
   genuine root-transitive non-level-transitive non-metabelian
   examples exist (D2-12).  D-intrans remains OPEN.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD2_structure_scan.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD2_support_routing.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD2_reduction_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD2_structure_scan.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD2_support_routing.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD2_reduction_audit.json`
