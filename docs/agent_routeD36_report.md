# Route D36 report: Basilica cycle-type collapse, count-pair reduction, partial subexponential upper bound (2026-12-19)

Scope: decisive Basilica `T_B(R)` test from D35. Read only D33-D35 reports and D-C ledger rows; no shared doc edited. Labels: **PROVED** / **PROVED (positive subfamily)** / **COMPUTATIONAL** / **GOAL / OPEN**.

## 1. Key structural discoveries

### D36-1 (even-length root-swapping words are full cycles) — PROVED
Let `w` be any reduced word, `P(w)=#(a,A) mod 2`, `m=|w|`.
- If `P=1` and `m` is even, then `w` has one `2^n`-cycle at every level `n`: sections toggle `a/A↔b/B`, so `P(M(w))≡#(b,B)≡m-P(w)≡1 (mod 2)`, and length parity is preserved under reduction. Iterating the root-swap recursion gives `C_w(n)=z^n`.
- If `P=1` and `m` odd, exactly one unary step `M(w)` (which swaps counts of `a/A` and `b/B`) reaches `P=0`; thus between splits there is at most one unary step.

### D36-2 (exact terminal-descriptor decomposition) — PROVED
Every descriptor-tree leaf is one of:
- `E` (empty): contribution `2^{n-e-o} z^o`;
- `F` (even-length `P=1` state): `z^{n-e}` (`o` cancels);
- `G_A` / `G_B` (odd powers of one root-swapping / root-fixing letter): `z^o W_{A/B}(n-e-o)`, where
  `W_B(N)=2^{N-1}+W_A(N-1)` (`N≥1`), `W_A(N)=z W_B(N-1)` (`N≥1`), `W_A(0)=W_B(0)=1`.
Here `e` is the number of splits and `o` the accumulated unary odd steps on the path. Checked against direct `Aut(T_n)` recursion on all words `|w|≤5` at `n=12`. Total terminal leaf count is bounded via the section budget; `o≤e+1`.

### D36-3 (positive-word subfamily is subexponential) — PROVED for words over `{a,b}`
For positive `w`, write `A=#a`, `B=#b`. Sectioning is explicit via runs:
if `A` is even, the two child count pairs are `(a0,A/2)` and `(B-a0,A/2)`, with `0≤a0≤B` (no cancellations).
Set `Ψ=log2(A+1)+log2(B+1)`. Unary steps only swap `(A,B)`. At a split (`A≥2` even),
`Ψ_child≤log2(B+1)+log2(A/2+1)`, a decrease `≥log2(3/2)`. The exceptional `A=0` state is a pure `b`-power; its split is `empty | a^B`, and the next nonterminal split has `A=B` even and strictly decreases `Ψ` (two steps per halving). Hence split depth `e≤C log2(R+1)=O(log R)` and `o=O(log R)` (with an absolute constant `C`). A descriptor type `(type,e,o)` therefore has `O(log^2 R)` possibilities. The total number of tree nodes is `R^{O(1)}` (height `O(log R)`), so the number of descriptor multisets is at most `exp(O(log^3 R))=exp(o(R))`. Thus the positive-word vocabulary satisfies `T^+_B(R)=exp(o(R))`.

### D36-4 (general-word height lemma) — OPEN, strong evidence
For a general cyclically reduced state (`U=#(a,A)`, `V=#(b,B)`, `m=U+V`), the positive `log` potential does not directly apply. Empirically:
- maximum split depth over all canonical cyclic words up to `L=12` is `6` (e.g. `B^8`); random hard-word search up to length `36` reached only `7`;
- the candidate potential `μ=m+max(U,V)` does **not** halve every 2 splits (counterexample `AABBAABBB: μ=14→12→9`), but over all canonical words `L≤11` it satisfies `2 μ(after 3 splits) ≤ μ(root)` whenever the path stays non-pure and non-terminal; no violation found in random length `≤50` fuzzing.
- A candidate proof uses the reduced-section bound `|s_red|+V(s_red)≤|m|+1` for a child section `s`, plus `U_parent≥V_child`, `V_parent≥U_child`; fuzz-tested on 50k random reductions but not yet proved all-`n` with cyclic reduction and unary swaps.

If **D36-H** (`μ` halves every ≤3 splits, or any logarithmic height bound for all general words) is proved, D36-2 immediately yields `T_B(R)≤exp(O(log^3 R))=exp(o(R))`, hence corrected D-C is REFUTED by Basilica `B` as in D35-7.

## 2. Three attempts / outcomes

1. **Partition/coloring collapse upper bound.** Succeeded rigorously for positive `{a,b}` words (D36-3, `exp(O(log^3 R))`). For arbitrary words, reduced to the single gap D36-H; no general proof yet.
2. **Explicit exponential family.** Tested binary necklaces and count-split descriptor sets: finite counts through `L=18` (positive words) and canonical counts through `L=12` grow quickly at small `L` (e.g. positive types 382 at `L=18`), but this is compatible with the loose `exp(log^3 R)` bound; no explicit pairwise-distinct proven family. The count-pair overapproximation recurrence `U(A,B)` was computed to mass `26` (e.g. 7212 profiles at 25), but it is an overapproximation and cannot certify lower bounds.
3. **Obstruction/parity audit.** Found and corrected a level-parity subtlety in D35: cycle types computed at even `n` can merge at odd `n` (e.g. `A` and `ABaB` agree for all even `n≥6` but differ for odd `n`). Thus D35's even-level counts are not sufficient unless stabilized across both parities; positive counts at `n=80` vs `81` differ slightly from `L=8` onward (e.g. `L=8: 13 vs14`, `L=16: 174 vs185`; `L=18` even 382, odd? not computed). Still no asymptotic change.

## 3. Adversarial audit

- D36-1/D36-2 are symbolic identities; descriptor contribution formula checked directly for all reduced words `|w|≤5` at `n=12`.
- D36-3 uses only positive words, no cancellation; the run formula is exact. Its conclusion `T^+_B(R)=exp(o(R))` does **not** by itself bound the full Basilica ball: general words with mixed signs remain.
- D36-H is **not proved**; finite checks up to `L=12`, `U≤26`, and random fuzz are evidence only. Do not label Basilica type-poor or D-C refuted.
- D35 counts were computed at even levels; equality relations can depend on `n mod 2`; odd-level cumulative counts were not exhaustively computed for full `B`.
- No exponential family and no exact general upper bound proved. Corrected D-C remains OPEN.

## 4. Exact open remainder

1. Prove D36-H: a logarithmic upper bound on canonical split depth for arbitrary cyclic words (likely via a 3-step `μ`-halving lemma, with cyclic reduction and unary swaps handled). This would complete `T_B(R)=exp(o(R))` and refute corrected D-C via Basilica `B`.
2. Alternatively, construct an explicit exponential family of general words with pairwise distinct cycle polynomials (positive words are ruled out by D36-3).
3. Recompute full `B` type counts at odd levels to remove the D35 parity caveat.

## 5. Reproducibility

Single-threaded inline Python only: exact recursive cycle-type calculator and descriptor recursion; enumeration of canonical cyclic/dihedral words up to `L=12`; positive words up to `L=18`; count-split DP to mass `26`; random fuzz length `≤50`. No heavy BFS/GAP; no shared docs written.
