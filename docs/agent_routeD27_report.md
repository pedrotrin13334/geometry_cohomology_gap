# Route D27 report: `a2t_a15` / `A→G` injectivity via free-product normal forms and section transducers (2026-12-17)

Scope: D-A′ sharp test `a2t_a15`; continuation of D18. Target: prove or obstruct injectivity of `A = S3 *_<z> V4 → G`. Read-only shared docs; only this report written. Light single-threaded computation using `scripts/routeD18_a2t.py` functions (no new script/output file).

Labels: **PROVED**, **PROVED UNDER HYPOTHESIS**, **COMPUTATIONAL**, **GOAL**.

## 1. Structural reduction `A = N ⋊ S3`, `N ≅ C2*C2*C2` (Bass–Serre/Kurosh)

Let `φ:A→S3` be the root-permutation map (`z↦(02)`, `c↦(120)`, `u↦(02)`). It is well defined on `A` (`z²=c³=(zc)²=u²=[z,u]=1`) and restricts to the identity on `S3=<z,c>`. Hence `A = N ⋊ S3` with `N=ker φ`, index 6. Also `φ(u)=φ(z)`, so `w:=zu ∈ N`; `u=zw`; `w²=1`, `[z,w]=1`.
Let `w_i=c^i w c^{-i}` (`i∈Z3`). In `A`, `z w z=w` and conjugation by `c` cycles `w_0→w_1→w_2→w_0`. By Bass–Serre/Kurosh for the finite-index subgroup `N` of `S3 *_<z> V4`: `N∩S3=1`, `N∩gV4g^{-1}` is a conjugate of `<w>` (order 2) over 3 double cosets (`S3/<z>`), and `χ(N)=6χ(A)=-1/2` gives c=3, r=0. Thus
**Claim D27-1 (PROVED):** `N ≅ <w_0,w_1,w_2 | w_i²=1> ≅ C2*C2*C2`. This was consistency-checked computationally for reduced-word decoding of root-trivial canonical states k≤8.

**Consequence (PROVED):** `ker(A→G) ⊂ N`; injectivity of `A→G` is equivalent to faithfulness of `N→G` (any element outside `N` has nontrivial root in `G`).

## 2. Exact sections of `w_i` and the letterwise transducer (Route 1)

Every `w_i` has trivial root permutation, so sections of products `w_{i1}...w_{im}` multiply leafwise; each reduced `N`-word length is preserved by section maps (checked directly). Exact first-level sections (element of `A`, written as `N`-symbol times right `S3` factor) are:
```
w0: b=0 -> w0;      b=1 -> w0 z;     b=2 -> w0
w1: b=0 -> w1;      b=1 -> w2;       b=2 -> w1 t   (t=(0 1))
w2: b=0 -> w2 r;    b=1 -> w1;       b=2 -> w2     (r=(1 2))
```
(`z=(02)`, `t=(01)`, `r=(12)`; all root data match D18 `state_section` on all root-trivial canonical states k≤8, 105 checks, 0 mismatch.)

Reading a reduced `N`-word left-to-right, the section at branch `a` is a finite-state transducer with state in `S3`: output symbol is conjugated by current state, state updates by the local `S3` factor. Because each `S3` update is a power of one reflection `r_s` (where `s=a-1 mod 3`), the final state is `r_s^{#_s(w)}`. Hence:

**Claim D27-2 (PROVED, all `n` / all reduced `N`-words):**
- Root permutation of the branch-`a` section of `g∈N` is trivial iff the count of symbol `s=a-1` in the reduced `N`-word of `g` is even.
- Consequently all three first-level sections have trivial root iff every symbol `0,1,2` occurs an even number of times (`π(w)=(0,0,0)`).
- `T_a` acts on reduced words as an involution by swapping two symbols inside blocks separated by `s`:
  - `a=0` (`s=2`): swap `0↔1` in odd-indexed blocks between 2s;
  - `a=2` (`s=1`): swap `0↔2` in odd-indexed blocks between 1s;
  - `a=1` (`s=0`): swap `1↔2` in even-indexed blocks between 0s.
  These block swaps preserve reducedness and word length.

**Claim D27-3 (PROVED equivalence):** A nonempty reduced `N`-word `w` of length `m` defines a kernel element of `A→G` iff the entire orbit of `w` under `Γ=<T_0,T_1,T_2>` lies in `S_m := {reduced words of length m with all three letter counts even}`. Indeed, sections preserve length, and trivial root at every iterated section is exactly `π=0` at every orbit word.

This is an all-`n` reduction of `A→G` injectivity to a finite combinatorial statement about the involution group `Γ` on `{0,1,2}`-words with no equal adjacent letters.

## 3. Computational evidence on `Γ` and the three orbit classes (Route 1/3)

All `Γ`-calculations below are light, exhaustive for listed `m`, and match D18.

