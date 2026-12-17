# G3e fork report: tight-budget state count, symmetric-ball threshold, state-alphabet splitting and audits

Date: 2026-12-17. Scope: G3 open goal for the finite-window F8 theorem
(`beta>0.6`, `|B_8|/|B_7|>1.5`, saturation `<1/2`, non-finite level
growth). Builds on `docs/no_automata_survives_proof_plan.md`,
`docs/agent_g3_state_alphabet_report.md`, `docs/agent_g3b_report.md`,
`docs/agent_g3c_report.md`, `docs/agent_g3d_report.md`, and the G3
entries in `docs/analytic_proof_worklog.md`. No shared docs were edited.

Status labels: **PROVED**, **PROVED UNDER HYPOTHESES**,
**COMPUTATIONAL**, **GOAL/CONJECTURE**. Every new statement is audited
adversarially in Section 4.

Notation: automaton with alphabet `A`, state set `S`, depth-m action
`phi_m(s) in Sym(A^m)`, level group `G_m=<phi_m(s)>`, root output group
`P=G_1`, root map `pi_m:G_m->P`, symmetric word balls `B_R(G_m)` and
`B_R(P)` in state generators and state-root generators respectively,
`E_P=E_cl^P(B_8(P))`, and reduced effective states
`S_m={phi_m(s):s in S, phi_m(s)!=1}`, `g_m=|S_m|`. For `m=3`
`g_3=|S_3|`. Write `R=pi_m(S_m) subset P\{1}` when root injection holds.
The stage-1 window at level `m` has `|B_8(G_m)|>=122`
(`log|B_8|/8>0.6`), `|B_8|/|B_7|>1.5`, `|B_8|/|G_m|<1/2`, and the tower
`G_n` is non-finite (not eventually constant). Audit-corrected (G3f-A1):
the valid implication is `non-finite => G_m is not isomorphic to P via
pi_m for every m`; the converse is false (G3f-2 q11 pure-V level group is
finite-stabilizing but not isomorphic to P). See G3e-2/G3f-A1 audits.

## 1. New proved lemmas

### Lemma G3e-1 (level-constant effective state count under tight budget) — **PROVED**

Assume the tight zero-excess condition at some level `m`:
\[
E_{\mathrm{cl}}^{G_m}(B_8(G_m)) = E_P(B_8(P)).
\]
Then for every `1<=j<=m`:
1. `E_cl^{G_j}(B_8(G_j)) = E_P(B_8(P))` (all intermediate levels are
   also tight).
2. `g_j = g_1 = |R_1|`, where `R_1={sigma_s != 1}` is the set of
   distinct nontrivial root outputs of the original states. In
   particular
   \[
   g_m = g_3 = g_1 \le |P|-1
   \]
   whenever `m>=3`.
3. `pi_m:S_m -> P\setminus{1}` is injective, and its image equals `R_1`.
   Every state with trivial root output has trivial depth-m action; every
   state with nontrivial root output has nontrivial depth-m action; and
   any two states with the same nontrivial root output have identical
   depth-m action (they may differ only at levels deeper than `m`).
4. `S_m` is exactly the set of depth-m actions of states realizing the
   distinct nontrivial root outputs; hence `g_m` depends only on the
   root-output set `R_1` (given tightness), not on hidden root-trivial
   effective generators.

**Proof.** Lemma 26(b) applied to `G_m` gives: `pi_m` is injective on
`S_m` and avoids `1`; otherwise a root-identity or duplicate-root state
would create a nonidentity kernel word of length `1` or `2` in
`B_8(G_m)`, contradicting Lemma 19 and equality. Also `pi_m` factors
through every intermediate projection `G_m -> G_j -> P`. Since
`pi_m(B_8(G_m))=B_8(P)` (Lemma 18), the projection sends `B_8(G_m)`
onto `B_8(G_j)` and `pi_j` sends `B_8(G_j)` onto `B_8(P)`. Lemma 1
(quotient monotonicity) gives
\[
E_P = E_{\mathrm{cl}}^{G_m}(B_8(G_m)) \ge
E_{\mathrm{cl}}^{G_j}(B_8(G_j)) \ge E_P,
\]
so equality holds for `G_j`. Applying Lemma 26(b) at level `j` gives
injectivity of `pi_j` on `S_j` and avoidance of `1`; applying the same
argument to every state shows no state with trivial root can be
effective at any depth `<=m`.

For the cardinality statement: any state with nontrivial root output is
effective at every depth `j>=1` because the root action is the depth-1
restriction of the depth-j action. Distinct nontrivial root outputs have
distinct depth-j actions, so `|R_1| <= g_j`. Conversely, injectivity of
`pi_j` on `S_j` gives `g_j=|pi_j(S_j)| <= |R_1|`. Thus `g_j=|R_1|` for
all `j<=m`. Point 3 follows from the same two inclusions plus the fact
that `phi_m(s)=1` forces all root actions trivial. QED.

