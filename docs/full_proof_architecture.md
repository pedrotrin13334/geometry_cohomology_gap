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
