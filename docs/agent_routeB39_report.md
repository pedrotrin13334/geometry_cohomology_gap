# Route B39 report: h=4 E=0 residual classification, h=6 adjacent-pair killing, and parity-law criterion

Date: 2026-12-18. Scope: Route B after B36. No shared docs edited. New file: only this report.
All computations were light, single-threaded, and in `/tmp` (50,000 h=4 patterns; 5,000,000 h=6
patterns in a small C loop; no heavy BFS/permutation degree).
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **GOAL**.

## Executive summary
1. **Route 1 (h=4, E=0; PROVED + COMPUTATIONAL CERTIFICATE).** The 124 fixed-hit mod-5 patterns
   split exactly into 112 with level-2 partition `2+2` and 12 with a single 4-block.
   - **112 pair patterns:** both pairs have opposite X-signs and merged middle exponent `0 mod 5`;
     each partition contains an adjacent opposite-sign pair. Persistence of the pair through all
     trivial levels, RB123's local lemma, and reducedness force
     \[
     |w|\ge \Lambda_{j-1}+2=\operatorname{lcm}_{5\le m\le j+3}(o_m)+2.
     \tag{RB139.1}
     \]
     Hence these contribute only `O(log T)` levels and `O((log T)^2)` to the product-sum.
   - **12 block-4 patterns:** level-3 masks split 8 of them into pairs (4 adjacent, 4 nested);
     for `j>=4` the same adjacent-pair argument gives (RB139.1). The remaining **4 mod-5 patterns**
     (listed below) stay 4-block through level 3. Exact mod-7 lift + level-4/5 mask census leaves
     **28 residue classes mod 35** (4 patterns x 7 lifts) unresolved. No short h=4 kernel word was
     constructed; levels 3 and 4 contribute only `O(log T)` each.
2. **Route 2 (h=6; PROVED + COMPUTATIONAL CERTIFICATE).** The mod-5 census reproduces
   `87,360` W1-trivial and `4,420` W2-trivial patterns, with level-2 partitions
   `100 [6]`, `1920 [4+2]`, `2400 [2+2+2]`, `0 [3+3]`. All `4,320` patterns having a size-2 mask
   have every size-2 mask opposite-sign with middle exponent `0 mod 5`. Of these, **3,600**
   (all `2+2+2` plus `1,200` of the `4+2`) contain an **adjacent** size-2 mask, so persistence plus
   RB123 gives (RB139.1) and removes them from all high-level kernels. RB127 support removes another
   **276** fixed-point-ineligible patterns; **544** fixed-hit mod-5 patterns remain unresolved
   (`504` partition `4+2` with nonadjacent pair, `40` single 6-block). Also, for **every fixed h**
   the nonzero-`E` sector contributes `O_h((log T)^2)=o(T)` (RB139.2).
3. **Route 3 (PROVED criterion + conditional bound).** RB121 gives a rigorous **parity-law-like**
   separation: a mask word identity in both infinite parity models cannot cause a high-level
   failure at constant partition. Combined with RB128, this supports a conditional theorem: if
   exact-last-depth growth `m(d)` is superlinear (any `m(d)>=c d^{1+\eta}`), every fixed-h sector
   has active levels `O(T^{1/(1+\eta)})` and product-sum `O(T^{1/(1+\eta)}\log T)=o(T)`. Both the
   hypothesis and the uniform large-h sum remain **GOAL**. No new explicit exponential family was
   found. **B-G4 remains open.**

## Route 1 — h=4, E=0 classification
All mod-5/W2 counts and the histogram
`(fixed-value count, fixed-position count): (0,0)=66, (1,2)=96, (1,4)=12, (2,4)=16`
were reproduced. The 124 fixed-hit patterns have exact level-2 shapes:
`56` partition `{(0,3),(1,2)}`, `56` partition `{(0,1),(2,3)}`, `12` single `{0,1,2,3}`.
For all 112 pair partitions every pair has opposite signs and middle residue `0 mod 5`; each
partition contains an adjacent opposite-sign pair (positions `(0,1)`/`(2,3)` or inner `(1,2)`).
Let `t,t+1` be such a pair with exact middle exponent `a`. Reducedness forces `a!=0` (otherwise
adjacent `X` and `X^{-1}` cancel). For a kernel word of level `j>=3`, the mask has size 2 at every
trivial level `2,...,j-1` (singleton obstruction forbids splitting), so its local word is identity
in `A_m` for `m=6,...,j+3`. RB123.1 (opposite signs) gives every `o_m | a`; hence
`\Lambda_{j-1}|a` and (RB139.1) holds. This proves exponential length in `j` on all 112 patterns
and their refinements.

