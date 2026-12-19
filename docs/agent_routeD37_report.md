# Route D37 report: D36-H PROVED via log potential; μ-halving candidate REFUTED (2026-12-19)

Scope: focused one-hour push on D36-H (general cyclic-word Basilica height lemma) for corrected D-C. Read only `agent_routeD36_report.md`, `agent_routeD35_report.md`, `agent_routeD33_report.md` and the D-C/D33-D36 ledger rows; no shared doc edited. Labels: **PROVED**, **PROVED UNDER LITERATURE**, **COMPUTATIONAL**, **REFUTED**, **GOAL/OPEN**.

## 0. Headline findings

1. **D36-H (existence of a logarithmic height bound) — PROVED.** The right potential is not `μ=m+max(U,V)` but
   `Φ(w)=log2((U(w)+1)(V(w)+1))`.
   For every cyclically reduced nonpure split state (`U` even, `U,V>0`) and every child section cyclically reduced to a nonpure word `c`:
   `Φ(w)-Φ(c) >= log2(3/2)`.
   The key input is **Lemma C**: in a cyclically reduced child section `c`, `V(c) <= U(w)/2`. This is proved algebraically below via a section homomorphism on the index-2 kernel and a 2-U chunk decomposition.
   Pure states are controlled separately (every <=2 splits halve the pure power length). Hence every split/unary path has depth `O(log R)` and the descriptor tree has `R^{O(1)}` nodes.
   With D36-2 (already PROVED) this gives `T_B(R) <= exp(O(log^3 R)) = exp(o(R))`, so corrected D-C is **REFUTED by Basilica B** (using D35-6, literature inputs: exponential word growth, infinite rigid stabilizers, not virtually solvable).

2. **The candidate `μ=m+max(U,V)` "halving every <=3 splits" — REFUTED** as a literal statement even on cyclic reduced words and even with cyclic/dihedral canonical rotation at every node. Explicit counterexample: `w=aaaabbbbaaaabbbbb` (U,V)=(8,9), `μ=26`, has a 3-split path (all intermediate states nonpure, nonterminal) ending at `baaaaaaaa` (U,V)=(8,1), `μ=17`; `2*17=34>26`. So D36-4's finite check stopped below the first failure length. The log potential `Φ` repairs the height lemma.

3. **Attempt outcomes.** Attempt 1 (direct μ/section inequalities) found the μ counterexample; Attempt 2 (cleaner potential) proved D36-H via Φ and Lemmas C/D; Attempt 3 (counterexample search) confirmed no counterexample to the logarithmic height (indeed the Φ proof rules out an exponential family), while exposing the μ-halving failure. No explicit exponential family exists because `T_B(R)<=exp(O(log^3 R))`.

## 1. Setup and section encoding (PROVED)

Let `F=<a,b>` with `A=a^{-1}, B=b^{-1}`, and for reduced words set
`U(w)=#(a,A)`, `V(w)=#(b,B)`, `m=|w|=U+V`.

Let `H={w in F : U(w) even}` (index-2 kernel of the parity map). For `w in H` reduced, define `r_0(w),r_1(w)` in the **original alphabet** by scanning `w` left-to-right with `q=0` (`q = #U before mod 2`):

- letter `a`: append to child `q`; letter `A`: append to child `1-q`; then flip `q`;
- letter `b` or `B`: append to child `1-q`.

Then free-reduce each selected subword. Let `φ:F->F` be the automorphism `a<->b, A<->B` (it swaps the pairs and preserves sign).

**Encoding lemma (PROVED).** For `w in H` reduced, the two first-level reducing sections of `w` in the Basilica wreath recursion `a=(1,b)σ, b=(1,a)` are
`s_i(w)=φ(r_i(w))`, `i=0,1`.
This is a direct induction from the wreath recursion; it was also checked against the exact section calculator on all reduced words `|w|<=11` and random words `|w|<=70`.