**Audit.** The proof uses only Lemmas 1, 18, 19, 26(b) and the
factorization of `pi_m`; at intermediate levels equality is obtained by
the two-sided squeeze, not assumed. The statement is specific to zero
excess: without equality, root-identity and duplicate-root effective
states can exist (G3e-4; the rerank corpus has both in non-tight cores).
The `<=|P|-1` bound is sharp in the finite root-cover case (`D_29`,
`g_3=57`, G3c-3/G3d-1). No bound on `|P|` or on `g_3` independent of
`|P|` follows.

### Lemma G3e-2 (symmetric root-ball threshold; sharpened non-finite g3 bound) — **PROVED**

Assume the tight budget `E_cl^{G_m}(B_8(G_m))=E_P(B_8(P))` and
non-finite level growth (so `G_m` is not isomorphic to `P` via `pi_m`
for any `m`). Let `R=pi_m(S_m)` and `B_1(P)={1}\cup R\cup R^{-1}`.
Then:
1. `|B_1(P)| <= |P|/2`.
2. Equivalently, writing `i=|R\cap R^{-1}|` (the number of elements of
   `R` whose inverses are also in `R`; this includes all involutions in
   `R` and all inverse-paired elements),
   \[
   1 + 2g_m - i \le \frac{|P|}{2}.
   \]
   In particular,
   \[
   g_m \le \frac{|P|}{2}-1,
   \]
   and if `R\cap R^{-1}=empty` (no involutions and no inverse pairs in
   `R`), then
   \[
   g_m \le \frac{|P|-2}{4}.
   \]
3. Any tightening of either inequality to a strict failure
   (`|B_1(P)|>|P|/2`) forces root diameter `<=2` with respect to the
   state roots and hence `G_m ~= P` (finite stabilization), excluding
   the non-finite window.

**Proof.** `B_1(P)` is symmetric and contains `1`. Suppose
`|B_1(P)|>|P|/2`. For every `p in P`, the sets `B_1(P)` and
`p B_1(P)^{-1}=p B_1(P)` both have size `>|P|/2`, so they intersect:
there are `x,y in B_1(P)` with `x=p y^{-1}`, hence `p=x y` (as
`y^{-1} in B_1(P)`). Every element of `B_1(P)` has a word of length
`<=1` in the state generators and inverses (its root is in
`{1}\cup R\cup R^{-1}=pi_m(B_1(G_m))`). Thus every `p in P` has root
word length `<=2` in the state generators. Lemma G3d-3 (tight
zero-excess plus root diameter `<=2` gives `G_m ~= P`) applies. As
recorded in G3d-3, `G_m ~= P` forces stabilization of all higher levels:
`G_m->G_{m-1}` is injective by factorization of `pi_m`, hence
`G_m~=G_{m-1}~=P`; inductively the kernels
`ker(G_{n}->G_{n-1})` have sections in the previous trivial kernel, so
`G_n~=P` for all `n`. This contradicts non-finite growth. Therefore
`|B_1(P)|<=|P|/2`.

For cardinality, `|B_1(P)|=1+|R\cup R^{-1}|=1+2|R|-|R\cap R^{-1}|`;
`|R|=g_m` by Lemma G3e-1. Substituting gives (2). Since
`i<=g_m`, `1+g_m<=|P|/2`, hence `g_m<=|P|/2-1`; if `i=0`, the stronger
bound follows. QED.

**Audit.** The improvement over Corollary G3d-4 is that the product-set
argument is applied to the symmetric ball `B_1(P)` rather than `R`
alone. It is not enough to count involutions only: `|R\cap R^{-1}|`
counts every element of `R` whose inverse also lies in `R`, including
inverse pairs of order `>2`. If `R` is inverse-closed, `i=g_m` and only
the first bound survives; if `R` has no inverse relation at all,
`i=0` gives the factor-two improvement. G3d-3 is used only in its
valid tight-budget form; non-finiteness is needed only to rule out
`G_m~=P`. The bound is relative to `|P|`, not `P`-independent; sharpness
is attained by the dihedral boundary family in Section 3.

### Lemma G3e-3 (tight ball-factorization bounds and window consequences) — **PROVED**

Assume tight zero excess at level `m`:
`E_cl^{G_m}(B_8(G_m))=E_P(B_8(P))`. Then:
1. `pi_m:B_k(G_m)->B_k(P)` is a bijection for every `0<=k<=4`.
2. For `1<=k<=4`,
   \[
   |B_{2k}(G_m)| \le |B_k(P)|^2,
   \qquad
   |B_{2k+1}(G_m)| \le |B_k(P)|\,|B_{k+1}(P)|
   \]
   whenever the odd index is `<=7`. In particular
   \[
   |B_8(G_m)|\le |B_4(P)|^2,\qquad
   |B_7(G_m)|\le |B_3(P)|\,|B_4(P)|.
   \]
3. In the stage-1 tight window (`beta>0.6` in particular):
   \[
   |B_8(G_m)|\ge 122 \implies |B_4(P)|\ge 12,
   \]
   and `g_m>=2`. (The lower bound `g_m>=2` holds without tightness in
   any stage-1 window because `g_m=1` makes `G_m` cyclic and
   `|B_8(G_m)|<=17`, so `beta<=log(17)/8<0.6`.)