**Block-4 12 patterns and level 3.** Using the faithful recursion
`X_j(u,x)=(X_{j-1}u,a_{m_j}^{[u=0]}x)`, `Y_j(u,x)=(Y_{j-1}u,b_{m_j}x)` (diagonal `Y`-section,
verified by reproducing `190` W2 identities on `Omega_2`), the level-3 partitions are:
4 patterns split into `{(0,3),(1,2)}`, 4 into `{(0,1),(2,3)}`, and 4 remain `{(0,1,2,3)}`.
The first 8 have an adjacent opposite-sign pair with middle residue `0 mod 5`; if `j>=4` (W3 trivial)
W3-A7 identity forces `o_7|a`, and persistence at higher levels adds `o_8,o_9,...`; with the
mod-5 residue this gives `\Lambda_{j-1}|a`, hence (RB139.1). For `j=3` the level is fixed and
contributes `O(log T)` only.

**Residual 4 mod-5 patterns** (signs, exponents mod 5):
`(1,-1,1,-1; 1,0,0,0,4)`, `(1,-1,1,-1; 2,0,0,0,3)`,
`(-1,1,-1,1; 2,0,0,0,3)`, `(-1,1,-1,1; 3,0,0,0,2)`.
For each, exact mod-7 census (whole-word A7 identity + pure-Y sum `0 mod 7`) gives `91` lifts.
Level-4 masks (W3 action mod 35) split `84` lifts into pairs (`42` adjacent, `42` nested) and keep
`7` lifts as a single 4-block; for those `7`, level-5 masks (W4 action, mod 35) again stay 4-block.
The `84` pair lifts fall under the persistence argument whenever `W4` triviality holds (otherwise
failure is at fixed level 4). Thus exactly `4 x 7 = 28` mod-35 residue classes survive through
level 5 as law-like single-block candidates; higher congruences were not enumerated. No short
h=4 `E=0` kernel word was found, so no girth improvement is claimed.

## Route 2 — h=6 census, adjacent pairs, and nonzero E
**Adjacent-pair lemma (PROVED).** The same persistence/RB123 argument applies whenever a
level-2 mask has size 2 at adjacent X-positions with opposite signs and middle exponent residue
`0 mod 5`: singleton obstruction keeps it size 2 at all trivial levels `2,...,j-1`; reducedness
makes the exact middle exponent nonzero; `A_6,...,A_{j+3}` identity forces (RB139.1).

**Exact h=6 mod-5 census (COMPUTATIONAL CERTIFICATE).** Counts: `5,000,000` patterns,
`87,360` W1-trivial, `4,420` W2-trivial (matches RB124). Partition shapes:
`100 [6]`, `1,920 [4+2]`, `2,400 [2+2+2]`. All `4,320` patterns with a size-2 mask have all
size-2 masks opposite-sign with middle residue `0 mod 5`; `3,600` have an adjacent size-2 mask
(all `2,400` of type `2+2+2`, plus `1,200` of type `4+2`). By the adjacent-pair lemma these
`3,600` mod-5 patterns cannot occur in high-level kernels with length `<Lambda_{j-1}+2`.

**Residual h=6.** The `720` non-adjacent-pair patterns are all partition `4+2` with size-2 pair at
one of `(0,5),(1,4),(2,5),(0,3)`, all pair residues law-like (`0 mod 5`, opposite signs). The
`100` single-block patterns have `60` nonfixed hit values and `40` fixed (`3` or `4`). By RB127,
`E=0` supports at `h=6` can only be fixed points or 3-orbits; a 3-orbit projects to all three
level-2 values `{0,1,2}` with mask size 2 each (exactly the `240` `2+2+2` no-fixed patterns, already
killed above). Hence the `216` nonfixed `4+2` patterns and `60` nonfixed single-block patterns
cannot contribute an `E=0` kernel element. The unresolved fixed-hit residual is `504+40=544`
mod-5 patterns (law-like pair/4-block or 6-block local words). Their exponential lower length is
not proved; no short h=6 family was constructed.

**Nonzero E for every fixed h (PROVED).** Fix `h`. Choose `i_0(h)` with `|Omega_{i_0-1}|>h`.
At every trivial level `i>=i_0` the empty mask is realized (at most `h` hit blocks), so the pure-Y
word identity in `A_{i+4}` gives `o_{i+4}|E`. Thus if `j>i_0` and `w` has first failure `j`,
\[
\operatorname{lcm}_{m=i_0+4}^{j+3} o_m \mid E,\qquad |E|\le T.
\tag{RB139.2}
\]
The tail lcm grows exponentially in `j` (RB120), so only `O_h(log T)` high levels plus `O_h(1)`
initial levels occur. The number of reduced h-X words of length `<=T` is
`O_h(T^{h+1})` (RB122), so the nonzero-E sector contributes `O_h((log T)^2)=o(T)` for each fixed h,
extending RB127.4 from `h<=4` to every fixed `h` (including `h=6`). The constant is not uniform in `h`.

