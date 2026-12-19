# Route B37 report: class-splitting witnesses, conditional D_f criteria, and small automata shells
Date: 2026-12-18. Scope: Route B after B36. No shared docs edited. New files: this report and the light single-threaded script `scripts/routeB37_shell_check.py`.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.

## Executive summary
1. **RB129 (PROVED UNDER HYPOTHESES): weaker sufficient criterion for `D_f(R)=o(R)`.** Class splitting at level `D`, radius `R` gives `u,v` of length `<=R` conjugate in `W_{D-1}` but not `W_D`. Any conjugator `t` yields nontrivial `k in K_D` of length `<=2|t|+2R`. Under `SCP(C)` (`|t|<=CR`) this gives `g_D<=2(1+C)R` and `D_f(R)<=floor(8(1+C)R+4)`, sharpening RB126's `+5` by one. If also `g_j>=phi(j)` with `phi(j)/j -> infinity`, then `D_f(R)<=phi^{-1}(2(1+C)R)=o(R)`; e.g. `g_j>=c j^{1+eps}` gives `O(R^{1/(1+eps)})=o(R)`. Exponential girth is sufficient but not necessary once `SCP(C)` is assumed.
2. **Route 1 obstruction (PROVED):** RB117/RB128 alone cannot give a sublinear (or unconditional) `D_f` bound. RB128 changes only the high-level threshold to `J>L+3`; worst-case first-failure and exact-depth bounds remain linear. Even the ideal short-witness bound `g_D<=2R` gives only `D<=8R+4`. Without a conjugator-length bound, `|t|` can be arbitrarily long; B35's `R=8` splitting with `g_4>20` refutes short-kernel-only reasoning. Missing inputs: a conjugator-length bound and superlinear separation (or a direct class-splitting sparsity theorem).
3. **RB130 (PROVED UNDER HYPOTHESES / using exact B35 data): quantitative SCP constant lower bound.** If `SCP(C)` holds at `R=8` for pairs conjugate in `W_3`, then B35's `f_{W_4}(8)=1107>913=f_{W_3}(8)` and `g_4>20` (hence `g_4>=21`) force `16(1+C)>=21`, i.e. `C>=5/16`. Thus any universal SCP constant satisfies `C>=5/16`.
4. **Route 2 (COMPUTATIONAL): Basilica group small diagonal shell ratios `>1`.** Exact permutation computations for `a=(1,b)sigma`, `b=(1,a)` (2-state binary automaton, known exponential group growth) give `f(6)=11, f(8)=13` at depth 3 (ratio `13/11=1.1818...`) and `f(8)=45, f(10)=51` at depth 4 (ratio `51/45=1.1333...`). This is finite-depth only; no asymptotic uniform `p>1` or positive-density ratio is proved. The cyclic adding machine has ratio `(4d+5)/(4d+1)>1` for all `d>=5`, yet polynomial growth and ratio tending to `1`, so ratio `>1` alone is not an exponential shell certificate.
5. **Gate status:** B-G1, `D_f(R)=o(R)`, RB53.2, and an asymptotic finite-state exponential shell counterexample remain **GOAL**.

