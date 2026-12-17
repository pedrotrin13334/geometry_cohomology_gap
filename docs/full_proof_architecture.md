# Full proof architecture (2026-12-16)

## Target

For finite-state Mealy automata with stage-1 ball growth at level 3
(`beta>0.6`, last ratio>1.5, `B_8` uncapped), certify
`E_cl(B_8) >= 17`, or exhibit a counterexample.

## Layer 1: universal inequalities (no Mealy structure needed)

1. Quotient monotonicity (Lemma 1):
   `E_cl^G(B) >= E_cl^{G/N}(pi B)`.
2. Central additive lift (Lemma 2):
   `E_cl^G(B) >= E_cl^{G/H}(pi B) + |B cap H| - 1`, `H <= Z(G)`.
3. Abelian elimination (Lemma 3/Theorem B): abelian `E_cl=|B|`.
4. Saturation-center (Lemma 4), pigeonhole/collision/centralizer (Lemma 5),
   R=8 thresholds (Lemma 6), generator-order bound (Lemma 7),
   collision lifting (Lemma 8).
5. Corrected coset bounds (Lemmas 9,10) and split/non-split affine orbit
   machinery (Lemma 11): for `G=M semidirect H`, classes over Q-class h
   correspond to `C_H(h)`-orbits on `M/T_h`; Lemma 12 gives orbit lower
   bounds by dimensions/centralizers.
6. Ball-restricted bounds:
   - Lemma 13': `E_D(B) >= max_z o_z(B)` (single-coset orbit hits) and
     `>= max_z ceil(t_z(B)/qmax)` using `T_x`-cosets;
   - Lemma 15: relative entropy chain
     `H(Y) = H(D)+H(O|D)`, `H(O|D)=H(V|D)-H(V|O,D)`,
     `H(Y) >= H(D)+H(V|D)-sum_D P(D) log qmax_D`.
7. Level-generator reduction invariance (Lemma 14): all level-m filter
   statistics depend only on `g_m = # distinct nonidentity state actions`.

## Layer 2: Mealy automaton constraints

8. Lemma 16 (root prime-recursion): every prime divisor of every level group
   `G_m` divides the order of the root output group
   `P = <sigma_s : s in S> <= S_A`.
9. Lemma 17 (finite collapse criterion): let `pi_2:G_2 -> P` be the root
   action and `K_2 = ker(pi_2)`. If `K_2 = 1`, then `G_m ≅ P` for all
   `m >= 2` (levels never grow; the `finite` heuristic is true).
   Proof: by induction on the projection kernel
   `J_m=ker(G_m -> G_{m-1})`: an element of `J_m` has first-level
   sections in `K_{m-1}`; once `G_{m-1}≅P` its root kernel is trivial, so
   `J_m=1`.
10. Transitivity obstruction (engineering): if the root action of `G` on
    the alphabet is transitive and `G` has trivial center, letter-dependent
    section tuples spread under diagonal G-action over all coordinates;
    without diagonal/central cancellation the level-2 kernel explodes.
11. Lemma 18 (root-image ball reduction): the root map satisfies
    `pi_m(B_R(G_m)) = B_R(P)`; hence any class-poor automaton has a
    class-poor root permutation group on the same radius.
12. Lemma 19 (kernel-ball excess): if `B_R(G_m) cap ker(pi_m)` contains a
    nonidentity element, then `E_cl(B_R(G_m)) >= E_cl(B_R(P))+1`.
    Corollary: if `E_cl^P(B_8(P))=16`, every realization with
    `E_cl<=16` must have `B_8(G_3) cap ker(pi_3)=1`, i.e. all root
    relations of length `<=8` lift trivially and the shortest nontrivial
    kernel word has length `>=9` (strictly relator-delayed).
13. Lemma 20 (template rigidity): for the faithful degree-22 root action
    of `P=C11 semidirect F2^10`, in the state template `{I,H,M}` with
    `H` root-only and `M`-sections in `{I,H,M}`, either `M^2` contributes
    a length-2 kernel word (forcing `E_cl>=17` by Lemma 19) or `M^2=1`
    and all level groups `G_m`, `m>=2`, are isomorphic to one finite
    subgroup of `C2^22 semidirect P` (order stabilizes at level 2).
    Thus this template cannot give a non-finite relator-delayed
    counterexample; remaining cases need nonconstant `H`-sections or
    additional inverse states.
14. Lemma 21 (abelianization class-splitting obstruction): any
    homomorphism `chi o pi : G_3 -> G_2^ab -> A` is constant on
    `G_3`-conjugacy classes. In the relator-delayed `T={0}` candidate
    (states `{I,H,M}`, `H` self-sections on pair 0, `M` diagonal
    involution), `G_2^ab=C_121`, `M` maps trivially and `H` to a
    generator; on `B_8` the pair `(root P-class, H-exp mod 121)` has 22
    values, so `E_cl(B_8)>=22>16`. Thus the relator-delayed route also
    requires the lifted abelianization to be trivial on ball collisions.