**Multiplicativity (PROVED).** More generally define `r_i^q(u)` by the same scanning rule with initial parity `q in {0,1}`. For reduced `u,v`:
`r_i^q(red(uv)) = red(r_i^q(u) r_i^{q+U(u) mod 2}(v))` in `F`.
For `u,v in H` and `q=0` this is `r_i(red(uv)) = red(r_i(u) r_i(v))`.
Proof is by induction on the number of boundary cancellations between `u` and `v`. Removing a cancelling boundary pair `xX` (`X=x^{-1}`): if `x` is a V-letter, both `x,X` go to child 1 (parity unchanged); if `x` is a U-letter, the last U of `u` has parity `q+1` and the first U `X` of `v` has parity `q'`, and the two are assigned to the same child (`a,A` to child1; `A,a` to child0); after removing the pair, the parity entering the remainder of `v` agrees with the state after `X`. Induct.

## 2. Attempt 1: direct μ analysis and its refutation

The reduced-section bounds `|s|+V(s)<=m+1` and `U_parent>=V_child, V_parent>=U_child` are true on tested data, but `μ=m+max(U,V)` is not the correct height.

### Counterexample to μ-halving (REFUTED candidate; COMPUTATIONAL CERTIFICATE)

Take `w=aaaabbbbaaaabbbbb`. Its counts are `(U,V)=(8,9)`, `m=17`, `μ=26`; it is cyclically reduced and is its own minimal cyclic rotation. A path of 3 splits (cyclic reduction at each node; unary steps shown) is:

```
aaaabbbbaaaabbbbb      (U,V)=(8,9)  mu=26
  split -> bbaaaabbaaaaa (U,V)=(9,4)  mu=22
  unary -> aabbaabbbbbbb (U,V)=(4,9)  mu=22
  split -> baabaaaaaaa   (U,V)=(9,2)  mu=20
  unary -> ababbbbbbbb   (U,V)=(2,9)  mu=20
  split -> baaaaaaaa     (U,V)=(8,1)  mu=17
```

Every displayed state is nonpure and nonterminal; after 3 splits `2*17=34>26`, so `2 μ(after 3 splits)<=μ(root)` fails. Even requiring dihedral-canonical rotations at every node fails, e.g. `AAAAbAAAAbbbbbbbbbb` (`(U,V)=(8,11)`, `μ=30`) reaches after 3 splits `AAAAAAAAb` (`(U,V)=(8,1)`, `μ=17`). These lengths (17 and 19) explain why D36-4's `L<=11` check and random search missed them.

This refutes only the μ candidate, not the existence of a logarithmic height.

## 3. Attempt 2: proof of D36-H via the log potential (PROVED)

### Lemma C (surviving parent-U letters in a cyclic child) — PROVED

Let `w in H` be a **reduced** word with `U(w)=2r`. Put `c_i=cycred(φ(r_i(w)))`. Then
`V(c_i) <= r = U(w)/2` for `i=0,1`.

**Proof.** Since `φ` commutes with cyclic reduction and swaps `U` and `V`,
`V(c_i)=U(cycred(r_i(w)))`.
Write `w=c_1...c_r` by cutting after every second occurrence of a letter in `{a,A}`; each `c_j` is a reduced contiguous subword with exactly two U letters. By multiplicativity, `r_i(w)=r_i(c_1)...r_i(c_r)` in `F`.

For a chunk `c=V_0 x W y V_2` (`x,y in {a,A}`, `W` a reduced V-only word, hence a pure power of `b` or `B`, or empty; if `W` is empty then `x=y` by reducedness):

- `r_0(V)=1` and `r_1(V)=V` for every V-word `V`.
- A direct check gives for `W` nonempty (and the empty case `x=y` gives `a` or `A`):

| `(x,y)` | `r_0(xWy)` | `r_1(xWy)` |
|---|---|---|
| `(a,a)` | `a W` | `a` |
| `(a,A)` | `a W A` | `1` |
| `(A,a)` | `W` | `1` |
| `(A,A)` | `W A` | `A` |

