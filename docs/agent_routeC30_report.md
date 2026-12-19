# Route C30 report: three attempts on C-MH2a via the C29 low-distance subset
Date: 2026-12-18. Scope: single-gate C-MH2a. Read only C29, C26, C23 reports and
the C-MH2a row of `docs/proof_ledger.md`. No shared docs edited. Light
single-threaded computation only (G4 exact data and existing C22/C23 outputs;
no G5 BFS recomputation, no G6+ search). Labels: **PROVED** / **PROVED UNDER
HYPOTHESES** / **COMPUTATIONAL** / **GOAL** / **FAILED ATTEMPT**.
## 1. Summary
1. **Attempt 1 (register b-weight scheduling + variance budget): NEW
   CONDITIONAL CRITERION, NOT CLOSED.** In the C29 register model let
   `rho(P)=#{b,B letters in P}`. Exact G4 data show every A4 element has a
   unique geodesic b-weight and the A4 histogram `{0:1,2:4,4:14,6:20,8:25}`
   equals exactly C23's one-coordinate excess histogram for `(1,v!=1)`
   (`{2:4,4:14,6:20,8:25}`, mean `6.000`). This supports a scheduling bound
   `excess <= |rho(P)-rho(Q)|+c_0`. Under a linear variance hypothesis
   `Var_{S_m}(rho)<=C 2^{m-4}`, the excess tail is explicit and summable;
   `S26/S27` fit if `c_0=2` and `C` stays near leaf variance. Neither the
   scheduling constant nor the variance bound is proved.
