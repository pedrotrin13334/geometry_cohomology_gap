# Route C35 report: `B'` kernel-word structure, lifted `lambda_n` obstruction, and a kernel-entropy criterion for H2/H2-o

Date: 2026-12-18. Scope: C-MH1' (metric access / saturation-avoiding levels for Basilica `B`). Three analytical attempts plus light rigorous meet-in-the-middle computation; no shared docs edited.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** / **COMPUTATIONAL CERTIFICATE** / **GOAL** / **FAILED ATTEMPT**.

Files: `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC35_lambda_search.py` (meet-in-the-middle search for `B'` words in `K_n`; prints only); this report.

Notation from C22/C31: `G_n=B/St_B(n)`, `K_n=ker(G_n->G_{n-1})=St_B(n-1)/St_B(n)`, `N_n=G_n'`, `Q_n=G_n/N_n`, `pi=(alpha,beta):B->Z^2`, `p_m=2^{ceil(m/2)}`, `q_m=2^{floor(m/2)}`, `Lambda_m=p_m Z x q_m Z`. Put
`lambda_n=min{|w|_B:1!=w in K_n}` and `beta_n=min{|w|_B:w in B' cap (St_B(n-1)\St_B(n))}` (set `beta_2=4`). By C31-2, `lambda_n<=L_n:=2^{floor((n-1)/2)}`.

## 1. Results

### 1.1 Lemma C35-1 (nonzero-section-abelianization branch of `B'` kernel words) — PROVED

Let `n>=2` and `w in B' cap K_n` have root sections `(u,v)`. Then `beta(u)=beta(v)=0`, `alpha(u)+alpha(v)=0`. Put `a=alpha(u)`.
If `a!=0`, then
\[
|w|_B \ge 2p_{n-2}+2 = C_n:=2^{\lfloor(n-1)/2\rfloor+1}+2 = 2L_n+2 .
\tag{1}
\]

Proof. Since `w in St_B(n-1)`, we have `u,v in St_B(n-2)`, so `pi(u)=(a,0) in Lambda_{n-2}`; hence `a in p_{n-2}Z` and `|a|>=p_{n-2}` (for `n=2`, `p_0:=1`). The length-abelianization bound gives `|u|,|v|>=|a|`, so `|w|>=|u|+|v|>=2|a|`. If `|w|>2|a|`, use that `w in B'` has even length: `|w|>=2|a|+2>=2p_{n-2}+2`. If `|w|=2|a|`, then `|u|=|v|=|a|` and equality holds in the downward inequality `|w|>=|u|+|v|`. Equality forces the raw level-1 section words `U_0,U_1` (each letter of `w` contributes its unique nontrivial generator section to one coordinate) to have lengths summing to `|w|` with no free cancellation. Moreover, a word of length `|a|` with abelianization `(+-a,0)` attains the length-abelianization bound `|g|>=|alpha|+|beta|` only if it has no `b/B` letters and no sign cancellation in the `a/A` letters; hence `U_0=a^{+-|a|}`, `U_1=A^{+-|a|}` as reduced words. A letter `a,A` contributes a `b/B` section, while `b,B` contributes an `a/A` section; hence raw sections pure in `a/A` force `w` to use only `b,B`. But `b,B` both have base section coordinate 1 and no root swaps, so a word in `b,B` has trivial coordinate-0 section, contradicting `u` nontrivial (`a!=0`). QED.

**Consequence.** In every `B'` kernel word the only branch not controlled by (1) is
\[
a=0:\quad u,v\in B'\cap St_B(n-2),\qquad \text{one of }u,v\text{ lies in }B'\cap K_{n-1}.
\tag{2}
\]

### 1.2 Conditional all-`n` formula for `lambda_n` — PROVED UNDER HYPOTHESES

Define the one-coordinate lift hypothesis:

- **(H_lift)** For every odd `m=2k+1>=3` and every `w in B' cap K_m` having a trivial root section (`(u,1)` or `(1,u)`), one has `|w|_B >= C_m`.

**Theorem C35-2.** Assume (H_lift). Then
\[
\beta_n \ge C_n = 2^{\lfloor(n-1)/2\rfloor+1}+2 \quad(n\ge2),
\tag{3}
\]
and consequently
\[
\lambda_n = 2^{\lfloor(n-1)/2\rfloor}\quad\text{for all }n\ge2.
\tag{4}
\]

