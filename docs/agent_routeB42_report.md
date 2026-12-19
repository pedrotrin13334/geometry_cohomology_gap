# Route B42 report: B-G1 attempts, universal-law obstruction to free saturation, and a correction to RB62

Date: 2026-12-18. Scope: single focused B-G1 task (radius growth / combined shell split /
SCP(C) / D_f control), using RB106/RB112/RB115/RB119/RB129/RB130, B41, and RB113.
No shared docs were edited. New file: only this report. No heavy computation; only a
light exact word/cyclic-reduction check of the RB113 law `r0`.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL-HEURISTIC**.

## Executive summary

1. **Attempt 1 (SCP(C)/D_f): no proof; obstruction recorded.** The RB129/B41 route
   remains conditional on `SCP(C)` and B41 girth `g_D >= ceil((D-3)/2)`. With `SCP(C)`
   it gives only `D_f(R) <= 4(1+C)R+3`. Splitting witnesses only need a *split-pair*
   conjugator bound `M(R)` (pairs conjugate in `W_{D-1}` but not `W_D`), yielding
   `D_f(R) <= 4M(R)+4R+6`; hence `M(R)=o(R)` is necessary to get `D_f=o(R)` from the
   known girth bound. No sublinear `M(R)` or constant `C` was proved, and universal
   `SCP(C)` is not implied by the first-failure/mask machinery. **GOAL.**

2. **Attempt 2 (free shell ratio / RB62): PROVED correction and a constant-factor
   obstruction to free saturation.** Using the RB113 universal law
   `r0 = A_8 B_10 = 1` (all `W_j`), the two reduced words
   \[
   A_8=X^3YXYXY^{-1}\ \ (\ell=8),\qquad
   C_{10}=YXYXY^{-1}Y^{-1}XXX Y\ \ (\ell=10)
   \]
   satisfy `A_8=C_{10}` in every `W_j` but are in distinct free conjugacy classes
   (their cyclic lengths are 8 and 10). A left-multiplication family of such merges
   gives a **constant-fraction deficit** of the stable class limit
   `L(R):=lim_D f_{W_D}(R)` below the free count `c_R(F_2)`:
   \[
   \delta_R:=c_R(F_2)-L(R)\ \ge\ \varepsilon\,c_R(F_2)\qquad(\varepsilon>0,\ R\ \text{large}).
   \tag{B42.1}
   \]
   Consequences: (a) `f_{W_D}(R)<=c_R(F_2)-1` for all `D` and all `R>=10`;
   (b) RB62's asserted stabilized equality `f_{W_D}(2D)=c_{2D}(F_2)` (under
   `D_f(2D)=o(D)`) is **FALSE for every even radius `2D>=10`**;
   (c) even the natural weakening `L(R)=(1-o(1))c_R(F_2)` is false. The free shell
   theorem RB34 applies to `c_R(F_2)`, not to `L(R)`, so RB62 as written does not
   prove the diagonal shell bound from `D_f=o(R)` alone. The correct conditional
   statement must prove a shell inequality for `L(R)` directly (or a much sharper
   retention estimate for free classes).

3. **Attempt 3 (genuine exponential-shell counterexample): none constructed.**
   The finite lamplighter quotients `Q_n` (`Q_5..Q_10`, all diagonal ratios 1) are
   diameter-saturated at radius `2n` in the recorded range and do not separate
   "shell ratio 1" from finite-level saturation. No asymptotic tower with
   exponential growth and diagonal shell ratio 1 (or a clean failure of B-G1)
   was obtained. **GOAL.**

## Attempt 1 — SCP(C) and split-conjugator reduction

Recall from RB129/B35: a split at depth `D` at radius `R` gives reduced `u,v` of
length `<=R` conjugate in `W_{D-1}` but not in `W_D`. Any conjugator `t` in
`W_{D-1}` of word length `m` gives `k=tut^{-1}v^{-1} in K_D \ {1}` of length
`<=2m+2R`, first failure `D`. B41 (`J(w)<=2|w|+3`) therefore gives
\[
D\le 4m+4R+3. \tag{B42.2}
\]
If a split-pair bound `m<=M(R)` holds, then any split depth at radius `R` obeys
`D<=4M(R)+4R+3`, i.e.
\[
D_f(R)\le 4M(R)+4R+6. \tag{B42.3}
\]
Under `SCP(C)` (`M(R)=CR`) this is B41's `4(1+C)R+3` up to the harmless constant;
with only the unconditional B41 girth `g_D>=(D-3)/2` no split-pair bound follows
(the B35 `R=8`, `D=4` split has `g_4>=21>16=2R`).