- **Orbits:** For every `m≤10`, `Γ` has exactly 3 orbits on reduced words of length `m`:
  - prefix `01`, size `2^{m-2}`;
  - prefix `02`, size `2^{m-2}`;
  - first symbol in `{1,2}`, size `2^m`.
  (For `m=2`: sizes 1,1,4.) Each orbit meets the complement of `S_m`; no `Γ`-orbit is contained in `S_m` for `m≤10`. In particular no kernel `N`-word of length ≤10 exists (consistent with D18 canonical scan k≤28).
- **Cyclic-bit triangularity:** Encoding adjacent cyclic differences gives `T_a` prefix-triangular (output bit `j` depends only on input prefix `≤j`) on the tested classes/m=7; short sequences toggling any bit while fixing its prefix were found for all tested prefixes. This suggests a prefix-induction proof of orbit transitivity, **not yet all-`n` proved**.
- **Dihedral-like action:** For `m=3..9`, `ord(T_0T_1)=ord(T_1T_2)=2^m`, `ord(T_0T_2)=2^{m-1}`. For `m=5,6`, `T_0T_1` has a single cycle on class `C` (`2^m`), a single cycle on class `B` (`2^{m-2}`), and two cycles on class `A` (`2^{m-3}`); `T_2` connects the class-A cycles.
- **Boolean action:** Not affine/linear in cyclic-difference bits (tested m=6); ANF degrees support triangular (not affine) structure.

**Conjecture D27-4 (GOAL, supported computationally m≤10):** `Γ` acts transitively on each of the three prefix classes. If proved, every orbit contains a word with an odd letter count, so no `Γ`-orbit lies in `S_m`, hence `A→G` is injective for all `n`, resolving `a2t_a15` as virtually free non-elementary (D-A′). The missing all-`n` piece is exactly transitivity of `Γ` (or a direct no-trap induction on `m`).

## 4. Bass–Serre/tree-action attempt (Route 2)

The Bass–Serre calculation did not yield a classical ping-pong on the ternary boundary, but it did give the exact structural reduction: `A=N⋊S3` with `N=C2*C2*C2`, and sections of `N` are leafwise transducers rather than general canonical-state graph walks. A hypothetical kernel `K≠1` is a nontrivial `S3`-invariant normal subgroup of `N` whose elements lie in `N'` (all three abelianization parities zero) and whose whole section tree stays in `N'`. No group-theoretic contradiction (e.g. free-product subgroup/rank argument) was completed; this route remains **GOAL**. The reduction D27-1..3 is the rigorous byproduct.

## 5. Longer search / classification attempt (Route 3)

- No kernel relation appears in the D18 canonical scan through k≤28; our independent `N`-word orbit check found none through `N`-length m≤10.
- Light one-/two-step survival counts inside `S_m` for even m≤16 are nonzero (e.g. m=16: |S_m|=24846, one-step survivors 6228, two-step survivors 720), so a naive one/two-step parity obstruction fails; any all-`n` proof must control arbitrary orbit length (consistent with D18 max-distance growth). No exhaustive state scan beyond D18 k≤28 was performed.
- Unconditional classification facts for `a2t_a15` are unchanged: (`G` infinite, `ell(G)≥5`, trivial rigid stabilizers all vertices, `G` quotient of `A=S3 *_<z> V4`). Unless Conjecture D27-4 or another injectivity proof is obtained, solvability/VF of `G` and D-A′ for this test remain **OPEN/GOAL**.

## 6. Adversarial audit

1. **Free-product step.** `φ` is a homomorphism on `A`; `N∩S3=1`; orbit size 3 of conjugates of `w` under `S3` (centralizer `<z>`); `χ(N)=-1/2` plus Kurosh forces three `C2` factors and no free factor. If the double-coset count were mistaken, a `C2 * F_1` alternative would contradict the explicit 3 conjugate generators; small-word decoding confirms no extra free generator.
2. **Section table.** Verified against D18 `state_section` for all 105 root-trivial canonical section computations k≤8; the parity criterion is derived from exact `S3` update, not assumed. Block-swap description is an exact consequence of the local table; it preserves reducedness and length (checked on all words up to m=10).
3. **Equivalence kernel↔orbit in S_m.** Relies on: sections of elements of `N` multiply leafwise (all `w_i` root-trivial), `T_a` involution, no length reduction, and tree-action faithfulness. All are used explicitly; no finite truncation is assumed.
4. **Computation limits.** Orbit transitivity and order calculations are computational only for stated `m`; no all-`n` claim is made from them. Conjecture D27-4 is labelled GOAL, not proved. D18 k≤28 scan is not superseded/extended beyond its stated scope.
5. **No shared docs edited.** Only `docs/agent_routeD27_report.md` was written.

## 7. Reproducibility pointers

- Functions/definitions reused: `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD18_a2t.py` (`gen_states`, `state_section`, `state_root`, `ROOTS`, `SEC_S`, `EL_S`), output `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD18_a2t.json` (per-length scan, k≤28).
- All Route D27 checks were short inline Python using those functions; no new output file was created. D27-1..3 are algebraic proofs; D27-4 and orbit/order data are computational/GOAL.
