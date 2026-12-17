# Route B29 report: support localization of short `K_j^α` words, exact `K_2/K_3` balls, and rate/class diagnostics

Date: 2026-12-17. Scope: Route B after Route B28. No shared docs were edited.
New files only:

- `scripts/routeB29_sections_and_classes.py` and
  `output/routeB29_sections_and_classes.json`
- `scripts/routeB29_audit.py` and `output/routeB29_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**.

## Executive summary

1. **RB103 (PROVED): support localization of short fixed-kernel words,
   strengthening RB94/RB97.** Let `w∈K_j^α` be a word of ambient length
   `L<M=3^{j-1}` and let `E(w)` be the blocks receiving an `X^{±1}`
   local `a_m` contribution (`|E(w)|≤L`). Then:
   - the maximal base `X_{j-1}`-cycle `C_0` has constant section in
     `C_{A_m}(a_m)`, and any untouched block on `C_0` forces that common
     section to equal `b_m^{e(w)}`;
   - hence `b_m^{e(w)}∈C_{A_m}(a_m)`, so `b_m^{e(w)}=1` and
     `e(w)≡0 mod ord(b_m)` (and `e(w)=0` if also `L<ord(b_m)`);
   - the base-cycle section is then **1**, and every nonbase
     `X_{j-1}`-cycle carrying a nonidentity section must be **entirely
     contained in `E(w)`**;
   - consequently the actual support of `w` as a base element satisfies
     \[
     |\operatorname{supp}(w)| \le |E(w)| \le \#\{X^{±1}\text{ letters}\}\le L,
     \tag{RB103.1}
     \]
     and is a union of complete `X_{j-1}`-cycles of total length `≤L`;
   - the base-cycle component of `w` can be nonidentity only if
     `L≥M=3^{j-1}`; `X_j^{±M}` attains length `M`, so the minimal
     length of a nontrivial base-cycle component is exactly `M`.
   This removes the "twist endpoint touched" escape of RB97 and gives a
   genuine support (not just cycle-count) bound. It still does not by
   itself count short kernel words subexponentially (RB100).

2. **RB104 (COMPUTATIONAL): exact `K_2^α` and `K_3^α` balls through
   radius 12 confirm the support picture.**
   - `K_2^α∩B_R` counts: `1` for `R≤2`, `3` for `3≤R≤9`, `5` for
     `10≤R≤11`, `7` at `R=12` (six nonidentity elements).
     The two length-3 elements are `X_2^{±3}`, supported on the entire
     base 3-cycle. The four nonbase elements appear only at lengths
     10 and 12 and are supported on the two fixed cycles `{3},{4}` of
     `X_1`, each with an `A_6` 3-cycle local section.
   - `K_3^α∩B_R` counts: `1` for `R≤8`, `3` for `9≤R≤11`, `11` at
     `R=12` (ten nonidentity elements). The two length-9 elements are
     `X_3^{±9}`, supported on the whole maximal 9-cycle. All eight new
     radius-12 elements are supported on a **single fixed point** of
     `X_2` (two elements on each of four fixed points), with local
     `A_7` 5-cycle section. No 3-cycle-supported nonbase element appears
     through radius 12.
   All listed elements satisfy `|supp(w)|≤|w|`; the base-supported
   elements attain `|supp(w)|=M=3,9`.

3. **RB105 (PROVED correction/rate statement): bounded `D_delta` gives
   `gamma=0`; sublinear `D_delta` alone does not give
   `gamma<beta/2`.** Using the exact product bound
   \[
   |C_{W_D}(X_D)\cap B_R|\le 3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|,
   \tag{RB105.1}
   \]
   each factor is trivially at most `|B_{2R}(W_j)|≤2·3^{2R}`. If
   `D_delta(2R)≤K` uniformly, only `j≤K+1` factors are nonconstant and
   the product is bounded independently of `R,D`, so `gamma=0` and RB69.3
   applies. If only `D_delta(R)=o(R)`, (RB105.1) gives at best
   `log|C∩B_R|=O(R D_delta(2R))=o(R^2)`, i.e. an upper rate `o(R)`, not
   `<beta/2`. This corrects the looser wording in the B28 summary; B18
   had already distinguished bounded from sublinear stabilization.

4. **RB106 (COMPUTATIONAL): finite-state lamplighter conjugacy-class
   stabilization depth grows in the small window and gives no
   counterexample.** Exact full groups `Q_5,...,Q_10` have orders
   `256,512,1024,2048,8192,16384`, saturating at radii
   `8,8,10,12,16,16`. Their ball class counts agree from `Q_9` to `Q_10`
   through radius 11, but `Q_10` adds new classes at radii
   `12,14,16`. Thus fixed-radius class stabilization depth is at least
   `10` at radius 12 whereas it is `9` for radii `4..11` in this window;
   no finite-state exponential shell counterexample is extracted.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new rigorous content is
RB103 and the rate clarification RB105, plus exact RB104/RB106 data.

---

## RB103 — Short fixed-kernel support localization — PROVED

Let `j≥2`, `m=j+4`, `p=X_{j-1}` acting on `Ω_{j-1}`, and let
`w∈K_j^α` have word length `L`. Thus `w` projects to `1` in `W_{j-1}`
and, as a base element `s=(s_v)_{v∈Ω_{j-1}}` of `W_j`, commutes with
`X_j`. Let `u0` be the base point at which `X_j` has local twist
`a_m`, and let `C_0` be the `p`-cycle of `u0` of length
`M=3^{j-1}`.

The fixedness equation (B25/RB97) is
\[
s_{p(v)}=f_v s_v f_v^{-1},\qquad
f_{u_0}=a_m,\quad f_v=1\ (v\ne u_0).
\tag{RB103.2}
\]
Also, with `E(w)` as in RB94 and `e(w)=#Y-#Y^{-1}`,
\[
s_v=\beta(w):=b_m^{e(w)}\qquad(v\notin E(w)),
\tag{RB103.3}
\]
and `|E(w)|≤#\{X^{±1}\text{ letters}\}≤L`.