4. Consequently every element `x in B_8(G_m)` is uniquely determined by
   a pair `(pi_m(u),pi_m(v)) in B_4(P)^2` for any choice of a
   length-splitting `x=uv` with `u,v in B_4(G_m)`; the number of lifts
   in `B_8(G_m)` over a given `p in B_8(P)` is at most the number of
   factorizations `p=ab` with `a,b in B_4(P)`.

**Proof.** (1) is Lemma 26(a) for `R=8`; injectivity on `B_4` restricts
to injectivity on `B_k` for `k<=4`, and `pi_m(B_k(G_m))=B_k(P)` by
Lemma 18. For (2), every word of length `<=2k` splits into two words of
length `<=k`; choosing one splitting `x=u v` and mapping `x` to
`(pi_m(u),pi_m(v))` gives an injection into `B_k(P)^2` by (1) because
two elements with the same pair have the same `u,v` and hence are equal.
The odd case is identical with lengths `k` and `k+1`. For (3), note
`|B_8(G_m)|>e^{4.8}=121.51...`, so `|B_8(G_m)|>=122`; then
`|B_4(P)|^2>=122` and `11^2=121<122` give `|B_4(P)|>=12`. If `g_m=1`
then `G_m` is generated by one effective state permutation and is
cyclic, so `B_8(G_m)` has at most `17` elements, contradicting
`beta>0.6`; hence `g_m>=2`. (4) is the injection statement unwound by
fibers. QED.

**Audit.** The factorization bound is not the trivial inequality
`|B_8(P)|<=|B_4(P)|^2` for the root ball; the tight content is that
`B_8(G_m)` (which may contain many lifts of root elements) injects into
pairs of root lifts by Lemma 26(a). It does not claim equality or
injectivity of `pi_m` on `B_8(G_m)`: two lifts of the same root element
can differ by a delayed kernel word of length `9..16`, which is outside
`B_8` as a kernel word but can appear as the difference of two
`B_8` elements. This is a genuine open inflation route recorded in
Section 5. The bound `g_m>=2` is unconditional but weak; no larger
analytic lower bound from beta/saturation is proved.

### Lemma G3e-4 (general-budget root-state injection modulo slack kernel classes) — **PROVED**

Let `E=E_cl^{G_m}(B_8(G_m))<=16`, let `E_P=E_cl^P(B_8(P))`, and set
`b=16-E_P>=0`. Let `S_m` be the reduced effective depth-m states,
`g_m=|S_m|`, `u=#\{s in S_m: pi_m(s)=1\}`, let `R=pi_m(S_m)\setminus{1}`
with `r=|R|`, and let `D=g_m-r-u` be the number of effective states
whose root duplicates another effective state's nontrivial root. Then:
1. The number of distinct `G_m`-conjugacy classes of nonidentity
   kernel elements meeting `B_8(G_m)` is at most `E-E_P<=b`.
2. All kernel witnesses produced by extra effective states lie in those
   classes:
   - each root-identity effective state `s in S_m` (there are `u`
     distinct elements `phi_m(s) in ker(pi_m)\cap B_1(G_m)`) represents
     a nonidentity kernel element in `B_1`;
   - for each nontrivial root `p in R`, choose one base effective state
     `s_p` with root `p`; every duplicate `t` with root `p` gives a
     nonidentity element `phi_m(t) phi_m(s_p)^{-1} in ker(pi_m)\cap
     B_2(G_m)`, and for fixed `p` the map `t |-> phi_m(t)phi_m(s_p)^{-1}`
     is injective.
   Consequently, in the tight case `b=0`, all these witnesses are
   identity, recovering Lemma G3e-1; in general every extra effective
   state beyond one representative per root is supported on at most `b`
   kernel conjugacy classes.
3. If every kernel conjugacy class meets `ker(pi_m)\cap B_2(G_m)` in at
   most `M` elements, then for each fixed nontrivial root `p` the number
   of effective states over `p` is at most `1+bM`; in particular
   `D <= r b M` and `u <= bM` (crude per-root bounds, not summed
   sharply).

**Proof.** Lemma 19 gives one `G_m`-class over the identity `P`-class
for the identity element plus one distinct class for every nonidentity
kernel class meeting `B_8`; each nontrivial `P`-class met by `B_8(P)`
contributes at least one `G_m`-class by Lemma 1. Hence
`E >= E_P + q_ker`, where `q_ker` counts nonidentity kernel classes in
`B_8`, so `q_ker<=E-E_P<=b`. Part 2 is the length-1/length-2 kernel
construction, with injectivity for fixed `p` because
`phi_m(t)phi_m(s_p)^{-1}` determines `phi_m(t)`. Part 3 follows by
summing class intersections in `ker\cap B_2` of size at most `M`. QED.

**Audit.** The proof does not bound `|C\cap ker\cap B_2|` by `b`; a
single noncentral kernel conjugacy class can contain many short kernel
elements (conjugation orbit of a section vector), so `D` can in
principle be much larger than `b` if `M` is large. Part 3 is stated with
the explicit `M` hypothesis precisely to prevent an overclaim; no
numeric rank/size bound for `M` is proved. Also `E-E_P` bounds all
nonidentity kernel classes, but extra `G_m`-classes over nontrivial
`P`-classes (if any) consume part of `E-E_P`, so the sharper budget is
actually `q_ker<=16-E_P-(extra classes over nonidentity P-classes)`.
The empirical audit in Section 2 only records non-tight behavior.

