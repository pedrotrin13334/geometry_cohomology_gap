# Route C33 report: finite-state C12-3 tests, exact wreath lower-central factors, and an explicit `p=2, o_{Q'}=8` exponential-defect family

Date: 2026-12-18. Scope: Route C33 on C-MH2b. Light single-threaded computations only (GAP SmallGroups order 128/16; GAP groups order<=512; inline Python permutation closures on <=27 points). No shared docs edited. Files: only this report; no scripts/output files created.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** / **COMPUTATIONAL CERTIFICATE** / **GOAL**.

---

## 1. Route 1: finite-state / automaton realization of C12-3

### 1.1 Tests of wreath-generating self-similar recursions — COMPUTATIONAL
On a `p`-ary rooted tree we tested finite-state recursions by exact permutation closure.

- The binary recursion `a=(b,1)σ, b=(a,1)` (with `g=(g_0,...,g_{p-1})σ_g`) gave level orders `2,8,64,4096` at depths `1,2,3,4`, i.e. `2^{1,3,6,12}`. This is the Basilica order sequence, not a lamplighter sequence.
- The ternary Basilica analogue `a=(1,1,b)σ, b=(1,1,a)` gave depth-2 order `3^4=81`, `|G_2'|=3^2`, and depth-3 order `3^{11}=177147`, but `|G_3'|=3^4=81`. Notice `|C_3 wr C_9|=3^{11}` coincidentally at depth 3, but `|(C_3 wr C_9)'|=3^8 != 3^4`; thus the depth-3 quotient is **not** `W=C_3 wr C_9`. No collapse to the C12-3 wreath quotient was found.
- At depth 2 the ternary group `G_2` has order `3^4` equal to the Sylow order and matches `C_3 wr C_3` (also `|G_2'|=3^2`). Let `τ=(1 2)`, let `s` be the pure root transposition `s=(1,1,1)τ`, and set `t=(t,s,s)τ`. The depth-2 quotient `t_2` has order 2, normalizes `G_2`, and satisfies `t_2 a t_2^{-1}a^{-1}, t_2 b t_2^{-1}b^{-1} ∈ G_2'`. Hence `Q_2=<G_2,t_2>` has order `162=2|G_2|`, `o_{G_2}=2`, and `Q_2'=G_2`. This is a finite-state **depth-2** instance for `p=3,m=3` (an order-162 group).
- At depth 3 the same `t` no longer normalizes `G_3` (`|<G_3,t_3>|>2|G_3|` and `t_3 a t_3^{-1}∉G_3`). Among the five root-transposition involutions `t=(v,u,u)τ` with `v,u∈{t,s,1}`, all normalized at depth 2 and none at depth 3. This is not an impossibility proof; it shows the natural finite-state reflection does not lift to all levels.

**Verdict Route 1.** No all-`e` finite-state realization of C12-3 was obtained and no new general automaton obstruction was proved. A finite-state depth-2 realization of the `p=3,m=3` case exists. All-`e` realization remains **GOAL**.

---

## 2. Route 2: exact lower-central factors of the C12-3 wreath and strata

### Lemma C33-1 (uniserial lower central series of `C_p wr C_{p^e}`) — PROVED
Let `p` be prime, `m=p^e`, `W=V ⋊ <σ> ≅ C_p wr C_m`, where `V=F_p^m` is the regular permutation module and `σ` shifts coordinates. Let `J=(σ-1)F_p[C_m]` be the augmentation ideal. Then
\[
\gamma_1(W)=W,\qquad \gamma_k(W)=J^{k-1}V\quad(k\ge2),\tag{1}
\]
the nilpotency class is `m`, and
\[
|\gamma_1/\gamma_2|=pm,\qquad |\gamma_k/\gamma_{k+1}|=p\quad(2\le k\le m).\tag{2}
\]
Proof. `W'=[V,σ]=JV`. For `k>=2`, `V` is abelian, so `[V,J^{k-1}V]=1` and `[<σ>,J^{k-1}V]=J·J^{k-1}V=J^k V`; induction gives (1). Since `F_p[C_m] ≅ F_p[t]/(t^m)`, multiplication by `J^r` has dimension `m-r` for `0<=r<=m`, giving (2). QED.

**Consequence.** Even though `|W'|=p^{m-1}`, all strict lower-central factors `γ_k/γ_{k+1}` (`k>=2`) have order `p`; the exponential defect comes from `m` bounded factors, not an exponentially large factor. Under C12-1/C16-2 critical-depth hypotheses (finite quotient order `exp(O(R))`, hence `m=O(R)`), here `M_lc<=pm=O(R)` and the stratified C12-1 sum is `O(R)·O(R^2)=exp(o(R))`. Thus a strict-stratum realization of the bare wreath `W=C_p wr C_m` cannot itself supply an exponential lower-central factor.

**Audit caveat.** If C12-3 is realized as the non-`p` group `Q=W ⋊_α C_2`, then `γ_2(Q)=Q'=W` and `[Q,W]=W'[α,W]=W` because `α-1=-2` is invertible on `W/W'`. Hence `γ_3(Q)=W=γ_2(Q)`: the lower central series **stabilizes at `W`**. C33-1 then describes the uniserial structure of the stabilized layer, not a strict deep stratum; C16-2 does not apply directly to this non-`p` stabilized case. The stable term has `B=min(|N'|,|γ_j|)=|W'|` and is the global second-derived-style mechanism. So C33-1 obstructs the strict-stratum version only, not a non-`p` realization of the stabilized term.

