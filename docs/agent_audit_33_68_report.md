# Independent audit of Lemmas/Corollaries/Theorems 33–68 (2026-12-17)

Scope: checked the statements/proofs in `docs/analytic_proof_worklog.md`
(lines ~2660–4705) and their summaries in `docs/proof_programme_status.md`
and `docs/no_automata_survives_proof_plan.md`. No shared docs were edited.

## High-priority corrections/errors

1. **Corollary 44.1 (normal-series layer denominator) — WRONG DENOMINATOR.**
   Text says for a layer `K_i=N_i/N_{i-1}` normal in `H_i=G/N_{i-1}`,
   `c_i >= ceil(d_i / |G/N_{i-1}|)`. Applying Lemma 44 to the group
   `H_i` with kernel `K_i` has quotient
   `H_i/K_i = (G/N_{i-1})/(N_i/N_{i-1}) = G/N_i`, so the correct
   denominator is **`|G/N_i|`**, not `|G/N_{i-1}|`. The displayed
   inequality with the larger denominator is still a weaker valid
   inequality, but it is not the stated estimate. With Lemma 45 the
   sharpened denominator is `o_i=[H_i:K_i C_{H_i}(K_i)]`.

2. **Corollary 45.1 (last sentence) — INVALID SHARPENING CLAIM.**
   Text says "The same replacement of `|H_i|` by
   `[H_i:K_i C_{H_i}(K_i)]` sharpens ... the normal-series bound
   Corollary 42.1." This is false if taken literally: replacing the
   denominator `|H_i|` in the centralizer bound
   `ceil(|L_i||C_{H_i}(K_i)|/|H_i|)` by the smaller number `o_i`
   produces a *larger* number that is not proved. The correct statement
   is: keep the Corollary 42.1 term unchanged and take the **max** with
   the Lemma 45 fusion term `ceil(d_{K_i}(L_i)/o_i)` per layer. For
   Corollary 44.1, the Lemma 45 replacement of the denominator
   `|G/N_i|` by `o_i` is valid (since `o_i <= |G/N_i|`).

3. **Theorem 67 proof (chief-series indexing) — REVERSED INEQUALITY
   DIRECTION / STATED SERIES AMBIGUITY.**
   - The proof writes
     `E_cl^{Q/Q_{i-1}}(B_{i-1}) >= E_cl^{Q/Q_i}(B_i) + c_i - 1`.
     With `Q=Q_0▹Q_1▹...▹Q_s=1`, `H_i=Q/Q_i` and
     `K_i=Q_{i-1}/Q_i`, Lemma 35 applies to `H_i=Q/Q_i` with kernel
     `K_i` and quotient `H_i/K_i ≅ Q/Q_{i-1}`; the correct line is
     `E_cl^{Q/Q_i}(B_i) >= E_cl^{Q/Q_{i-1}}(B_{i-1}) + c_i - 1`.
     Telescoping from `i=s` down to `i=1` (or summing in reverse)
     then gives the stated bound `E_cl^Q(B) >= 1 + sum_i(c_i-1)`, so
     the theorem's final formula is valid; the displayed proof line is
     wrong as written.
   - The parenthetical "(each `Q_i` normal in `Q`? more generally `Q_i`
     normal in `Q_{i-1}` ...)" is insufficient: to have `K_i` normal
     in `H_i=Q/Q_i`, chief-series terms must be normal in `Q` (as in a
     standard chief series). State `Q_i normal in Q` for all `i`.