## Route 3 — parity-law-like masks and a conditional exact-depth bound
**Parity-law-like separation (PROVED).** Call a reduced word `v` parity-law-like if `v=1` in both
infinite models `P_odd,P_even` of RB117/RB121. By RB121's bounded-trajectory proof this is
equivalent to `v=1` in every `A_m` with `m>|v|+5`. Consequently:
1. If a kernel word `w` of length `L` has first failure `J>L+1` and every realized level-`J` mask
   local word `v` (necessarily `|v|<=L`) is parity-law-like, then every such `v` is trivial in
   `A_{J+4}`, contradicting `w!=1` in `W_J`. Thus a high-level failure must realize a
   non-parity-law-like mask.
2. If `J>L+3`, RB128 forces strict mask refinement at `J` or `J-1`; combining gives a
   prefix-difference word `q` of length `<=2L-2` with exact last depth `J-2` or `J-3`.

This separates law-like masks (identity stable in both infinite parity models) from genuine
high-depth failure masks. It does not by itself bound the number of non-law-like masks at large h.

**Conditional consequence (PROVED UNDER HYPOTHESIS).** Assume `m(d)>=c d^{1+\eta}` for some
`c>0,eta>0`. For any kernel word `w` of length `L` at level `j`: if `j<=L+3`, then `j<=T+3`;
otherwise RB128 gives `m(j-3)<=2L-2`, so `j<=3+((2L-2)/c)^{1/(1+\eta)}`. Hence words of length
`<=T` can occupy only `O(T^{1/(1+\eta)})` levels. For each fixed `h`, the total number of reduced
h-X words of length `<=T` is `O_h(T^{h+1})`, so summing per-level log counts over those levels gives
\[
\sum_{j:\,\text{fixed }h}\log(1+|K_j^\alpha\cap B_T|)
\le O_h(T^{1/(1+\eta)}\log T)=o(T).
\tag{RB139.3}
\]
If `m(d)>=c^d`, the same argument gives `O_h((log T)^2)`. Neither hypothesis is proved (RB117 has
only linear `m(d)>=(d-1)/2`), and even fixed-h bounds with constants depending on `h` do not control
the `h=Theta(T)` sector, so B-G4 is not closed. No new explicit exponential family was built; the
RB118 fixed-point families remain covered by RB120's `o(R)` product-sum bound.

## Adversarial audit and status
1. **Persistence scope:** the size-2 mask argument uses only trivial levels before first failure;
   at the failure level itself singleton splitting is allowed and is why fixed low levels (`3,4`)
   still contribute `O(log T)` but no exponential lower bound is claimed for them.
2. **Exact action verification:** the recursion with diagonal `Y_j` reproduces the exact W2 census
   (`190` h=4, `4,420` h=6). Level-4/5 h=4 masks use CRT mod 35 and exact W3/W4 actions on
   `Omega_3` (210) / `Omega_4` (1,680); no claim is made beyond the enumerated mod-7 lifts and the
   residual 28 mod-35 classes.
3. **h=6 census:** the C enumeration is exact for mod-5 W1/W2 conditions; the directed counts
   `3,600`, `720`, `100`, `544` depend on the exact partition/adjacency classification. The
   nonadjacent pair cases can be law-like (`exact middle sum = 0`), so they are correctly left
   unresolved rather than claimed killed.
4. **Nonzero E:** the empty-mask argument requires `j>i_0(h)`; the finite initial levels and `o_m`
   divisibility cover only fixed `h`, and the `h`-dependent constants are not uniform. It does not
   address large `h` with `h>=|Omega_{i-1}|`.
5. **RB139.3 is conditional and fixed-h:** `m(d)>=c d^{1+\eta}` is open; no claim of `g_j` growth
   or of a uniform large-h product bound follows. Cross-parity stability was not used.
6. **Gate status:** B-G4 remains **GOAL**. Progress: conditional high-level h=4 classification
   (28 mod-35 law-like classes left), h=6 removal of `3,600/4,420` W2 mod-5 patterns plus fixed-h
   nonzero-E bound, and a rigorous parity-law separation criterion. No shared docs edited.