### Lemma G3e-5 (level-m twin-orbit compression and P-independent state-alphabet splitting) — **PROVED**

Fix a level `m>=1` and an automaton with effective state set `S_m`,
`g_m=|S_m|`. Since `g_{j}<=g_m` for `j<=m` (audit-corrected wording:
the raw restriction map need not be injective, but every effective
depth-(j-1) action is realized by some state whose depth-j action is
nonidentity, and distinct depth-(j-1) actions give distinct such lifts,
giving an injection `S_{j-1}->S_j`), every section depth-(m-1) action in
`{phi_{m-1}(s|_a):a in A, s in S}` takes values in
`S_{m-1}\cup{1}` of size at most `g_m+1`.

For `a in A` define the **effective level-m column**
\[
c_m(a)=\bigl(\phi_{m-1}(s|_a)\bigr)_{s\in S_m}
\]
(well-defined independently of the choice of representative of a
permutation `phi_m(s)`, because equal depth-m permutations have equal
root and equal depth-(m-1) section permutations at every letter; at
most `(g_{m-1}+1)^{g_m}<= (g_m+1)^{g_m}=:C(g_m)` possible columns).

Let `O,O'` be distinct `P`-orbits on `A`. Call them **m-twin** if there
is a bijection `phi:O->O'` such that:
- (a) `phi` is `P`-equivariant: `phi(p a)=p phi(a)`;
- (b) for all `a in O`, `c_m(phi(a))=c_m(a)` as tuples of permutations
  of `A^{m-1}`;
- (c) for every `s in S_m` and `a in O`, the permutation
  `q=phi_{m-1}(s|_a)` of `A^{m-1}` satisfies
  `q|_{O'} = phi^{tensor(m-1)} q|_O (phi^{-1})^{tensor(m-1)}`
  (restriction to the respective orbit powers; condition (c) is checked
  from the names in `c_m(a)`, not extra data).

Then:
1. **Level-m twin compression.** If `O,O'` are `m-twin`, deleting the
   letters of `O'` (restricting every root permutation and every
   transition column to `A'=A\setminus O'`) produces an automaton with
   isomorphic level-m group `G_m` and the same root group `P` up to
   isomorphism; hence the same `g_m`, `B_8` class statistics and
   `E_cl^{G_m}(B_8)`.
2. **P-independent orbit count.** In an automaton with no `m-twin pair`
   of `P`-orbits, the number of `P`-orbits of size `s` is at most
   \[
   \Lambda_s(g_m):=(s!)^{g_m}\,(g_m+1)^{g_m s},
   \]
   and the total number of letters lying in orbits of size `<=s_0` is at
   most
   \[
   \sum_{s=1}^{s_0} s\,\Lambda_s(g_m).
   \]
3. **State-alphabet splitting dichotomy.** For any fixed bounds
   `g_0,s_0`, a level-m twin-reduced automaton with `g_m<=g_0` and all
   `P`-orbits of size `<=s_0` has
   \[
   A \le \sum_{s=1}^{s_0} s\,\Lambda_s(g_0),
   \]
   an explicit bound depending only on `(g_0,s_0)`, independent of
   `|P|`. Contrapositively, if `A` is unbounded along a family with
   `g_m` bounded, then the maximal `P`-orbit size is unbounded (a
   sparse/large-orbit root action, i.e. the G1 regime), after
   level-m twin compression.

**Proof.** (1) Root permutations preserve `P`-orbits, so `A'` is
invariant under every state root permutation. Restriction of
permutations of `A^m` to `(A')^m` gives a surjective homomorphism
`G_m -> G_m'`. Also `P` acts faithfully on `A'`: if `p in P` fixes `A'`
pointwise, it fixes `O` pointwise (since `O subset A'`), and
`P`-equivariance of `phi` then fixes `O'=phi(O)` pointwise, so `p` fixes
`A` and is `1`. For injectivity, let a state word `w` act trivially on
`(A')^m`. Its root permutation fixes `A'` pointwise, hence fixes `O`
and `O'` pointwise by equivariance. For `a in O` and `b=phi(a)`,
condition (b) and `P`-equivariance of `phi` imply that the
depth-(m-1) section permutations `w|_a` and `w|_b` are equal as full
permutations of `A^{m-1}` (the section states along the paired root
orbit have equal depth-(m-1) permutations termwise). Since `w` is
trivial on `(A')^m`, `w|_a` fixes `(A')^{m-1}` pointwise, hence so does
`w|_b`. Condition (c) propagates to the words `w|_a,w|_b`: `w|_{O'}`
and `w|_O` are conjugate by `phi^{tensor(m-1)}`, and `w|_a` fixes
`O^{m-1}` pointwise (as `O subset A'`), so `w|_b` fixes `O'^{m-1}`
pointwise. Thus `w|_b` fixes `(A')^{m-1}\cup O'^{m-1}=A^{m-1}`
pointwise, i.e. is identity, for every `b in O'`. At letters in `A'`,
`w` is already trivial on the subtree, so `w=1` in `G_m`. Hence
restriction is an isomorphism `G_m~=G_m'`, and it maps state generators
and word balls equivariantly. This proves (1).

