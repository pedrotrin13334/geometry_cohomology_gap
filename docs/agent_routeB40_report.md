# Route B40 report: centralizer-ball filtration, high-level addressing collapse, and B-G3 reductions

Date: 2026-12-18. Scope: target B-G3, Route B after B39. No shared docs edited. Purely analytical; no scripts or computation were run. Inputs read: B39, B36, B33, B31, and the B-G3 ledger entries only. Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **GOAL**.

## Executive summary
1. **Exact centralizer data (B40.1, PROVED).** The cycle count `c_D=c(X_D)` on `Omega_D` satisfies `c_1=3`, `c_D=(D+4)(c_{D-1}-1)+3`, recovering RB91 and giving `|K_D^alpha|=3(m_D-3)!/2*(m_D!/2)^{c_{D-1}-1}`. The order recursion alone does not bound word balls; even the `E=0` support count is only `exp(O(R(log c_{j-1}+log|A_{m_j}|)))` at moving `j`.
2. **Ball filtration (B40.2, PROVED).** With `C_j(R)=C_{W_j}(X_j) cap B_R` and `K_j^alpha(R)=K_j^alpha cap B_R`, `|C_D(R)|<=|C_1(R)| prod_{j=2}^D |K_j^alpha(2R)|`, hence `log|C_D(R)|<=log 3+sum_{j=2}^{8R+4} log|K_j^alpha(2R)|`. Control of the kernel ball product-sum gives centralizer-ball control with one radius doubling and no per-level additive accumulation.
3. **Addressing collapse at high height (B40.3, PROVED).** For integer `R>=0` and `j>=8R+13`, projection is a bijection `C_{W_j}(X_j) cap B_R -> C_{W_{j-1}}(X_{j-1}) cap B_R`; hence `|C_D(R)|=|C_{8R+12}(R)|` for all `D>=8R+12`. Moving-center/addressing correction vanishes in the height tail; only an `O(R)` window remains.
4. **Reductions and status.** B-G3 reduces rigorously to a uniform bound on `Pi(R)=sum_{j>=2} log|K_j^alpha cap B_{2R}|` or to a low-window synthesis lemma. Fixed-`h` sector data gives no uniform large-`h` coefficient, so no sharpened `gamma<beta/2` threshold follows. **B-G3 remains GOAL.**

## Route 1 — exact recursion, support count, and ball filtration

### B40.1 — cycle recurrence and kernel order (PROVED)
Let `m_d=d+4`. RB127's orbit-size formula for `X_D` gives orbit counts `2 prod_{d=2}^D m_d` (fixed points, size 1), `2 prod_{d=k+2}^D m_d` of size `3^k` for `1<=k<D`, and one orbit of size `3^D`. Hence
\[
c_D=2\prod_{d=2}^{D}m_d+2\sum_{k=1}^{D-1}\prod_{d=k+2}^{D}m_d+1 .
\tag{B40.1}
\]
Separating `k=1,...,D-2` yields
\[
c_1=3,\qquad c_D=(D+4)(c_{D-1}-1)+3
\quad (c_2=15,\ c_3=101,\ c_4=803,\ c_5=7221,\ c_6=72203).
\tag{B40.2}
\]
The RB91 centralizer kernel is `K_D^alpha=ker(C_{W_D}(X_D)->C_{W_{D-1}}(X_{D-1}))={c in K_D:cX_D=X_Dc}`. By RB127.1 its values are arbitrary in `A_{m_D}` on the `c_{D-1}-1` nonbase `X_{D-1}`-orbits, and lie in `C_{A_{m_D}}(a_{m_D})` of order `3(m_D-3)!/2` on the base orbit. Thus
\[
|K_D^\alpha|=\frac{3(m_D-3)!}{2}\left(\frac{m_D!}{2}\right)^{c_{D-1}-1},
\tag{B40.3}
\]
and multiplying by `|C_{W_1}(X_1)|=3` recovers the RB91 all-`D` order recursion.

