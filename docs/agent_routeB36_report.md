# Route B36 report: centralizer orbit support, refinement locality, and the h=4 obstruction
Date: 2026-12-18. Scope: Route B after B35. No shared docs were edited. New files: only this report. A 50,000-pattern mod-5 enumeration was run single-threaded inline; no heavy search or permutation degree was built.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.

## Executive summary
1. **RB127 (PROVED):** support of an element of `K_j^alpha` is invariant under `X_{j-1}` and, when the net Y-exponent `E` is zero, is a union of whole `X_{j-1}`-orbits contained in the level-j hit set. Orbit sizes are `3^{k(u)}`, where `k(u)` is the length of the initial coordinate prefix lying in `{0,1,2}`. Fixed points number `(j+3)!/60`, every nonfixed orbit has size divisible by 3, and the special orbit of `0^{j-1}` has size `3^{j-1}`. If `h<=5`, `j>=3`, and `E=0`, every supported orbit is a fixed point: a 3-orbit projects injectively to three level-`(j-1)` trivial hit masks, each of size `>=2`, forcing `h>=6`.
2. **h=4 consequence (PROVED + COMPUTATIONAL):** if `E!=0`, triviality at levels `2,...,j-1` forces `lcm_{m=6}^{j+3} o_m | E`, hence `j=O(log L)` and contribution `O((log T)^2)=o(T)`. For `E=0`, supports are fixed points. Among the 190 h=4 `W_2`-trivial mod-5 patterns, an exact census finds 66 with no fixed-point hit, 96 with two fixed hits at one fixed `Omega_1` value, 12 with four at one value, and 16 with four across two values. Thus 66/190 patterns cannot contribute an `E=0` element of `K_j^alpha`.
3. **RB128 (PROVED):** high-level first failure needs mask refinement at `J` or `J-1` once `J>L+3` (improved threshold via RB121). The worst-case `J<=4L+4` and exact-depth bound `m(d)>=(d-1)/2` are unchanged.
4. **No closure of B-G4.** The remaining h=4 `E=0` obstruction is refinement time / exact-last-depth growth `m(d)`; h>=6 retains 4,420 `W_2`-trivial mod-5 patterns at h=6. Direct counting and the D_f/SCP route give no unconditional improvement, and no exponential large-h counterexample was constructed.

## RB127 — centralizer orbit support — PROVED (necessary conditions)
At depth `j`, write `sigma=X_{j-1}` on `Omega_{j-1}`, `m_j=j+4`, and a kernel element as `c=(c_u)_{u in Omega_{j-1}} in A_{m_j}^{Omega_{j-1}}`. By (RB113.3), `X_j(u,x)=(sigma u,a^{[u=0^{j-1}]}x)` with `a=a_{m_j}`. If `c` commutes with `X_j`, equating compositions gives
\[
c_{\sigma u}=a^{[u=0^{j-1}]}c_u a^{-[u=0^{j-1}]}. \tag{RB127.1}
\]
Thus `c_{sigma u}=c_u` for `u!=0`; along the `sigma`-orbit of `0=0^{j-1}` all values equal `c_0`, and returning to `0` gives `c_0 a=a c_0`. Hence `supp(c)` is a union of `sigma`-orbits.
**Orbit sizes.** For `u=(c_1,...,c_{j-1})`, let `k(u)` be the largest `k<=j-1` with `c_1,...,c_k in {0,1,2}` (`k=0` if `c_1 in {3,4}`). If `k=0`, `u` is fixed. If `k>=1`, `X_{j-1}^3` fixes the first coordinate and applies `X_{j-2}` to the tail, so induction gives `|Orb_sigma(u)|=3^{k(u)}`. The special orbit is `{0,1,2}^{j-1}` of size `3^{j-1}`; fixed points are exactly `c_1 in {3,4}`, numbering `2*6*...*(j+3)=(j+3)!/60`.
**Support when `E=0`.** If `E=#Y-#Y^{-1}=0`, every untouched block has local word `1`, so `supp(c)` lies among the level-j hit blocks of the `h=h(w)` X-letters. By (RB127.1)-(RB127.2),
\[
\operatorname{supp}(c)\text{ is a union of sigma-orbits of size }\le h. \tag{RB127.2}
\]
If `j>=3`, `h<=5`, and a supported orbit has size `3^k>=3`, then `k=1` (the special orbit has size `>=9>5`). Its projection to `Omega_{j-2}` has three distinct points; they are realized level-`(j-1)` hit blocks, and each trivial mask has size `>=2` by the singleton obstruction, forcing `h>=6`. Thus
\[
j\ge3,\ h(w)\le5,\ E=0\quad\Longrightarrow\quad \operatorname{supp}(c)\subseteq\operatorname{Fix}(X_{j-1}). \tag{RB127.3}
\]
This applies to `K_j^alpha` since its elements commute with `X_j`; if `alpha` imposes extra conditions, the conclusions remain necessary.
**Nonzero `E`.** For `h<=4`, at every trivial level `i=2,...,j-1`, `|Omega_{i-1}|>=5>h`, so the empty mask is realized and `o_{m_i}|E`. Hence
\[
E\ne0\Rightarrow \operatorname{lcm}_{m=6}^{j+3}o_m\mid E,\quad |E|\le L,\quad j=O(\log L). \tag{RB127.4}
\]
Also if `J>L+3`, then `o_{m_{J-1}}>L`, so `E=0` directly.