## Route 1: class-splitting witness reduction and conditional criteria
Let `f_W(R)` be the number of `W`-conjugacy classes meeting the radius-`R` ball. If `f_{W_D}(R)>f_{W_{D-1}}(R)`, then because `W_D -> W_{D-1}` maps the radius-`R` ball onto the radius-`R` ball, some `W_{D-1}`-class splits: there are reduced words `u,v` of length `<=R` conjugate in `W_{D-1}` but not `W_D`. Choose a conjugator `t` in `W_{D-1}` and lift to `W_D`. Then
\[
k:=\tilde t\,\tilde u\,\tilde t^{-1}\tilde v^{-1}\in K_D,\qquad k\ne1,\qquad |k|\le 2|t|+2R. \tag{B37.1}
\]
This reduction is unconditional. Consequences:
- **Unconditional conditional-on-`m` bound.** If the chosen conjugator has length `m`, then `g_D<=2m+2R`; RB117.2 (`g_D>=ceil((D-4)/4)`) gives `D<=8m+8R+4`. Without an `R`-dependent bound on `m`, no unconditional upper bound on `D_f(R)` follows.
- **Sharpened SCP upper bound (PROVED UNDER HYPOTHESES).** Under `SCP(C)`, take `m<=CR`; then `g_D<=2(1+C)R`, hence `D_f(R)<=floor(8(1+C)R+4)` (B37.2). This improves RB126's `8(1+C)R+5` by `1` by using RB117's exact girth output instead of passing through `D_delta((1+C)R)`.
- **RB129 superlinear criterion (PROVED UNDER HYPOTHESES).** Assume `SCP(C)` and `g_j>=phi(j)` for large `j`, with `phi(j)/j -> infinity` (not necessarily monotone). Any splitting level `D` obeys `phi(D)<=2(1+C)R`. Given `eps>0`, choose `M` with `phi(j)>=M j` for `j>=J_M`; then `D<=max(J_M,2(1+C)R/M)`, so `D_f(R)/R<=eps` eventually. Hence `D_f(R)=o(R)`. If `g_j>=c j^{1+eta}` (`eta>0`), then explicitly `D_f(R)=O(R^{1/(1+eta)})=o(R)` (B37.3). Thus B-G2's exponential girth target is stronger than needed for this route.

**Why RB117/RB128 alone stop here (PROVED as an obstruction).** RB117 gives only `g_j>=ceil((j-4)/4)`; RB128 forces high-level mask refinement once `J>L+3` but leaves both `J<=4L+4` and `m(d)>=(d-1)/2` unchanged (B36). Hence the known first-failure/girth input is linear and cannot make `phi(j)/j -> infinity`. Moreover, B35's exact `R=8` data have `f_{W_4}(8)>f_{W_3}(8)` while `g_4>20>16=2R`, so a split need not produce a kernel word of length `<=2R`; a long conjugator `t` is essential. The missing inputs are: (i) an `R`-dependent conjugator bound `m<=M(R)` (`SCP(C)` is the simplest, though `M(R)=o(R)` alone would not suffice with linear girth), and (ii) superlinear `g_j` (or an independent theorem that splitting depths are sparse). Neither is proved in the B32-B36 corpus.

## Route 2: small finite-state automata shell checks
We tested the 2-state binary Basilica automaton group `a=(1,b)sigma`, `b=(1,a)`, whose exponential growth is a known group property (not inferred from finite quotients). At depth `d`, states are expanded recursively into exact permutations of the `2^d` leaves; `scripts/routeB37_shell_check.py` does exact BFS in generators and inverses to radius `R`, and counts conjugacy classes meeting the ball by BFS under conjugation by generators and inverses. No approximation or sampling is used.

| depth `d` | `|B_{2d}|` | `f_{G_d}(2d)` | `|B_{2d+2}|` | `f_{G_d}(2d+2)` | ratio |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 2 | 1 |
| 2 | 8 | 5 | 8 | 5 | 1 |
| 3 | 54 | 11 | 64 | 13 | `13/11 = 1.1818...` |
| 4 | 988 | 45 | 2060 | 51 | `51/45 = 1.1333...` |

Thus Basilica quotients show diagonal shell class growth `>1` at finite depths `d=3,4` in an exponential-growth 2-state automaton group, in contrast with saturated lamplighter quotients `Q_5,...,Q_{10}` (B33/B35). However, `d=3,4` are finite computations; they prove neither `liminf f(2d+2)/f(2d)>1` nor positive-density shell growth. They are a computational candidate, not an asymptotic counterexample or proof of RB53.2.