### Proof of the claims

1. **Base cycle is constant in `C(a_m)`.** Along `C_0`, (RB103.2) has
   a twist at the single edge `u_0→p(u_0)` and identity on the other
   `M-1` edges. Composing around the cycle gives
   `s_{u_0}=a_m s_{u_0}a_m^{-1}`, so `s_{u_0}∈C_{A_m}(a_m)`;
   all other vertices equal either `s_{u_0}` or
   `a_m s_{u_0}a_m^{-1}=s_{u_0}`, hence `s_v=s_{u_0}` for every
   `v∈C_0`.

2. **Untouched block kills the common section.** If `L<M`, then
   `|E(w)|≤L<M=|C_0|`, so choose `v∈C_0\E(w)`. Then
   `s_{u_0}=s_v=β(w)=b_m^{e(w)}`. Therefore
   `b_m^{e(w)}∈C_{A_m}(a_m)`. By the local commuting-power lemma
   (RB94.3, valid for all `m≥5`),
   `<b_m>∩C_{A_m}(a_m)={1}`, so `b_m^{e(w)}=1`,
   i.e. `e(w)≡0 mod ord(b_m)`. If also `L<ord(b_m)`, then
   `|e(w)|≤L<ord(b_m)`, so `e(w)=0`. In either case the common
   base-cycle section equals `1`.

3. **Support only on completely covered nonbase cycles.** For a
   nonbase `p`-cycle `C`, no twist occurs, so (RB103.2) gives
   `s_v=x_C` constant on `C`. If `C⊄E(w)`, some `v∈C` has
   `s_v=β(w)=1`, so `x_C=1`. Hence every block with `s_v≠1` belongs
   to a nonbase cycle entirely contained in `E(w)`. In particular
   `supp(w)⊆E(w)`, giving (RB103.1).

4. **Base-component length threshold.** If the base-cycle section is
   nonidentity, it is nonidentity at all `M` points of `C_0`, so
   `C_0⊆E(w)` and `L≥|E(w)|≥M`. Conversely `X_j^M` lies in `K_j^α`
   (its projection is `X_{j-1}^M=1` and it commutes with `X_j`) and
   has base section `a_m` on the entire `C_0`, so its length `M` is
   achieved. Hence the minimal ambient word length of a nontrivial
   base-cycle component is exactly `M=3^{j-1}`.

**Audit.** The proof uses only the exact fixed-section equation
(RB103.2), the support count `|E(w)|≤#X` from RB94, and the
all-`m≥5` local commuting-power lemma. Finite checks in RB104 confirm
`|supp(w)|≤|w|` and exact equality `M=3,9` for the base-supported
`X_2^{±3},X_3^{±9}`.

**Limits.** RB103 does not bound the number of possible choices of
`E(w)`, the touched-cycle labels in `A_m`, or local `a_m` products on
covered cycles. The RB100 counting obstruction (`~3^L/sqrt L`
exponent-zero reduced words) is untouched. In particular RB103 does
**not** prove a subexponential bound on `|K_j^α∩B_{2R}|`.

