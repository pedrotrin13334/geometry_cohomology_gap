# Route C10 report: H2 barriers, ball-local inner-defect bounds, and next-level Basilica second-derived data

Date: 2026-12-17. Scope: Route C10 follow-up to C9. Only light
single-threaded computations were used (including one short GAP call with
`nice -n 15` and timeout). No shared docs were edited.

Status labels: **PROVED** / **CONDITIONAL** / **COMPUTATIONAL** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC10_ball_inner.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC10_h2_barriers.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC10_next_level.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC10_ball_inner.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC10_h2_barriers.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC10_next_level.json`
- this report.

Notation as in C8/C9: `G_n<=W_n(a)` level quotients of a fixed
finite-state automaton with `r0` states; `Q=G_n`, `N=G_n'`, `N'=G_n''`,
`L_R=B_R(Q) cap N`; `M_N(R)`, `M_Q(R)` ball-local inner and `Q`-class
maxima; `o_N=[Q:N C_Q(N)]`. H2 is the C8-2 theta-ball criterion:
`r_theta(G_n)<=C a^n` plus positive level entropy `log|G_n|>=gamma a^n`.
H3/H4 are critical-radius ball growth / layer mass.

## 1. C-MH1': status of H2 for exponential-growth finite-state groups

### Proposition C10-1 (entropy-dilution barrier for naive direct products) — PROVED
Two natural attempts to build an exponential-growth finite-state
obstruction to H2 by product constructions fail to preserve positive
critical level entropy.

1. **Coordinate product.** Suppose a finite-state group is a
   coordinatewise product of an `a_1`-ary factor `H` and an `a_2`-ary
   factor `K` at every level, acting on the product alphabet
   `a=a_1 a_2` (each factor depends on its own coordinates). Then
   \[
   \log|G_n|\le \log|W_n(a_1)|+\log|W_n(a_2)|
   =O(a_1^n+a_2^n),
   \tag{1}
   \]
   while `log(a^n)=n\log(a_1a_2)`. Thus
   \[
   \frac{\log|G_n|}{a^n}=
   O\!\left(\frac{\max(a_1,a_2)^n}{(a_1a_2)^n}\right)\longrightarrow0
   \quad(a_1,a_2\ge2),
   \tag{2}
   \]
   so the critical level entropy is zero; H2's antecedent fails.

2. **Interleaved level product.** If two binary factors act on disjoint
   subsets of tree levels of asymptotic densities `p_1,p_2<1`
   (`p_1+p_2<=1`), the factor of density `p` sees depth `p n+O(1)`,
   hence
   \[
   \log|G_n|\le O\bigl(2^{p_{\max}n}\bigr),\qquad
   \frac{\log|G_n|}{2^n}\le
   O\!\left(2^{-(1-p_{\max})n}\right)\longrightarrow0.
   \tag{3}
   \]
   Again critical entropy is lost.

The bounds (1)-(3) use only the iterated wreath-product order bound
`log|W_n(a)|=((a^n-1)/(a-1))\log(a!)` (C3/RC3-1). Numerical values
(`output/routeC10_h2_barriers.json`): for two binary factors on the
4-letter product alphabet, the maximum possible ratio
`log|G_n|/4^n` is `0.347, 0.260, 0.152, 0.081, 0.042, 0.021` at
`n=1..6` and decays by `1/2` per level; for two binary factors on
alternating levels, `log|G_n|/2^n` shows the same decay. Thus the
obvious "slow factor × exponential factor" constructions cannot produce
an exponential-growth positive-entropy H2 obstruction.

### Proposition C10-2 (separating-depth + entropy-matching criterion for H2-o) — PROVED
Let `beta=lim_{R->infinity} log|B_R(G)|/R` be the word-growth rate of
the infinite finite-state group (the limit exists by submultiplicativity
of ball growth). Suppose along levels `n_j->infinity`:
(i) `beta>0` (exponential growth);
(ii) the level projection `pi_{n_j}` is injective on
`B_{C a^{n_j}}(G)` for some fixed `C>0` (equivalently the shortest
nontrivial word in the level stabilizer `St_G(n_j)` has length
`>C a^{n_j}`); and
(iii) `log|G_{n_j}|/a^{n_j} = beta C + o(1)`.
Then
\[
|B_{C a^{n_j}}(G_{n_j})|=|B_{C a^{n_j}}(G)|
\ge e^{(\beta-o(1))C a^{n_j}},
\tag{4}
\]
so
\[
\frac{|B_{C a^{n_j}}(G_{n_j})|}{|G_{n_j}|}\ge e^{-o(a^{n_j})}.
\tag{5}
\]
In particular the weaker ("subexponential-fraction") form **H2-o**
`|B_{C a^n}(G_n)| >= e^{-o(a^n)}|G_n|` holds, and `H3` with radius
`C a^{n_j}` follows:
\[
\log|B_{C a^{n_j}}(G_{n_j})|
\ge \bigl(\beta C-o(1)\bigr)a^{n_j}
=\bigl(\beta-o(1)\bigr)R_j.
\tag{6}
\]
If instead `log|G_{n_j}| - log|B_{C a^{n_j}}(G)|=O(1)`, then the original
constant-fraction H2 holds with `theta=e^{-O(1)}`.

Proof. Injectivity gives the first equality in (4); the exponential ball
lower bound is the definition of `beta`; (iii) divides (4) by `|G_n|`;
`R_j=C a^{n_j}` is geometric at consecutive/bounded-gap levels and
`a^{n_j}=R_j/C` gives (6). QED.

**Remarks.** (a) Injectivity + (iii) is a stringent matched-entropy
condition: injectivity implies `|B_{Ca^n}(G)|<=|G_n|`, hence
`beta C<=liminf log|G_n|/a^n`, while (iii) pins the limsup to `beta C`.
(b) The branch-delay example C5-5 (Basilica shortest kernel word
`~sqrt(a^n)`) violates (ii) at radius `C a^n`. (c) H2-o is weaker than
H2 and already sufficient for H3/SD (up to a polynomial fusion loss);
it is a useful target if exact constant-fraction coverage is too strong.

### Status of H2 in the target class — GOAL
Neither direction is settled for general exponential-growth finite-state
groups:
- **No proof:** H2/H2-o remains open beyond C10-2's matched-injectivity
  condition and the trivial H1 (`diam<=C a^n`) hypothesis.
- **No obstruction:** C9's two finite-state obstructions do not apply to
  the exponential-growth positive-entropy class (Grigorchuk has
  subexponential growth; the lamplighter has zero critical-depth level
  entropy). C10-1 shows the obvious product constructions lose positive
  critical entropy. A genuinely non-product mechanism would be needed
  to refute H2 in the target class.

### Hcrit vs Hsuper coverage — clarified
With H2-o added, the hybrid C-MH1' criterion has three sufficient
branches:
- **Hcrit-const:** H2 (constant fraction) or H1/H3/H4;
- **Hcrit-exp:** H2-o (subexponential fraction loss) at critical radius;
- **Hsuper:** supercritical `n=Theta(R)` layer mass with a proved fusion
  mechanism (conjugation paths RC3-6/C4-5 for lamplighter; corrected
  C8-3/C8-4 ranges; direct inner bounds of C10-3 below).

Lamplighter is covered only by Hsuper; Grigorchuk by none (outside target);
small exponential branch quotients (Basilica/GS3/Hanoi) show constant
critical fractions at computed levels but no asymptotic proof. All
three branches imply SD/T only together with their fusion hypotheses;
existence of a covering branch for every target group is **GOAL**.

## 2. C-MH2a/b: ball-local inner defect and finite-state realization barrier

### Proposition C10-3 (ball-local inner-defect bound via `N'`-balls) — PROVED
Let `Q` be finite, `N normal in Q`, `L_R=B_R(Q) cap N`. Then for every
`R`:
\[
M_N(R)\ \le\ |B_{2R}(Q)\cap N'|,
\tag{7}
\]
\[
M_Q(R)\ \le\ o_N\,|B_{2R}(Q)\cap N'|,
\tag{8}
\]
and hence the collision/chief bounds may be sharpened to
\[
c_N(L_R)\ \ge\ \frac{|L_R|}{M_Q(R)}
\ \ge\ \frac{|L_R|}{o_N\,|B_{2R}(Q)\cap N'|}.
\tag{9}
\]
Proof. Fix `x in L_R` and let `z in x^N cap L_R`. Then
`z x^{-1} in N'=[N,N]` and its word length is at most
`|z|+|x|<=2R`. The map `z |-> z x^{-1}` is injective, so
`|x^N cap L_R|<=|B_{2R}(Q) cap N'|`, giving (7).
For a `Q`-class `x^Q`, the number of `N`-classes contained in it is at
most `o_N` (C8-5; `Q` acts on the set of `N`-classes via the image of
order `o_N`). Each `N`-class `D` meeting `L_R` satisfies
`|D cap L_R|<=|B_{2R} cap N'|` by applying the same injective map to a
point `y in D cap L_R` and `z in D cap L_R`. Summing over at most `o_N`
`N`-classes gives (8). Equation (9) is the max-fibre bound
`c_N>=|L_R|/M_Q`. QED.

This bound is genuinely ball-local: it replaces the global `|N'|` of
C8-7 by the radius-`2R` ball inside `N'`. It is useful whenever the
layer ball does not fill `N'` at radius `2R`; when `2R>=diam` it reduces
to the global bound `|N'|`.

### Computational checks of C10-3 — COMPUTATIONAL
Exact small-level values from `output/routeC10_ball_inner.json`
(`B_2R cap N'` is the ambient word ball in `Q`):

| group | `R` | `|L_R|` | exact `c_N` | exact `M_N` | exact `M_Q` | `|B_{2R} cap N'|` | `o_N` | bound `M_N` | bound `M_Q` |
|---|---|---|---|---|---|---|---|---|---|
| grig012 L4 | 4 | 6 | 4 | 1 | 2 | 1 | 8 | 1 | 8 |
| grig012 L4 | 8 | 36 | 9 | 4 | 8 | 27 | 8 | 27 | 216 |
| grig012 L4 | 16 | 382 | 17 | 27 | 98 | 32 | 8 | 32 | 256 |
| basilica L4 | 4 | 5 | 3 | 1 | 2 | 4 | 16 | 4 | 64 |
| basilica L4 | 8 | 94 | 9 | 8 | 22 | 16 | 16 | 16 | 256 |
| gs3 L3 | 4 | 9 | 3 | 1 | 4 | 1 | 9 | 1 | 9 |
| gs3 L3 | 8 | 91 | 15 | 3 | 13 | 3 | 9 | 3 | 27 |
| a2t L2 | 3 | 5 | 3 | 1 | 2 | 7 | 4 | 7 | 28 |
| a2t L2 | 5 | 31 | 5 | 4 | 14 | 9 | 4 | 9 | 36 |
| a2t L2 | 9 | 81 | 8 | 9 | 36 | 9 | 4 | 9 | 36 |

All inequalities (7)-(9) hold. At grig012 L4, `R=4` the bound
`|B_8 cap N'|=1` is tight for `M_N=1` while the global `|N'|=32` is
useless; at `R=8` the bound `27<32` is already sharper than global.
At `R=16` the `2R=32` ball saturates `N'`, so only the global bound is
available. In the a2t L2 rows the relation `M_N(R)=|B_{2R} cap N'|` is
also tight at `R=3,7,9`. These are tiny-level checks, not asymptotic
statements.

### Finite-state realization of the wreath obstruction: barrier and open status
A direct root-fixing lift of two finite-state groups `H,K` to two
subtrees would use states `hat s` with root identity and sections
`(s,1)` (or `(1,t)`). In the standard Mealy-automaton definition the
section states `s,t` belong to the state set and therefore also act at
the root; the full state-generated group is no longer `H×K`
(root-fixing), and the lifted root-fixing subgroup is not the full
automaton group. If one allows a **distinguished generating subset**
with auxiliary non-generating states, the root-fixing lifts do generate
a group whose level-`n` quotient is `H_{n-1}×K_{n-1}`; taking
`H=Grigorchuk` (intermediate growth, positive entropy) and `K` an
exponential-growth finite-state group (e.g. lamplighter) would then
give an exponential-growth finite-state group with positive critical
entropy failing H2, since in any ball of radius `C a^n` the left
`H`-section lies in `B_R(H)` and
`|B_R(H_{n-1})|/|H_{n-1}| <= |B_R(H)|/|H_{n-1}| = exp(o(a^n))/exp(Theta(a^n)) -> 0`.
Under the standard all-states-generate convention this construction is
not available, and C10-1 shows coordinate/level-split direct products
lose positive entropy. Thus:
- the wreath trivial-outer/large-inner family of C8-6 remains an
  abstract finite-group obstruction;
- branch towers give finite-state examples with small `o_N` and
  `|G_n''|` a fixed positive fraction of `|G_n'|` (C9 data: grig level5
  `|N'|/|N|=1/16`, and now Basilica level5 `|G''|/|G'|=2^{12}/2^{18}=1/64`),
  but no finite-state realization of `o_N=1` with proven exponential
  inner defect is known;
- proving a finite-state constraint excluding such a realization, or
  constructing it with a more integrated automaton, remains **GOAL**.

## 3. Next-level `G_n''` growth for Basilica and a2t — COMPUTATIONAL
`output/routeC10_next_level.json`:

**Basilica exact GAP computation** (single process, nice 15): levels 4
and 5 give

| `n` | `|G_n|` | `|G_n'|` | `|G_n''|` | `log2|G_n''|/2^n` | `log2|G_n/G_n''|` |
|---|---|---|---|---|---|
| 4 | 4096=`2^12` | 256=`2^8` | 16=`2^4` | 0.250 | 8 |
| 5 | 8388608=`2^23` | 262144=`2^18` | 4096=`2^12` | 0.375 | 11 |

This confirms the same trend as C9 for the non-just-infinite Basilica
tower: the ratio `log2|G_n''|/2^n` rises from `0` (n=3) to `0.25` (n=4)
to `0.375` (n=5), and `|G/G''|` grows (`2^6,2^8,2^11`). Thus the
hypothesis `log|G_n''|=o(2^n)` is empirically false through level 5 for
Basilica as well, although C9-3's just-infinite proof does not apply
(Basilica abelianization is `Z^2`); an all-`n` Basilica lower bound
remains **GOAL**.

**a2t_e18bc378b8.** Atlas rows: n=1 order 6, n=2 order 324, `|G''|=9`
(ratio `0.352`), n=3 order 708588, `|G''|=6561=3^8` (ratio `0.470`,
index `108`), n=4 order `7.412e15` still `ORDERCAP` with no `derived2`
(`log2|G_n|/3^n=0.651`, positive entropy). No level-4 `G''` computed
here (would require a heavier permutation/quotient computation);
remains **GOAL** if wanted.

## 4. Status summary

- **PROVED:** C10-1 entropy-dilution barriers for coordinate-product and
  interleaved-level direct products; C10-2 separating-depth +
  entropy-matching criterion for H2-o/H3; C10-3 ball-local inner-defect
  bounds (7)-(9).
- **CONDITIONAL:** C10-2 applied to any specific tower satisfying
  injectivity + matched entropy; root-fixing direct-product H2
  obstruction only under a distinguished-generating-subset automaton
  convention.
- **COMPUTATIONAL:** exact ball-local `N'`-ball/M_N/M_Q tables at small
  radii for basilica L4, grig012 L4, gs3 L3, a2t L2; entropy-dilution
  numerical tables; exact Basilica level-4/5 orders and derived
  subgroup orders from GAP; atlas a2t_e18bc378b8 level-4 ORDERCAP data.
- **GOAL:** H2/H2-o for exponential-growth finite-state groups;
  non-product obstruction or proof; finite-state realization/constraint
  for the wreath obstruction; all-`n` Basilica `G''` bound and a2t
  level-4 derived order; global closure of C-MH1'/C-MH2a/C-MH2b.

## 5. Adversarial audit

1. **H2 remains open.** C10-1 is only a barrier to naive product
   constructions; it is not a no-go theorem for all finite-state
   automata. C10-2 is a sufficient implication with a strong
   injectivity/entropy-matching hypothesis; it does not prove H2 for any
   exponential-growth branch tower (Basilica delay violates injectivity
   at `C a^n`). No new exponential-growth finite-state H2 obstruction
   was constructed.
2. **H2-o vs H2.** H2-o permits fraction `e^{-o(a^n)}`, which suffices
   for positive critical rate H3 but is strictly weaker than constant
   fraction H2. The gap between the two remains; the C8/SD fusion losses
   at critical depth are polynomial in `R=Theta(a^n)`, subexponential in
   `a^n`, so H2-o is indeed sufficient for SD with the existing fusion
   bounds when `log|G_n''|` is subexponential; otherwise fusion loss may
   still block.
3. **C10-2 matched-entropy condition is restrictive.** Injectivity and
   `log|G_n|/a^n=beta C+o(1)` force equality between two independent
   asymptotic invariants; no example is verified. C8 ball domination
   also shows injectivity cannot hold with `beta C` strictly above the
   entropy rate.
4. **Ball-local inner bound (7) can degenerate to C8-7.** At critical
   radii in branch quotients often `2R>=diam(N')` (grig012 L4 at R=16,
   basilica L4 at R>=8), so `|B_{2R} cap N'|=|N'|` and no improvement
   over the global second-derived bound occurs. It helps only at small
   radii (`R=4,8` for grig012 L4, `R=4` for basilica/gs3) which are
   far from asymptotic critical scale. The bound is exact but its
   asymptotic usefulness is unproven.
5. **Wreath finite-state realization barrier is not a no-go theorem.**
   The argument that active section states must also generate the
   standard automaton group rules out the naive root-fixing lift, and
   C10-1 rules out simple coordinate/level-split products; a more
   integrated finite-state automaton could still realize a similar
   trivial-outer/large-inner phenomenon. Conversely no such realization
   was found. The distinguished-generating-subset construction is not a
   standard finite-state automaton group and is only an explanatory
   model.
6. **Basilica level-5 computation scope.** The GAP values
   `|G_5|=8388608`, `|G_5'|=262144`, `|G_5''|=4096` were obtained by a
   single nice/timeout GAP call `SelfSimilarLevelQuotient` plus two
   derived-subgroup calls; they are exact for level 5. They do not prove
   an all-`n` trend for `log|G_n''|/2^n`; only levels 3-5 are known
   (`0,0.25,0.375`). The atlas a2t level-4 derived order was not
   computed; `ORDERCAP` there refers to class-count cap, not nonexistence
   of `G''`.
7. **Small-level bias.** All exact collision/ball tables are levels
   `<=4`, orders `<=4096`; tightness of `M_N=|B_{2R} cap N'|` at a few
   rows is not evidence of an asymptotic identity.
8. **No closure.** C-MH1', C-MH2a and C-MH2b remain open. C10 adds
   entropy-dilution barriers, a conditional separating-depth criterion
   for H2-o, a genuinely ball-local inner-defect bound with small-level
   checks, and exact next-level Basilica second-derived data showing the
   failure of the `log|G_n''|=o(2^n)` trend continues through level 5.