**Outcome.** The existing mask/precondition framework gives no conjugator length
control: it controls first failure of individual words, not distances in the
conjugacy relation. Proving `SCP(C)` (or even `M(R)=o(R)`) remains open. We also
note that the B41 bound is linear in `m` by (B42.2), so even a linear `M(R)` cannot
yield a sublinear `D_f`; either `M(R)=o(R)` or superlinear `g_j` (via RB129) is
needed. `SCP(C)` remains **GOAL**, conditional consequences unchanged.

## Attempt 2 — universal law `r0` obstructs free saturation; RB62 correction

### The exact split of RB113's law — PROVED

RB113 proves that
\[
r_0=X^3YXYXY^{-2}X^{-3}Y^2X^{-1}Y^{-1}X^{-1}Y^{-1}=1
\quad\text{in every }W_j\ (j\ge1).
\]
Write `r0` as the freely reduced concatenation `r0=A_8 B_10`, with
\[
A_8=XXX\,YXYXY^{-1}\quad(\text{length }8),
\]
\[
B_{10}=Y^{-1}X^{-1}X^{-1}X^{-1}YYX^{-1}Y^{-1}X^{-1}Y^{-1}.
\]
The inverse word `C_10=B_10^{-1}` is
\[
C_{10}=YXYXY^{-1}Y^{-1}XXXY
\]
(length 10, first `Y`, last `Y`, no cyclic cancellation). Direct parsing of the
RB113 token string verifies that `r0=A_8 B_10` and that both `A_8,C_10` are
freely and cyclically reduced. Since `r0=A_8 B_10=1` in every `W_j`, we have
\[
\boxed{\ A_8=C_{10}\quad\text{in every }W_j.\ } \tag{B42.4}
\]
Both words are freely reduced and cyclically reduced, with cyclic lengths 8 and 10;
free conjugacy preserves cyclically reduced length, so `A_8` and `C_{10}` lie in
**distinct free conjugacy classes**. Hence the two free classes merge in every
`W_j`. In particular, for every `R>=10` and every `D`,
\[
f_{W_D}(R)\le c_R(F_2)-1. \tag{B42.5}
\]
This already contradicts the claim in RB62 that `D_f(R)=o(R)` implies
`f_{W_D}(R)=c_R(F_2)` for large `D`: for even `R=2D>=10`, `f_{W_D}(R)` can never
reach `c_R(F_2)`.

*Verification.* The split was checked by exact free reduction and canonical cyclic
rotation of the RB113 word: `A_8` and `B_10^{-1}` are reduced, cyclic lengths 8 and
10, and the canonical cyclic words differ. The only input used is RB113 (PROVED);
no computation beyond a short exact word check.

### Constant-fraction deficit — PROVED

Let `s>=2`, `R=s+10`, and let `W_s` be the set of freely reduced words `w` of
length `s` whose first letter is `X` and whose last letter lies in `{X,Y}`.
Then:
- concatenation `wA_8` and `wC_{10}` is freely reduced, because the inverse of the
  first letter of `A_8` is `X^{-1}` and of `C_{10}` is `Y^{-1}`, neither of which is
  the last letter of `w`;
- both `wA_8` and `wC_{10}` are cyclically reduced (first letter `X`, last letters
  `Y^{-1}` and `Y` respectively, not inverse to `X`);
- by (B42.4), `wA_8=wC_{10}` in every `W_D`.

Count. The number of reduced words of length `s` starting in `X` is `3^{s-1}`.
Of these, at most `3^{s-2}` end in `X^{-1}` and at most `3^{s-2}` end in `Y^{-1}`,
so `|W_s|>=3^{s-2}`. The map `w -> wA_8` is injective as reduced words, and each
free conjugacy class of cyclic length `s+8` has at most `s+8` cyclic rotations, so
the number of distinct free classes `S_A` represented by `{wA_8}` satisfies
`|S_A|>=3^{s-2}/(s+8)`. Likewise `|S_C|>=3^{s-2}/(s+10)` for `{wC_{10}}`.
The sets `S_A` and `S_C` are disjoint (cyclic lengths `s+8` versus `s+10`).

Under the quotient `F_2 -> W_D`, every class of `S_C(w)` maps to the same `W_D`
class as its partner in `S_A` (they are equal elements by (B42.4)). Hence the image
of `S_A union S_C` in `cl(W_D)` has size at most `min(|S_A|,|S_C|)`, so the number
of distinct free classes merged is at least `max(|S_A|,|S_C|)`:
\[
c_R(F_2)-f_{W_D}(R)\ge \max(|S_A|,|S_C|)\ge \frac{3^{s-2}}{s+10}
=\frac{3^{R-12}}{R}. \tag{B42.6}
\]
On the other hand, the standard free class count satisfies `c_R(F_2)<=C3^R/R`
for an absolute `C` (cyclically reduced words of length `l` are at most
`4*3^{l-1}`, modulo at most `l` rotations; sum over `l<=R` is dominated by the last
term since the ratio is ~1/3). Taking `D->infinity` in (B42.6) gives
\[
\delta_R:=c_R(F_2)-L(R)\ \ge\ 3^{-12}C^{-1}\,c_R(F_2), \tag{B42.7}
\]
a constant positive fraction of the free class count. In particular
`L(R) != (1-o(1))c_R(F_2)`.

