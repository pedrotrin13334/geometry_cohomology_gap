# Route D28 report: proof of D27-4 and injection `A→G` for `a2t_a15` (2026-12-17)

Scope: continuation of D27 on the D-A′ sharp test `a2t_a15`. Read only `docs/agent_routeD27_report.md` and the D-A′/D-intrans ledger rows; no shared docs edited. Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.

## 1. Main result

**Theorem D28-1 (PROVED, all m).** For every `m≥2`, `Γ=<T0,T1,T2>` acts transitively on each of the three classes
`C01(m)` (prefix `01`), `C02(m)` (prefix `02`), `CC(m)` (first symbol in `{1,2}`).
This proves **Conjecture D27-4 (PROVED)**.

**Corollary D28-2 (PROVED, assuming D27-1..3 and D18-2).** No nonempty `Γ`-orbit of reduced `N`-words lies in `S_m`. Hence `N→G` and `A→G` are injective for all `n`; `G≅A=S3 *_<z> V4`, which is virtually free, infinite, and non-solvable. Thus `a2t_a15` is a positive D-A′ test case (trivial rigid stabilizers D16-7 ⇒ virtually free, not virtually solvable).

## 2. Conventions, equivariance, local-toggle lemma

Write a reduced word as `w=x_0...x_{m-1}`, letters in `Z/3`. For `T_a`, put `s=a-1 mod 3` and
`(p_0,p_1,p_2)=(1,0,1)`: `T_a` fixes `s` and swaps `a↔a+1` at positions where the parity of the number of `s`'s strictly to the left equals `p_a`. This is exactly the D27 block-swap definition.

**Prefix equivariance (PROVED).** The rule at position `i` depends only on `x_0...x_{i-1}`. Hence deleting the last letter commutes with every `T_a`: `π(T_a w)=T_a(π w)`. Also `T0,T2` fix the first symbol (`p_0=p_2=1≠0`), while `T1` fixes `0` and swaps `1↔2`; all three fix the second symbol of a word starting `0`. Thus the three classes are `Γ`-invariant.

**Lemma D28-3 (local toggle, PROVED).** Let `v` be nonempty reduced of length `ℓ`, ending in `s=a-1`, with `T_a(v)=v` and `#_s(v)≡p_a (mod 2)`. Then `T_a` swaps the two one-letter extensions of `v`.

*Proof.* The extensions append the two letters in `{a,a+1}`. At the next position the parity of preceding `s`'s is `#_s(v)≡p_a`, so `T_a` is active and swaps `a↔a+1`, fixing the parent. ∎

## 3. Explicit representatives with local toggles

Let `alt(x,y;r)` denote the length-`r` alternating word in `{x,y}` starting with `x`. The following families are defined for every indicated length; each word is reduced, in the stated class, fixed by the indicated generator, and has the required parity for Lemma D28-3.

- **Class `CC`.** At level `1`, take `v=1`, `T2` (`s=1`, `#_1=1≡p_2`), swapping children `0,2`. For `m≥2`, take `v=alt(1,0;m-1)2`: exactly one `2`, at the end. `T0` is inactive before the final `2` and fixes it, while `#_2=1≡p_0`; so `T0` fixes `v` and swaps its children `0,1`.
- **Class `C01`.** At level `2`, take `v=01`, `T2` (`s=1`, fixes the sole `1`, `#_1=1`). For `m≥3`, take `v=0·alt(1,2;m-2)·0`: starts `01`, ends `0`, and has exactly two `0`'s. `T1` (`s=0,p_1=0`) is inactive between the two `0`'s and has empty active blocks before the first and after the last; it fixes `v` and `#_0=2≡0` gives the child swap.
- **Class `C02`.** At level `2`, take `v=02`, `T0` (`s=2`, `#_2=1`). For `m≥3`, take `v=0·alt(2,1;m-2)·0`; the same two-zero argument with `T1` applies.

Labels: the formulas and fix/swap properties are **PROVED** symbolically; they were also checked computationally for all representatives `m≤12` (all reduced, fixed, and child-swapping).

## 4. Proof of transitivity (D28-1)

**Lemma D28-4 (induction step, PROVED).** Suppose `Γ` is transitive on a length-`m` invariant class `K_m` and has one element `h` that fixes some `v0∈K_m` and swaps its two children. Then `Γ` is transitive on `K_{m+1}`.

*Proof.* For any `v∈K_m`, choose `g∈Γ` with `g(v0)=v`; then `g h g^{-1}` fixes `v` and swaps its two children. Given `w,w'∈K_{m+1}`, map `π(w)` to `π(w')` by some `γ∈Γ`. Then `γ(w)` is a child of `π(w')`; if it is not `w'`, apply the conjugate of `h` at `π(w')`. ∎

