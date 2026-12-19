# Route C31 report: finite-quotient monotonicity, exact kernel words, and unconditional depth-10 separation of Basilica `B_8`

Date: 2026-12-18. Scope: C-MH1' sharp sub-target (Basilica `B_8` separation). Light single-threaded computation only; no shared docs edited.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** / **COMPUTATIONAL CERTIFICATE** / **GOAL**.

Files: `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC31_lambda_check.py` (meet-in-the-middle depth-8/9 tree-action check; prints only); this report.

Inputs: C22 (all-`n` S1-S3, C22-1/C22-2/C22-5), C21 (indexing), C18 (depth-10 count `7545`). Notation: `G_n=B/St_B(n)`, `K_n=ker(G_n->G_{n-1})=St_B(n-1)/St_B(n)`, `N_n=G_n'`, `Q_n=G_n/N_n`, `pi=(alpha,beta):B->Z^2`, `Lambda_n=pi(St_B(n))=p_n Z x q_n Z` with `p_n=2^{ceil(n/2)}`, `q_n=2^{floor(n/2)}`, `lambda_n=min{|w|_{G_n}:1!=w in K_n}`. Because words lift letterwise,
`lambda_n=min{|w|_B: w in St_B(n-1)\setminus St_B(n)}`. Put `beta_n=min{|w|_B: w in B'\cap(St_B(n-1)\setminus St_B(n))}`.

## 1. Results

### 1.1 Lemma C31-1 (monotonicity of finite-quotient `lambda_n`) — PROVED
For `n>=2`, `lambda_n>=lambda_{n-1}` (`lambda_1=1`).
Proof: if `g in St_B(1)` has sections `(g_0,g_1)` in `B`, each of `a,b,A,B` has one nontrivial first-level section of length 1, so `|g|_B>=|g_0|_B+|g_1|_B`. Let `w in St_B(n-1)\setminus St_B(n)`. Its sections lie in `St_B(n-2)` and one, say `u`, lies outside `St_B(n-1)`, so `u in St_B(n-2)\setminus St_B(n-1)` and `|w|_B>=|u|_B>=lambda_{n-1}` by (1). Minimize. QED.

### 1.2 Lemma C31-2 (explicit kernel words, all `n`) — PROVED
For all `k>=1`,
`w_{2k}=b^{2^{k-1}} in K_{2k}\setminus{1}` (length `2^{k-1}`), `w_{2k+1}=a^{2^k} in K_{2k+1}\setminus{1}` (length `2^k`).
Proof: C22-2 gives exact orders `p_m,q_m` of `a,b` in `Q_m=G_m/N_m` (hence upper bounds in `G_m`, and nonidentity in `Q_m` implies nonidentity in `G_m`). For `n=2k`: `q_{2k-1}=2^{k-1}` kills `b^{2^{k-1}}` in `G_{2k-1}`, while in `Q_{2k}` its class has order 2. For `n=2k+1`: `p_{2k}=2^k` kills `a^{2^k}` in `G_{2k}`, while in `Q_{2k+1}` its class has order 2. QED.
Consequently `lambda_n<=2^{floor((n-1)/2)}` for all `n>=2`.

### 1.3 Lemma C31-3 (abelianization lower bound) — PROVED
For `w in St_B(n-1)\setminus St_B(n)`: (i) if `n=2k` and `pi(w) notin Lambda_{2k}`, then `|w|_B>=2^{k-1}`; (ii) if `n=2k+1` and `pi(w) notin Lambda_{2k+1}`, then `|w|_B>=2^k`; (iii) if `n=2k+1` and `0!=pi(w) in Lambda_{2k+1}`, then `|w|_B>=2^k`.
Proof: `|w|_B>=|alpha|+|beta|`. For `n=2k`, `Lambda_{2k-1}=2^kZ x 2^{k-1}Z`, `Lambda_{2k}=2^kZ x 2^kZ`, forcing `beta==2^{k-1} (mod 2^k)` and `|beta|>=2^{k-1}`. For `n=2k+1`, `Lambda_{2k}=2^kZ x 2^kZ`, `Lambda_{2k+1}=2^{k+1}Z x 2^kZ`, forcing `alpha==2^k (mod 2^{k+1})` in (ii), and in (iii) `0!=pi(w)` has `|alpha|+|beta|>=min(2^{k+1},2^k)=2^k`. QED.
Thus at odd `n` every `w in K_n` with `pi(w)!=0` has `|w|>=2^k`; even levels reduce to odd ones via C31-1. Only `B'`-words remain.

