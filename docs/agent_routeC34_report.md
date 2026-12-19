# Route C34 report: nonabelian centers, mixed branch-tower witnesses, and abelian-center reduction for C-MH2a

Date: 2026-12-18. Scope: single-gate C-MH2a after C26; conservative budget. Read only `docs/agent_routeC21_report.md`, `docs/agent_routeC22_report.md`, `docs/agent_routeC26_report.md`, and the C-MH2a row of `docs/proof_ledger.md`. No shared docs edited; no new script/output needed. All computations are exact consequences of cited C22/C25/C26 facts (only exact external input: C22 level-5 BFS).

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** / **COMPUTATIONAL COROLLARY** / **GOAL**.

## 1. Summary

1. **Route 1 (bounded centers): REFUTED by an explicit recursive family.** There is proper nonabelian `A_n^mix <= N_n` with `log2|Z(A_n^mix)|=(3/8)2^n-4`, constant `[A_n^mix:Z(A_n^mix)]=64`, and `log2|C_{N_n}(A_n^mix)|=(5/12+o(1))2^n`; hence `|C_{N_n}(A_n^mix)|/[N_n:A_n^mix]=2^{(1/8+o(1))R}`. Thus no bounded/subexponential all-`n` center theorem for proper nonabelian `A<=N_n` exists.
2. **Route 2 (branch towers): finite-level nonabelian witness; all-n ball mass GOAL.** At `n=5` (`R=32`), `A_5^mix` has order `2^14`, index `16`, and `C_{N_5}(A_5^mix)=psi_5^{-1}(Z(N_4) x A_4)` of order `2^8`; it lies inside `A_5<=L_32(G_5)` by C22's exact BFS, so C19-1 gives `d_{N_5}>=2^8/2^4=16=2^{R/8}`. Such nonabelian subgroups do occur in branch towers; asymptotic ball access reduces to the same unresolved metric problem, with no all-`n` proof or obstruction.
3. **Route 3 (center reduction/alternatives): PROVED reduction for subexponential `[A:Z(A)]`; no new H2/H2-o.** For every `A<=N_n`, `Z=Z(A)`, `|L cap C_N(A)|/[N:A] <= [A:Z]*|L cap C_N(Z)|/[N:Z]`. Hence if `[A:Z(A)]<=2^{o(R)}`, any exponential nonabelian defect is dominated by an abelian defect with the same exponent. `A_n^mix` has `[A:Z]=64`, so nonabelian `A` adds no new mechanism here. Exponential-`[A:Z]` and H2/H2-o remain **GOAL**.

No attempt closes C-MH2a unconditionally.

## 2. Route 1: exact mixed branch-tower family and centralizer

By C22 (8) and S3, `N_{m-1} x N_{m-1} <= psi_m(N_m)` (`m>=2`), so for any `X,Y<=N_{m-1}` the preimage `psi_m^{-1}(X x Y)` is a subgroup of `N_m` isomorphic to `X x Y`. Let `A_m` be the abelian product lift of `A_4` (`|A_4|=2^6`, C21/C25), and set
\[
A_4^{\rm mix}:=N_4,\qquad A_n^{\rm mix}:=\psi_n^{-1}(A_{n-1}^{\rm mix}\times A_{n-1})\quad(n\ge5).
\tag{1}
\]

**Proposition C34-1 (mixed nonabelian family) — PROVED from C22 S3 and C22/C25 base data.** For all `n>=4`,
\[
\log_2|A_n^{\rm mix}|=\tfrac38 2^n+2,\quad \log_2|Z(A_n^{\rm mix})|=\tfrac38 2^n-4,\quad [A_n^{\rm mix}:Z(A_n^{\rm mix})]=2^6=64.
\tag{2}
\]
For `n>=5`, `A_n^mix` is nonabelian and proper in `N_n`, with `log_2[N_n:A_n^mix]=(7/24+o(1))2^n`.