### 2.2 Actual Basilica/Grigorchuk/GS3 strata — status
No all-`n` factor recurrence was proved. Known small-level data (Basilica L4 factors `16,4,2,2,2,2,2,2`; Grig L4 `8,4,4,2,2,2,2,2`; GS3 L3 `9,3,9,3,3`) do not distinguish bounded factors from a factor growing later. The class at L4/L3 is already superlogarithmic, so small levels give no evidence either way. A proof of an exponential deep factor or of an all-`n` subexponential factor bound remains **GOAL**.

---

## 3. Route 3: `p=2, o_{Q'}=8` allows fully exponential inner defect

### Theorem C33-2 (`o_{Q'}=8` does not bound derived/inner size) — PROVED
For `s>=4`, let `H=D_{2^s}=<r,s_0 | r^{2^{s-1}}=1, s_0^2=1, s_0 r s_0=r^{-1}>` (order `2^s`), and let
\[
Q_s=H\wr C_2=(H\times H)\rtimes<τ>\tag{3}
\]
with `τ` swapping the two factors. Put `N=Q_s'`. Then
\[
|Q_s|=2^{2s+1},\qquad |N|=2^{2s-2},\qquad [Q_s:N]=8,\tag{4}
\]
\[
|N'|=2^{2s-5}=|Q_s|/64,\qquad \max_{x\in N}|x^N|=|N|/8=|N'|=2^{2s-5},\tag{5}
\]
and
\[
o_{Q_s'}=[Q_s:N C_{Q_s}(N)]=8.\tag{6}
\]
Proof. Write `H'=<c=r^2>` of order `m=2^{s-2}`. Modulo `D'=H'×H'`, `Q_s'` is the anti-diagonal image of `H^{ab} ≅ C_2^2`, so (4) follows. Clearly `N` contains `H'×H'`, `A=(r^{-1},r)`, and `B=(s_0,s_0)`. Conjugation by `A` is trivial on `H'×H'`; conjugation by `B` inverts both coordinates, giving commutators `< (c^2,1),(1,c^2) >`; `[A,B]` supplies `(c,c^{-1})`. In `Z_m^2` these vectors generate `< (2,0),(0,2),(1,-1) >`, of index 2, proving `|N'|=m^2/2=2^{2s-5}`. For `x=B`, centralizing `B` in `H×H` forces each coordinate into `C_H(s_0)`; intersecting with `N` gives exactly 8 elements, so `|B^N|=|N|/8=|N'|`, proving (5). Finally, `C_{Q_s}(N)⊆N`: an element of `H×H` centralizing `H'×H'` and `B` has both coordinates in `C_H(H')∩C_H(s_0)`, which for `s>=4` is contained in `H'⊆N`; no element in the `τ`-coset centralizes `H'×H'` (it swaps coordinates). Hence `N C_{Q_s}(N)=N` and (6) follows from `[Q_s:N]=8`. QED.

### Order-512 computational certificate — COMPUTATIONAL CERTIFICATE
GAP `WreathProduct(SmallGroup(16,7), C2)` (`H=D_{16}`) gives `|Q|=512`, `|N|=64`, `|N'|=8`, `o_N=8`, `max |x^N|=8`, with lower-central orders `[512,64,16,8,4,2,1]`. The other order-16 nonabelian wreath products had `o_N=8` with `|N'|=2` or `8`: specifically `D_{16},QD_{16},Q_{16}` gave `|N'|=8`, the rest `|N'|=2`. This matches Theorem C33-2 at `s=4`.

**Also available at order 128.** A light GAP scan found exactly 14 groups of order 128 with `N=Q'` nonabelian and `o_N=8`: all have `|N|=16`, `|N'|=2`, `N ≅ C_2×D_8` or `C_2×Q_8`, and lower-central factor sizes at most 8. Thus the order-128 minimal examples have tiny derived defect; Theorem C33-2 shows this is not an outer-index phenomenon.

**Consequence.** The minimal `p=2` outer index 8 (C20-3) is compatible with exponential inner class and derived defect: `o_{Q'}=8` cannot by itself obstruct C-MH2b. Any obstruction must use finiteness/level-tower constraints, not merely `|Q/(Q'C_Q(Q'))|=8`. Whether the `Q_s` (or a related tower) can occur as level quotients of a fixed finite-state automaton is **GOAL**.

---

## 4. Status summary and adversarial audit

- **PROVED:** C33-1 exact uniserial lower-central series of `C_p wr C_{p^e}` with all strict factors order `p`; C33-2 family `Q_s=D_{2^s} wr C_2` with `o_{Q'}=8`, `|Q''|=|Q|/64`, and max inner class `|Q''|`.
- **COMPUTATIONAL:** ternary and binary self-similar recurrence orders; depth-2 finite-state involution giving an order-162 semidirect realization for `p=3,m=3`; its failure at depth 3 for five natural root-transposition states; GAP order-128 scan (14 hits) and order-512 wreath certificate.
- **GOAL:** all-`e` finite-state realization of C12-3 (or an obstruction proof); all-`n` lower-central factor bound or exponential deep stratum for the branch towers; tower realization of the C33-2 mechanism; closure of C-MH2b.

Audit points:
1. C33-1 applies to strict strata of the bare `p`-group `W`. For the non-`p` C12-3 group `Q=W⋊C_2`, `γ_j(Q)` stabilizes at `W`; the route becomes the stabilized/global term and is not covered by C16-2's strict-stratum estimate. No overclaim is made there.
2. C33-2 is abstract finite-group structure, not a finite-state tower. It proves an upper-bound obstruction from `o_{Q'}=8` alone is impossible, not that the tower can realize it.
3. The depth-2 ternary involution does not extend to depth 3 in the five natural states tested; this is computational failure, not an impossibility theorem.
4. All GAP/Python runs respected the light budget (order <=512 groups, <=27-point permutation closures, short timeouts). C-MH2b remains OPEN.