### 1.4 Lemma C31-4 (one-coordinate section excess in `B'`) — PROVED
If `w in B'\cap St_B(1)` has sections `(u,1)` or `(1,u)` with `u in B'` nonidentity, then `|w|_B>=|u|_B+2`.
Proof: downward gives `|w|>=|u|`; both lengths even since `w,u in B'` and `L==alpha+beta (mod 2)`. Suppose equality. Then every letter contributes its unique nontrivial section to the coordinate containing `u`, with no cancellation and none to the trivial coordinate. With `a=(1,b)σ`, `A=(b^{-1},1)σ`, `b=(1,a)`, `B=(1,a^{-1})`, nontrivial-section indices are `s_a=s_b=s_B=1`, `s_A=0`, root parities `eps_a=eps_A=1`, `eps_b=eps_B=0`. Let `eta_i` be suffix parity of `a,A`. For coordinate 0 the condition `s_i=eta_i`, `eta_0=eta_L=0`, allows transitions `0->1` only `a`, `1->0` only `A`, `1->1` only `b/B`; reducing `Aa=1` leaves `a b^m A` or `a B^m A` (`m>=1`), whose coordinate-0 section has abelianization `(+-m,0)!=(0,0)`, contradiction. For coordinate 1, `s_i=1+eta_i` leaves only `b^m` or `B^m`, whose coordinate-1 section is `a^{+-m}` with `(0,+-m)!=(0,0)`. Equality impossible; parity excludes difference 1. QED.

### 1.5 Proposition C31-5 (`beta_n` lower bound) — PROVED
`beta_2>=4`, and for `n>=3`,
`beta_n >= min{2 p_{n-2}, beta_{n-1}+2} = min{2^{1+ceil((n-2)/2)}, beta_{n-1}+2}`.
Hence `beta_n>=2n-4` for all `n>=2`, in particular `beta_11>=18`.
Proof: `beta_2>=4` (nonidentity `B'` has even length, no reduced length-2 word is nonidentity with `pi=0`). For `n>=3`, let `w in B'\cap(St_B(n-1)\setminus St_B(n))` be minimal with sections `(u,v) in St_B(n-2)^2`. C22 (5) in `B` gives `beta(u)=beta(v)=alpha(w)/2=0`, `alpha(u)+alpha(v)=beta(w)=0`, so `pi(u)=(a,0)`, `pi(v)=(-a,0)`. One of `u,v`, say `u`, is outside `St_B(n-1)`.
If `a!=0`: `u in St_B(n-2)` gives `a in p_{n-2}Z`; `|u|,|v|>=|a|`, so `|w|>=|u|+|v|>=2p_{n-2}`.
If `a=0`: `u,v in B'`, `u` nonzero in `K_{n-1}`, so `|u|>=beta_{n-1}`. If `v=1`, C31-4 gives `|w|>=|u|+2`; if `v!=1`, `|v|>=4`, so `|w|>=|u|+4`. Thus `|w|>=beta_{n-1}+2`. Finally `2p_{n-2}>=2n-4` (`n=3,4,5` direct; `n>=6` since `2^{n/2}>=2n-4`), so induction gives `beta_n>=2n-4`. QED.

### 1.6 Theorem C31-6 (unconditional depth-10 separation and exact `7545`) — PROVED (plus C18 count)
`lambda_11>=18>16`. Indeed, for `0!=w in K_11`, `pi(w) in Lambda_10=32Z x 32Z`. If `pi(w)!=0`, then `|w|_B>=|alpha|+|beta|>=32`; if `pi(w)=0`, then `w in B'` and `|w|_B>=beta_11>=18`. By C31-1, `lambda_n>=lambda_11>=18` for all `n>=11`.
Let `w in St_B(10)` be nonidentity minimal. Faithful tree action gives a least level `n>=11` where `w` is nontrivial; its image lies in `K_n\setminus{1}`, so `|w|_B>=lambda_n>=18`. Hence `St_B(10)\cap B_{16}={1}`: **depth 10 separates the radius-8 ball `B_8`**. Two length-8 words equal in `G_10` have difference of length `<=16` in `St_B(10)`, hence are equal in `B`. With C18's depth-10 quotient count `|B_8(G_10)|=7545`, this certifies the exact infinite-ball value `|B_8(B)|=7545`. QED. (C18's count alone was a quotient lower approximant.)

