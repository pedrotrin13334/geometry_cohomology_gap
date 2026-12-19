# Route B41 report: suffix-cost lemma, slope-1 exact-depth bound, and sharpened first-failure/girth constants

Date: 2026-12-18. Scope: single focused B-G2 task (kernel girth `g_j` / exact-depth
`D_delta` control) after B39. No shared docs edited. New file: only this report.
Light single-threaded exact point-action BFS/extension checks were run inline
(no files written); no heavy BFS/GAP was used.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL-HEURISTIC**.

## Executive summary

1. **PROVED (new): exact-depth lower bound improved from slope `1/2` to slope `1`.**
   For every reduced `q` of exact last target depth `d`,
   \[
   \boxed{\ m(d)\ \ge\ d-2\qquad(d\ge0).\ }
   \tag{B41.1}
   \]
   This replaces the RB117/RB138 bound `m(d) >= (d-1)/2`. The new input is a
   **suffix-cost lemma**: after a strict mask drop `S_{j-1} \supsetneq S_j`
   (`j in {d,d+1}`), the chosen `X`-letter cannot be followed by zero or one
   letter; at least two suffix letters are forced. The resulting recurrence
   \[
   m(d)\ \ge\ \min\bigl(d-2,\ 3+m(d-1),\ 3+m(d-2)\bigr)
   \tag{B41.2}
   \]
   closes induction at slope `1` (RB138.2 had coefficient `1`, giving only slope
   `1/2`).

2. **PROVED consequences (first-failure bound and girth constants doubled):**
   \[
   J(w)\le 2|w|+3\quad\text{for every non-law reduced }w,
   \qquad
   g_j\ \ge\ \left\lceil\frac{j-3}{2}\right\rceil,
   \qquad
   D_\delta(R)\le 4R+3.
   \tag{B41.3}
   \]
   These improve RB117's `J<=4L+4`, `g_j>=ceil((j-4)/4)`, and `D_delta<=8R+5`
   by a factor `2` in the asymptotic slope. Law decidability drops from level
   `4L+4` to `2L+3`; truncated `Rel(W_j)` stabilizes for `j>2L+3`. Under
   RB129's `SCP(C)`, one gets `D_f(R)<=4(1+C)R+3` (was `8(1+C)R+4`).

3. **Attempt 2 (sharpness/negative): the RB121 stability threshold saturates up
   to an additive constant.** Pure `Y`-powers give local point-map success at
   modulus `d+3` and failure at same-parity modulus `d+5` with word length
   `d+3` (for even `d`, `v=Y^{d+3}`). Thus no argument using only local
   alternating-group point stability can make `m(d)` superlinear; superlinear
   `m(d)` or `g_j` would need genuinely cross-level mask-nesting/kernel input.
   A light exact BFS (depth `D=16`, radius `30`, 250k/256k states) reproduces
   `m(1..6,8)=1,2,4,7,14,12,-,26`; an exhaustive suffix test on shortest
   witnesses finds no exact `+2` extension with suffix length `<=3`. No linear
   upper construction for `m(d)` was found either.

4. **Attempt 3 (direct `D_delta`/refinement): no independent sublinear bound.**
   Refinement reduces any high-level kernel failure to exact depth `J-3/J-2`
   with length `<=2L-2`; combined with B41.1 this gives `J<=2L+3`. Any further
   improvement via this engine requires superlinear `m(d)` or a stronger
   refinement-length bound, neither available. Exact `g_4,g_5,g_6` remain open;
   light meet-in-the-middle is not feasible because the unresolved bulk is
   `h>=6` (with `h>=7` not even mod-5 classified). **B-G2 remains OPEN.**

---

## Attempt 1 — suffix-cost lemma and slope-1 exact depth — PROVED

### Suffix-cost lemma (PROVED)

Let `q` be reduced, of length `L`, with exact last depth `D>=4` for `(eps,eta)`,
`eps,eta in {0,1}`. Let `S_1 supseteq ... supseteq S_{D+1}` be the nested hit
sets of its `X`-type positions (RB117). Suppose that for some `j in {D,D+1}`
there is a strict drop `S_{j-1} supsetneq S_j`, and let `t` be an `X`-type
letter in `S_{j-1}\setminus S_j`, with prefix `P` and suffix `R`:
`q = P t R`. Then
\[
\boxed{\ |R|\ \ge\ 2.\ }
\tag{B41.4}
\]

**Proof.** Let `eps_t=0` if `t=X` and `eps_t=1` if `t=X^{-1}`. Membership
`t in S_{j-1}` and `t notin S_j` says that `P` has exact last depth `j-2`
for `(eps,eps_t)`: `P(eps^{j-2})=eps_t^{j-2}` in `Omega_{j-2}`, while
`P(eps^{j-1}) != eps_t^{j-1}`. Hence in `Omega_D`, the first `j-2` coordinates
of `P(eps^D)` equal `eps_t`, the next coordinate (index `j-2`) has value
`c != eps_t`, and the remaining coordinates are arbitrary.

