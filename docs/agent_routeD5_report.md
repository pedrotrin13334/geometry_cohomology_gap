# Route D5 report: sphere-type increments, bounded-activity branch audit, and section-closure loop (2026-12-17)

Scope: continuation of Route D4 on the remaining gates: (1) D-C
direct exponential sphere variety/H-local for regular branch groups
and bounded-activity cases; (2) D-A′ just-infinite/branch classification
of diagonal subdirect finite-rigid-stabilizer groups; (3) D-intrans
beyond the pro-2 section obstruction.  Labels: **PROVED**,
**CONDITIONAL**, **COMPUTATIONAL**, **GOAL**.  No shared doc was
modified.

New artifacts (only these were written):
- `scripts/routeD5_audit.py` -> `output/routeD5_audit.json`
- `docs/agent_routeD5_report.md` (this file)

All computations were light and sequential.

---

## 0. Correction to earlier Route D growth labels — PROVED (literature/repo)

The earlier Route D/D2 table listed the **Grigorchuk group** as an
"exponential word growth" branch candidate.  This is false: the first
Grigorchuk group has **intermediate word growth** (Grigorchuk 1984;
the repo's own note `results/atlas/grigorchuk_infinite_growth.md`
records its intermediate growth and intermediate conjugacy growth).
Likewise Fabrykowski–Gupta has intermediate growth (already corrected
in Route D for FG).  The exponential-growth bounded branch families
are GS3, Basilica and Hanoi3 (plus Bellaterra, virtually free); the
Grigorchuk and FG groups are excluded from the hypothesis of T by
growth.  Their type-richness question is still a D-C structural
question (D-C as stated in Route D did not require exponential
growth), but they are not counterexamples to T.

---

## 1. D-C: sphere increments and bounded-activity branch cases

### Claim D5-1 (type-poorness is equivalent to subexponential new sphere types) — PROVED

For a finitely generated self-similar group `G`, define
`T_{m,l}` as the set of level-`m` cycle types realized by elements of
word length exactly `l`, and let `s_l` be the number of cycle types
that appear for the **first time** at exact word length `l` (taking
the union over levels; more precisely
`s_l = sup_{m,R} |T_{m,≤l} \ T_{m,≤l-1}|`).  Then:
1. If `G` is level-type-poor (Route D Section 0.1), then for every
   `ε>0`, for all sufficiently large `l`, `log s_l ≤ ε l`; hence
   `s_l = e^{o(l)}`.
2. Conversely, if `s_l ≤ e^{ε l}` for all sufficiently large `l`,
   then for every level `m` and radius `R`,
   `tau_m(R) ≤ Σ_{l≤R} s_l = O(e^{εR})`, so `G` is level-type-poor.

Consequently level-type-poorness is exactly the statement that new
sphere types have subexponential per-length growth; type-richness is
exactly the statement that new sphere types grow at least `e^{c l}`
along a subsequence/positive-density set of lengths.  In particular
H5 ("exponential sphere type variety") is not weaker than
type-richness: the two are equivalent up to replacing "ball" by
"new sphere" types.

### Claim D5-2 (bounded-activity branch audit) — COMPUTATIONAL / literature

The named bounded-activity branch families split by the hypotheses of
D3-5 (finite-index regular branch):

| family | word growth | regular branch subgroup | D3-5 depth-1 localization? | latest ball h_type |
|---|---|---|---|---|
| Grigorchuk `grig012` | intermediate | `K=< (ab)^2>^G`, index 16 | yes | (not in census; intermediate) |
| GS3 | exponential | `K=G'`, index 9 | yes | 0.368 (R=8) |
| Fabrykowski–Gupta | intermediate | `K=[G,G]` | yes (Route A9 says regular branch) | 0.243 (R=14) |
| Basilica | exponential | weakly regular over `B'`, **infinite index** | **no** (`B'` infinite index, linear word-metric equivalence fails) | 0.458 (R=12) |
| Hanoi3 | exponential | regular branch, branching `K` not identified in ledger; not just infinite | conditional on finite-index `K` | 0.307 (R=14) |
| Bellaterra | exponential (VF) | n/a | trivial rigid stabilizers | 0.321 (R=8) |

(Values from `output/routeD5_audit.json` `named_branch_type_rates`;
finite-window rates, not asymptotic.)

### Claim D5-3 (why depth-1 localization does not close D-C) — PROVED / CONDITIONAL

