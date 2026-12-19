# Route B38 report: B-G2 superlinear kernel girth and D_delta upper bound

Date: 2026-12-18. Scope: Route B after B36, single-gate hourly task, conservative budget. No shared docs edited. Only this report was written; light single-threaded inline Python BFS was run (no files). Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.

## Executive summary

1. **No closure.** No superlinear or exponential lower bound on `g_j`, no `D_delta(R)=o(R)` or `O(log R)`, and no tightening of `g_4 in [21,27]`, `g_5 in [21,35]`, `g_6 in [21,243]` was obtained. Three distinct attempts were made; the exact obstructions are isolated below.
2. **Exact-depth refinement (PROVED).** The constant-chain branch of RB117 improves to `|q|>=d-2` via RB121 stability, but the strict-decrease branch gives a prefix of length `<=|q|-1` of exact last depth `d-1` or `d-2`. The resulting dichotomy still inductively caps the bound at `m(d)>=(d-1)/2`; it does not yield superlinear `m(d)`. Consequently RB117 (`J<=4L+4`), RB117.2 (`g_j>=ceil((j-4)/4)`), and RB117's `D_delta(R)<=8R+5` are unchanged.
3. **D_delta implication (PROVED, qualitative).** Since RB107.3 gives `D_delta(R) <= max{j:g_j<=2R}`, any superlinear lower bound `g_j/j -> infinity` already implies `D_delta(R)=o(R)` (without a rate), and exponential `g_j>=c^j` implies `D_delta(R)=O(log R)`. Thus a direct `o(R)` proof must essentially supply the same kind of lower bound; no independent deficit argument was found.
4. **Independent exact-depth computation (COMPUTATIONAL).** A tuple-state BFS using the RB113.3 coordinate rules reproduces the B34 table `m(1..6,8)=1,2,4,7,14,12,26`, finds no depth 7 or depths 9..13 at radius 28 in the exact 14-coordinate prefix action, and gives the per-target-pair minima through `d=6` (new light diagnostic). The observed values are consistent with linear growth, so superlinear `m(d)` cannot be assumed.
5. **Attempts 1-3.** (1) `h`-decomposition/local lcm persistence: fixed small `h` reduces to local identities, but `h=4` late refinement and `h>=6` remain; no modulus-divisibility lemma for local words with `>=4` X letters. (2) Exact-depth/refinement: reduces to `m(d)`, capped at slope `1/2`. (3) Exact girth: structural exclusions route all potential `K_4` witnesses of length `<=26` and `K_5` witnesses of length `<=34` to `h>=6`, where light enumeration cannot decide.

## Attempt 1 — h-decomposition and local lcm persistence

Let `w` be a reduced kernel word in `K_j`, length `L`, first failure `j`, with `h` X-type letters. For each trivial level `l=2,...,j-1`, the hit-block partition `P_l` of the `h` positions has blocks of size `>=2` (singleton obstruction RB117), and `P_{l+1}` refines `P_l`.

**Fixed small h (analysis).**
- `h=0`: pure Y requires `Lambda_{j-1}|exponent`, hence `L>=Lambda_{j-1}` (exponential in `j`).
- `h=2`: RB123 proves `L>=Lambda_{j-1}+2` exponential in `j`; nothing new.
- `h=3,5`: only level 2 (RB124).
- `h=4`: at all trivial levels the partition of 4 positions has blocks of size `>=2`, hence is either one 4-block or two 2-blocks; it can split at most once before failure. If `E!=0`, untouched-mask identity forces `lcm_{m=6}^{j+3}o_m | E`, giving `j=O(log L)` (RB127). If `E=0`, then (i) after a split to two pairs, each pair local word has two X letters and RB123's local lemma forces its internal exponent to be divisible by `lcm` of `o_m` over the persistence interval; an early split therefore makes `L` exponential in the interval length; (ii) a late split or persistent 4-block has local word identity in many `A_m`, but this local word may be law-like on all `A_m` and fail only through mask refinement. That residual case is exactly an exact-last-depth problem for a prefix difference `q` (see Attempt 2). B36's 66/190 fixed-hit exclusion does not close the 124 fixed-hit patterns.
- `h>=6`: at `h=6` a supported 3-orbit consumes six positions (RB127), and RB124 retains 4,420 `W_2`-trivial mod-5 patterns; no `W_2`/`W_3` classification for `h>=8` was attempted. RB122 gives only `exp(O(h log T))` words of length `<=T` in fixed `h`; for `h=Theta(T)` this is exponential in `T`.