4. **Lemma 43 / Corollary 43.2 / plan: "r=1 is exact conjugacy
   lifting" — TERMINOLOGY OVERCLAIM.** Lemma 43's identity is correct:
   `r_{G,K}(g)=1` gives `|[g]_G cap aK|=1` for every `K`-coset over
   `[pi(g)]_Q` and `|[g]_G|=|[pi(g)]_Q|` (class-size preservation).
   It does **not** imply there is a unique `G`-class over each
   `Q`-class. Counterexample: `G=Q x K` with `K` a nontrivial central
   direct factor: `K cap G'=1`, hence `r=1` everywhere, but each
   `Q`-class has `|K|` distinct `G`-classes above it. This also affects
   the sentence in Corollary 43.2 ("`K cap G'=1` ... exact conjugacy
   lifting") and the plan bullet `K cap G'=1 implies exact conjugacy
   lifting`; reword to "class-size preserving / one point per K-coset"
   and note uniqueness of class lifting is a separate condition.

5. **Corollary 47.1 — hypothesis unnecessarily restrictive and audit
   note wrong.** The proof (map `q |-> [q,x]` has kernel `C_Q(x)` and
   image inside `Q'`) does not use class-2 or p-group hypotheses; it
   proves `|[x]_Q| <= |Q'|` for every finite group `Q`. Hence
   `E_cl^Q(B_Q) >= ceil(|B_Q|/|Q'|)` holds for **arbitrary finite
   groups** (for abelian `Q'=1` it gives exact `|B_Q|`). The audit
   sentence "commutator-map kernel/image bound valid exactly in class
   2" is false. Either strengthen the corollary to all finite `Q` or at
   least remove the false "exactly in class 2" claim and note the
   broader validity.

6. **Theorem 58 item 5 — mixed notation for identity term.** The listed
   expression `o_0(B_Q) + sum_D max_q ceil(b_{D,q}/r_D)` combines the
   abelian-kernel `o_0` (Lemma 38/Cor 38.2, defined only when the kernel
   is abelian and `o_0` counts `H`-orbits on `M` met by `B cap M`) with
   Corollary 43.1 for arbitrary normal kernels. For a general normal
   kernel `K` the correct Cor 43.1 formula is the full sum over **all**
   `Q`-classes including the identity class:
   `sum_{D including {1}} max_{q in D} ceil(b_{D,q}/r_D)`.
   Clarify the abelian-kernel specialization vs general kernel formula.

7. **Lemma 56 display — missing ceiling.** The third kernel lower bound
   is written `t_F^N(B)/o_N`; it should be
   `ceil(t_F^N(B)/o_N)` for consistency with Lemmas 45/51 (the
   un-ceiled real number is still a valid weak lower bound, but the
   displayed "screen" should use the ceiling).

8. **Theorem 62 prose — "subsumes Lemma 46" is overstated.** Theorem 62
   is valid, but it bounds internal `K_i`-class collisions
   `d_{K_i}(L_i)`; Lemma 46 uses class-function tuples on `H_i` via
   `t_i <= c_i`. These are different valid lower bounds; combine them
   by taking a max rather than claiming strict subsumption.

9. **Theorem 64 base — define `L(Q,B)` explicitly.** The metabelian base
   is described as "the exact affine-orbit formula" whose orbit counts
   `o_h(B)` are not explicitly computed from the ball data alone. To be
   an operational proved lower bound, define the base `L(Q,B)` as the
   proved ceiling screen `sum_h ceil(|B cap C_h|/(tau_h |H|))` (or keep
   the exact formula but state that the computable screen is the
   ceiling sum). The induction itself is valid.

10. **Theorem 66 step 4 / Theorem 58 context.** Theorem 66's final
    statement uses the finite simple-section pool of Corollary 28.5
    ("for fixed alphabet `m`") but Theorem 66 is stated for a general
    finite `Q`; add the hypothesis that `Q` is a quotient of a level
    quotient of an `m`-ary self-similar automaton (otherwise Cor 28.5
    and `m` are undefined).

## Lemma-by-lemma / result status

| Result | Status | Audit notes |
|---|---|---|
| Lemma 33 | PROVED | Telescoping Lemma 2 over central series; valid. |
| Cor 33.1 | PROVED | Class-2 (`G'<=Z(G)`) central lift; valid. |
| Family consequence after 33 | VALID prose | Commutator length-4 examples valid; minor wording only. |
| Lemma 34 | PROVED | Upper-central series iteration; valid (`Z_infty` hypercenter, quotient centerless). |
| Cor 34.1 | PROVED | Frattini quotient abelian + Lemma 30; valid. |
| Lemma 35 | PROVED | Fiber count over identity quotient class; valid. |
| Cor 35.1 | PROVED | `N=G'`, abelian quotient; valid. |
| Cor 35.2 | PROVED | Telescope Lemma 35 over normal series; valid. |
| Lemma 36 | PROVED UNDER HYPOTHESES | Split affine, fixed-point-free `T_h=M`; formula exact. |
| Cor 36.1 | PROVED UNDER HYPOTHESES | Cyclic `q>=17` count 16+1=17 checks out. |
| Lemma 37 | PROVED UNDER HYPOTHESES | Non-split extension, `M` abelian, fixed-free `phi`; proof valid. |
| Cor 37.1 | VALID prose | Same screen; valid. |
| Lemma 38 | PROVED | Bound `o0 + sum ceil(b_D/(|H| tau_h))`; orbit-size proof valid. |
| Cor 38.1 | VALID | Specialization of Lemma 38. |
| Lemma 39 | PROVED | Joint quotient class tuple invariant; valid. |
| Cor 39.1 | VALID | Direct/product tuple screen valid. |
| Lemma 40 | PROVED | Class-function tuple transport; valid. |
| Cor 40.1 | PROVED | Character/order screen; valid. |
| Lemma 41 | PROVED | `c_N >= ceil(|B∩N||Z(N)|/|G|)`; valid. |
| Cor 41.1 | PROVED | Kernel quota screen; valid. |
| Lemma 42 | PROVED | Centralizer bound `C_G(N)`; valid and sharpens 41. |
| Cor 42.1 | PROVED | Layer centralizer bound; valid. |
| Cor 33.2 | PROVED | Reversed lower central series is central; valid. |
| Remark central series | VALID | Any central series `[N_i,G]<=N_{i-1}`; valid. |
| Cor 33.3 | PROVED | Lower exponent-p series central; valid. |
| Lemma 43 | PROVED (math), terminology fix | Orbit-stabilizer identity valid; fix r=1 lifting wording (item 4). |
| Cor 38.2 | PROVED | Max over cosets avoids double counting; valid. |
| Cor 43.1 | PROVED | General normal-kernel coset-fiber bound; valid. |
| Cor 43.2 | PROVED (math), terminology fix | Central kernel formula valid; fix "lifting" sentence (item 4). |
| Lemma 44 | PROVED | Internal class-fusion bound; valid. |
| Cor 44.1 | VALID BUT CORRECTION | Layer denominator must be `|G/N_i|` (item 1); with that fixed, valid. |
| Lemma 45 | PROVED | `o_N=[G:N C_G(N)]`, `c_N>=ceil(d_N/o_N)`; valid. |
| Cor 45.1 | VALID; last sentence false | Max of two kernel bounds valid; fix claim about replacing `|H_i|` in Cor 42.1 (item 2). |
| Lemma 46 | PROVED | Class-function tuples on H_i layers; valid. |
| Lemma 47 | PROVED | Class-size screen; valid. |
| Cor 47.1 | PROVED; statement stronger | Valid for all finite groups; remove "exactly class 2" audit claim (item 5). |
| Lemma 48 | PROVED | Split cyclic-by-abelian exact formula; valid. |
| Lemma 49 | PROVED | Power-map/equivariant class-function tuple; valid. |
| Lemma 50 | PROVED | Kernel + quotient class-function lift `c_N+t_F-1`; valid. |
| Lemma 51 | PROVED | Internal class-function fusion screen; valid. |
| Lemma 52 | PROVED | Stratified class-size bound; valid. |
| Cor 52.1 | PROVED | Stratified kernel + quotient lift; valid. |
| Lemma 53 | PROVED | Non-split abelian-by-abelian exact affine-orbit formula; valid. |
| Lemma 54 | PROVED | Nilpotent Sylow-product tuple screen; valid. |
| Lemma 55 | PROVED | Abelian-root commutator tariff; valid. |
| Lemma 56 | PROVED (minor ceiling fix) | Lifted root-normal preimage screen valid; add ceiling in display (item 7). |
| Cor 47.2 | PROVED | Valid class-2 combination; note Cor 47.1 stronger/universal. |
| Lemma 57 | PROVED | Direct-power / wreath-base internal class screen; valid. |
| Theorem 58 | PROVED synthesis | All ingredients proved; fix item 5 wording; item 6 Cor47.1 restriction not harmful. |
| Cor 53.1 | PROVED | Exact class-2 affine-translation formula; valid (Q8/Heisenberg check). |
| Cor 53.2 | PROVED | Stratified class-2 coset screen; valid. |
| Lemma 59 | PROVED | Level-tower fiber factorization; valid. |
| Lemma 60 | PROVED | Stratified Cauchy–Schwarz; valid. |
| Cor 60.1 | PROVED | Kernel + collision lift; valid. |
| Lemma 61 | PROVED | Internal collision-fusion screen; valid. |
| Theorem 62 | PROVED (wording fix) | Collision-layer bound valid; "subsumes L46" overstated (item 8). |
| Lemma 63 | PROVED | Short kernel-word tariff; valid. |
| Cor 53.3 | PROVED | Metabelian exact formula; valid (Q' abelian and quotient abelian). |
| Theorem 64 | PROVED (clarity fix) | Recursive solvable screen valid; define base `L` operationally (item 9). |
| Lemma 65 | PROVED | Center-saturation + prime-index lift; valid. |
| Cor 28.5 | PROVED | Radical/simple-section normal form; valid; composition factor pool argument sound. |
| Theorem 66 | PROVED (hypothesis clarification) | Radical decomposition valid; add automaton-quotient/alphabet hypothesis for step 4 (item 10). |
| Theorem 67 | PROVED (proof/index fix) | Final chief-series formula valid; fix proof telescoping direction and chief-series definition (item 3). |
| Cor 16.1 | PROVED | Prime support from root; valid. |
| Cor 35.4 | PROVED | Abelian-quotient lift; valid. |
| Lemma 68 | PROVED | Abelian-root ball-image screen; valid. |

## Other checks
- No false numbered theorem was found among 33–68; the items above are
  either proof/notation errors with the final inequality still valid by
  the corrected argument (items 1,2,3,6,7,8,9,10), a true but
  over-restricted/mis-audited statement (item 5), or a terminology
  overclaim (item 4).
- Small spot check: class-2 formula Cor 53.1 on `Q8` gives
  `|M|+3*1=2+3=5=K(Q8)` on `B=Q`, matching the five Q8 classes.