Proof. `N_4` is nonabelian with `|N_4|=2^8`, `|Z(N_4)|=4`, and `A_4` is abelian of order `2^6` (C22/C25). By C22 S3, (1) is a direct product at every lift step: `A_n^mix` has `2^{n-4}` leaves, one `N_4` and `2^{n-4}-1` copies of `A_4`. Thus `log_2|A_n^mix|=8+6(2^{n-4}-1)=6*2^{n-4}+2`, and `Z(X x Y)=Z(X) x Z(Y)` gives `log_2|Z(A_n^mix)|=2+6(2^{n-4}-1)=6*2^{n-4}-4`, proving (2). The `N_4` factor makes it nonabelian. Also `[N_5:A_5^mix]=2^{18}/2^{14}=16`, and C22 (`L_n/2^n->2/3`) gives `log_2[N_n:A_n^mix]=L_n-((3/8)2^n+2)=(7/24+o(1))2^n`. QED.

**Proposition C34-2 (full centralizer) — PROVED using C22 S1-S3 and the C25/C26 two-coset facts.** Let `f_n:=log_2|C_{N_n}(A_n^mix)|` and let `E_n` be C25's centralizer exponent (`E_4=6`, `E_n=2E_{n-1}+1_{n odd}`, `E_n/2^n->5/12`). Then
\[
f_5=8,\qquad f_n=f_{n-1}+E_{n-1}+\mathbf 1_{\{n\ {\rm odd}\}}\quad(n\ge6),
\tag{3}
\]
\[
f_n/2^n\to 5/12,\qquad \log_2\frac{|C_{N_n}(A_n^mix)|}{[N_n:A_n^mix]}=\Bigl(\frac{5}{12}-\frac{7}{24}+o(1)\Bigr)2^n=\Bigl(\frac18+o(1)\Bigr)2^n.
\tag{4}
\]
Sketch. Put `F_n:=C_{N_n}(A_n^mix)`, `Z_m:=C_{G_m}(A_m)` (C25/C26: two equal cosets, classes `0` and `gamma_m`, sizes `2^{E_m}`), and `\widetilde F_m:=C_{G_m}(A_m^mix)`. A root-swapping element cannot centralize `A_m^mix`: conjugation swaps the coordinate projections of `A_m^mix` in `G_{m-1}^2`, whose orders `|A_{m-1}^mix|` and `|A_{m-1}|` differ by factor 4 (2). A root-fixing centralizing element has sections `(u,v)` with `u in \widetilde F_{m-1}`, `v in Z_{m-1}` and equal `b`-class (C22 S2). Base: `\widetilde F_4=Z(N_4)` lies in class `0` only while `Z_4` has classes `0` and `gamma_4=(2,0)`, so `|\widetilde F_5|=4*128=2^9` with two classes `0,gamma_5`, and `|F_5|=4*64=2^8`. For `m>=6`, induction with the C26 class formula `(alpha_m,beta_m)=(2 beta_{m-1}(u),alpha_{m-1}(u)+alpha_{m-1}(v))` shows `\widetilde F_m` again has two equal cosets `0,gamma_m` over `F_m`. Parity of `gamma_{m-1}` (C26: `a`-class for even `m-1`, `b`-class for odd `m-1`) gives: `m` even: `F_m=F_{m-1}|C_{N_{m-1}}(A_{m-1})|`; `m` odd: `F_m=2F_{m-1}|C_{N_{m-1}}(A_{m-1})|`, i.e. (3). Since `E_{n-1}/2^{n-1}->5/12`, the contraction `f_n/2^n=(1/2)(f_{n-1}/2^{n-1})+(1/2)(E_{n-1}/2^{n-1})+O(2^{-n})` yields (4). QED. Note `1/8<3/8`, consistent with C21's inequality `|C_N(A)|/[N:A]<=|Z(A)|`.

## 3. Route 2: finite-level witness and all-`n` assessment

**Corollary C34-3 (level-5 nonabelian witness) — COMPUTATIONAL COROLLARY of C22's exact `G_5` BFS plus C34-1/2.** At `n=5`, `R=32`,
\[
|A_5^{\rm mix}|=2^{14},\quad [N_5:A_5^mix]=2^4,\quad |C_{N_5}(A_5^mix)|=2^8.
\tag{5}
\]
Here `C_{N_5}(A_5^mix)=psi_5^{-1}(Z(N_4) x A_4)` and `Z(N_4)<=A_4` (`C_{N_4}(A_4)=A_4`, C21), so `C_{N_5}(A_5^mix)<=psi_5^{-1}(A_4 x A_4)=A_5`. C22's exhaustive level-5 BFS proves every element of `A_5` has length `<=32`, hence
\[
L_{32}(G_5)\cap C_{N_5}(A_5^mix)=C_{N_5}(A_5^mix),\qquad d_{N_5}\ge 2^8/2^4=16=2^{R/8}.
\tag{6}
\]
So proper nonabelian subgroups give a valid finite-level C-MH2a mechanism with the same `1/8` exponent as C25's abelian centralizer coset.