Proof (sketch). `beta_2=4=C_2`. Suppose a counterexample to (3) exists and choose a word `w in B' cap K_n`, `|w|<C_n`, of minimal length among all counterexamples over all levels. Let `(u,v)` be its sections.
- If `a!=0`, Lemma C35-1 gives `|w|>=C_n`, contradiction.
- Hence `a=0`. By (2), after swapping coordinates, `u in B' cap K_{n-1}` and `v in B' cap St_B(n-2)`.
- If `v!=1`: `v` lies in `K_m` for some `m>=n-1`. Since `|v|<|w|<C_n`, minimality of `|w|` forces `|v|>=C_{n-1}` (if `v` were a counterexample it would be shorter; for `m>=n`, `C_m>=C_n>|v|` so `|v|<C_m` indeed). Likewise `|u|>=C_{n-1}`. Thus `|w|>=|u|+|v|>=2C_{n-1}`. Now `C_n=C_{n-1}` for `n` even and `C_n=2C_{n-1}-2` for `n` odd, so in both cases `2C_{n-1}>=C_n`, contradiction.
- If `v=1`: C31-4 gives `|w|>=|u|+2`. For `n` even, `|u|>=C_{n-1}=C_n`, contradiction. For `n` odd, (H_lift) gives `|w|>=C_n`, contradiction.

Thus (3) holds. For `w in K_n\setminus B'` (so `pi(w)!=0`), C31-3 gives `|w|>=L_n`; for `w in B' cap K_n`, (3) gives `|w|>=2L_n+2>L_n`. Since C31-2 supplies a word of length `L_n`, (4) follows. QED.

**Audit of (H_lift):** naive versions are false. A one-coordinate lift of `u in B'` need not have length `2|u|-2`: the exact free-word section calculation for `w=aaaabbAAAABB` (length 12, in `B' cap K_5`; it passes the finite-quotient check) gives sections `(1,u)` with `u=bbaaBBAA` of `B`-length 8 (explicit word length 8; its depth-4 action has `G_4`-distance 8, so no shorter `B`-word exists), while `12<2*8-2=14`. Thus the required bound is genuinely about odd-level one-coordinate lifts and their `a=0` cascades, not a general linear lift formula.

### 1.3 Unconditional improvements to `beta_n` and `lambda_11` — PROVED + COMPUTATIONAL CERTIFICATES

The MITM search (`scripts/routeC35_lambda_search.py`; exhaustive over reduced words up to half-length, verified at depth `n`, single-threaded, at most 118,096 words) gives:
\[
\begin{array}{c|c|c|c}
 n & \text{searched length} & \text{shortest }B'\text{ word in }K_n & \text{example}\\ \hline
2 & - & 4 & [a,b]=abAB\\
3 & \le16 & 6 & aabAAB=[a^2,b]\\
4 & \le16 & 6 & abbABB=[a,b^2]\\
5 & \le16 & 10 & aaaabAAAAB=[a^4,b]\\
6 & \le16 & 10 & abbbbABBBB=[a,b^4]\\
7 & \le18 & 18 & a^8 b A^8 B\\
8 & \le18 & 18 & a b^8 A B^8\\
9 & \le20 & >20\ (\text{so }\ge22\text{ by parity}) & -\\
10 & \le18 & >18 & -\\
11 & \le16 & >16 & -
\end{array}
\tag{5}
\]
All `B'` words have even length, so the empty `<=20` search at `n=9` gives `beta_9>=22`, and the exact `n=8` value is `beta_8=18`.