(2) A transitive `P`-action of degree `s` up to `P`-equivariant
isomorphism is a homomorphism `P->S_s` with transitive image up to
conjugacy in `S_s`. Since `P` is generated by the at most `g_m` distinct
nontrivial root outputs (g1<=g_m and Lemmas G3e-1/G3e-4 give
root-generation by at most g_m roots), such a homomorphism is determined
by the images of `<=g_m` generators, giving at most `(s!)^{g_m}`
isomorphism types. For a fixed orbit type of size `s`, the effective
decoration is an assignment of a column `c_m(a) in C(g_m)` to each of
the `s` letters, at most `C(g_m)^s` assignments; condition (c) only
filters assignments. Hence at most
`(s!)^{g_m}C(g_m)^s=(s!)^{g_m}(g_m+1)^{g_m s}=\Lambda_s(g_m)`
`m`-twin types of degree `s`. If there were more `P`-orbits of size `s`
than `Lambda_s(g_m)`, two would have the same orbit type and an
equivariant column-preserving bijection satisfying (c), i.e. would be
`m`-twin; deleting one preserves `G_m` by (1). In a twin-reduced
automaton at most one orbit per type remains, proving the orbit count;
summing `s` letters per orbit gives the total-letter bound. (3) is
immediate specialization and contraposition. QED.

**Audit.** Conditions (b) and (c) are exactly what is needed for the
restriction proof; equality of full depth-(m-1) permutations alone is
not enough to control the action on `O'^{m-1}` (condition (c) supplies
the missing restricted conjugacy). The count uses only that `P` is
generated by `<=g_m` roots; it does not require tightness and does not
depend on the order of `P`. It does not assert that distinct non-twin
decorations split conjugacy classes at level m; that is the remaining
G1/G3 decorated-orbit splitting goal. The bound `Lambda_s(g_m)` is
enormous but explicit and uniform in `|P|`. For fixed `s,g`, it also
gives a P-independent replacement for the `tau_s(P)` factor in Lemma
G3-B (indeed `tau_s(P)<=(s!)^{g_m}`); the essential new content is the
truncated-orbit dichotomy isolating an unbounded orbit rather than an
unbounded `|P|`.

## 2. Adversarial audit of earlier G3 statements and data readings

### 2.1 G3c-1 short-word-redundancy caveat — audit correction

Theorem G3c-1 states that under tight budget, if `s,t in S_eff` lie in
the same root `P`-class and a minimal root-conjugator word `w` has
length `ell<=3`, then `u=w s_j w^{-1}s^{-1}=1` and "therefore
`s=w s_j w^{-1}` is short word-redundant of length `<=7`". This
conclusion is **not valid** if the word `w` itself contains the state
`s` being expressed: the relation involves `s` on both sides and does
not express `s` in terms of the other generators. The valid statement
is the avoiding-conjugator version of Lemma G3d-5 (and the G3c-1 length
dichotomy with `w` allowed to use `s`, read only as a bounded-length
conjugacy relation, not as redundancy).

**Explicit counterexample to the redundancy reading (COMPUTATIONAL,
verified in `output/g3e_mtwin_orbit_check.json`, part C).** In `S3` on
3 letters, take `s=(0 1)` and `t=(1 2)`. Then:
- `s,t` are distinct transpositions (one `P`-class in `S3`);
- `t` is not in the subgroup `<s>` of order 2, so `t` is not redundant
  as a generator of `S3`;
- `w=s t s` (length 3, containing both `s` and `t`) satisfies
  `w s w^{-1}=t`; even `w=s t` (length 2) satisfies `w s w^{-1}=t`;
- no word avoiding `t` conjugates `s` to `t` (avoiding `t` leaves only
  `<s>={1,s}`, and conjugating `s` by `1` or by `s` fixes `s`).
Thus G3c-1's `ell<=3` branch cannot be read as word-redundancy of `t`
without the avoiding hypothesis; G3d-5 is the correct formulation. The
root-only `S3` automaton on its faithful 3-letter action is tight
(`E_P=K(S3)=3` with `B_8=S3`, `G_m~=S3` finite, so `E_cl=3=E_P`), so
this is also an explicit tight-budget example of the self-conjugator
situation.

### 2.2 G3b/G3c rerank `E_cl` range correction

The G3b report says the 120 exact rerank cores have `E_cl` in
`24..85`. Re-audit of `output/exact_class_rerank_results.json` in
`scripts/g3e_slack_audit.py` finds:
- **114/120** cores have `E_cl>=24` (up to 85);
- **6/120** cores have `E_cl_l3_ball=6` (`l3_order=54`, `l3_ball=17`,
  `beta=log(17)/8=0.354<0.6`, `proxy_stage1=False`, `E_P=3`).
