# Route C32 report: three attempts on C-MH2a via the C30 conditional criterion
Date: 2026-12-18. Single-gate C-MH2a. Read only C30, C29, C26 reports and the
C-MH2a row of `docs/proof_ledger.md`. No shared docs edited; one light G4 BFS
and small finite computations only (no G5+ BFS, no scripts left behind).
Labels: **PROVED** / **PROVED UNDER HYPOTHESES** / **COMPUTATIONAL** /
**GOAL** / **FAILED ATTEMPT**.

## 1. Summary
1. **Attempt 1 (scheduling bound): PARTIAL, NOT CLOSED.** Proved a signed
   b-exponent invariant for even-root-parity register lifts, giving a genuine
   obstruction to SCHED on unrestricted reduced pairs. An exhaustive free-word
   BFS through root length 11 (`74,057` even-parity section pairs) found no
   residual excess above `c0=2`, and G4 confirms `rho(parent)=chi1+chi2` on all
   64 `A4` elements. No proof for all `m` or all `A_{m-1}^2` was obtained.
2. **Attempt 2 (variance recurrence): PARTIAL / DIAGNOSTIC, NOT CLOSED.**
   Derived the exact ideal recursion and its two-step max form
   `Var(rho_m)=8 Var(max(R,R'))`. Exact finite iteration to `m=12` under the
   *unproved* ideal recursion gives normalized `Var(rho_m)/2^{m-4}` about
   `2.5-2.9` for `S26/S27` but rising from `3.25` to `9.94` for `S39`, above
   the C30 `~3.5` threshold. This is not an actual counterexample: the
   idealization already misses C23's exact level-5 mean by `0.444`.
3. **Attempt 3 (alternative budget/obstruction): NO CLOSURE.** Proved
   `c0>=2` is necessary for unrestricted reduced pairs (witness `(a,1)`), but
   this witness is not in `A_{m-1}`. At level 5 the average excess above
   `E|rho-rho'|` is only `0.44385<1`, so pointwise `c0=2` is loose on average;
   no rigorous averaged scheduling or variance obstruction was proved.

## 2. Attempt 1: register scheduling (SCHED)
Use the C29/C30 register model. For a root word `W` track physical sections
`(X,Y)`, starting `(1,1)`. Right-appending root letters gives
`b:(X,Y)->(X,Ya)`, `B:(X,Y)->(X,YA)`,
`a:(X,Y)->(Yb,X)`, `A:(X,Y)->(Y,XB)` (free reduction at each step).
Even root parity means an even number of `a/A` letters.

**Signed exponent invariant — PROVED (free wreath recursion).** Pair the
`a/A` occurrences consecutively as `(1,2),(3,4),...`; each pair starts and ends
at even root orientation. Root `b/B` letters append only `a/A` and do not
affect b-exponents. The four pair types contribute to signed b-exponents
`beta_b=#b-#B` in `(X,Y)` as:
- `aa`: `(+1,+1)`;
- `AA`: `(-1,-1)`;
- `aA`: `(0,0)` (both letters land in the same register and cancel in
  exponent, although intervening letters can obstruct free cancellation);
- `Aa`: `(0,0)`.
Hence every even-parity lift satisfies `beta_b(P)=beta_b(Q)` over the free
group (and modulo the b-abelianization in finite `G_k`). Consequently a
reduced pair such as `(1,bb)` (`beta_b=0` vs `2`) is not liftable at all,
even though `rho(P)+rho(Q)=2` is even. This shows parity of total `rho` is not
the only obstruction. For `P,Q` reduced geodesics of `A_{m-1}` elements both
signed exponents are zero, so the invariant is vacuous on `A_{m-1}^2`.

**Lower bound `c0>=2` for unrestricted reduced pairs — PROVED.** Target
`(a,1)` has length sum `1`, `rho` difference `0`. A root word of length `<=2`
with even a/A parity is either: no `a/A` (writes only into `Y`), or one of
`aa,aA,Aa,AA`, whose reduced sections are `(b,b),(1,1),(1,1),(B,B)`. None is
`(a,1)`. The word `abA` gives sections `(a,1)` (relation `abA=(a,1)`) at
length `3`, i.e. excess `2`. Thus any pointwise bound needs `c0>=2`.
Caveat: `a` is not in `A_{m-1}`, so this does not force `c0>=2` on `A^2`.

**Exhaustive free-word diagnostic — COMPUTATIONAL.** BFS over all reduced root
words `W` over `{a,A,b,B}` up to length 11, with free-reduced sections,
recorded `74,057` distinct even-parity pairs `(P,Q)`. For every recorded pair,
`L - (|P|+|Q|+|rho(P)-rho(Q)|) <= 2`, with maximum 2 attained (e.g.
`(baaB,1)` has base `6`, minimum length `8`). Many small pairs absent from
the BFS are excluded by `beta_b(P)!=beta_b(Q)`. This supports `c0=2` for short
free pairs satisfying the invariant, but is neither an all-length statement
nor aware of Basilica reduction relations.

**G4 base check — COMPUTATIONAL.** Rebuilding `G4` (`|G4|=4096`, distances and
unique geodesic b-weights), the unique abelian index-4 subgroup of `N4`
matching C29/C30 has 64 elements and joint `(length,rho)` distribution
`(0,0):1,(6,2):4,(8,4):9,(10,4):3,(10,6):10,(12,4):2,(12,6):6,(12,8):4,`
`(14,6):4,(14,8):12,(16,8):9`. Its distance/rho histograms reproduce C29/C30
exactly. For all 64 elements, with sections `(u,v)` in `G3` having unique
lengths `l_i` and weights `r_i`, one has `rho(g)= (l1-r1)+(l2-r2)` exactly;
the lift distance excess `d4(g)-l1-l2` takes only `0,2,4`. This verifies one
level of C30 eq. (4), not all levels.