### 1.7 Exact `lambda_n` pattern
- **PROVED** `lambda_n=2^{floor((n-1)/2)}` for `n=2..8` (extends C5-5's `n=4..8`: `beta_3>=4>2`, `beta_5>=6>4`, `beta_7>=10>8`; even levels use C31-1 and C31-2).
- **COMPUTATIONAL CERTIFICATE** at `n=9`: the script enumerates all `13,120` reduced words of length `<=8` (`7543` distinct depth-8 tree actions, matching C18's depth-8 count), probes all depth-8 collision pairs of total length `<=15`, and finds no product trivial on depth 8 but nontrivial on depth 9. Thus `lambda_9>=16`; `a^{16}` is trivial on depth 8 and nontrivial on depth 9, so `lambda_9=16`.
- **PROVED** `lambda_10=16`: C31-1 gives `>=lambda_9=16`; `b^{16}` has length 16 and lies in `K_10` (both checked by the script).
- **GOAL for `n>=11`:** only `18<=lambda_11<=32` is proved. The recurrence allows a `B'` word of length `18..31` in `K_11`; neither constructed nor ruled out. The all-`n` pattern may first fail at `n=11`; no discrepancy is claimed. Bound (5) already suffices for `B_8`.

## 2. Three attempts and outcome
1. **Abelianization/Q recursion (C31-3):** works unconditionally for all nonzero classes `pi(w) notin Lambda_n` and for nonzero `pi(w) in Lambda_n` at odd levels; shows pure powers are minimal among visible-abelianization words. Blind to `B'`-words.
2. **Explicit shortest words + `B'` obstructions (C31-2, C31-4, C31-5):** pure powers exist for all `n`; one-coordinate excess gives `beta_n>=2n-4`, enough at `n=9,10` (with check at `n=9`) but only linear, so formula open for `n>=11`. No discrepancy at `n<=10`.
3. **Weaker sufficient bound (C31-1, C31-5, C31-6):** finite-quotient monotonicity plus `beta_11>=18` and abelianization `>=32` give `lambda_11>=18>16`; this succeeded and resolves the sharp `B_8`/`7545` sub-target.

## 3. Adversarial audit
1. **Indexing:** `lambda_10=16` (not 32). Depth `M=10` needs `K_n` escaped for all `n>10`; first relevant level is `n=11` (pattern would give 32). We use only unconditional `lambda_11>=18>16`.
2. **Infinite-group inequality:** C31-1/C31-5 use `|g|_B>=|g_0|_B+|g_1|_B` proved from generator sections, not only finite C22-5. Passing between `G_n` and `B` word minima uses letterwise lifting, so no finite relation can undercut the `B` lift minimum.
3. **Abelianization:** `|w|_B>=|alpha|+|beta|` since each generator moves one coordinate by `+-1`; the cases `pi notin Lambda_n`, `pi in Lambda_n` nonzero, `pi=0` are exhaustive, with `Lambda_n` from C22-2.
4. **Excess lemma scope:** proved only for `u in B'` and one coordinate trivial. Equality words exist for nonzero abelianization (`a b A` has sections `(bab^{-1},1)`, length 3); the `B'` hypothesis is essential. Both coordinate placements checked; parity excludes `+1`.
5. **`beta_11` arithmetic:** `p_9=32` makes the `a!=0` branch `>=64`; descent adds `>=2` per level from `beta_2>=4`. The bound `2n-4` is conservative; no optimality/formula for `beta_n` claimed.
6. **Computation scope:** single-threaded, `512`-leaf permutations, `13,120` words, no large group/BFS; `7543` matches C18 independently. Certifies only `lambda_9>=16` (`lambda_9=16`) and power-word memberships, not lengths 16-31 at `n=11`.
7. **Dependency:** exact `7545` uses C18's computational depth-10 quotient count plus our PROVED kernel bound. No other C-MH1' component (H2/H2-o, ball access, all-`n` `lambda_n`) is closed.

## 4. Status summary
- **PROVED:** C31-1 monotonicity; C31-2 explicit kernel words all `n`; C31-3 abelianization lower bounds; C31-4 `B'` excess `+2`; C31-5 `beta_n>=2n-4`, `beta_11>=18`; C31-6 `lambda_11>=18>16`, depth-10 separation of `B_8`, exact `|B_8(B)|=7545` (with C18 count); exact `lambda_n` for `n=2..8` and `n=10`.
- **COMPUTATIONAL CERTIFICATE:** `lambda_9=16` via depth-8/9 meet-in-the-middle (`13,120` words, `7543` actions; no nonidentity `K_9` word length `<=15`; `a^{16} in K_9`, `b^{16} in K_10`).
- **GOAL:** all-`n` exact `lambda_n` (`n>=11`, especially shorter `B'`-word at `n=11`); remaining C-MH1'/C-MH2 components.