### Corrected conditional formulation — PROVED clarification

Let `L(R)=lim_{D->infinity} f_{W_D}(R)` (finite integer limit, monotone bounded by
`c_R(F_2)`). If `D_f(R)=o(R)` along even diagonals, then for all large `D`
\[
f_{W_D}(2D)=L(2D),\qquad f_{W_D}(2D+2)=L(2D+2).
\]
To obtain RB53.2 it therefore suffices that
\[
\frac{L(R+2)}{L(R)}\ge 1+c_0\quad\text{eventually}, \tag{B42.8}
\]
but RB34 does **not** supply (B42.8), and (B42.7) shows that replacing `L` by
`c_R(F_2)` is invalid by a constant factor. Thus RB62's diagonal shell criterion
needs an additional hypothesis on `L` (or a direct `L`-shell construction); it is
not a consequence of `D_f(R)=o(R)` plus the free shell theorem as currently
written. This is a correction of the B14/RB62 proof step, not a refutation of the
eventual diagonal shell bound itself.

## Attempt 3 — exponential-shell counterexamples

The known finite-state lamplighter quotients `Q_n` have `Q_n -> Q_{n-1}` and
recorded orders/diameters (B33/RB119) with `diam(Q_n)<=2n` for `n=5..10`, so at
radius `2n` the ball already covers the group and `f(2n+2)/f(2n)=1` is a
finite-group saturation phenomenon. No asymptotic proof that `diam(Q_n)<=2n` for
all large `n`, and no infinite exponential-growth tower with diagonal shell ratio
1, was obtained. Odometer remains polynomial-growth. Thus no genuine
counterexample to B-G1/RB53.2 is constructed; finite data cannot be used as an
asymptotic counterexample. **GOAL.**

## Adversarial audit

1. **RB113 split check.** The relation is read exactly from the RB113 token list
   `X^3 Y X Y X Y^{-2} X^{-3} Y^2 X^{-1} Y^{-1} X^{-1} Y^{-1}`. Its prefix of
   length 8 is `A_8`; the inverse of the remaining length-10 suffix is `C_10`.
   Both are freely reduced; cyclic reduction leaves lengths 8 and 10 respectively,
   so they are not freely conjugate. The equality (B42.4) holds in every `W_j`
   because RB113 proves `r0=1` universally (j>=1).
2. **Counting scope.** The family `wA_8`, `wC_{10}` stays inside the ball of radius
   `R=s+10`; condition `first(w)=X`, `last(w) in {X,Y}` ensures reduced and
   cyclically reduced concatenations. Rotation counts divide by at most `s+8` and
   `s+10`; the two class sets have different cyclic lengths and are disjoint.
   The map to `W_D` classes has image at most `min(|S_A|,|S_C|)` since every `S_C`
   class maps to the same `W_D` class as its `S_A` partner. Therefore (B42.6) is a
   valid lower bound on the deficit. The upper bound `c_R<=C3^R/R` is standard
   and only needs an absolute `C`.
3. **What is not claimed.** (B42.7) shows a constant-factor deficit of `L` below
   free counts; it does **not** prove that `L(R+2)/L(R)` fails to be `>1` or that
   B-G1 is false. It only invalidates the RB62 proof step that identified the
   stabilized value with `c_R(F_2)` and the transfer of RB34 to `L`.
4. **SCP statements.** The split-pair bound (B42.3) is conditional on an unproved
   `M(R)`; universal `SCP(C)` is not proved or disproved here. No assertion is made
   that universal `SCP(C)` fails.
5. **Lamplighter.** Ratios `1` are finite-radius saturation; no asymptotic claim.

## Exact open remainder for B-G1

- Prove a shell inequality for the stable limit `L(R)` itself (or retention
  `L(R)>=alpha c_R` plus a direct two-radius separation), or prove B-G1 directly.
- Or prove a split-pair conjugator bound `M(R)=o(R)` (or `SCP(C)` together with
  superlinear `g_j`), giving `D_f(R)=o(R)` via (B42.3).
- Or construct a genuine asymptotic exponential-growth tower with diagonal shell
  ratio 1 (respecting the saturation caveat) / otherwise establish B-G1 fails in
  general.
- Correct RB62 in the ledger: replace `f_{W_D}(2D)=c_{2D}(F_2)` by
  `f_{W_D}(2D)=L(2D)`, and record the proved deficit (B42.7). B-G1 remains **OPEN**.