These 6 are not tight zero-excess (`E_cl=6>E_P=3`), have no
duplicate-root effective states (`g_3=2=g_1`, `u=0`), and fail the
stage-1 beta threshold; they do not create an F8 survivor. The earlier
statement that all 120 have `E_cl>=24` should be corrected when
integrating this report.

### 2.3 Non-tight slack audit on the rerank corpus

`scripts/g3e_slack_audit.py` -> `output/g3e_slack_audit.json`
(**COMPUTATIONAL**):
- `g3` distribution `{2:78,3:40,4:2}` (agrees with G3b).
- `E_P` distribution `{3:119,4:1}`; `0/120` tight `E_P=16`.
- Root-identity effective states occur in `38/120` cores; extra
  duplicate-root effective states (`d_extra=g3-g1-u>0`) occur in
  `20/120` cores (`d_extra` max 2), increasing 27-49 kernel classes
  above `E_P`; minimum `E_cl` among these is `30` (not a survivor).
- For all 120 cores, `E_cl-E_P >= d_extra+u` (the kernel-class excess
  dominates the count of extra effective states), consistent with the
  length-1/length-2 kernel witness construction of Lemma G3e-4, but
  the corpus has no tight or `E_cl<=16` stage-window case to test cheap
  slack inflation.

### 2.4 Level-m twin compression exact check

`scripts/g3e_mtwin_orbit_check.py` -> `output/g3e_mtwin_orbit_check.json`
part A (**COMPUTATIONAL** support for G3e-5(1)): alphabet `A=4`,
`P=C2=<tau>`, `tau=(0 1)(2 3)`, states `0` identity, `1,2` both with
root `tau`. Exhausting all `25*25=625` tables satisfying the level-2
twin column condition `root(trans[s][0])=root(trans[s][2])` and
`root(trans[s][1])=root(trans[s][3])`, the exact level-2 group order on
`A^2` equals the order after deleting `O'={2,3}` in **625/625** cases
(`G_2` orders 2/4/8). Of these, `81` are raw twins, while `544` are
level-2 twins that are **not** raw twins (columns use different raw
state names with equal root classes); all 544 also preserve `G_2`
order. Example table:
`trans=[[0,0,0,0],[0,0,0,0],[0,1,0,2]]`, full order 8, deleted order 8.
This confirms that condition (b)-(c) at level `m` is a genuine
strengthening of raw twin deletion for level-m statistics.

### 2.5 Orbit-count bound sanity

Same output, part B (**COMPUTATIONAL**): for `P=S3` (`g=2`),
`P=V4` (`g=2`), `P=C2^3` (`g=3`), enumeration of homomorphisms
`P->S_s` up to `S_s`-conjugacy for `s=2,3` gives transitive action
type counts `<= (s!)^g` in all cases (e.g. `V4` degree 2: `tau_2=3 <=
4`; `C2^3` degree 2: `tau_2=7 <= 8`; `C2^d` formula
`tau_2=2^d-1 <= 2^d`), supporting the generator-count step in G3e-5(2).

## 3. Counterexample engineering and sharpness

### 3.1 Dihedral reflection boundary family attains G3e-2 equality

`scripts/g3e_boundary_reflection.py` part A ->
`output/g3e_boundary_reflection.json` (**COMPUTATIONAL** exact finite
group calculations for odd `m=5,...,31`).

Let `P=D_m=<r,s | r^m=s^2=1, srs=r^{-1}>` (m odd), with reflections
`f_a=r^a s`, `a in Z_m`. Take
\[
R=\{f_a: a\in Z_m,\ a\ne 0\},\qquad |R|=m-1.
\]
Then:
- `|P|=2m`, each reflection is an involution, so
  `|B_1(P)|=1+|R\cup R^{-1}|=m=|P|/2`: exact equality in Lemma G3e-2.
- `|R\cap R^{-1}|=m-1=g_3`, so the general bound
  `g_3<=|P|/2-1` is attained: `g_3=m-1`.
- The word diameter of `P` with respect to `R` is exactly `3`:
  `|B_1|=m`, `|B_2|=2m-1` (the missing reflection `f_0` is not in
  `B_2`; products of two reflections are rotations or identity),
  `|B_3|=2m=P`. Thus this is the minimal `diameter=3` boundary case
  allowed by Corollary G3d-4/G3e-2.
- The root conjugacy class count on `B_8(P)=P` is
  `E_P=K(D_m)=(m+3)/2`.
- At `m=29`: `|P|=58`, `K(D_29)=16`, `g_3=28=|P|/2-1`,
  `|B_1|=29`, diameter `3`, `B_8=P` (`|B_8|=58`),
  `E_cl=E_P=16` **tight** for the root-only automaton (states identity
  plus the 28 reflections with trivial sections; section roots are
  distinct at every depth so `g_1=g_2=g_3=28` by G3e-1). Its stage
  quantities are `beta=log(58)/8=0.5076<0.6`, `saturation=1`, last
  ratio `|B_8|/|B_7|=1`, and levels stabilize finite (`G_n~=D_29`).
  Thus it is excluded from the non-finite stage window by beta,
  saturation, ratio and non-finiteness, but it is the sharpest tested
  example for G3e-2/G3e-1 without stage hypotheses.