**All-`n` assessment — GOAL.** `A_n^mix` is an iterated preimage of a direct product of `N_4` and `A_4` leaves, hence lies in the branch tower; such nonabelian subgroups cannot be excluded structurally. Its centralizer `F_n` has rate `5/12`, matching C25's `C_{N_n}(A_n)`, but the exact ball fraction `|L_R cap F_n|/|F_n|` is not controlled by C22 S1-S3. C22-5 gives only the same mean-`0.72R` lower-bound regime as for `A_n`, and no matching exponential obstruction is available. Route 2 thus neither closes C-MH2a nor rules out the mechanism; it reduces it to the same unresolved word-access question.

## 4. Route 3: center reduction and alternatives

**Proposition C34-4 (abelian-center domination) — PROVED.** Let `A<=N_n`, `Z=Z(A)`, `C=C_N(A)`, and `L=L_R`. Then `A cap C=Z`, `AC<=C_N(Z)<=N`, and `[N:Z]=[N:A][A:Z]`. Since `C<=C_N(Z)` and `L cap C<=L cap C_N(Z)`,
\[
\frac{|L\cap C|}{[N:A]}=[A:Z]\frac{|L\cap C|}{[N:Z]}\le [A:Z]\frac{|L\cap C_N(Z)|}{[N:Z]}.
\tag{7}
\]
Hence if `[A:Z(A)]<=2^{o(R)}`, any exponential C19-1 defect from `A` implies an abelian-subgroup defect of the same rate. By C34-1, `A_n^mix` has `[A:Z]=64`, so its mechanism is dominated by the abelian center `Z(A_n^mix)=Z(N_4) x A_4^{2^{n-4}-1}`, the same product-lift regime as the abelian centralizer route. Thus bounded-index-on-center nonabelian `A` adds no new mechanism beyond abelian subgroups.

The exponential-`[A:Z(A)]` case remains **GOAL**: (7) loses an exponential factor there, and no argument from S1-S3 or C25/C26 bounds the ball mass of `C_N(A)` or `C_N(Z(A))`. **H2/H2-o and second moment — GOAL / no result.** The exact structural data give no new collision/second-moment or approximate-kernel bound; C11-1/C12-2 and separating `St_G(M) cap B_{2R}={1}` remain open. `A=N_n` remains dead by C22 (`|Z(N_n)|=4`).

## 5. Status summary and adversarial audit

- **PROVED:** C34-1 mixed family with exponential center `2^{(3/8+o)R}`, `[A:Z]=64`, proper nonabelian for `n>=5`; C34-2 recurrence (3), centralizer rate `5/12`, ratio rate `1/8`; C34-4 inequality (7).
- **COMPUTATIONAL COROLLARY:** C34-3 level-5 witness `d_{N_5}>=16=2^{R/8}` via C22's exact `G_5` BFS certificate.
- **GOAL:** all-`n` ball access for `F_n` and the abelian center subgroup; exponential-`[A:Z]` nonabelian case; any nonabelian ratio beating `1/8`; H2/H2-o; closure of C-MH2a.
- **Audit caveats.** (1) C34-1 uses only C22 S3 iterated and C22/C25 base facts `|N_4|=2^8`, `|Z(N_4)|=4`, `A_4` abelian order `2^6`. (2) C34-2 relies on C25's two-coset description and `E_n` recurrence as recalled in C26 and the C-MH2a row; root-swap exclusion uses `|A_{m-1}^mix|/|A_{m-1}|=4`, and parity matches C26's `gamma_m` coordinates. If a recalled C25 fact were misstated, (3)-(4) would be conditional, but no new hypothesis is introduced here. (3) (6) is finite-level only, not an all-`n` ball estimate; no claim is made on asymptotic ball fraction of `F_n`. (4) No claim is made that no nonabelian `A` beats `1/8`; only that the exhibited tower matches the abelian `1/8` global rate and bounded-`[A:Z]` nonabelian defects reduce to abelian centers. (5) No shared docs edited; no new files except this report; run time negligible.