**Order is not a ball bound.** For `c in K_j^alpha` represented by a word of length `L` with net `E=0`, RB127.2 confines support to at most `L` `X_{j-1}`-orbits of total size at most `L`. The valid crude bound
\[
|K_j^\alpha\cap B_R|\le |C_{A_{m_j}}(a)|\sum_{r=0}^{R}\binom{c_{j-1}-1}{r}\Bigl(\frac{m_j!}{2}\Bigr)^r
\tag{B40.4}
\]
has logarithm `O(R(log c_{j-1}+log|A_{m_j}|))`, useless at moving `j`; it also excludes `E!=0`, where untouched blocks may be nontrivial.

### B40.2 — centralizer ball filtration (PROVED)
Let `C_j(R)=C_{W_j}(X_j) cap B_R(W_j)` and `K_j^alpha(T)=K_j^alpha cap B_T(W_j)`. Projection `pi_j:W_j->W_{j-1}` sends `X_j` to `X_{j-1}`, so `pi_j(C_j(R)) subset C_{j-1}(R)`. Since `C_j->C_{j-1}` is surjective with kernel `K_j^alpha` (RB91), on each nonempty fiber over `tau` pick `c_0`; the map `c |-> c_0^{-1}c` injects that fiber into `K_j^alpha(2R)`. Therefore
\[
|C_j(R)|\le |C_{j-1}(R)|\,|K_j^\alpha(2R)|,\qquad |C_D(R)|\le |C_1(R)|\prod_{j=2}^{D}|K_j^\alpha(2R)|.
\tag{B40.5}
\]
Here `|C_1(R)|<=|C_1|=3`. By RB117.2, `g_j>=ceil((j-4)/4)`, so `K_j^alpha(2R)={1}` if `j>8R+4`. Hence
\[
\log|C_D(R)|\le \log 3+\sum_{j=2}^{8R+4}\log|K_j^\alpha(2R)|
\tag{B40.6}
\]
uniformly in `D`. The only radius loss is the single factor `2` in `2R`; it does not multiply with height.

## Route 2 — moving centralizer, shortest lifts, and addressing cost

### B40.3 — high-height metric collapse (PROVED)
Fix `j>=2` and `tau in C_{j-1}(R)`. Choose a word `g` of reduced length `r<=R` representing `tau`, and let `g^{(j)}` be the same word in `W_j`. Its projection is `tau`, so `delta=[g^{(j)},X_j]` lies in `K_j` and has length at most `2r+2<=2R+2`. If `j>=8R+13`, then `ceil((j-4)/4)>2R+2`, so RB117.2 forces `delta=1`; thus `g^{(j)}` already commutes with `X_j`, proving surjectivity of `C_j(R)->C_{j-1}(R)`.

For injectivity, if `c_1,c_2 in C_j(R)` have equal projection, then `c_1^{-1}c_2 in K_j^alpha` has length at most `2R`. For `j>=8R+5`, RB117.2 gives `g_j>2R`, so `c_1=c_2`. Combining,
\[
j\ge 8R+13\quad\Longrightarrow\quad C_{W_j}(X_j)\cap B_R\ \xrightarrow{\ \sim\ }\ C_{W_{j-1}}(X_{j-1})\cap B_R,
\tag{B40.7}
\]
and `|C_D(R)|=|C_{8R+12}(R)|` for all `D>=8R+12`.

**Interpretation.** Any additive lift/addressing defect above height `8R+12` is impossible by the proved linear girth bound, independently of RB91's algebraic surjectivity. RB91 alone gives existence without word-length control; (B40.7) gives zero defect in the height tail. The remaining regime is the finite window `2<=j<=8R+12`.

**Fixed-point conjugators.** RB118's `g c g^{-1}` pays `L_0+2r` to move a split by Schreier distance `r`; exact data at `j=3,5,7` have `max r=5,20,59`. RB120's product-sum for these families is `o(R)`, a lower-family calculation, not an upper bound for arbitrary `K_j^alpha`. Nonfixed orbits, multiple local values, and mixed supports still lack a metric synthesis bound.

**Concrete missing lemma (AS, GOAL).** *Low-window synthesis:* there are explicit functions `A_j(r)` such that every algebraic centralizer lift, or every `K_j^alpha` element supported on prescribed orbits with local data reachable in length `r`, has a word representative of length at most `r+A_j(r)`, with the low-window contribution `sum_{j<=8R+12} log(1+A_j(R))=o(R)` (or absorbed by a kernel-ball bound). RB91 gives existence, not `A_j(r)`; sparsely supported commutator data need not yield a sparse correction section.

