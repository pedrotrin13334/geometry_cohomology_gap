# Route C26 report: centralizer two-coset recursion, explicit gamma representatives, no closure

Date: 2026-12-17. Scope: single-gate C-MH2a after C25; conservative budget. Read only `docs/agent_routeC25_report.md`, `docs/agent_routeC23_report.md`, and the C-MH1'/C-MH2a rows of `docs/proof_ledger.md`. No shared docs edited. One light exact `G_4` computation was run (single-threaded, no `G_6+` BFS); no script file was written.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** / **GOAL** / **FAILED ATTEMPT**.

## 1. Summary

1. **Attempt 1 (coupled average-distance recursion for `C_n`): PARTIAL PROVED REDUCTION, NOT CLOSED.** Extending the C25 centralizer recursion from `C^N_n=C_n intersect N_n` to all of `C_n` gives an exact two-coset section recursion. A light exact `G_4` run gives `mu_4^0=11.53125` and `mu_4^1=11.625` for the extra `a^2 A_4` coset. The zero-excess baseline is `mu_n^0/2^n >= (mu_4^0+mu_4^1)/32 = 0.7236328125`; all lift excess is nonnegative. No all-`n` bound on the excess vectors and no positive-density obstruction were proved.
2. **Attempt 2 (explicit cosets `C^N_n/A_n` and alternating `gamma_m`): NEW PROVED STRUCTURE, BALL ACCESS STILL GOAL.** Every `gamma_m` class has an explicit power representative of exact minimal word length `k_m=2^{floor(m/2)-1}` (alternating `a` for even `m`, `b` for odd `m`). At odd `m=2r+1`, an explicit flip `tau_m in C^N_m \ A_m` has word length in `[2^r,2^r+2]`. The quotient has `|C^N_n/A_n|=2^{F_n}` with `F_n=sum_{m odd, 5<=m<=n}2^{n-m}`, `F_n/2^n -> 1/24`, and independent bit coordinates. Local costs are `O(2^{m/2})`, but ancestor embedding/localization is uncontrolled; no loss `<1/8` ball estimate or positive-density obstruction was proved.
3. **Attempt 3 (sharpen C-MH1' `lambda_n`): FAILED TO CLOSE.** C25 monotonicity gives no growth rate; C22 S1-S3 are structural, not word metric. The explicit `rho_m` powers are nontrivial in the abelian quotient, hence do not test finite-level kernel separation `lambda_n`. All-`n` pattern remains **GOAL**.

No attempt closes C-MH2a unconditionally.

## 2. Attempt 1: two-coset average-distance recursion for `C_n`

Let `C_n=C_{G_n}(A_n)`, `C^N_n=C_n intersect N_n`, and `U_n^eps={g in C_n : [g]=eps gamma_n in Q_n}` (`eps in {0,1}`). By C25, `U_n^0=C^N_n`, `|U_n^0|=|U_n^1|=2^{E_n}`, and `C_n=U_n^0 union U_n^1`.

**Section-class formula and general `C_n` recursion — PROVED (from C22 S2/S3 and the C22 class formula used in C23/C25).** For root-fixing `g` with sections `(u,v)` and equal `b`-class in `Q_{n-1}`,
\[
 \alpha_n(g)=2\beta_{n-1}(u),\qquad \beta_n(g)=\alpha_{n-1}(u)+\alpha_{n-1}(v).
\tag{1}
\]
With `p_n=2^{ceil(n/2)}`, `q_n=2^{floor(n/2)}`, and `gamma_n=(p_n/2,0)` for even `n`, `(0,q_n/2)` for odd `n`, Eq. (1) gives:
- `n` even: `U_n^eps` has sections `(U_{n-1}^eps)^2`;
- `n` odd: `U_n^0` has sections `(U_{n-1}^0)^2 union (U_{n-1}^1)^2`, while `U_n^1` has sections `(U_{n-1}^0 x U_{n-1}^1) union (U_{n-1}^1 x U_{n-1}^0)`.

Each displayed pair occurs once and the two odd branches are equiprobable under uniform elements. This reduces to C25's `C^N_n` recursion when `eps=0` and explains every factor of two in C25's `|C^N_n|=2^{E_n}` recurrence.

Let `mu_n^eps` be mean `G_n`-distance on uniform `U_n^eps`, and let `e_n^{ab}` be mean lift excess (lifted distance minus `d_{n-1}(u)+d_{n-1}(v)`) for the corresponding section classes. Then
\[
\begin{aligned}
 n\ \hbox{even}:&\quad \mu_n^0=2\mu_{n-1}^0+e_n^{00},\qquad \mu_n^1=2\mu_{n-1}^1+e_n^{11};\\
 n\ \hbox{odd}:&\quad \mu_n^0=\mu_{n-1}^0+\mu_{n-1}^1+e_n^{\rm same},\qquad \mu_n^1=\mu_{n-1}^0+\mu_{n-1}^1+e_n^{\rm mix}.
\end{aligned}
\tag{2}
\]
Here `e_n^{\rm same}` averages over `00,11` and `e_n^{\rm mix}` over `01,10`; all `e`'s are nonnegative by C22-5.

**Exact base coset mean — COMPUTATIONAL (light `G_4` BFS).** Reproducing `|G_4|=4096`, `|N_4|=256`, `|A_4|=64`, `|C_{G_4}(A_4)|=128`, and the C22/C25 `A_4` histogram gives
\[
 \mu_4^0=11.53125,\qquad U_4^1=a^2A_4,\qquad
 \hbox{hist}(U_4^1)=\{2{:}1,4{:}2,6{:}3,8{:}5,10{:}11,12{:}16,14{:}21,16{:}5\},
\tag{3}
\]
hence `mu_4^1=11.625`; also `a^2A_4=C_{G_4}(A_4)\A_4` and its `Q_4` class is `(2,0)`. Thus the extra centralizer coset is not cheaper at the base: its mean is larger by `0.09375`.

Zero excesses in (2) make the two cosets equal at level 5 and yield
\[
 \mu_5^0=\mu_4^0+\mu_4^1=23.15625,\qquad \mu_n^0/2^n\ge 23.15625/32=0.7236328125.
\tag{4}
\]
This is a rigorous lower bound only. A mean-distance proof would need all-`n` upper control of both excess families in (2) keeping `mu_n^0/2^n<1`, giving via Markov a constant ball fraction (far stronger than C25's exponential threshold).

**Centralizing does not remove the obstruction.** C23's exact one-coordinate pair `(w_5,1)` has `w_5 in A_5=U_5^0` and `1 in U_5^0`, so it lies in the `00` branch of `C^N_6=U_6^0` and forces `e_6^{00}>=16`. Thus `C^N_n` has no uniformly bounded lift excess. Only an average/tail improvement with two coset types is open; no all-`n` estimate was proved. **GOAL.**

## 3. Attempt 2: explicit `gamma_m` representatives and quotient bits

**Theorem C26-1 (explicit minimal `gamma_m` powers) — PROVED.** Put `k_m:=2^{floor(m/2)-1}` for `m>=4`, and
\[
 \rho_m:=\begin{cases}a_m^{k_m},&m\ \hbox{even},\\ b_m^{k_m},&m\ \hbox{odd}.\end{cases}
\tag{5}
\]
Then `rho_m in C_m`, `[rho_m]=gamma_m in Q_m`, and `d_{G_m}(rho_m)=k_m`.

Proof sketch. Use `a_m^2=(b_{m-1},b_{m-1})`, `b_m=(1,a_{m-1})`, and C25's base `rho_4=a_4^2 in C_4\A_4`. For even `m=2r`, `k_m=2^{r-1}`, `k_m/2=k_{m-1}`, so `a_m^{k_m}` has sections `(rho_{m-1},rho_{m-1})`; equal `b`-classes give `rho_m in C_m`. For odd `m=2r+1`, `k_m=k_{m-1}` and `b_m^{k_m}=(1,rho_{m-1})`; even-level `rho_{m-1}` has `b`-class `0`, equal to the identity section, so C25 applies. Eq. (1) gives class `gamma_m`. Any word in class `gamma_m` has net exponent of the relevant generator congruent to half the modulus, requiring at least `k_m` letters; the displayed power attains it. QED.

**Corollary C26-2 (explicit root flips at odd levels) — PROVED.** For odd `m=2r+1>=5`, let `k=k_{m-1}=2^{r-1}` (so `rho_{m-1}=a_{m-1}^k`) and
\[
 \tau_m:=a_m^{-1}b_m^k a_m b_m^k.
\tag{6}
\]
Then `tau_m in C^N_m=U_m^0`, `tau_m notin A_m`, its sections are `(rho_{m-1},rho_{m-1})`, and
\[
 2^r=2k\le d_{G_m}(\tau_m)\le 2k+2=2^r+2.
\tag{7}
\]
Indeed `a_m^{-1}b_m^k a_m` has sections `(a_{m-1}^k,1)`, and multiplying by `b_m^k=(1,a_{m-1}^k)` gives `(a^k,a^k)`. Both sections are in class `gamma_{m-1}` with `b`-class `0`; (1) gives `Q_m`-class `0`, hence `tau_m in N_m` and `C^N_m`. Lower bound is C22-5; upper is word length. Word-length parity is even, but attainment of `2^r` itself is not claimed.

**Quotient/coset coordinates — PROVED.** Since `A_n` is abelian and `C^N_n=C_{N_n}(A_n)` centralizes it, `A_n` lies in `Z(C^N_n)` and `C^N_n/A_n` is a group. Recursively its order is `2^{F_n}` with
\[
 F_4=0,\qquad F_n=2F_{n-1}+\mathbf 1_{\{n\ \mathrm{odd}\}},\qquad
 F_n=\sum_{\substack{5\le m\le n\\ m\ \mathrm{odd}}}2^{n-m},\qquad
 F_n/2^n\to\sum_{j\ge2}2^{-(2j+1)}=1/24.
\tag{8}
\]
Equivalently, uniform elements of `C^N_n/A_n` are specified by independent fair bits at every node of odd depth `m>=5`: even levels copy child coordinates independently; odd levels add a root bit selecting the `(rho,rho)` reference coset and leave two independent lower bit-vectors. This recovers C25's index rate `1/24` with explicit coordinates.

**Word-length assessment — GOAL.** Local flips satisfy `d(tau_m)=2^{(m-1)/2}+O(1)`. Half the bits times `2^{n-m}` copies would give the formal local-cost sum
\[
 \sum_{j\ge2}\frac{2^{n-(2j+1)}}{2^n}\cdot\frac{2^j+2}{2}=1/6+o(1).
\tag{9}
\]
This is **HEURISTIC ONLY**: it counts `|tau_m|` at a node and ignores possibly superlinear embedding/localization through ancestors in `G_n`. C23's one-coordinate excess shows localization can exceed the section sum. No bound keeping total length below `R` (or loss below `1/8`) was proved; no positive-density obstruction found. Ball access remains **GOAL**.

## 4. Attempt 3: `lambda_n` and C-MH1'

C25's only all-`n` word-metric lemma is monotonicity `lambda_n^B>=lambda_{n-1}^B`, which supplies no growth factor. C22 S1-S3 describe abelian/section structure, not relation/kernel-length lower bounds. The powers `rho_m` in (5) have length `2^{floor(m/2)-1}` but are nontrivial in `Q_m`, so they are not finite-level kernel elements and cannot certify separating `lambda_n`. No induction upgrading finite checks to C5-5's all-`n` pattern `2^{floor((n-1)/2)}` was found. **GOAL / FAILED ATTEMPT.**

## 5. Status and adversarial audit

- **PROVED:** two-coset recursion and class formula (1)-(2); explicit `rho_m` with exact distance `k_m` (C26-1); explicit `tau_m in C^N_m\A_m` with `2^r<=d(tau_m)<=2^r+2` (C26-2); quotient order and bit parametrization (8); lower bound `mu_n^0/2^n>=0.7236328125`.
- **COMPUTATIONAL:** `G_4` base coset data (3), including `mu_4^1=11.625`, `a^2A_4=C_{G_4}(A_4)\A_4`; the run used only depth-4 permutations (`|G_4|=4096`) and reproduced C25's `A_4` histogram and `|C_{G_4}(A_4)|=128`.
- **PROVED UNDER HYPOTHESES / GOAL:** if the two excess vectors in (2) admit all-`n` average or lower-tail control keeping `mu_n^0<R` (or directly keeping C25's loss `<1/8`), centralizer-coset access and C20-2 follow; no such bound is proved. Estimate (9) is heuristic only.
- **FAILED / NO RESULT:** uniform bounded excess in `C^N_n` (`e_6^{00}>=16` via `w_5`); positive-density obstruction; localization bound for `tau_m`; all-`n` `lambda_n`; C-MH2a closure.
- **Audit caveats:** (i) Eq. (1) uses `beta(u)=beta(v)` as recalled from C22 and matches all C25 parity factors; (ii) `rho_m` alternates `a`/`b` because generators swap under sections; (iii) centrality of `A_n` in `C^N_n` is needed for the quotient; (iv) the sum (9) omits ancestor embedding and is not a word-length bound; (v) no claim is made that `mu_n^0/2^n<1` is true/false or that centralizer-coset ball access fails.