## RB128 — refinement locality — PROVED
Let `w` be reduced of length `L`, first failure `J`, and `P_i` its level-`i` hit-block partition. Assume `J>L+3`, so `m_{J-2}=J+2>L+5`. If `P_{J-2}=P_{J-1}=P_J`, every realized mask word `v` (including the empty mask, realized since `|Omega_{J-3}|>L`) has length `<=L` and is trivial in both `A_{J+2}` and `A_{J+3}` because `w=1` in `W_{J-2},W_{J-1}`. RB121 same-parity identity stability (`m>l+5`) propagates triviality from `A_{J+2}` to `A_{J+4}`. Hence every mask word is trivial in `A_{J+4}`, so `w=1` in `W_J`, contradiction. Thus `P_i` strictly refines at `J-1` or `J`. As in RB117 this yields a prefix-difference word of length `<=2L-2` with exact last target depth `J-3` or `J-2`.
RB121 improves the constant-partition branch of exact-depth stability to `L>=d-2`, but the refinement branch recurses `d -> d-2` with cost 1 in length, so the iterated lower bound remains `m(d)>=(d-1)/2` and `J<=4L+4` is unchanged.

## Attempt 1 — extending sector decomposition to large h
**h=4, `E!=0`.** By (RB127.4), only `O(log T)` levels can carry such words. All reduced h=4 words of length `<=T` number at most a constant times `T^5`, so their product-sum contribution is at most `O(log T)*O(log T)=O((log T)^2)=o(T)`. This part is rigorous.
**h=4, `E=0`.** By (RB127.3), support is confined to fixed hit blocks. The first coordinate of `H_t^{(j)}` is the prefix action in `W_1=A_5`; it is fixed by `X_{j-1}` iff it is `3` or `4`. Exact enumeration of all `2^4*5^5=50,000` mod-5 patterns gives `W_1`-trivial 1040 and `W_2`-trivial 190 (both match RB124). For the 190 patterns, the histogram of `(distinct fixed values in {3,4} hit in Omega_1, total fixed hit positions)` is `(0,0):66`, `(1,2):96`, `(1,4):12`, `(2,4):16`. Hence 66 patterns cannot support a nonzero `E=0` element of `K_j^alpha` at any `j>=3`; the remaining 124 are not eliminated.
At trivial levels a 4-element partition with blocks of size `>=2` is either a single 4-block or two pairs, with at most one strict refinement before failure. A persistent pair gives two local h=2 alternating words; RB123.1 forces their internal exponents to be divisible by the `lcm` over the persistence interval, so a long pair interval requires a large exponent. The unresolved case is a late first refinement (or immediate failure after the first refinement): its level is governed by an exact-last-depth prefix difference `q` of length `<=2L-2`, with only the linear RB117 bound `m(d)>=(d-1)/2`. This is the exact h=4 obstruction.
**h>=6.** At h=6 a supported 3-orbit is not excluded and consumes all six X positions (three level-`(j-1)` parent masks of size exactly 2). RB124 retains 4,420 `W_2`-trivial mod-5 patterns at h=6. No mod-7 or higher classification was attempted; no subexponential or product bound follows.

## Attempt 2 — direct counting, packing, and counterexample search
RB114 gives `sum_j(|K_j cap B_T|-1)<=2*3^T-2`, while RB117 permits `<=4T+4` active levels. Even a global `exp(o(T))` count (RB122), spread over `Theta(T)` levels, gives only `sum_j log <=O(T*o(T))=o(T^2)`, not `cT`; the full packing yields only `O(T^2)` by Jensen. Thus RB114+RB117+RB122 alone cannot reach B-G4. RB127 removes at most 66/190 of one fixed-h mod-5 class and leaves zero-Y-exponent entropy (RB100's `~3^L/sqrt L`) and h>=6 untouched.
No genuine exponential large-h family was constructed. RB118 fixed-point conjugate families fit RB127 (fixed points are singleton orbits), and their moving-level sum was already proved `o(R)` in RB120. Products of a 3-orbit seed at h>=6 were not ruled out, but no short seed or lower bound was obtained.

## Attempt 3 — auxiliary D_f / SCP / rate route
Using RB121 in RB117's exact-depth proof improves only the constant-partition branch (`L>=d-2`); the worst `d->d-2` recurrence is unchanged, so `m(d)>=(d-1)/2`, `J<=4L+4`, and `D_delta(S)<=8S+5` stand. Thus the conditional RB126 bound `D_f(R)<=8(1+C)R+5` under `SCP(C)` is not improved. RB117 gives no upper bound on conjugator length; it only bounds the depth of a separating kernel word from below in terms of length. No alternative sufficient criterion for `gamma<beta/2` follows from the B-G4 data read; `D_f(R)=o(R)`, `SCP(C)`, and the product bound remain **GOAL**.

## Adversarial audit and status
1. **No overreach on `K_j^alpha`:** RB127 uses only that its elements are kernel elements commuting with `X_j` (as in RB118). If `alpha` denotes a smaller subgroup, (RB127.1)-(RB127.4) still hold.
2. **Empty-mask case separated:** support bound (RB127.2) is stated only for `E=0`; nonzero `E` can give nontrivial sections on all untouched blocks, handled for h<=4 by (RB127.4), not by a false support restriction.
3. **h=4 exclusion scope:** it uses `E=0` and `j>=3`; it does not exclude `E!=0` appearances nor the 124 patterns with fixed hits.
4. **Mod-5 census:** the 50,000-pattern enumeration reproduces RB124 counts 1040/190, but certifies only the mod-5 fixed-hit statement, not higher levels or `W_3`.
5. **RB128:** sharpens only the threshold to `J>L+3`; relies on RB121 identity stability and the empty mask at `J-2`, automatic for `J>=5`.
6. **Gate status:** B-G4 remains open; no `c<beta/2` product bound and no counterexample. Remaining frontiers are h=4 `E=0` refinement-time control, h>=6 mask/local-identity counting, and exact-last-depth growth `m(d)`. No shared docs or scripts were edited.