Assume `G` is regular branch over a finite-index subgroup `K`
(D3-5).  Depth-1 localization gives `K`-ball type supply inside
`G`-balls of linearly comparable radius, and conversely `G` type-poor
implies `K` type-poor (D3-5).  Therefore the localization step cannot
turn a hypothetical type-poor `G` into a contradiction: it simply
transfers the same subexponential type supply to the localized rigid
elements at depth 1.  Multiplying independent localized elements is
blocked by D3-6/D4-3: under type-poorness local sphere colours are
subexponential and cycle products have total word-length budget `≤KR`
(D4-2), giving only `e^{o(R)}` cycle types (up to the explicit
assignment caveat across distinct top cycle lengths in D4-3).

For Basilica the weak-branch subgroup `B'` has infinite index in `B`;
the finite-index word-metric equivalence used in D3-5 is unavailable,
so even depth-1 localization is not proved there.  Consequently:
- bounded-activity finite-index regular branch cases (GS3, Grigorchuk,
  FG; Hanoi if `K` finite index) satisfy H1 and depth-1 localization,
  but D-C still needs a direct exponential sphere-variety proof (D5-1)
  or the Route A finite-group/derived-length contradiction;
- the weakly regular Basilica case needs an additional weak-branch
  localization lemma.

D-C remains **OPEN (GOAL)**.

---

## 2. D-A′: just-infinite / branch and diagonal subdirect classification

### Claim D5-4 (just-infinite tame cases) — PROVED

Let `G` be an infinite finitely generated group.
1. If `G` is virtually free and just infinite, then `G` is virtually
   cyclic.  Proof: take a finite-index normal free subgroup `F_r`;
   finite index forces `r≥1`.  If `r≥2`, then `F_r'` is a nontrivial
   characteristic subgroup of the normal subgroup `F_r`, hence normal
   in `G`, and it has infinite index in `G` (infinite index in `F_r`),
   contradicting just infiniteness.  Thus `r=1` and `G` is virtually
   cyclic.
2. If `G` is finitely generated abelian and just infinite, then
   `G ≅ Z`.  (A f.g. abelian group of rank `≥2` has an infinite-index
   nontrivial subgroup.)
Hence any just-infinite group satisfying D-A′ via the VF or the
abelian/VS tame branch is virtually cyclic (or finite).

### Claim D5-5 (diagonal subdirect normal form and its limits) — PROVED

From D3-2 and D4-4: for a level-transitive self-similar group with
finite rigid stabilizers, at a level `m` with `rist_G(v)=1` for all
`v∈L_m`, the finite-index stabilizer `K=St_G(m)` embeds in
`G^{L_m}` with **all coordinate kernels trivial**; equivalently every
nonidentity `k∈K` has at least two nontrivial coordinate sections.
For `d=2`, `m=1`, Goursat's lemma upgrades this to `K` being the graph
of an isomorphism between its two section images.  For `d≥3`, or
`m>1`, the abstract subdirect relation
`{(g,h,k): φ(g)φ(h)φ(k)=1}` (injective `φ`) shows that trivial
coordinate kernels do not force the graph form.

No just-infinite/branch classification theorem is proved here.  In
particular, the natural question "just infinite + finite rigid
stabilizers + self-similar => virtually cyclic (or solvable)?" remains
open; D-A′ therefore remains **OPEN (GOAL)**.

### Claim D5-6 (finite-level normal-closure tests are inconclusive) — COMPUTATIONAL

Normal closure of one generator in finite quotients
(`output/routeD5_audit.json`):
- Bellaterra: normal closure of `b` has index 4 at levels 3 and 4;
- lamplighter: normal closure of `b` has index 2 at levels 3 and 4;
- `Z²` automaton 98: normal closure of `A` has indices 4,4,8 at levels
  3,4,5 (growing, consistent with the infinite-index normal subgroup
  `Z×0`).
The Bellaterra finite-quotient index is constant even though the
infinite Bellaterra group has a normal subgroup (normal closure of a
free factor) of infinite index (quotient `C_2*C_2` infinite).  Thus
finite-level normal-closure indices are not a reliable just-infinite
test, just as finite-level rigid stabilizers are not (D4-5).

---

## 3. D-intrans: section-closure loop beyond the pro-2 obstruction

### Claim D5-7 (section-closure loop for a2t_0a03c6c6c6) — PROVED