---

## RB104 — Exact `K_2^α` and `K_3^α` balls through radius 12 — COMPUTATIONAL

`routeB29_sections_and_classes.py` performs exact BFS in `W_2` and `W_3`
using `build_gens`, tests `proj(h)=1` and `hX=Xh`, and extracts the
local `A_m` block permutations of each hit. Cumulative counts:

| `D` | `R=0..12` cumulative `|K_D^α∩B_R|` | nonidentity | total `W_D` ball at R12 |
|---:|---|---:|---:|
| 2 | `1,1,1,3,3,3,3,3,3,3,5,5,7` | 6 | 669,457 |
| 3 | `1,1,1,1,1,1,1,1,1,3,3,3,11` | 10 | 1,059,819 |

These agree with B21/B22 through R12/R10 respectively (audit checks
`K2_counts_match_B21`, `K3_counts_match_R10`).

### `K_2^α` support classification

`X_1` has cycles: one 3-cycle `{0,1,2}` and two fixed points `{3},{4}`.

- `R=3`: two nonidentity elements `X_2^{±3}`; support is the full base
  3-cycle `{0,1,2}` (`support_size=3`), local cycle type `(1,1,1,3)`
  (an `A_6` 3-cycle) at each of the three blocks.
- `R=10`: two new elements; support is the two fixed cycles `{3},{4}`
  (`support_size=2`), each carrying a 3-cycle local section.
- `R=12`: two further elements of the same fixed-cycle type.
- No element supported on a single fixed cycle appears through R12;
  all nonbase elements through R12 have support `{3},{4}` and first
  occur at length 10, well above the base threshold `M=3`.

### `K_3^α` support classification

`X_2` has cycle histogram `{9:1, 3:3, 1:12}` on 30 points.

- `R=9`: two nonidentity elements `X_3^{±9}`; support is the whole
  maximal 9-cycle (`support_size=9`), local type `(1,1,1,1,3)` at all
  nine blocks.
- `R=12`: eight new elements. Each has `support_size=1`, supported on
  a single fixed point of `X_2` (the eight are two elements on each of
  four fixed points), with local `A_7` type `(1,1,5)` (a 5-cycle).
- No 3-cycle-supported nonbase element appears through R12.
- All ten nonidentity elements obey `support_size≤radius`; the two
  base elements have `support_size=M=9`.

**Audit.** Exact BFS/permutation enumeration; support extraction reads
the block permutation `sigma_u(k)=h[u m+k]-u m`. The audit confirms
prior-count agreement, `support_size≤length`, base-support counts and
exact lengths, and the R12 fixed-point support pattern. The run takes
about 12.6 seconds single-threaded (two exact balls up to one million
states).

**Interpretation.** The data illustrate RB103 sharply: short nonzero
components can only sit on fully covered cycles, and the base-cycle
threshold `M=3^{j-1}` is attained; nonbase fixed-cycle components
appear at larger (but apparently modest) lengths (10,12). This is not
an asymptotic lower bound and does not by itself bound the number of
short `K_j^α` elements.

---

## RB105 — Bounded versus sublinear `D_delta` in the rate criterion — PROVED

Recall `g_j` is the shortest nonidentity word in `ker(W_j→W_{j-1})`,
`D_delta(R)` is the last depth where the free deficit drops, and
B14's equivalence says `D_delta(R)<D` iff `g_j>2R` for `D_delta<j≤D`.
B25 gives exact surjectivity and the short-ball bound (RB105.1).

Let `d=D_delta(2R)`. For `j>d+1` the projection is injective on the
`2R`-ball, hence `K_j^α∩B_{2R}={1}`. For `j≤d+1`,
\[
|K_j^\alpha\cap B_{2R}|\le |B_{2R}(W_j)|
\le |B_{2R}(F_2)|=2\cdot 3^{2R}.
\]
Therefore
\[
\log |C_{W_D}(X_D)\cap B_R|
\le \log 3+(d+1)\log(2\cdot 3^{2R})
=O(R\,d).
\tag{RB105.2}
\]

Consequences:
- If `D_delta(2R)≤K` for all large `R` (uniformly bounded depth),
  then (RB105.2) is `O(R)` with constant `O(K)`, while in fact the
  product is over finitely many finite groups, so
  `|C∩B_R|≤3∏_{j=2}^{K+1}|K_j^α|=:C_K` is bounded; hence `gamma=0`.
  If `beta>0` along the relevant moving scale, RB69.3 then gives
  exponential max class fibers.