**Residual-loss accounting.** (B40.5) absorbs multiplicative loss by the one-time `R->2R`; (B40.7) makes height-dependent lift loss zero above `8R+12`. The RB14/17/18 residual factors were not re-read here: if they enter as height-lift or additive addressing loss in the tail, (B40.7) kills them; inside the low window they must reduce to AS or to the kernel product-sum below.

## Route 3 — relation to B-G2/B-G4 and sector limitations

### Conditional reduction to kernel product-sum (PROVED)
Define
\[
\Pi(R):=\sum_{j=2}^{\infty}\log|K_j^\alpha\cap B_{2R}|.
\tag{B40.8}
\]
RB117.2 makes this finite (`j<=8R+4`). By (B40.6),
\[
\log|C_{W_D}(X_D)\cap B_R|\le \log 3+\Pi(R)\qquad\text{for every }D\ge1.
\tag{B40.9}
\]
Thus `Pi(R)=o(R)` or `Pi(R)<=cR+o(R)` gives the corresponding centralizer-ball control with no extra `D`-factor or addressing term. If the B-G4 typical-fiber comparison requires rate `c<beta/2`, proving `Pi(R)<=cR+o(R)` with that `c` suffices; (B40.9) is one-way and does not upper-bound `Pi` from bounds on individual `|C_D|`.

### Dependence on B-G2 growth (PROVED UNDER HYPOTHESES)
If B-G2 supplies a monotone girth lower bound `g_j>=G(j)`, then (B40.7)'s argument gives `C_D(R)=C_{J_G(R)}(R)` and truncates (B40.8) at
\[
J_G(R)=\max\{j:G(j)\le 2R+2\}+O(1).
\tag{B40.10}
\]
With the known `G(j)=(j-4)/4`, `J_G(R)=O(R)`; with conjectural exponential girth `G(j)=c^j`, it drops to `O(log R)`. This is only a height reduction: even `O(log R)` active levels leave `Pi(R)` uncontrolled, so B-G2 alone does not close B-G3/B-G4.

### Sector data limitation
RB139/B36-RB127 stratify fixed-`h` sectors (`h=4,6`), bound the fixed-`h` nonzero-`E` sector by `O_h((log T)^2)=o(T)`, and leave finitely many residual fixed-`h` classes. Constants depend on `h`, whereas `h(w)` can grow as large as `R` in `K_j^alpha cap B_R`. The large-`h` sector and residual fixed-`h` classes still contribute arbitrarily to `Pi(R)`. Hence current sector data gives no unconditional positive linear coefficient in (B40.8) and no numerical sharpening of `gamma<beta/2`; no new counterexample was found. RB118's saturated fixed-point families remain consistent with `o(R)`.

## Adversarial audit and status
1. **Order versus ball:** (B40.1)-(B40.3) are exact group-order statements and imply no word-ball bound; (B40.4) is only an `E=0` support count and is superexponential at moving `j`.
2. **Constants:** cutoffs `8R+4, 8R+5, 8R+12, 8R+13` come from the unoptimized RB117.2 constant `1/4`; only `O(R)` matters. The factor `2R` is already inside `Pi(R)`.
3. **B40.3 scope:** it starts from `tau in C_{j-1}(R)`; it says nothing about lifting elements whose shortest `W_{j-1}` word exceeds `R`.
4. **No hidden genericity:** no random-word, generic-fiber, or independence hypothesis is used. B40.1-B40.3 and (B40.9) are deterministic.
5. **Unverified residual references:** RB14/17/18 factors were outside the permitted read set; only the conditional accounting via (B40.5) and (B40.7) is asserted.
6. **Gate status:** B-G3 remains **GOAL**. New rigorous content: `c_D` recurrence and kernel order (B40.1), centralizer-ball product filtration (B40.2), high-height addressing collapse (B40.3), and reductions (B40.6)-(B40.10). Missing core: a uniform large-`h` kernel-ball product bound, or low-window synthesis plus support control.