Hence:
- For child 1, `r_1(c_j)=V_0 (single U letter or 1) V_2` has **at most one U letter linearly**. The concatenation of `r` such chunk images has at most `r` U letters, and free/cyclic reduction only removes U pairs. Thus `U(cycred(r_1(w)))<=r`.
- For child 0, `r_0(c_j)=r_0(xWy)` has the form `a^ε W A^η` (`ε,η in {0,1}`; if `W` is empty then `ε+η<=1`, since a reduced chunk with `x,y` opposite signs cannot have `W` empty). The following Lemma D applied to these `r` factors gives `U(cycred(product))<=r`.

### Lemma D (product of restricted factors) — PROVED

Let `F_j=a^{ε_j} W_j A^{η_j}` (`ε_j,η_j in {0,1}`, `W_j` a V-word or empty, and if `W_j` empty then `ε_j+η_j<=1`) for `j=1..r`. Then `U(cycred(F_1...F_r))<=r`.

**Proof.** Mark the optional leading `a` token `L_j` (`ε_j=1`, exponent `+1`) and optional trailing `A` token `R_j` (`η_j=1`, exponent `-1`). Treat every nonempty `W_j` as an immovable separator. Deleting/cancelling V-letters can only merge adjacent a/A-runs and, by the triangle inequality, cannot increase the sum of absolute exponent sums; so it suffices to bound the cyclic reduced U count by the sum of absolute exponent sums of the separators' gaps.
If there are `m>0` nonempty `W_j` (around the cyclic word), there are `m` gaps. In a gap between two consecutive nonempty separators, the tokens are: possibly `R_j` (`-1`), then the single tokens of the empty-`W` factors lying in this gap (sum `E_i`, say `n_i` of them, `|E_i|<=n_i`), then possibly `L_k` (`+1`). Thus the gap exponent is `E_i+δ_i` with `δ_i in {-1,0,1}`, and
`Σ_i |E_i+δ_i| <= Σ_i (|E_i|+1) <= Σ_i n_i + m = r`
because `r=m+Σ n_i`. If `m=0`, all factors are single `a`/`A` letters and the reduced cyclic word has U count `|#a-#A|<=r`. ∎

This proves Lemma C. ∎

### Log-potential drop (PROVED)

Let `w` be a cyclically reduced, nonpure state with `U=2s`, `V>=1` (root split). For a child `c=cycred(s_i(w))` that is nonpure, write `(u,v)=(U(c),V(c))`. Always `u<=V` (child U letters come from parent V letters). By Lemma C, `v<=U/2`. Hence
\[
(u+1)(v+1)\le (V+1)(U/2+1),
\]
so with `Φ(w)=log2((U+1)(V+1))`,
\[
Φ(w)-Φ(c)\ \ge\ \log_2\frac{U+1}{U/2+1}
=\log_2\frac{2(U+1)}{U+2}\ \ge\ \log_2\frac32
\]
(the last function is increasing for `U>=2`, equal to `3/2` at `U=2`).

### Unary steps, terminal and pure states (PROVED)

- Even-length `P=1` states are terminal `F` (D36-1); empty states terminal `E`.
- Odd-length `P=1` states have one unary step `M=red(s_0s_1)` with `U(M)<=V`, `V(M)<=U`, so `Φ(M)<=Φ(w)`; after cyclic reduction `M` has even U parity (D36-1), so at most one unary occurs before a split.
- Pure reduced words are `x^k` (`x in {a,A,b,B}`).
  * `a^k`/`A^k` with `k` odd are terminal `G_A`/`G_B` (D36-2); with `k` even one split gives two pure children `b^{k/2}`/`B^{k/2}`.
  * `b^k`/`B^k` split into `empty` and a pure `a`/`A` power of the same length `k`; hence in at most two splits the length halves.
  Therefore a pure path has split depth `O(log k)`.

### Height bound and type-poorness (PROVED)

Start with any reduced word of length `<=R`; cyclic reduction (conjugacy) and inversion invariance let us pass to a cyclically reduced word of length `<=R` with the same cycle type. Along any descriptor path:

- as long as the state is nonpure and nonterminal, every split decreases `Φ` by at least `log2(3/2)`, while `Φ(root)<=2log2(R+1)`;
- unary steps at most one per split and do not increase `Φ`;
- if a path hits a nonterminal pure state, the remaining split depth is `O(log R)`;
- terminal `E`/`F` stops the path.

Hence every path has at most `2log2(R+1)/log2(3/2)+O(log R)=O(log R)` splits and unary steps. The descriptor tree has branching at most 2 and height `O(log R)`, hence at most `R^{O(1)}` nodes/leaves. By D36-2 each terminal leaf contributes a descriptor from `{E,F,G_A,G_B}` with parameters `e,o=O(log R)`, so there are `O(log^2 R)` descriptor values. The number of descriptor multisets of size at most `R^{O(1)}` over `O(log^2 R)` values is
\[
\le (R^{O(1)})^{O(\log^2 R)}=\exp(O(\log^3 R))=\exp(o(R)).
\]
Therefore `T_B(R)<=exp(O(log^3 R))=exp(o(R))`. In particular `T^+_B` (D36-3) is subsumed; the full Basilica ball has subexponential cycle-type vocabulary.

## 4. Consequence for corrected D-C (PROVED UNDER LITERATURE)

D35-6 records (literature): Basilica `B` has exponential word growth (Grigorchuk–Zuk Prop. 4, cited in Petschick–Rajeev arXiv:2103.05452), infinite rigid stabilizers (D16-10/C12-4), and is not virtually solvable (Grigorchuk–Zuk). The present theorem gives `T_B(R)=exp(o(R))`. By D35-7, **corrected D-C (exponential growth + infinite rigid stabilizers + not VS ⇒ type-rich) is REFUTED by Basilica B**, and consequently Route D must exclude this weak-branch exponential-growth type-poor group (or add a hypothesis separating it).

## 5. Attempt 3 / adversarial audit

- **Computational checks performed** (single-threaded inline Python only): exact section calculator verified against literature conventions on all reduced words `|w|<=11`; Lemma C (`2 V(cycred child)<=U`) checked exhaustively on all reduced words `|w|<=11` with even U and randomly up to length 70 (no violation); log-drop `Φ(parent)-Φ(child)>=log2(3/2)` checked exhaustively on cyclic reduced words and block-structured words with large imbalances (no violation, equality only in families like `aab^k -> b a^k`, `(U,V)=(2,k)` child `(k,1)`); μ-halving violation found and traced explicitly.
- **Proof audit.** The only external ingredients are D36-1/D36-2 (already PROVED in D36) and D35-6 literature facts. Lemma C's proof relies on (i) the selection encoding `s_i=φ(r_i)`, checked by induction and finite tests, (ii) multiplicativity of `r_i` on `H`, proved by boundary-cancellation parity check, (iii) the four-case chunk table, and (iv) Lemma D's separator/run count, which only uses triangle inequality and the fact that V-cancellations merge runs. No step uses unproved section bounds; in particular the asymmetric bound `|s|+V(s)<=m+1` was not needed in the final proof.
- **No overclaim.** The μ-halving statement is false; the **existence** of a logarithmic height is proved. `T_B(R)<=exp(O(log^3 R))` depends on D36-2's descriptor decomposition (previously PROVED). The refutation of corrected D-C via Basilica uses the literature inputs in D35-6 and is labelled PROVED UNDER LITERATURE.
- **Remainder.** None for D36-H or for the Basilica `T_B(R)` upper bound. Open in Route D: update the ledger/report package to remove Basilica from the D-C candidate list and restate corrected D-C excluding type-poor exponential-growth weak-branch groups; the GS3 word-growth question (D35) and `a3_094` remain separate open items.

## 6. Reproducibility

All computations were inline, single-threaded Python (`nice -n 10`), no files/scripts written outside this report, no heavy BFS/GAP. Key tested quantities: section arithmetic, Lemma C exhaustive/random, Φ drop exhaustive/block random, explicit μ counterexample trace.