## Layer 3: how the full proof should close

A universal proof needs to establish one of:

A. **Global entropy/orbit lower bound:** for every finite-state automaton
   with stage-1 growth and sufficiently large/nontrivial level-3 group,
   `H(class(X)) >= log17` for `X` uniform on `B_8`; equivalently a relative
   entropy bound along the chief series using Lemma 11-15.

B. **Structural classification of small-class cases:** any stage-1
   survivor with `E_cl(B_8)<=16` must be a monolithic affine group of the
   fixed-point-free C11-type; then Lemma 16-17 + the transitivity
   obstruction rule out a faithful Mealy realization with non-finite
   level growth and small kernel, or force it into a finite/saturated case.

C. **A finite realizable counterexample** from the exceptional seed would
   refute the target, so the full proof must prove realizability
   impossibility or find one.

## Current status of the bridge

- All tested stage-1 exact cores in the atlas/rerank/census satisfy the
  bound; uniform-ball Shannon passes every tested stage-1 exact core.
- Abstract group seed cloud found exactly one abstract positive seed:
  `G=F2^10 semidirect C11` (order11264, `B_8=466`, beta.768, ratio1.726,
  `E_cl(B8)=16`, `H=2.446`).
- Its faithful root action has minimal degree ~22; constant and
  letter-dependent 2-state/3-state Mealy realizations either collapse to
  finite order11264/22528 or explode the kernel; no non-finite realization
  with `E_cl<=16` has been found.
- Lemma 25 (section-subgroup stabilization, 2026-12-17): with
  `T={s|_a}` the section states, `L_2=<phi_2(t):t in T>` and
  `J_2=ker(G_2->P)`, if `L_2 cap J_2={1}` then `G_n ≅ G_2` for all
  `n>=2`. Corollary 25.1 gives a dichotomy for pure-V `{I,M}` families
  with involution root: either level-2 stabilization or a length-2
  kernel word in `B_2` (Lemma 19 tariff, `E_cl>=17` when `E_P=16`; for
  `E_P<16` only the tariff `E_P+1`). Corollary 25.2 gives the
  section-state relator-delay condition (short normal generators).
  Lemma 26 packages zero-budget word lifting (`B_4` bijection,
  effective-state root injection, inert-letter alphabet reduction).
  Atlas/census check: in the 70 stage1 exact cores of
  `output/section_recursion_audit.json`, `L_2=G_2` in 66/70 and those
  cores all have exact `E_cl(B_8) in 27..256`.
- The missing formal step is a Mealy-realization/entropy inequality ruling
  out such an extension generally, or an explicit section construction
  hiding kernel growth beyond the radius-8 ball.
- Relator-delayed realizations over degree-22 `C11` exist (all short
  relators lift, `B_8=490`, `H^121=1` at level 2 but not level 3), but
  Lemma 21's abelianization split gives `E_cl(B_8)>=22`.
- Partial-self-section templates over `D_11` and `S_4` also pass stage-1
  ball growth but split root conjugacy classes by depth-3 cycle type to
  lower bounds 17..21 and 23..30; full-support diagonal sections lose the
  growth ratio. This motivates a structural partial-self-section
  class-splitting lemma as the next proof target.
- The C9 near-miss seed `F2^6⋊C9` (faithful degree 18) gives B8=490 and
  cycle-type lower bound 14, but `G_2^ab=C81` and H-exponent mod 81
  yields 21 classes on B8; the delayed power relation `H^9` creates the
  same abelianization lift obstruction as C11. Random A=4,S=3 hits with
  <=16 cycle types had exact E_cl(B8) in 24..61, showing cycle-type
  bounds alone are too weak for closing path (A).

## Theorem D (residual counterexample normal form, 2026-12-17)

Assume a finite-state Mealy automaton with root output group `P=G_1`
and level groups `G_m` is a counterexample: some `G_m` has
`E_cl^{G_m}(B_8)<=16` and the automaton levels do not stabilize
(equivalently every projection kernel `J_n=ker(G_n->G_{n-1})` is
nontrivial for `n>=2`, so in particular `J_3 != 1`; `J_2` is the root
kernel `ker(G_2->P)`). Put `E_P=E_cl^P(B_8(P))`. Then all of the
following hold simultaneously:

1. **Root/level pigeonhole.** `E_P <= E_cl^{G_3}(B_8) <= 16` (Lemma 1
   and Lemma 18); `J_3 != 1` and `J_2 != 1` (Lemma 17 contrapositive).
2. **Kernel-ball tariff.** Let `k_ker` be the number of distinct
   `G_2`-conjugacy classes of nonidentity elements of `J_2` meeting
   `B_8(G_2)`. Then `E_cl^{G_2}(B_8) >= E_P + k_ker`, so
   `k_ker <= 16-E_P` (Lemma 19 plus the short-relation tariff).
   Every such kernel class beyond the identity root class costs one
   unit of the `16-E_P` budget.