2. **Attempt 2 (subset/base/quotient optimization): NEW TRADEOFFS, NO
   CLOSURE.** Sizes 26 and 27 (absent from C29's table) maximize raw excess
   budgets (`0.480769`, `0.476852`) while keeping `eps_S<1/8`, with small
   density margins (`0.002111`, `0.005514`). The best allowed A5 subset
   (`k=646`) is no better in budget (`0.406637`) and has margin `0.000064`.
   Quotient bits cost `>=3` units of excess per unit density gain, worse than
   A4 leaf restriction (`~2.48`). No subset/base removes the all-n gap.
3. **Attempt 3 (probabilistic/obstruction): NO RIGOROUS OBSTRUCTION FOUND.**
   Sparse worst-case pairs (`E_6^*>=16`) have exponentially small probability
   in `S_{k-1}^2`, so they do not force average excess to diverge. A
   b-weight obstruction would require `Var(rho)` above the budgets below;
   none is available. Random padding trades mismatch for extra length and
   does not close the gate. No attempt closes C-MH2a unconditionally.
## 2. Attempt 1: b-weight scheduling and variance budget
**Register accounting from C29 — PROVED.** Each root letter appends one letter
to a section register before reduction: root `b/B` appends `a/A` to the
second register; root `a` appends `b` to the first and swaps; root `A`
appends `B` to the second and swaps. For a lifting word `W` of even root
parity with pre-reduction sections `P,Q`, `|W|=|P|+|Q|`; b/B letters appended
to sections come from root a/A letters, and a/A letters appended come from
root b/B letters. In particular `|W|>=d(u)+d(v)` (C22-5), and excess above
`|P|+|Q|` is controlled by register-schedule incompatibilities.
**Exact A4 geodesic b-weight data — COMPUTATIONAL.** A G4 BFS (4096 states,
single-threaded, using C22 group routines) tracking all b/B counts along
geodesic words gives: every A4 element has a unique geodesic b-weight; full
distribution `rho=0:1,2:4,4:14,6:20,8:25`, exactly matching C23's `(1,v!=1)`
excess histogram. For low-distance subsets:
- `S26` (cheapest 26): `rho` counts `0:1,2:4,4:11,6:10`, `mean d=8.30769`,
  `Var(rho)=2.67456`, `E|rho-rho'|=1.71598`;
- `S27` (`d<=10`): counts `0:1,2:4,4:12,6:10`, `mean d=8.37037`,
  `Var(rho)≈2.579`, `E|rho-rho'|≈1.717`;
- `S32`: counts `0:1,2:4,4:12,6:13,8:2`, `mean d=8.93750`,
  `Var(rho)=3.15234`, `E|rho-rho'|≈1.879`;
- `S39={d<=12}`: counts `0:1,2:4,4:14,6:16,8:4`, `mean d=9.48718`,
  `Var(rho)=3.25049`, `E|rho-rho'|≈1.915`.
The opposite one-coordinate `(u,1)` in C23 has mean `6.219`, so register
orientation matters; a proved template may need two orientation weights.
**Scheduling bound (SCHED) — GOAL.** For section words `P,Q` of `u,v`, one
expects a lift word with
` |W| <= |P|+|Q|+|rho(P)-rho(Q)|+c_0 ` (1)
for a small absolute `c_0` (diagonal C23 excesses `0,2,4`, mean `1.031`,
suggest `c_0≈2` or `4`; not proved). No finite template proving (1) was found.
**Conditional variance criterion — PROVED UNDER HYPOTHESES.** Assume (1) and,
for a subset `S` and all `m>=4`,
` Var_{S_m}(rho) <= C 2^{m-4}. ` (2)
Let `mu_m=E_{S_m}|W_m|`. Independent uniform sections give by Cauchy-Schwarz
`D_m:=E|rho(u)-rho(v)| <= sqrt(2 Var rho_m) <= sqrt(2C)2^{(m-4)/2}` (`m>=5`).
Hence the weighted excess tail is at most
` sum_{k>=5}(D_{k-1}+c_0)/2^k <= sqrt(2C)/(32(1-2^{-1/2})) + c_0/16
  = 0.106694 sqrt(2C) + c_0/16. ` (3)
For `c_0=2` and `C=v_4` (leaf variance):
| subset | base | budget `1-base` | Cauchy tail (3) | margin |
|---|---:|---:|---:|---:|
| `S26` | 0.519231 | 0.480769 | 0.371857 | 0.108912 |
| `S27` | 0.523148 | 0.476852 | 0.36750 approx | 0.10935 |
| `S32` | 0.558594 | 0.441406 | 0.39265 | 0.04876 |
| `S39` | 0.592949 | 0.407051 | 0.39710 | 0.00995 |
Using exact `D_4/32` at `k=5` and (2) only for `m>=5` replaces the tail
coefficient by `0.07544 sqrt(2C)`, giving margins `0.1277` (`S26`) and
`0.0298` (`S39`). Sensitivity: with `c_0=4`, `S39` fails and `S26` is
borderline (`0.4969>0.4808`); with `c_0=2`, `S39` tolerates only
`C<~1.07 v_4` in the uniform version, while `S26` tolerates `C<~2.08 v_4`.
**Why (2) is nontrivial.** Ignoring constants, a parent has
` r_par ≈ (l_1-r_1)+(l_2-r_2),  l_par-r_par ≈ r_1+r_2+|r_1-r_2|
  = 2 max(r_1,r_2). ` (4)
The `max` can amplify tail fluctuations; a crude `Var(max)<=2Var` bound gives
factor `8` two-step variance growth, too large for (2). Monte-Carlo recursion
diagnostics (`m=5..7`, 3000 samples, **not proof**) gave
`Var(rho_m)/2^{m-4}` around `1..4`, compatible with small `C`. Both (1) and
(2) remain **GOAL**.
## 3. Attempt 2: optimized subset/base/quotient tradeoffs
All arithmetic is exact from A4/A5 distance histograms (and G4 weights above);
labels **COMPUTATIONAL**.
| A4 subset | `|S|` | mean `d` | base | budget | `eps_S` | margin `1/8-eps` |
|---|---:|---:|---:|---:|---:|---:|
| cheapest 26 | 26 | 8.30769 | 0.519231 | 0.480769 | 0.122889 | 0.002111 |
| all `d<=10` | 27 | 8.37037 | 0.523148 | 0.476852 | 0.119486 | 0.005514 |
| cheapest 32 | 32 | 8.93750 | 0.558594 | 0.441406 | 0.104167 | 0.020833 |
| `d<=12` | 39 | 9.48718 | 0.592949 | 0.407051 | 0.086329 | 0.038671 |
| all 64 | 64 | 11.53125 | 0.720703 | 0.279297 | 0.041667 | 0.083333 |
The minimum admissible size is `|S|=26` (`|S|=25` gives `eps=0.12642>1/8`).
`S26/S27` maximize budget but have density margins ~10x smaller than `S39`;
any positive margin suffices if the Markov gap is uniform, but tiny margins
are fragile.
**A5 base.** For `A_n≅A_5^{2^{n-5}}`, `eps_S=1/24+(1/32)log_2(4096/|S|)`;
`eps<1/8` requires `|S|>=646`. From C22's A5 histogram: `k=646` has
`mean d=18.9876`, base `0.593363`, budget `0.406637`, margin `0.000064`;
`k=700` base `0.600625`, budget `0.399375`; `k=1500` base `0.674`, budget
`0.326`; all 4096 base `0.801346`, budget `0.198654`. A5 is no better and has
longer leaf words (up to `d=22` in cheapest 646), so variance is not smaller.
**Quotient bits and centralizer cosets.** Including odd-level quotient bits
through level `M` gains density `2^{-m}` per level and costs the C29 local
heuristic terms `2^{-j-2}+2^{-2j-1}` (`m=2j+1`): cumulative `(gain,cost)` are
`M=5:(0.03125,0.09375)`, `M=7:(0.039062,0.132812)`,
`M=9:(0.041016,0.150391)`, ratio `>3`. Restricting A4 leaves 64->26 costs
density `0.08122` and gains budget `0.20147` (ratio `2.48`), strictly better.
The extra centralizer coset `U_4^1=a^2A_4` has mean `11.625>11.53125` (C26),
so full coset mixing does not lower the base mean. No mixed choice helps.
## 4. Attempt 3: probabilistic and obstruction checks
1. **Sparse worst cases do not obstruct the average.** C23's `E_6^*>=16`
   witness `(w_5,1)` is one pair among `|A_5|^2` with one identity coordinate.
   In `S_{k-1}^2` any fixed small bad set has probability
   `O(|S|^{-2^{k-5}})`, exponentially small; thus worst-case escalation does
   not force average `e_k^S` to grow.
2. **Second-moment/Markov.** Markov on uniform `S_n` needs a uniform gap
   `mu_n<=(1-delta)2^n`; Chebyshev adds `Var<=o(2^{2n})` and does not relax
   the mean threshold. Attempt 1 is its quantitative version: if (1),(2) hold
   with constants fitting the table, `mu_n/2^n<1-delta` uniformly and Markov
   gives a constant fraction of `S_n` in `L_R`, closing C-MH2a.
3. **Random padding — GOAL.** Inserting `aA` or `bB` in a root word changes
   root b-weight by `0` or `2` at cost `2`, so low b-weights can be raised to
   reduce pair mismatch. Average padding cost is same order as mismatch;
   hard normalization over all `|S|^N` elements is linear in `N` due extreme
   leaves. No rigorous bound was obtained.
4. **Obstruction — FAILED ATTEMPT.** A contradiction would need
   `Var(rho_m)` above the table thresholds or a separate invariant lower
   bound. At level 4 `E|rho-rho'|≈1.7-1.9`; CLT-type `sqrt(N)` growth with
   leaf variance `~2.6-3.3` is compatible with the conditional budgets, not
   an obstruction. No positive-density obstruction was proved.
## 5. Status and audit
- **PROVED:** register accounting; conditional criterion (2)-(3); exact
  density/budget formulas and tradeoff comparisons.
- **COMPUTATIONAL:** A4 geodesic b-weight uniqueness and histogram, exact
  match with C23 `(1,v!=1)` excess; subset variances/mismatches; A5 subset
  arithmetic; Monte-Carlo diagnostics (not used in any proof).
- **PROVED UNDER HYPOTHESES / GOAL:** proving (1) with explicit small `c_0`
  and (2) with `C` inside table thresholds closes C-MH2a via C29+Markov.
  Neither hypothesis is proved.
- **GOAL / NOT CLOSED:** all-n template `c_0`, variance bound (2), padding
  concentration, obstruction, C-MH2a closure.
- **Audit caveats:** (i) `rho` is total b/B letter count, not the exponent
  sum `beta`; C23 beta ranges are a different statistic. (ii) `(u,1)` and
  `(1,u)` excesses differ in C23, so orientation weights may be needed.
  (iii) Cauchy tail constants are conservative; exact `D_4` improves margins.
  (iv) Monte-Carlo recursion is finite-sample noise only. (v) No shared docs
  edited; no G5 BFS or G6+ search run.