**Lemma C35-3 (unconditional linear `beta_n` improvement; PROVED using (5)).** For all `n>=9`,
\[
\beta_n \ge 2n+4.
\tag{6}
\]
Moreover
\[
\beta_{10}\ge24,\quad \beta_{11}\ge26,\quad\text{hence}\quad \lambda_{11}\ge26
\tag{7}
\]
(improving C31's `18<=lambda_11<=32` to `26<=lambda_11<=32`).

Proof. Base `n=9`: (5) gives `beta_9>=22=2*9+4`. Inductive step: let `w in B' cap K_n` be minimal (`n>=10`) with sections as in (2) (case `a!=0` gives `>=C_n`, and `C_n>=2n+4` for `n>=9`; check `n=9,10,11,12` directly and `C_n` grows exponentially). Then `u in B' cap K_{n-1}` gives `|u|>=beta_{n-1}>=2n+2`. If `v=1`, C31-4 gives `|w|>=2n+4`. If `v!=1`, then `v in K_m` for some `m>=n-1`: if `m=n-1`, `|v|>=beta_{n-1}>=2n+2`; if `m>=n`, C31-5 gives `|v|>=2m-4>=2n-4`. In either case `|w|>=|u|+|v|>= (2n+2)+(2n-4)=4n-2>=2n+4`. This proves (6). For (7): `beta_10`: sections (2) with `n=10`; `a!=0` gives `>=34`; `a=0` gives `|u|>=beta_9>=22`, `v=1` gives `>=24`, `v!=1` gives `>=22+min(beta_9,2*10-4)=22+16=38`; so `beta_10>=24`. `beta_11`: `a!=0` gives `>=66`; `a=0` gives `|u|>=beta_10>=24`, `v=1` gives `>=26`, `v!=1` gives `>=24+min(24,18)=42`; so `beta_11>=26`. Since nonzero-`pi` words in `K_11` have length `>=32` by C31-3, `lambda_11>=26`. QED.

### 1.4 Proposition C35-4 (exact recursive structure of finite-level kernels) — PROVED

Let `K_1:=G_1` and `r_n:=log_2|K_n|=L_{n-1}+floor(n/2)+1` (with `L_{n-1}=log_2|N_{n-1}|`, `L_1=0`). From C22 S2/S3:
- `K_n` is elementary abelian, and `K_n->Q_n` has image of order 2, equal to `Lambda_{n-1}/Lambda_n`, generated by `gamma_n=(0,q_n/2)` for `n` even and `gamma_n=(p_n/2,0)` for `n` odd. In particular the `b`-coordinate of `gamma_n` is nonzero for `n` even and zero for `n` odd.
- Under the injective section map `psi_n:G_n -> G_{n-1}^2` (defined on `St_{G_n}(1)`; `K_n<=St_{G_n}(1)` for `n>=2`):
\[
\psi_n(K_n)=
\begin{cases}
K_{n-1}\times K_{n-1}, & n\ \text{even},\\[2mm]
\{(g_0,g_1)\in K_{n-1}^2:\ g_0N_{n-1}=g_1N_{n-1}\}, & n\ \text{odd}.
\end{cases}
\tag{8}
\]
Consequently `r_n=2r_{n-1}` for `n` even and `r_n=2r_{n-1}-1` for `n` odd, matching the closed formula for `r_n`.

Proof. An element `g in K_n` fixes depth `n-1`, hence fixes the root and has sections `(g_0,g_1)` with `g_0,g_1 in K_{n-1}`; conversely such a pair lifts in `St_{G_n}(1)` iff S2's equal-`b`-coordinate condition holds modulo `N_{n-1}`. By the preceding bullet, when `n` is even (`n-1` odd) every element of `K_{n-1}` has zero `b`-coordinate in `Q_{n-1}`, so all pairs are allowed; when `n` is odd (`n-1` even), two elements of `K_{n-1}` have equal `b`-coordinate iff they have the same class in `K_{n-1}/N_{n-1}=<gamma_{n-1}>~C_2`. The size identities give the ranks. QED.

### 1.5 Proposition C35-5 (kernel-ball-entropy criterion for H2/H2-o) — PROVED

For `R>=s>=0`, put `f_n(R):=|B_R(G_n)|/|G_n|` and `q_n(s):=|K_n cap B_s(G_n)|/|K_n|`. Then:
\[
|B_R(G_n)| \ge |B_{R-s}(G_{n-1})|\cdot |K_n cap B_s(G_n)|,
\tag{9}
\]
\[
|B_R(G_n)| \le |B_R(G_{n-1})|\cdot |K_n cap B_{2R}(G_n)|.
\tag{10}
\]
Hence
\[
f_n(R+s)\ge f_{n-1}(R)\,q_n(s),\qquad f_n(R)\le f_{n-1}(R)\,q_n(2R)\le q_n(2R).
\tag{11}
\]
Proof. For (9), choose for each `y in G_{n-1}` a coset representative `t_y in G_n` represented by a geodesic word of `y`; then `|t_y|_{G_n}=|y|_{G_{n-1}}` (a shorter word would project to a shorter word for `y`). For `y in B_R(G_{n-1})` and `k in K_n cap B_s(G_n)`, the elements `k t_y` have length `<=R+s` and distinct pairs give distinct elements (projection recovers `y`, then `k`). For (10), every fiber of `B_R(G_n)->G_{n-1}` is contained in a coset of `K_n`; fixing one point of a nonempty fiber, every other member differs from it by an element of `K_n` of length `<=2R`. QED.

Taking `s=R` in (9) and iterating,
\[
f_n(C2^n)\ \ge\ f_m(C2^m)\prod_{k=m+1}^{n} q_k(C2^{k-1}).
\tag{12}
\]
For Basilica, `log_2|G_n|/2^n->2/3` and `r_n/2^n->1/3`. Therefore:
- **Sufficient for H2-o:** if for some `C>0`, `-log_2 q_k(C2^{k-1})=o(2^k)`, then (12) gives `f_n(C2^n)>=2^{-o(2^n)}=e^{-o(2^n)}`. Equivalently, the kernel ball captures asymptotically the full kernel entropy: `log_2|K_k cap B_{C2^{k-1}}|=r_k-o(2^k)`.
- **Sufficient for constant-fraction H2:** if `q_k(C2^{k-1})->1` with `sum_k (1-q_k(C2^{k-1}))<infty` (or more generally `sum_k -log_2 q_k<infty`), then (12) gives `f_n(C2^n)>=theta>0`.
- **Necessary:** H2 at radius `C2^n` (`f_n(C2^n)>=theta`) implies by (10) `q_n(2C2^n)>=theta`; H2-o (`f_n(C2^n)>=e^{-o(2^n)}`) implies `-log_2 q_n(2C2^n)=o(2^n)`. Thus, **up to the constant factor 4 between radii `C2^{n-1}` and `2C2^n`, H2-o for Basilica is equivalent to kernel-ball entropy saturation `log_2|K_n cap B_{C'2^{n-1}}|=r_n-o(2^n)`.**

So H2/H2-o is reduced exactly to the word-metric ball entropy inside the elementary abelian kernel `K_n`, whose recursive pair structure is (8). The same lift distortion appearing in (H_lift) enters `q_n`: `K_n` pairs `(g_0,g_1)` need words of length governed by `psi_n^{-1}`.

### 1.6 Small-level exact kernel diagnostics — COMPUTATIONAL

Exact BFS on `G_3` (order 64, tiny) and `G_4` (order 4096, tiny; consistent with C22's `|G_4|=4096`) gives:
- `K_3`: distance histogram `{0:1,2:1,4:1,6:3,8:2}`, diameter `8=2^3`.
- `K_4`: distance histogram `{0:1,2:1,4:2,6:3,8:6,10:11,12:12,14:15,16:13}`, diameter `16=2^4`.
Thus `diam(K_n)<=2^n` holds at `n=3,4`; at `n=4` the ball of radius `C2^{n-1}=8` contains `13/64` of `K_4`. This is only tiny-level evidence, not an asymptotic claim.

## 2. Three attempts and outcomes

1. **All-`n` `lambda_n` / structural recursion on `B'` kernel words.** PROVED Lemma C35-1 (nonzero section-abelianization branch has length `>=2L_n+2`) and conditional Theorem C35-2: a single odd-level one-coordinate lift lower bound (H_lift) implies `beta_n>=C_n=2L_n+2` and hence `lambda_n=2^{floor((n-1)/2)}` for all `n`. FAILED to prove (H_lift) all-`n`; a naive `|w|>=2|u|-2` lift inequality is FALSE (explicit exact-section counterexample in §1.2). COMPUTATIONAL CERTIFICATE exact `beta_n` for `n<=8` (`4,6,6,10,10,18,18`) and `beta_9>=22`; PROVED the resulting all-`n` improvement `beta_n>=2n+4 (n>=9)` and `lambda_11>=26`.
2. **H2/H2-o via exact finite-level kernels.** PROVED the exact kernel-ball-entropy criterion C35-5 and the exact recursion C35-4 for `K_n` (pair structure, ranks, order-2 image in `Q_n`). Reduced H2-o for Basilica, up to a constant factor 4 in radius, to kernel-ball entropy saturation; constant H2 to summable kernel-ball deficits. Did not prove or refute the kernel-ball lower bound; that is now the sharp remaining metric input.
3. **Light computation.** Implemented and ran single-threaded MITM search for `B'` kernel words up to half-length 10 (max 118,096 reduced words; no BFS over `G_n`, no GAP), certifying the table in (5); plus tiny exact `G_3,G_4` BFS for kernel diameters. All outputs fit in memory (`<=30 MB` in the largest run) and ran with `nice -n 10`; largest run (`n=9`, `L<=20`) took 33 s.

## 3. Adversarial audit

1. **Difference between `lambda_n` and `beta_n`.** The MITM table searches only `B'` words (`pi=0`); pure power words like `a^{16}` have nonzero `pi` and are not in the table. Conclusions about `lambda_n` combine the table with C31-2/C31-3 and Lemma C35-1; no claim that the table alone determines `lambda_n`.
2. **Search rigor/scope.** The MITM enumerates all reduced words up to half-length, hashes exact depth-`(n-1)` permutations plus abelianization, checks partner inverse action/opposite abelianization, and recomputes the full depth-`n` action of every candidate pair from scratch. Every reduced word of length `<=L` in `K_n cap B'` has a prefix/suffix split with both halves of length `<=ceil(L/2)`, so absence certifies no element of length `<=L`. The search is finite-quotient (`G_{n-1}->G_n`), not Gaussian/random. Only lengths up to 20 were searched; no all-`n` claim.
3. **Parity in the `n=9` upgrade.** `B'` words have even length (`length ≡ alpha+beta mod 2`), so "no word `<=20`" sharpens to `beta_9>=22`, which is used in Lemma C35-3.
4. **Lemma C35-1 equality step.** Equality `|w|=2|a|` forces no free cancellation in raw sections; and equality in `|u|>=|alpha(u)|+|beta(u)|=|a|` forces any length-`|a|` word for `u` to contain no `b/B` letters and no `a/A` sign cancellation, so the reduced raw sections are pure `a/A` monomials (not merely by free-group uniqueness). Since `b,B` are the only source of `a/A` section letters and each has base section coordinate 1, a word in `b,B` has empty coordinate-0 raw section; contradiction with `u` nontrivial. The parity of `|w|` (even) upgrades strict `>2|a|` to `>=2|a|+2`; no gap.
5. **Minimal-counterexample step in C35-2.** It only uses minimality in word length over all levels; when `v in K_m` with `m>n`, `C_m>=C_n>|w|>|v|`, so `v` would itself be a shorter counterexample. The comparison `2C_{n-1}>=C_n` holds for both parities (`2C_{n-1}=C_n+2` for odd `n`).
6. **No overclaim on (H_lift).** It is proved only at `n<=8` via exact `beta_n=C_n` (and trivially at `n=11` lower? not to `C_11`), and is the exact open remainder. The naive linear lift inequality was refuted, so C35-2 is genuinely conditional.
7. **H2 criterion factor-of-4 radius.** The lower and upper bounds use kernel radius `C2^{n-1}` versus `2C2^n`; the equivalence is only up to constant radius rescaling, and H2-o (subexponential fraction loss) is not constant-fraction H2. No claim that any kernel-ball estimate for Basilica has been proved; only the reductions.
8. **Kernel recursion (8).** Uses C22 S2/S3 plus injectivity of `psi_n` on `St_{G_n}(1)`; the order-2 image `Lambda_{n-1}/Lambda_n` is computed from `p_m,q_m` and its `b`-coordinate parity checked for both parities. No circular use of word metrics.
9. **Small-level kernel data.** `G_3/G_4` BFS is exact but tiny; `diam(K_3)=2^3`, `diam(K_4)=2^4` does not prove `diam(K_n)<=2^n` and is labelled diagnostic only.
10. **No shared docs edited.** Only this report and `scripts/routeC35_lambda_search.py` written.

## 4. Exact open remainder

- **Main obstruction (C-MH1' λ part):** prove (H_lift): every odd-level `w in B' cap K_{2k+1}` with a trivial root section has length `>=C_{2k+1}=2^{k+1}+2`. Equivalently (by C35-2) prove `beta_n>=2^{floor((n-1)/2)+1}+2` all `n`. Currently: exact `beta_n` for `n<=8`; `beta_9>=22`, `beta_10>=24`, `beta_11>=26`; all-`n` `beta_n>=2n+4 (n>=9)`; `26<=lambda_11<=32`; exact `lambda_n` known `n<=10`.
- **H2/H2-o:** prove (or refute) the kernel-ball entropy saturation `log_2|K_n cap B_{C2^{n-1}}|=r_n-o(2^n)` for some `C` (equivalently `q_n(C2^{n-1})>=2^{-o(2^n)}`), using the recursive pair structure (8) and the word-metric distortion of `psi_n^{-1}`; for constant H2 need summable deficits `q_k->1`. This same lift distortion is the metric input missing in both attempts.
- **Beyond λ_n:** C-MH2a/C-MH2b ball access and centralizer-coset criteria remain as in C25/C34; C35-5 gives a general kernel-entropy reformulation of H2/H2-o but does not supply the Basilica bound or obstruction.