3. **Section-subgroup kernel.** Let `T={s|_a}` be the state names
   occurring as first-level sections,
   `L_2=<phi_2(t):t in T> <= G_2`. Then
   `L_2 cap J_2 != {1}` (Lemma 25; otherwise all levels would
   stabilize at `G_2`). Every nonidentity element of `L_2 cap J_2`
   that is represented by a section-state word of length `<=8` is a
   kernel element counted in item 2; in particular for the tight case
   `E_P=16`, every nonidentity element of `L_2 cap J_2` needs a
   section-state word of length `>=9` (Corollary 25.2).
4. **Zero-budget rigidity (`E_P=16`).** If `E_P=16` then
   `B_8(G_2) cap J_2={1}`, every root relation of length `<=8` lifts
   trivially in `G_2`, the root map is injective on `B_4(G_2)`
   (bijection `B_4(G_2) <-> B_4(P)`), the reduced effective state
   actions inject into `P\{1}` (no root-identity or duplicate-root
   states), and `g_2` equals the number of distinct nontrivial root
   outputs (Lemma 26).
5. **Abelianization and wreath invariants.** For every normal quotient
   `Q` of `G_m` (in particular `G_m^ab`, `G/Z`, and the stages of any
   maximal-normal chain) the image / projected invariant of `B_8` must
   take `<=16` values on conjugacy classes. Concretely, any
   homomorphism `chi o pi : G_m -> A` with `A` abelian is constant on
   conjugacy classes (Lemma 21), so on `B_8` the pair
   `(root P-class, chi(pi(x)))` must have `<=16` values; recursively,
   the depth-3 cycle type and full-wreath type multiset must not split
   beyond 16; the delayed-power `C_{q^2}` abelianization splits
   (`C_{121}` for q=11, `C_{81}` for q=9, `C_{25}` for q=5) are the
   concrete obstructions.
6. **Quotient-witness restriction.** By Lemma 1 every proper normal
   quotient `Q=G_m/N` satisfies `E_cl^Q(pi(B_8))<=16`; hence any
   quotient witness with `E_cl^Q >=17` (Theorem A) rules out the
   candidate. In particular the center quotient, derived quotients,
   and maximal-normal-chain quotients used in the stage sieves must
   all remain class-poor (`<=16`).
7. **Prime and alphabet constraints.** Every prime divisor of every
   `|G_m|` divides `|P|` (Lemma 16). After deleting inert fixed letters
   and one of each pair of twin `P`-fixed letters with identical
   transition columns, the number of individually fixed letters is
   `<= (g_m+1)^{g_m}`; unbounded middle alphabet must therefore come
   from genuinely moving sparse root orbits (dihedral/cyclic/affine
   rank-one/monomial families), which the cycle-type/abelianization
   splitting and short-relation tariff attack; data support `g_3<=4`
   (Lemmas 14, 25, 26 and the alphabet-bound audits).
8. **Derived-kernel residual.** Any kernel class in item 2 lying in
   `J_2 cap G_2'` still costs its Lemma 19 class if visible in `B_8`;
   a delayed derived kernel word of length `>8` is invisible to the
   `{q^2}`-exponent factor of Lemma 21 and to the `B_8` ball, but is
   constrained by the inversion reduction (Lemma 23), the orbit-parity
   obstruction (Lemma 24: for cyclic seeds `s r s = r^{-1}` forces
   `pi_A(w)=0`, hence `w^2=1`, and with `H^{q^2}=1` gives `w=1`),
   and the relation-module generation check.

**Remaining bridge to the closed theorem.** The blocks above reduce a
counterexample to a tightly constrained residual: a class-poor root
permutation group `P` (possibly sparse/large-degree), a nontrivial
section-state kernel `L_2 cap J_2` delayed past section-word length 8
(unless `E_P<16` spends its small budget), a derived/abelianization
invisible delayed kernel, and every quotient class-poor. To finish the
no-automata-survive theorem one must supply:
(A) a class-splitting bound for sparse large-orbit root families
(dihedral/cyclic/affine rank-one/monomial) covering the large-alphabet
case, closing the empirical `g_3<=4` threshold;
(B) a finite-presentation/relation-module argument showing that a
non-finite class-tight candidate's delayed section-state kernel either
reappears in the abelianization (`C_{q^2}` split) or produces a short
derived class in `B_8`, eliminating the length>8 derived escape; or
(C) a universal quotient-witness/relative-entropy inequality that
supplies a proper quotient with `E_cl>=17`.
The empirical atlas/census corpus (all 70 stage1 exact cores satisfy
`E_cl(B_8) in 27..256`, uniform-ball Shannon 90/90, and exact
small-core census/Corners A,B,C) is consistent with this normal form
and shows no counterexample survives.