**Obstruction.** A rigorous superlinear bound through this route needs either (a) a modulus-divisibility theorem for local words with `s>=4` X letters analogous to RB123.1, or (b) a genuine lower bound on exact-last-depth refinement time for `h=4` and arbitrary `h>=6`. Neither follows from known local identities; large `h` counting does not control the product-sum over `O(T)` levels.

## Attempt 2 — exact-depth, mask refinement, and D_delta

**Exact-depth dichotomy (PROVED).** Let `q` of length `L` have exact last depth `d>=2` for `(eps,eta)`, with nested hit-chain `S_1 superset ... superset S_{d+1}` as in RB117. If `S_{d-1}=S_d=S_{d+1}`, the local word `v=L_S(q)` (`|v|<=L`) maps `eps` to `eta` in `A_{m_{d-1}}=A_{d+3}` but not in `A_{m_{d+1}}=A_{d+5}`. These moduli have the same parity; RB121 stability (`m,m'>|v|+5`) forces `d+3<=|v|+5`, i.e.
\[
L\ge |v|\ge d-2. \tag{RB138.1}
\]
Otherwise a strict decrease at `j in {d,d+1}` produces a prefix of length `<=L-1` with exact last depth `j-2 in {d-2,d-1}`. Thus
\[
m(d)\ \ge\ \min\bigl(d-2,\ 1+m(d-1),\ 1+m(d-2)\bigr). \tag{RB138.2}
\]
Induction gives only `m(d)>=(d-1)/2`: the `1+m(d-2)` branch has slope `1/2`, and the `1+m(d-1)` branch has slope at most `1`. This recovers the RB117 bound and isolates the strict-decrease chain as the sole obstruction to superlinearity.

**Refinement consequence.** By RB128, if `J>L+3`, the mask partition strictly refines at `J-1` or `J`, producing `q` of length `<=2L-2` with exact last depth `d in {J-3,J-2}`. Hence any lower bound `m(d)>=phi(d)` with `phi(d)/d -> infinity` yields `L >= phi(J-3)/2 - O(1)`, i.e. superlinear `g_j`; to get `D_delta=O(log R)` one needs `phi(d)` exponential. No superlinear `phi` is known; (RB138.1)-(RB138.2), the cross-parity difference at length 8 (`[X,Y]^2`, RB121), and the possibility of law-like local words each block the linear-to-superlinear step.