Contrasts:
- `R` = all `m` reflections: `|B_1|=m+1>|P|/2`, and `B_2=P`
  (`diameter=2`); Lemma G3e-2/G3d-3 collapses any tight assignment.
- `R=P\setminus{1}` at `m=29`: `g_3=57`, diameter 1, the G3c-3/G3d-1
  root-cover example (collapses to finite `D_29`).

### 3.2 Short-presentation collapse kills the boundary family under tight sections

`scripts/g3e_boundary_reflection.py` part B ->
`output/g3e_boundary_reflection.json` (**COMPUTATIONAL** via GAP for
`m=5,7,11,13,17,19,23,29`). On the `m-1` reflection generators
`s_a (a=1,...,m-1)`, impose the relators
\[
s_a^2=1,\qquad s_a s_b s_c s_d=1 \quad\text{when } a-b+c-d\equiv0
\pmod m.
\]
All have length `2` or `4` (`<=8`). GAP computes the FpGroup order:
`m=5->10`, `7->14`, `11->22`, `13->26`, `17->34`, `19->38`, `23->46`,
`29->58` — exactly `2m=|D_m|` in every checked case. Therefore the
surjection from the free group on `R` onto `D_m` factors through a
group of order `2m`, so its kernel is normally generated by relators of
length `<=4<=8`. By Lemma G3d-2, **any tight section assignment**
on the `D_m` boundary reflection generating set forces `G_m~=D_m`
(finite stabilization). Hence the sharp G3e-2 equality family cannot
produce a tight non-finite counterexample; it illustrates how the
girth>8 condition of Corollary G3d-4 interacts with the symmetric-ball
bound. The analytic statement for general odd `m` is not proved here
(computational for the listed range; the relator pattern strongly
suggests it holds for all odd `m`).

### 3.3 Note on delayed-kernel ball inflation (open engineering route)

Under tight budget, if there is a nonidentity kernel word `k` of length
`9<=L<=16`, splitting `k` into four blocks of length `<=4`,
`k=u v v'^{-1} u'^{-1}` with `u,v,u',v' in B_4(G_m)`, produces two
distinct elements `uv` and `u'v'` in `B_8(G_m)` with the same root
image in `P` (Lemma G3e-3(4)); Corollary 27.1 forces them to be
`G_m`-conjugate and to share order/cycle type. Thus delayed kernel
words of length `<=16` can inflate `|B_8(G_m)|` over `|B_8(P)|` while
keeping the same number of `P`-classes, potentially satisfying
`beta>0.6` with a small root ball. Whether such inflation can keep
`E_cl^{G_m}(B_8)<=16`, preserve saturation `<1/2`, and remain
non-finite is **OPEN/GOAL**; it is the main reason a stage-window
counterexample cannot be ruled out merely from the root ball.

## 4. Consolidated window constraints (status board)

In the tight zero-excess, non-finite stage-window case
(`E_cl^{G_m}(B_8)=E_P<=16`):
- PROVED: `g_3=g_1`, `pi_m` injective on `S_m`, no root-identity
  effective states (G3e-1);
- PROVED: `|B_1(P)|=1+2g_3-i<=|P|/2`, so `g_3<=|P|/2-1`, and
  `g_3<=(|P|-2)/4` if `R\cap R^{-1}=\emptyset` (G3e-2);
- PROVED: `|B_8(G_m)|<=|B_4(P)|^2`, `|B_4(P)|>=12`, and `g_3>=2`
  (G3e-3);
- PROVED: if `A` is unbounded with `g_m` bounded, some `P`-orbit is
  unbounded (G3e-5), reducing to sparse large-orbit G1;
- PROVED: if the automaton is root-cover, diameter `<=2`, short
  presentation length `<=8`, or twin-degenerate at level `m`, it
  collapses finitely/is compressible (G3d-1/2/3, G3e-5);
- PROVED: high root-class multiplicity/g3 still only yields the
  word-redundant/delayed-kernel dichotomy (G3c-1 corrected, G3d-5
  avoiding form; G3e-4 slack structural form).

No `P`-independent numeric bound on `g_3` (such as `g_3<=4`) is proved.
No unconditional numeric threshold holds without stage/non-finiteness
(D_29 and the D_m boundary family are tight counterexamples with
`g_3`=57 and 28, finite/stage-failing). The minimal root-state
generating count (size of a minimal subset of `R` generating `P`, or
of a minimal subset of `S_eff` generating `G_m`) can be strictly
smaller than `g_3` because of word-redundant states (G3c-1/G3d-5); the
only proved root-generator-rank constraints are the quotient/p-group
bounds of Corollary G3-E. No bound on either the minimal root-state
count or the reduced effective-set length beyond `g_3` bounds is
proved.

## 5. Exact remaining open obligations