Applying Lemma D28-4 to the representatives in §3 proves transitivity:
- `CC`: base `m=1` `{1,2}` is transitive under `T1`; the `CC` representatives supply the toggle at every level `m≥1`.
- `C02`/`C01`: base level `m=2` is a singleton in each class; the level-2 and level-≥3 representatives supply the toggle at every level.
This proves Theorem D28-1 for all `m≥2` (and the `{1,2}` orbit at `m=1`).

## 5. No orbit is contained in `S_m`

For odd `m`, `S_m=∅` since a sum of three even counts is even. For even `m`, every class contains a word outside `S_m`:
- If `m≡2 (mod 4)`, take alternating `0,1,...` in `C01`; alternating `0,2,...` in `C02`; alternating `1,0,...` in `CC`. The repeated nonzero symbol count is `m/2`, which is odd.
- If `m≡0 (mod 4)`, use the explicit representatives `0·alt(1,2;m-2)·0` (`C01`), `0·alt(2,1;m-2)·0` (`C02`), and `alt(1,0;m-1)·2` (`CC`). The two middle symbol counts (respectively one of `0,2`) are `m/2-1` or `1`, hence odd.
By transitivity, no orbit of any class is contained in `S_m`. (Computational consistency: orbits are exactly the three classes for every `m≤12`; witness check passed.)

## 6. Consequence for `a2t_a15`

By D27-3, a nontrivial kernel element of `A→G` would give a nonempty reduced `N`-word whose whole `Γ`-orbit lies in some `S_m`; §5 excludes this. Hence `N→G` is injective, and by D27-1 (`ker(A→G)⊂N`) `A→G` is injective. By D18-2, `G≅A≅S3 *_<z> V4`, an amalgam of finite groups, hence virtually free. It contains `<c,u>≅C3*C2`, so it is non-elementary (infinite, non-virtually-cyclic since virtually free and contains a nonabelian free subgroup) and non-solvable. Combined with D16-7 (trivial rigid stabilizers), this closes `a2t_a15` positively for D-A′.

## 7. Attempts and negative evidence recorded

1. **Cyclic-difference/prefix-triangular attempt (successful input).** Encoding an edge by `d_i=x_i-x_{i-1}∈{±1} mod 3`, direct substitution gives `d_i(T_a w)=(-1)^{e_i}d_i`, where `e_i=1` iff the number of `s`'s among `x_0,...,x_{i-1}` has parity `p_a`. This is strictly triangular (depends on the prefix, not `d_i`) and motivates Lemma D28-3.
2. **Direct parity/trap-escape attempt (negative for bounded-step shortcuts).** For `w∈S_m` and fixed `s`, let `Q_s(w)` be the parity of the number of non-`s` letters in odd-parity `s`-blocks. Because `m-n_s` is even, `T_a(w)∈S_m` iff `Q_s(w)=0`. Exhaustive light counts up to `m=12`: `(m, |S_m|, 1-step survivors, 2-step survivors)` are `(2,0,0,0)`, `(4,6,0,0)`, `(6,30,6,0)`, `(8,78,12,0)`, `(10,414,138,30)`, `(12,1518,384,72)`. Thus one-/two-step survival inside `S_m` persists; a bounded parity argument cannot suffice. This is **COMPUTATIONAL** only.
3. **Rooted-tree local-toggle/conjugacy induction (successful proof).** Using prefix equivariance and explicit infinite families of stabilizer representatives, §3–§4 prove all-level transitivity without any finite truncation. This supersedes the computational evidence in D27.

## 8. Adversarial audit and limitations

- The generator convention `p=(1,0,1)` and block descriptions match D27 verbatim; `T_a` preserves length and reducedness. The local-toggle lemma uses only this convention and is independent of finite computation.
- Prefix equivariance is exact because `T_a` is a letterwise rule determined by strictly preceding `s`-parities, not by the whole word or its length.
- Conjugating one local toggle to every vertex uses only transitivity at the previous level and the group property of `Γ`; no hidden normality assumption is needed.
- The representative fix/swap checks were verified both symbolically and by exhaustive inline computation for `m≤12`; only small sets were used (`≤3·2^11` words) and no new shared files were written.
- The final D-A′ conclusion is conditional only on the prior all-`n` reductions D27-1..3 and D18-2, not on finite-level computations.
- **Status:** D27-4 is now **PROVED**; D28-2 and the positive `a2t_a15` D-A′ conclusion are **PROVED UNDER D27/D18 HYPOTHESES** (which are themselves recorded as PROVED in the ledger). No unresolved mathematical step remains inside D28.