**Polynomial-growth control example (PROVED).** For the adding machine (`C_{2^d}` quotient of the 1-state binary odometer), the group is abelian, so conjugacy classes are singletons. When `4d+1<=2^d` (all `d>=5`), the radius-`R` ball contains exactly `2R+1` powers until wrap-around, hence `f_{G_d}(2d)=4d+1` and `f_{G_d}(2d+2)=4d+5`. The ratio is `>1` for every `d>=5` but equals `1+4/(4d+1)->1`; class count is polynomial. Thus finite-depth ratio `>1` is not by itself an exponential-shell counterexample; uniform `p>1`, positive-density growth, or an exponential-rate lower bound is required.

## Route 3: B35/B36 data and SCP consequences
1. **B37.4 SCP constant lower bound (PROVED; data from B35).** Assume `SCP(C)` at radius `8` in `W_3`. From `f_{W_4}(8)>f_{W_3}(8)`, choose `u,v` length `<=8` conjugate in `W_3` but not `W_4`, and a conjugator `t in W_3` of length `<=8C`. Lifting gives nontrivial `k in K_4` of length `<=16C+16=16(1+C)`. Since B35/B14 gives `g_4>20`, i.e. `g_4>=21`, we get `16(1+C)>=21`, so `C>=5/16=0.3125`. In particular `SCP(C)` is false for every `C<5/16` (at `R=8`), while `C` around `0.5` remains compatible with the current girth interval `[21,27]`. This is a necessary condition, not a proof of SCP at any constant.
2. **Why known one-/two-step mechanisms do not give linear `D_f`.** RB115 support-size splitting adds classes at level `j` only when `2L_j+2<=R` (with `L_j` the exponential order parameter). By RB120 this holds for only `O(log R)` levels, although the summed number of new classes over those levels is `Theta(sqrt R)`. Thus RB115 can explain many classes at few depths, not splitting at `Theta(R)` distinct depths. Likewise a single-level jump such as `R=8` at depth `4` contributes one to `D_f`; linear `D_f` requires control of `Theta(R)` distinct depths, for which RB114 currently allows exponentially many distinct kernel words and imposes no linear count bound.
3. **Consecutive-level audit.** B35's `D_delta(8)=3` versus `D_f(8)>=4` shows that girth-controlled levels do not control the next class-splitting level. The RB126 `+5` bound remains valid but is superseded by (B37.2) under the same hypothesis.

## Adversarial audit and status
1. **SCP(C) is unproved.** RB129, (B37.2), and (B37.4) are conditional on SCP (except the conditional-`m` identity (B37.1), which is unconditional). No claim is made that SCP holds at any finite `C`.
2. **Superlinear girth is unproved.** RB117 gives only linear `g_j`; RB128 does not improve it. Criterion (B37.3) is a conditional partial implication, not a B-G1 closure.
3. **Basilica data scope.** Counts `(11,13)` and `(45,51)` are exact finite permutation computations at depths 3 and 4. Known exponential growth of the infinite Basilica group is cited, not proved here; finite-depth ratios do not establish an asymptotic shell theorem.
4. **Adding-machine check.** Its ratio `>1` is rigorous but tends to `1`; it warns against overinterpreting ratio `>1`.
5. **B35 data use.** (B37.4) relies on exact B35/RB126 values `f_{W_3}(8)=913`, `f_{W_4}(8)=1107`, and `g_4>20`; no independent B13/B14 recomputation was done.
6. **Computation cost.** `scripts/routeB37_shell_check.py` is single-threaded, exact, runs in a few seconds under `nice -n 10`, and uses no heavy BFS on the alternating tower.

**Gate status after B37:** B-G1 / `D_f(R)=o(R)` / RB53.2 / asymptotic finite-state exponential shell counterexample remain **GOAL**. New proved/conditional items: RB129 conditional superlinear-girth criterion; (B37.2) `+4` sharpening; (B37.4) `C>=5/16`; computational Basilica shell ratios `>1` at depths 3 and 4.