**Computational exact-depth diagnostic.** Using the coordinate rules (RB113.3) on the prefix-closed truncated tuple action (`D=8` for per-pair values, `D=14` for `d<=13`), single-threaded BFS gave:
- all pairs combined: `m(1..6,8)=1,2,4,7,14,12,26`; no depth 7 or 9..13 at radius 28 (matches B34's radius-30 truncated result; radius 28 is exact for tested states).
- per-target-pair minima through `d=6` (lengths): `(0,0): 2,4,5,9,15,14`; `(0,1): 1,3,4,8,14,13`; `(1,0): 1,3,4,8,14,13`; `(1,1): 2,2,5,7,15,12`.
These are **COMPUTATIONAL** finite diagnostics, not lower bounds for large `d`. They show `m(d)` is nonmonotone and still of size `~3d` at `d=8`, so a superlinear `m(d)` claim would require a genuinely new mechanism.

**D_delta consequence (PROVED upper-bound logic).** Since drops in the deficit at depth `j` require `g_j<=2R` (RB107.3), `D_delta(R)<=max{j:g_j<=2R}`. If `g_j/j -> infinity`, then for every `eps>0`, `g_j>2R` for all `j>=eps R` and large `R`, so `D_delta(R)=o(R)` qualitatively (no rate). If `g_j>=c^j` then `D_delta(R)=O(log R)`. The converse is not claimed (deficit need not drop merely because `g_j<=2R`). No independent direct deficit estimate improving RB117 was found.

## Attempt 3 — exact small girth and implications

Current intervals (RB107/RB112/RB121/B35): `g_4 in [21,27]`, `g_5 in [21,35]`, `g_6 in [21,243]`; exact values open. Structural exclusions already proved:
- Any `K_4` witness of length `<=26` must have `h>=6` or be pure-X: `h=2` needs `L>=Lambda_3+2=37`; `h=4` needs `W_3`-triviality, whose minimum reduced length is 39; `h=3,5` occur only at level 2; pure Y has no level-4 kernel (`o_8=7` divides `ord(Y_3)=35`); pure X powers give level 2 (`X^3`), level 3 (`X^9`), and level 4 (`X^{27}`), so none of length `<27`.
- Any `K_5` witness of length `<=34` must have `h>=6`: `h=2` needs `>=37`; `h=4` needs `>=39`; `h=3,5` only level 2; pure Y first achieves level 5 at `Y^{35}` (length 35).
- `h=0` and `h=2` sectors are exponential in level; `h=4` and `h>=6` are the open bulk.

A light exact search over `h>=6` reduced words of length 21..26 in `W_4` or 21..34 in `W_5` was not attempted: even at `h=6` the `W_2`-trivial mod-5 class has 4,420 patterns, and `W_3`/`W_4` mask and local `A_7,A_8` tests on all signs/exponent compositions up to length 34 are far beyond a conservative single-threaded budget; `h>=8` is unclassified. Thus no interval tightening is claimed.

**Asymptotic implication.** Even exact determination of `g_4,g_5,g_6` would not by itself give asymptotic superlinearity; the low values `>20` are far below the exponential prime-power caps `g_j<=L_j` and consistent with linear growth. Conversely, any proof of `g_j>=c^j` or `g_j>=j^{1+eps}` would immediately feed into RB117's exact-depth/refinement engine only if it comes with improved `m(d)` or a substitute for the strict-decrease chain.

## Adversarial audit and status

1. **No overclaim on `m(d)`.** RB138.1 is proved only in the constant-chain case; RB138.2 is a conditional recurrence, and its induction yields only the old linear bound. The BFS numbers are finite diagnostics on prefix-closed truncations (`D=8` radius 20 for per-pair `d<=6`; `D=14` radius 28 for `d<=13`), not asymptotic statements.
2. **Truncation exactness.** The RB113.3 action on the first `D` coordinates is closed, so distances to truncated states are exact; however the radius cap only excludes depths whose minimal length exceeds 28, and gives no lower bound beyond that.
3. **h=4 analysis scope.** Early-split lcm persistence uses RB123 for pair blocks; the persistent 4-block/late-split case can evade length growth if the local word is law-like on all `A_m`, so the reduction to exact-depth is not a proof of exponential `h=4` kernels. The centralizer/fixed-point exclusions of RB127 apply only where hypotheses apply.
4. **Large-h and large-h counting.** RB122 is a global count, not a product-sum bound; no assertion is made about `h=Theta(T)`.
5. **D_delta logic.** Only the implication from girth to `D_delta` is proved; the converse fails as a formal implication because RB107 gives a necessary, not sufficient, condition for a deficit drop.
6. **Gate status.** B-G2 remains open: `g_j` superlinear/exponential, `D_delta=o(R)`/`O(log R)`, and exact `g_4,g_5,g_6` are all **GOAL**. No shared docs were edited; only this report was created.
