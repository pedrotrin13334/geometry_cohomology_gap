# Agent report: G1 sparse large-orbit class splitting

Scope: attack priority G1 from `docs/no_automata_survives_proof_plan.md`
— sparse large-orbit root actions (dihedral/cyclic/affine rank-one/
monomial) — using the `{I,R,S}` partial-self-section template over
dihedral `D_m`, computational checks, and any rigorous subfamily lemma.

## Summary

- Wrote and ran `scripts/g1_sparse_orbit_splitting_check.py`, output
  `output/g1_sparse_orbit_splitting_check.json` (90 records).
- For the `{I,R,S}` dihedral template with nonempty proper rotation
  support `T`, the depth-3 cycle-type + root-P-class lower bound on
  `B_8` is:
  - `m=11`: min 16 (3 sampled support patterns), max 25;
  - `m=13`: min 17, max 24;
  - `m=17`: min 18, max 26;
  - `m=19`: min 18, max 28;
  - `m=23`: min 18, max 23 (3 patterns);
  - `m=29`: min 18, max 23 (3 patterns).
  No pattern at `m>=13` fell below 17 in the sampled test; the lowest
  values occur when `T` is close to full (complement of a small set).
- With additional `S` self-sections on an invariant support, the lower
  bounds are 25–28 for all `m=11,13,17,19` tested (`B_8=764/766`).
- Two rigorous subfamily lemmas are proved below; the general
  large-orbit class-splitting theorem remains a goal/conjecture.

## Rigorous lemmas (PROVED)

### Lemma G1.1 (root-only dihedral template stabilizes)
For the template `{I,R,S}` with `I` all-identity, `R` root rotation
`r(i)=i+1`, `S` root reflection `s(i)=-i`, and all transition sections
identity (`T=∅`), every level group `G_n` is isomorphic to the root
group `P=D_m` for all `n>=1` (in particular finite; levels stabilize).
Proof: all states have identity sections, so the level projection
`G_n->G_{n-1}` is an isomorphism by Lemma 17/Lemma 25 (the section-state
subgroup at level 2 is trivial). QED.

### Lemma G1.2 (proper rotation support produces a delayed level-2 kernel word)
Let `m>=3`, `T subset Z/m`, and consider the template states `{I,R,S}`
with `R` root rotation `r(i)=i+1`, `S` root reflection
`s(i)=-i` root-only, and `R` sections `R` on `T` and `I` elsewhere.
Suppose `0<|T|<m` and `m` does not divide `|T|` (in particular this
holds for every prime `m` and every nonempty proper `T`). Then the
length-`m` word `R^m` evaluates in `G_2` to a nonidentity element of
`ker(G_2 -> P=D_m)`. Consequently `L_2 cap J_2 != {1}` for the
section-state subgroup `L_2`, so the sufficient stabilization criterion
of Lemma 25 does not apply; the kernel is relator-delayed past radius
8 for every `m>=11` (`R^m` has word length `m>8`, invisible in `B_8`).
Proof: in the level-1 quotient `P=D_m`, `(R^m)` acts as `r^m=1`, so it
lies in `J_2=ker(G_2->P)`. At level 2, the first-level section of
`R^m` at any letter `a in Z/m` is the product of the `m` sections of
`R` along the `r`-orbit of `a`. Since the orbit is all of `Z/m`, this
product is `R^{|T|}` evaluated in level 1, i.e. the rotation
`r^{|T|} in D_m`, which is nonidentity because `m` does not divide
`|T|`. Hence `R^m != 1` in `G_2`. QED.

### Lemma G1.3 (root-only dihedral ball baseline)
For odd `m>=17`, the root-only dihedral group `D_m` with symmetric state
generators `r,s` has symmetric ball of radius 8 of size 32 and meets
exactly 10 `D_m`-conjugacy classes: identity, 8 rotation classes
`{r^{±j}}` (`1<=j<=8`), and one reflection class. QED by normal forms in
`D_m` and word length `|r^j|=|j|`, `|r^j s|=|j|+1`.

## Computational check details (COMPUTATIONAL, not a general proof)

Script: `scripts/g1_sparse_orbit_splitting_check.py`
Output: `output/g1_sparse_orbit_splitting_check.json`

Method: build the Mealy automaton on alphabet `m` with states
`0=I,1=R,2=S`; compute the level-3 permutations via
`automata_c.level_perms(m,3,trans,outs,3)`; BFS the symmetric ball of
radius 8 in `(R,R^{-1},S,S^{-1})` (cap 30000, none capped); for each
ball element compute the root permutation on `Z/m` (first digit), its
`D_m`-conjugacy class, and its full depth-3 cycle type on `m^3` points.
The recorded lower bound is
`#{ (P-class(root), depth-3 cycle-type) : g in B_8 }`.

Representative results (full detail in JSON):

| m | P-classes hit | min LB | max LB | patterns with LB<17 |
|---:|---:|---:|---:|---|
| 11 | 7 | 16 | 25 | complement_singleton (16), rand_k8_1 (16), rand_k9_0 (16) |
| 13 | 8 | 17 | 24 | none |
| 17 | 10 | 18 | 26 | none |
| 19 | 10 | 18 | 28 | none |
| 23 | 10 | 18 | 23 | none |
| 29 | 10 | 18 | 23 | none |

For all nonempty proper sampled `T`, `B_8=731` (stage-1 ball growth
beta=log(731)/8=0.823, last ratio ~1.95). `T=empty/full` fail stage-1
ball growth as previously recorded. Additional `S` self-sections give
`B_8=764/766` and LB 25–28.

For the `m=11`, `T=Z/11\{0}` (LB 16) case, GAP computes
`|G_3| = 1790860486510474744493062` and `AbelianInvariants(G_3) = [2,121]`,
so an `C_2 x C_121` abelianization exists and likely splits the
remaining 16 cycle-type classes; exact class count was not enumerated
due to the huge level-3 order.

## Residual goal / conjecture for G1

**GOAL/CONJECTURE G1-D (dihedral template cycle splitting):** For every
odd prime `m>=13` and every nonempty proper `T subset Z/m`, in the
`{I,R,S}` template the pair `(root D_m-class, depth-3 cycle type)`
takes at least 17 values on `B_8(G_3)`. The data support this for
m=13,17,19,23,29 and all sampled support patterns (including
complement supports that minimise the bound). This would clear that
entire template subfamily without exact class enumeration.

Residual points:
1. Prove G1-D analytically for general `m` and `T` (cycle types of
   rotation/reflection words depend on convolutions of `1_T`; the
   minimum occurs at near-full support);
2. handle the `m=11` low-bound patterns (LB=16) via abelianization
   (`G_3^ab` contains `C_121`) or exact class splitting;
3. extend beyond the template to arbitrary sparse large-orbit root
   actions (dihedral/cyclic/affine rank-one/monomial), which remains
   the open G1 bridge.

Files touched: `scripts/g1_sparse_orbit_splitting_check.py`,
`output/g1_sparse_orbit_splitting_check.json`,
`docs/agent_g1_sparse_orbit_report.md`. No main worklog/status/plan/
audit files were modified.