**Status — GOAL.** No induction proving SCHED for all `m` (or all
`A_{m-1}^2`) was found. The unresolved step is controlling `a/A` word order
and repeated orientation stalls without accumulating extra b/B pairs.

## 3. Attempt 2: variance recurrence and moments
Let `chi=l-rho`. Under the exact idealization of C30 eq. (4),
`r_m=chi_{m-1}^{(1)}+chi_{m-1}^{(2)}` and
`chi_m=2 max(r_{m-1}^{(1)},r_{m-1}^{(2)})` for independent sections.
Eliminating `chi` gives the exact two-step relation
`r_m = 2 max(R1,R2)+2 max(R3,R4)` with four iid copies of `r_{m-2}`, hence
`Var(r_m)=8 Var(max(R1,R2))`. The crude bound
`Var(max(R,R'))<=2 Var(R)` is far too weak; a normal approximation gives
`Var(max)~0.6817 Var`, i.e. two-step factor `~5.45>4` and superlinear
`Var/2^{m-4}` growth. A rigorous upper bound or lower bound was not proved.

**Exact finite iteration of the ideal recursion — COMPUTATIONAL.** Base joint
distributions are exact from the G4 check above; `S26/S27/S39` are taken from
C30. Values of `C_m:=Var(rho_m)/2^{m-4}`:

| subset | m=4 | m=6 | m=8 | m=10 | m=12 |
|---|---:|---:|---:|---:|---:|
| `S26` | 2.675 | 2.584 | 2.540 | 2.516 | 2.489 |
| `S27` | 2.579 | 2.556 | 2.631 | 2.727 | 2.848 |
| `S39` | 3.250 | 3.848 | 5.075 | 7.029 | 9.939 |

For `S39`, two-step variance ratios are `~5.54,5.66`, matching the max-normal
factor `~5.45`; `S26/S27` remain near factor 4. Under C30's Cauchy tail budget
(`c0=2`), the allowed constants are roughly `5.56` (`S26`), `5.44` (`S27`),
`3.5` (`S39`), so the ideal recursion would rule `S39` out already by `m=12`
while keeping `S26/S27` viable. It does **not** prove actual `Var` behavior.

**Why the idealization is not an actual proof — AUDIT.** C23/C29 give exact
mean level-5 excess `e5^00=2.58056640625`. From the G4 distribution,
`E|rho-rho'|` on uniform `A4` is `2.13671875`, so the mean overhead above
`|rho-rho'|` is `0.44384765625`, not a bounded `o(1)` term. Extra scheduling
letters can alter both `length` and `rho`, so the ideal recurrence is only a
diagnostic. Moreover C30's hypothesis is an upper bound; failure of the ideal
model would not refute variance `(2)`, and success would not prove it.
**Status: PROVED conditional algebra; COMPUTATIONAL diagnostic; GOAL.**

## 4. Attempt 3: average excess budget / obstruction
1. **Average overhead may be smaller than pointwise `c0` — GOAL.** At level 5,
   `e5^00-E|rho-rho'|=0.44384765625<1`; if one could prove a uniform averaged
   scheduling overhead `<1` (instead of pointwise `c0=2`), C30 tail
   `c0/16=0.125` would improve to `<=0.0625`, creating comfortable margin for
   `S39`. No symmetry or pairing argument was found: conjugating a lift by a
   root swap also conjugates section elements and can change geodesic lengths;
   reversing/inverting keeps `rho` unchanged rather than swapping sections.
2. **Partial ideal tail check — COMPUTATIONAL.** Summing the ideal exact
   `E|rho_m-rho_m'|/2^{m+1}` over `m=4..12` gives `0.14385` (`S26`),
   `0.14861` (`S27`), `0.20350` (`S39`), before the `c0/16=0.0625` term and
   unknown future terms. The `S39` variance growth makes its truncated tail
   already non-negligible, but this is not a bound on actual lifts.
3. **Obstructions found — PARTIAL.** The signed b-exponent invariant rules out
   unrestricted pairs like `(1,bb)`; `(a,1)` rules out `c0<2` there. No
   obstruction was found to SCHED on `A_{m-1}^2`, nor to linear variance
   growth itself; the `S39` ideal growth is only conditional evidence. Padding
   by inverse pairs adds cost comparable to mismatch and still has unbounded
   normalization issues, as in C30.

## 5. Status and adversarial audit
- **PROVED:** signed b-exponent invariant for even-parity free register lifts;
  unrestricted-pair impossibility `(1,bb)`; `c0>=2` from `(a,1)`; conditional
  ideal two-step variance identity `Var(r_m)=8Var(max)`.
- **COMPUTATIONAL:** G4 A4 joint `(length,rho)` and section recursion;
  `E|rho-rho'|=2.13671875` vs `e5=2.58056640625`; exhaustive root BFS to 11
  (`c0=2` on reached pairs); ideal recursion table to `m=12` (not used as a
  proof of actual variance).
- **GOAL / NOT CLOSED:** all-`m` SCHED on `A_{m-1}^2`; actual variance bound
  `(2)` or weaker summable bound; uniform-averaged scheduling overhead; closure
  of C-MH2a. No shared docs edited.
- **Audit caveats:** (i) `rho` counts both `b` and `B`, whereas the invariant
  controls signed `beta_b`; do not conflate them. (ii) The free-word BFS ignores
  Basilica relations and does not transfer automatically to `A_{m-1}`. (iii)
  G4 base verification covers one level only; C23's level-5 extra `0.44385`
  shows constants matter. (iv) The ideal variance recursion is unproved and
  its `S39` growth cannot be reported as an actual counterexample.