- If `D_delta(R)=o(R)` only, (RB105.2) gives
  `(1/R)log|C∩B_R|=O(D_delta(2R))=o(R)`, not an `R`-independent
  constant. Even the favorable `D_delta(R)=O(log R)` gives only an
  `O(log R)` upper rate, which does not establish `gamma<beta/2`.
- To get `gamma<beta/2` from the product, one needs either (i) uniform
  bounded `D_delta`, or (ii) a genuine bound
  `∑_{j≤D_delta(2R)} log|K_j^α∩B_{2R}| ≤ cR` with `c<beta/2`.
  RB100/RB103 do not supply (ii).

**Audit.** Immediate from RB91.6 and the trivial ball bound; no new
computation. This clarifies the exact rate implication stated loosely
in B28.

---

## RB106 — Lamplighter `Q_5..Q_10` conjugacy-class depth — COMPUTATIONAL

Using the finite-state lamplighter groups `Q_n` generated by the
recursive `a,b` of B26/B28 (`routeC3_nonabelian_scaling`), exact full
enumeration and union-find under conjugation by `a,b` gives:

| `n` | degree | full order | saturation radius |
|---:|---:|---:|---:|
| 5 | 32 | 256 | 8 |
| 6 | 64 | 512 | 8 |
| 7 | 128 | 1,024 | 10 |
| 8 | 256 | 2,048 | 12 |
| 9 | 512 | 8,192 | 16 |
| 10 | 1,024 | 16,384 | 16 |

Let `f_n(R)=f_{Q_n}(R)` be the number of conjugacy classes met by
`B_R(Q_n)` (classes of the full group; after saturation this is total
class count). Selected rows (`n=5..10`):

| R | `f_5` | `f_6` | `f_7` | `f_8` | `f_9` | `f_10` |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | 23 | 23 | 23 | 23 | 29 | 29 |
| 8 | 28 | 32 | 40 | 56 | 85 | 85 |
| 11 | 28 | 32 | 40 | 56 | 93 | 93 |
| 12 | 28 | 32 | 40 | 56 | 106 | 108 |
| 14 | 28 | 32 | 40 | 56 | 120 | 131 |
| 16 | 28 | 32 | 40 | 56 | 128 | 160 |

Observations:
- For `R≤11`, the last change in the window occurs at `Q_9`
  (`f_9=f_10`); for `R=12,14,16`, `Q_10` strictly increases the class
  count over `Q_9`. Thus the fixed-radius class-stabilization depth
  grows beyond 9 at radius 12 in this finite-state tower.
- Monotonicity in `n` and `R` holds throughout (audit checks).
- This is only a small-window diagnostic (`n≤10`); it does not establish
  a linear/superlinear asymptotic class depth, nor does it produce a
  finite-state counterexample to RB53.2 (the diagonal shell ratio was
  not computed). It shows that uniform bounded class stabilization is
  not visible even in the natural finite-state lamplighter quotients.

**Audit.** Exact full group enumeration for `Q_5..Q_10` (orders all
verified), union-find conjugation orbits generated by conjugation by
`a` and `b` (inverses are powers), and cumulative class counts.
`output/routeB29_audit.json` has `all_checks_ok: true`.

---

## Status after B29

| Gate | B29 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer rate | RB103 support localization + base-component threshold `3^{j-1}`; exact K2/K3 support data; RB105 sharpened rate implication | Bound nonbase short `K_j^α` balls using quotient identity plus local `A_m` constraints; or prove uniformly bounded `D_delta`/product-rate `<beta/2` |
| B-G2 / kernel fibers | No change to girth data `g_2=3,g_3=5,g_4..g_6>20`; RB103 applies only to centralizing kernel, not full kernel | Prove superlinear `g_j`/`D_delta=o(R)` or construct fixed-gap finite-state exponential collision |
| B-G1 / shell cumulative | Conditional diagonal criterion unchanged; lamplighter class diagnostic shows class depth is not uniformly bounded in small window | Prove `D_f(R)=o(R)`/RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Support bound `|supp|≤L` and base threshold; no uniform moving control | Uniform moving centralizer/addressing control |

**Audit conclusion.** All B29 checks pass. RB103 and RB105 are proved;
RB104 and RB106 are exact finite computations. No result closes
B-G1..B-G4, T, or F8.