1. **G3e-O1 (core g3 threshold in the full window).** Prove a
   `P`-independent upper bound or structural tariff for `g_3` under
   tight zero excess + stage-1 unsaturated + non-finite growth, beyond
   `g_3<=|P|/2-1` and diameter/girth constraints. Strikingly, small
   `g_3=2` can coexist with unbounded `|P|` (2-generated `D_m`), so a
   bare numeric `g_3` bound cannot eliminate large sparse root groups;
   it must be paired with G1 or with the stage ball/class argument.
2. **G3e-O2 (non-tight slack inflation).** Handle `E_P<16`: extra
   effective states over duplicate roots or root-identity are
   supported on `<=16-E_P` kernel conjugacy classes, but no bound on
   the intersection size `M=|C\cap ker\cap B_2|` or on `D` is known
   (Lemma G3e-4). Need a centralizer/class-size or stage-growth bound
   ruling out cheap slack inflation.
3. **G3e-O3 (sparse large-orbit splitting, shared G1).** Lemma G3e-5
   reduces unbounded alphabet at bounded `g_m` to unbounded `P`-orbit
   size. Still missing: proof that every sparse large-orbit family
   (dihedral/cyclic/affine/monomial) either splits `B_8` into `>=17`
   classes or stabilizes finitely (G1-D').
4. **G3e-O4 (decorated-orbit class splitting).** Level-m twin
   compression counts non-twin decorated orbit types, but does not prove
   that distinct non-twin decorations force distinct `G_m`-classes or
   depth-3 cycle types beyond 16. The non-tight/non-stage counterexamples
   of G3c-4/G3d-6 show extra tight/stage hypotheses are essential.
5. **G3e-O5 (self-conjugator caveat for conjugate generators).** The
   `S_3` example shows a short conjugator may use the state `s` itself;
   G3d-5 only treats avoiding conjugators. Need a bound on
   same-`P`-class multiplicity in a minimal generating set when every
   root conjugator necessarily uses `s`, or an argument reducing that
   case to the delayed-kernel/G2 branch. Also correct the wording of
   G3c-1 in any integration.
6. **G3e-O6 (delayed kernel length 9..16 and ball inflation).**
   Under tight budget the shortest nonidentity kernel word has length
   `>=9`; if its length is `<=16`, it produces distinct conjugate
   lifts in `B_8` over the same root (Section 3.3). Need to prove such
   lifts either force `>=17` classes/cycle types or violate saturation/
   growth (or show all tight window candidates must have shortest
   kernel `>16`, ruling out this inflation).
7. **G3e-O7 (lower bound from stage growth).** Only `g_3>=2` is proved
   analytically. No proof that `g_3>=3` or that `g_3=2` (2-generated
   root/state group) is impossible in the stage window; existing
   dihedral `g_3=2` templates fail via cycle-type/class lower bounds
   `>=17` or ratio, but this is G1 territory.
8. **G3e-O8 (small-rank p=2,3 p-group quotient families).** The
   Frattini/rank screens of Corollary G3-E (`d(Q)<=4` for `p=2`,
   `d(Q)<=2` for `p=3`) still need exponent/ball enumeration to close
   the remaining small-rank p-group quotient families.
9. **G3e-O9 (shared-doc integration).** Per instructions no shared docs
   were edited. The parent should integrate: new labels G3e-1..5,
   corrected G3b rerank `E_cl` range, corrected G3c-1 self-conjugator
   wording, and the D_m boundary/GAP check.

## 6. Files added by this fork

- `scripts/g3e_boundary_reflection.py`
- `output/g3e_boundary_reflection.json`
- `scripts/g3e_mtwin_orbit_check.py`
- `output/g3e_mtwin_orbit_check.json`
- `scripts/g3e_slack_audit.py`
- `output/g3e_slack_audit.json`
- `docs/agent_g3e_report.md` (this file)

## 7. Status summary

**PROVED:** G3e-1 tight level-constant effective state count
(`g_3=g_1`, root injection, no hidden root-trivial effective states);
G3e-2 symmetric root-ball bound
(`|B_1(P)|<=|P|/2`, `g_3<=|P|/2-1`, `g_3<=(|P|-2)/4` if
`R\cap R^{-1}=\emptyset`); G3e-3 ball-factorization bounds and
`|B_4(P)|>=12`, `g_3>=2`; G3e-4 general-budget root-state injection
modulo `<=16-E_P` slack kernel classes; G3e-5 level-m twin compression
and P-independent orbit-count/alphabet splitting dichotomy.

**PROVED UNDER HYPOTHESES:** G3e-4(3) conditional on class-intersection
size `M`; G3e-5 is proved for the level-m effective column/twin
definition (restriction/orbit-data hypotheses explicit).

**COMPUTATIONAL:** D_m reflection boundary family and GAP
short-presentation collapse (m=5..29); 625/625 level-2 twin compression
and 544 non-raw cases; 120-core slack audit and its correction of the
rerank E_cl range; S3 self-conjugator audit.

**GOAL/CONJECTURE:** remaining items G3e-O1..O8 (especially a numeric
or structural `g_3` threshold in the full stage window, non-tight slack
inflation, and sparse large-orbit decorated-orbit splitting shared with
G1). G3 itself remains OPEN; F8 is not closed by this fork.