Work in `Omega_D` on the first `D` coordinates ("coordinate `i`" means index
`i`, modulus `m_{i+1}=i+5`).

- If `t=X` (`eps_t=0`), then `c != 0`. Applying `X` twists exactly the
  coordinates `0,...,j-2` (their lower prefixes are all `0`), and fixes the
  later coordinates. Coordinates `0,...,j-3` become `1`; coordinate `j-2`
  becomes `v:=a_{m_{j-1}}(c)`. Since `c!=0` and `a_m` is the 3-cycle
  `(0 1 2)`, one has `v!=1`.
- If `t=X^{-1}` (`eps_t=1`), symmetrically coordinates `0,...,j-3` become `0`,
  coordinate `j-2` becomes `v:=a_{m_{j-1}}^{-1}(c)` with `v!=0` (as `c!=1`).

Now test a single suffix letter `sigma in {X,Y,X^{-1},Y^{-1}}` applied to the
first `D` coordinates of the post-`t` point. Since `D>=4` and `j in {D,D+1}`,
the leading constant block (`1`'s for `t=X`, `0`'s for `t=X^{-1}`) has length
at least `D-2>=2`, and the next coordinate is the bad value `v` (`v!=1` for
`t=X`, `v!=0` for `t=X^{-1}`).

*For `t=X`:*
- `X`: index `0` maps `1->2` unconditionally; result is not in `{0,1}`.
- `X^{-1}`: index `0` maps `1->0`. If `eta=1`, fail. If `eta=0`, index `j-2`
  receives `a^{-1}(v)` because all its lower coordinates are `1`; `a^{-1}(v)=0`
  would force `v=1`, impossible.
- `Y`: at index `0` (modulus `5`, odd), `b_5(1)=2`; fail both targets.
- `Y^{-1}`: at index `0`, `b_5^{-1}(1)=0`. If `eta=1`, fail; if `eta=0`,
  index `1` (modulus `6`, even) has leading value `1` because `D-2>=2`, and
  `b_6^{-1}(1)=1 != 0`; fail.

*For `t=X^{-1}`:*
- `X`: all leading `0`'s twist through indices `0,...,j-2`, so indices become
  `1` and `a(v)`; `eta=0` fails at index `0`; `eta=1` needs `a(v)=1`, forcing
  `v=0`, impossible.
- `X^{-1}`: index `0` maps `0->2`; fail both targets.
- `Y`: index `0` maps `0->1`, index `1` maps `0->2` (since `m_6=6` even); fail
  both targets.
- `Y^{-1}`: index `0` maps `0->4`; fail both targets.

Thus no one-letter suffix reaches `eta^D`; therefore `|R| != 0,1`, proving
(B41.4). Edge cases `D<=3` are handled by the base cases of (B41.1) below. QED.

### Recurrence and induction (PROVED)

We prove `m(d)>=d-2`. The cases `d=0,1,2` are immediate; for `d=3`, an
exact-depth word is nonempty (`L>=1=d-2`). Let `d>=4`, and let `q` length `L`
have exact last depth `d`.

- **Constant top chain:** if `S_{d-1}=S_d=S_{d+1}`, then the local word
  `v=L_S(q)`, `|v|<=L`, maps `eps` to `eta` in `A_{m_{d-1}}=A_{d+3}` and fails
  to do so in `A_{m_{d+1}}=A_{d+5}`. These moduli have the same parity. By
  RB121 (same-parity point-map stability for `m,m'>|v|+5`), if `|v|<d-2`, then
  `d+3>|v|+5` and `d+5>|v|+5`, forcing agreement, contradiction. Hence
  `L>=|v|>=d-2` (this is RB138.1).
- **Strict drop:** otherwise the nested chain drops at `j=d` or `j=d+1`.
  Choose `t in S_{j-1}\setminus S_j` with prefix `P` and suffix `R`. Then `P`
  has exact last depth `j-2`, so `|P|>=m(j-2)`. By (B41.4), `|R|>=2`, hence
  `L>=|P|+1+|R|>=m(j-2)+3`.
  - `j=d`: by induction `L>= (d-4)+3=d-1>=d-2`.
  - `j=d+1`: by induction `L>= (d-3)+3=d>=d-2`.

Thus `m(d)>=d-2` in all cases. Together with RB138.1 this also proves the
sharpened recurrence (B41.2). QED.

### Consequences (PROVED)

Let `w` be a reduced non-law word of length `L`, first failure `J`.