Use the Route A9 classification of `a2t_0a03`: `G=<x,y>`,
`x=(x,x,x)ρ` (`ρ` a 3-cycle), `y=(y,y,x)τ` (`τ` a transposition),
with `x^3=1`, `N=St(1)=<z,w>` abelian, `z=y^2`, `w=(xy)^2`, and
exact section formulas (Route A9):
\[
  z=(z,\;xy,\;yx),\qquad w=(y,\;w,\;x y x^{-1}).
\]
Hence the first-level section quotients are:
\[
  Q_0=\langle z,y\rangle=\langle y\rangle,\quad
  Q_1=\langle xy,w\rangle=\langle xy\rangle,\quad
  Q_2=\langle yx,xyx^{-1}\rangle,
\]
2-groups (`Q_0,Q_1` cyclic; `Q_2` a computed 2-group), consistent
with the pro-2 obstruction D4-6: none can be level-transitive on a
ternary tree.  Symbolic section
computation (`output/routeD5_audit.json`) gives:
\[
  \operatorname{sec}(y)=(y,y,x),\quad
  \operatorname{sec}(xy)=(xy,xy,x^2),\quad
  \operatorname{sec}(yx)=(x^2,yx,yx).
\]
Therefore the section closures satisfy:
- `Q_0^{sat}` contains `y` and its section `x`, so `Q_0^{sat} = G`;
- `Q_1^{sat}` contains `xy` and its section `x^2`; since `x^3=1`,
  `x=(x^2)^2`, and then `y=x^{-1}(xy)`, so `Q_1^{sat}=G`;
- `Q_2^{sat}` contains `yx` and its section `x^2`; then `x∈Q_2^{sat}`
  and `y=(yx)x^{-1}`, so `Q_2^{sat}=G`.

Thus for every first-level vertex the section closure of the
first-level section quotient is the **whole intransitive group `G`**.
Iterating the section-closure operator loops back to `G`; it is not a
descent to a proper level-transitive group.  Together with the pro-2
obstruction (the raw quotients `Q_x` are 2-groups and cannot be
level-transitive), this shows both naive section routes fail for
`a2t_0a03`, even though the group is tame (solvable of derived length
3 by Route A9).

### Claim D5-8 (a2t_a15d2e5ada status) — CONDITIONAL / COMPUTATIONAL

For `a2t_a15` the level-order formula `|G_n|=3·2^{3n-3}` (`n=3..8`,
Route A9) makes `St(1)` pro-2 at computed levels, so the raw section
quotients are 2-groups of orders `2,8,32` at levels 2–4 (D4-6) and
cannot be level-transitive.  The symbolic section closure loop has not
been proved all-level because `N=St(1)` is not classified as in A9;
the observed derived-length pattern `2+⌊log_2 n⌋` remains open.  This
is a concrete non-level-transitive open candidate (GOAL).

### D-intrans status (GOAL)

Beyond the pro-2 obstruction, D5-7 shows that the only structurally
available closure operation (`Q ↦ Q^sat`) can be trivial in the sense
that it returns the original intransitive group.  Hence no reduction
from arbitrary finite-state self-similar groups to level-transitive
ones is known; the intransitive case must be handled by tame/
solvability arguments (as in A9 for `a2t_0a03`) or by a new
structural dichotomy.  D-intrans remains **OPEN (GOAL)**.

---

## 4. Adversarial audit summary

1. **Growth-label correction:** the Grigorchuk group has intermediate
   word growth, not exponential; earlier Route D/D2 listings of it as
   an exponential branch candidate are withdrawn.  FG is intermediate
   too.  T is unaffected for those groups (excluded by growth).
2. **D-C:** D5-1 proves level-type-poorness is equivalent to
   subexponential new sphere types per exact length, so type-richness
   genuinely requires exponential sphere variety.  Depth-1
   localization D3-5 plus the multiset wall D3-6/D4-2/D4-3 cannot
   produce it from type-poorness; Basilica also lacks finite-index
   depth-1 localization.  D-C remains OPEN.
3. **D-A′:** just-infinite virtually free groups are virtually cyclic
   (D5-4); finite-rigid-stabilizer diagonal subdirect normal form and
   binary Goursat graph are proved, but no classification of the
   infinite diagonal case is obtained.  Finite-level normal-closure
   tests are inconclusive (Bellaterra constant index 4 despite
   infinite-index normal in the infinite group).  D-A′ remains OPEN.
4. **D-intrans:** for `a2t_0a03`, all first-level section quotients
   are 2-groups (not level-transitive), and their section
   closures equal the whole group `G` (D5-7): both closure/quotient
   routes fail.  `a2t_a15` is likewise pro-2 at computed levels; the
   all-level closure/derived pattern is open.  D-intrans remains OPEN.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD5_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD5_audit.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD5_report.md`