1. If `J<=L+3`, then `J<=2L+3`. If `J>L+3`, RB128 gives a prefix-difference
   word `q` of length `<=2L-2` with exact last depth `J-3` or `J-2`. By
   (B41.1):
   - `J-3`: `J-5 <= m(J-3) <= 2L-2` implies `J<=2L+3`;
   - `J-2`: `J-4 <= 2L-2` implies `J<=2L+2`.
   Hence `J(w)<=2L+3` for every non-law `w`. In particular every non-law word
   of length `<=L` has failed by level `2L+3`, giving law decidability at
   level `2L+3` and truncated `Rel(W_j)` stabilization for `j>2L+3`.
2. Any nonidentity kernel word `w in K_j` has first failure `J=j` and length
   `L>=g_j`, so `j<=2g_j+3`, i.e. `g_j>=ceil((j-3)/2)`. (The same bound holds
   for `h_j >= g_j`.)
3. By RB61.2/RB107, `D_delta(R)` is the last depth `D` with `g_D<=2R`, and also
   equals `max{J(w): |w|<=2R}` (any word of length `<=2R` with first failure
   `J` witnesses `g_J<=2R`, and conversely). Hence
   `D_delta(R)<=2(2R)+3=4R+3`.
4. **Conditional SCP update (PROVED UNDER HYPOTHESES).** Under RB129's
   `SCP(C)`, any class-splitting level `D` satisfies `g_D<=2(1+C)R`; by (2),
   `D<=4(1+C)R+3`, so `D_f(R)<=4(1+C)R+3` (improves RB129's
   `8(1+C)R+4`). The conditional superlinear-girth criterion of RB129 is
   unchanged in hypothesis and conclusion.

---

## Attempt 2 — sharpness of the exact-depth stability bound and finite exact-depth diagnostics

### Local sharpness example (PROVED)

The RB121 same-parity threshold is nearly sharp for point mapping in the
alternating groups. Take even `d>=4` and set `m=d+3` (odd). Let
`v=Y^{m}`, of length `m=d+3`. In `A_m`, `b_m` has order `m`, so `v` is the
identity (hence maps `0` and `1` to themselves). In `A_{m+2}=A_{d+5}` (odd),
`b_{m+2}^{m}` moves `0` to `m != 0,1` (for `m>=5`), so `v` fails both point
mappings `0->0,1`. Thus the constant-chain stability obstruction
`|v| >= (m-2) - O(1) = d-2` cannot be improved beyond an additive constant by
any local stability argument, even restricted to the simpler point-map
problem. Consequently:
- any superlinear or exponential `m(d)` must come from cross-level hit-mask
  nesting (the prefixes `P_t`), not from local `A_m` permutation stability;
- likewise any superlinear `g_j` cannot be obtained from local stability alone.

### Light exact-depth diagnostics (COMPUTATIONAL, finite)

A single-threaded exact BFS in the prefix-closed point action on `Omega_16`
(moduli `5..20`, radius `30`) used 250,507 states from `0^16` and 255,983 from
`1^16`. It reproduces `m(1..6,8)=1,2,4,7,14,12,-,26` (all depths `<=8`;
depth `7` not attained at radius `30`). This is consistent with linear growth
and supports the slope-1 bound (B41.1); it does not prove any asymptotic upper
bound.

A targeted extension test took shortest witnesses of exact depths `2,4,6` for
all four `(start,target)` pairs, appended a matching `X^{±1}` (the strict-drop
letter `t`) and every reduced suffix of length `2` or `3` (48 suffixes), and
checked the exact last depth on `Omega_26`. No extension reached exact depth
`+2`. This is a finite diagnostic only: it shows that the naive recursive
constructions `m(d+2)<=m(d)+O(1)` fail on the shortest witnesses, but does not
rule out other recursive constructions with different prefixes.

### Obstruction recorded

No explicit subexponential exact-depth construction and no proof of
superlinear `m(d)` emerged. The remaining alternative is a global mask-chain
lower bound that forces the nested prefixes to accumulate length faster than
`d`; the local algebra of `A_m` cannot supply this by the sharpness example
above.

---

## Attempt 3 — direct `D_delta`/refinement route and small-girth status

1. **Refinement bottleneck (PROVED).** For a kernel word `w` length `L` with
   `J>L+3`, RB128 produces in general a prefix-difference `q=P_uP_t^{-1}` of
   length up to `2L-2` with exact last depth `J-3` or `J-2`. Using B41.1 gives
   `J<=2L+3`; to improve to `J<=o(L)` one needs either `m(d)` superlinear
   (`q` length `2L` cannot reach depth `J`) or a better upper bound on the
   prefix-difference length than `2L-2` in kernel words. No argument improving
   `2L-2` was found: the two prefixes are unrelated a priori except through
   being prefixes of the same reduced word, and their lengths can each be near
   `L`.
2. **`D_delta` direct route (negative).** By RB61.3/RB107,
   `D_delta(R)=max{J(w):|w|<=2R}`. Thus every word-level first-failure bound is
   also a `D_delta` bound; (B41.3) yields `D_delta(R)<=4R+3`, but no direct
   deficit argument avoiding exact depth was found. The known lower bound is
   RB107/RB112 `D_delta(R)>=(1-o(1))ln(2R)`. The gap between `4R+3` and `o(R)`
   is still `Theta(R)` from this engine. In particular, if `m(d)` is merely
   linear (as the sharpness example and BFS data suggest), the RB128 refinement
   route can never prove `D_delta=o(R)` or superlinear `g_j`.
3. **Small exact girths unchanged.** Our bound does not tighten the known
   intervals `g_4 in [21,27]`, `g_5 in [21,35]`, `g_6 in [21,243]`.
   B35/B39 exclusions route any `K_4` witness of length `<=26` and any `K_5`
   witness of length `<=34` to `h>=6`; the mod-5 `W_2`-trivial class at `h=6`
   has 4420 patterns, of which B39 kills/removes all but 544 fixed-hit
   patterns, while `h>=7` patterns are not mod-5 classified. A light
   meet-in-the-middle over all reduced words of length 21..34 is not feasible,
   and no cheap rigorous certificate was found.

---

## Adversarial audit and status

1. **Suffix lemma scope.** The proof checks all four single-letter suffixes,
   both `t=X,X^{-1}`, both target signs `eps_t`, and both output targets
   `eta in {0,1}`. It assumes a reduced word and `D>=4`; `d<=3` are treated by
   base cases. The key non-degeneracy is `v!=1` for `t=X` and `v!=0` for
   `t=X^{-1}`, valid because the local generator is a 3-cycle on `0,1,2` and
   fixes other residues. No hidden parity assumption enters.
2. **Recurrence base/induction.** The strict-drop branch uses
   `m(j-2)` with `j-2<d` for `j in {d,d+1}`, so induction is well-founded.
   The constant branch is exactly RB138.1, which uses RB121's improved
   `m>l+5` threshold. The result `m(d)>=d-2` is a lower bound only; it is not
   claimed tight for exact-depth words (only for the relaxed local point-map
   problem via `Y^{d+3}`).
3. **First-failure conversion.** The bound `J<=2L+3` uses RB128's refinement
   theorem, whose hypothesis is `J>L+3`; the case `J<=L+3` is trivially
   `<=2L+3`. It applies to non-law reduced words; law-like words (e.g. RB113's
   `r0`) have no first failure and are not claimed to fail.
4. **`g_j` versus `h_j`.** `g_j` is the full kernel girth (first failure `j`);
   our bound applies to all kernel words. `h_j` (centralizing `K_j^alpha`) is
   `>=g_j`, so the bound also holds for `h_j`, but no centralizer-specific
   improvement is claimed.
5. **`D_delta` identification.** `D_delta(R)=max J` over words of length
   `<=2R` follows from RB61.2/3: if `J(w)<=2R` failure then `g_J<=|w|<=2R`;
   conversely `g_J<=2R` gives a word of length `<=2R` failing at `J`. No
   upper bound on `D_delta` is inferred from `g_j` without this bidirectional
   step.
6. **Conditional SCP statement.** The improved `D_f` bound is conditional on
   the unproved `SCP(C)`; no finite `C` is proved. The constant lower bound
   `C>=5/16` (RB130) is unaffected.
7. **Computational scope.** The BFS and extension tests are finite diagnostics
   on prefix-closed truncations; they are not proofs of asymptotic lower or
   upper bounds and are not used as premises of any PROVED statement.
8. **Gate status.** B-G2 remains **OPEN**. New proved items: (B41.1)–(B41.4)
   and the conditional SCP refinement; no superlinear/exponential `g_j`,
   no `D_delta=o(R)` or `O(log R)`, no exact `g_4,g_5,g_6`.

## Exact open remainder for B-G2

- Prove or construct `m(d)` superlinear/exponential (or a matching linear
  upper construction to exclude the exact-depth route).
- Prove `g_j` superlinear/exponential (or refute it by an explicit kernel-word
  family of sub-superlinear length).
- Prove `D_delta(R)=o(R)` or `O(log R)` directly, or determine exact
  `g_4 in [21,27]`, `g_5 in [21,35]`, `g_6 in [21,243]` (light computation
  insufficient given the `h>=6`/`h>=7` bulk).
- All conditional consequences remain conditional on `SCP(C)` and/or
  superlinear `m(d)`; B-G2 is not closed.
