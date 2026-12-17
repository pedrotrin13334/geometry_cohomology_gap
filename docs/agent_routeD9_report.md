# Route D9 report: GS3/Hanoi new-type witnesses, abstract coset-tree counterexample to D-A′ without finite-state, and a2t_a15 Q_fixed/parity audit (2026-12-17)

Scope: Route D9 follow-up to D8.  Priorities: (1) D-C faithful
level-6 GS3/Hanoi witnesses and Basilica B′ localization; (2) D-A′
abstract construction/impossibility for the finite-abelianization
non-solvable class; (3) D-intrans/D6-D, especially the all-k
period-2 parity profile of `a2t_a15` (coordinated with A16's
transducer hierarchy).  Labels: **PROVED**, **CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**.  No shared doc was modified.

New artifacts (only these were written):
- `scripts/routeD9_audit.py` -> `output/routeD9_audit.json`
- `docs/agent_routeD9_report.md` (this file)

All computations were light and single-threaded.

---

## 1. D-C: new-type witnesses and Basilica

### Claim D9-1 (GS3/Hanoi3 level-6 new-type witnesses) — COMPUTATIONAL

`output/routeD9_audit.json` records explicit shortest words realizing
every new sphere cycle type at level 6 for `R≤8`.  In the generator
indexing of `routeD8_audit` (GS3 states `0=a,1=a^-1,2=t,3=t^-1`;
Hanoi states `0=a,1=a^-1,2=b,3=b^-1`):
- GS3 has 18 new-type witnesses.  At `R=8` the witness words include
  `02021203`, `02021212`, `02021312`, `02021313`, `02030213`,
  `02031213`, `02120213`, `02120313` (many begin with the alternating
  block `0202…`), with cycle-type summaries such as
  `{9:21,27:20}`, `{3:6,9:67,27:4}`, `{1:87,3:166,9:16}`.
- Hanoi3 has 12 new-type witnesses; at `R=8` they are `01020102`
  (`{1:486,243:1}`) and `01021012` (`{1:2,2:80,81:1,243:2}`), plus
  `R=6,7` witnesses such as `010101` (`{243:3}`), `012012`,
  `0101012`, `0102012`.

The witnesses show no immediate substitution/power family: the GS3
alternating blocks `0202…` account only for a polynomial family of
length-`R` words, and the other new types come from mixed
inverse/power patterns.  No explicit realizable exponential-type
family is extracted, and D7-1's realizability obstruction remains.
**COMPUTATIONAL / GOAL.**

### Claim D9-2 (Basilica B′ localization status) — GOAL / COMPUTATIONAL

No new structural localization theorem is obtained.  What is known:
- `B/B'≅Z²` infinite, so D3-5 finite-index localization fails and
  A10-RA34 blocks any `St(r)≤H≤B'`.
- D7-2/D8-2: level-quotient `B_n'` minimal generator numbers
  `1,3,3,3` at levels 2–5; greedy 3-generator metrics show max
  `D/B`-length ratio `0.50` at level 3 and `1.25` at level 4 (weak
  finite distortion evidence only).
- A direct attempt to generate `B_n'` by the three normal conjugates
  `[a,b]`, `a[a,b]a^{-1}`, `b[a,b]b^{-1}` failed at levels 3–5
  (orders 4 vs 8, 32 vs 256, 1024 vs 262144), so those fixed
  conjugates are not a uniform generating set; finite generation of
  `B'` remains open.

D-C remains **GOAL**.

---

## 2. D-A′: an abstract coset-tree counterexample without self-similarity

### Claim D9-3 (coset-tree construction; D-A′ fails for arbitrary level-transitive tree actions) — PROVED

Let `G` be any infinite finitely generated residually finite group.
Choose a descending chain of normal finite-index subgroups
`G=N_0 ≥ N_1 ≥ N_2 ≥ …` with `∩_n N_n = 1` (e.g.
`N_n = ∩{K ◁ G : [G:K]≤n}` suitably stabilized; residual finiteness
gives trivial intersection).  Let `T` be the coset tree whose level-`n`
vertices are the left cosets `G/N_n`, with parent map
`g N_{n+1} ↦ g N_n`.  Then:
1. `G` acts faithfully and level-transitively on `T` by left
   multiplication;
2. every rigid vertex stabilizer `rist_G(v)` for a non-root vertex
   `v` is trivial.

Proof.  Level-`n` action on `G/N_n` is transitive (left
multiplication) and faithful on the union of levels because
`∩_n N_n = 1`.  Let `v = g N_n` with `n≥1` and let `x∈rist_G(v)`.
Since `G` is infinite and `G/N_n` is finite, for `m>n` large enough
the level-`m` quotient has another vertex outside the subtree of `v`;
equivalently choose `h∈G` with `h N_n ≠ g N_n`.  As `x` fixes every
vertex outside `T_v` at every deeper level, for every `m' > n` we have
`x h N_{m'} = h N_{m'}`, hence `h^{-1} x h ∈ N_{m'}`.  Since this
holds for all sufficiently large `m'` and `∩ N_{m'} = 1`, we get
`h^{-1}xh = 1`, so `x=1`.  QED.

Apply to `G = SL(3,Z)` (or any finitely generated residually finite
non-solvable non-virtually-free group with finite abelianization;
`SL(3,Z)` is linear hence residually finite, has finite abelianization,
contains free subgroups / is not virtually solvable, and is not
virtually free).  The coset-tree action of `SL(3,Z)` is faithful,
level-transitive, has trivial rigid stabilizers, and `SL(3,Z)` is
non-solvable and not virtually free.  This is an **abstract
counterexample to D-A′ if the finite-state/self-similar/fixed-alphabet
hypotheses are dropped**.  In particular:
- there is no purely group-theoretic obstruction in the
  finite-abelianization non-solvable class to having finite/trivial
  rigid stabilizers;
- even allowing arbitrary spherically homogeneous rooted trees, D-A′
  fails;
- the proof of D-A′ must use the finite-state self-similar / fixed-
  degree structure essentially.

Caveat: the coset tree of `SL(3,Z)` has varying level degrees and the
action is not known to be finite-state or self-similar; it does not
refute the finite-state D-A′ as stated.  It does show that the D7-3
"diagonal subdirect finite-abelianization" hypothesis alone is not a
group-theoretic contradiction; self-similarity is the missing input.

### D-A′ status — GOAL

The finite-state self-similar finite-abelianization diagonal subdirect
class remains open; no finite-state counterexample or impossibility
proof is obtained.  D9-3 rules out purely abstract arguments.

---

## 3. D-intrans/D6-D: a2t_a15 Q_fixed and aggregate parity audit

### Claim D9-4 (Q_fixed is not a generic global property) — COMPUTATIONAL

`output/routeD9_audit.json` exhausts all words in `{x,y}` of length
`≤7` whose root permutation is a transposition and whose `y`-count
parity is odd.  The counts by `(y_parity,Q_fixed)` are:
\[
  (1,0): 63,\qquad (1,1): 64.
\]
Examples with `Q_fixed=1` include `y`, `yyy`, `xyyy`, `yxyy`, `yyxy`,
`yyyx`, `xxxxy`, `xxxyx`.  Hence `Q_fixed(w)=0` is **not** a
consequence of the root being a transposition plus `#y(w)` odd; any
all-k proof of `Q_fixed(w_k)=0` must use the specific return-word
structure `w_k`, not a general word identity.

### Claim D9-5 (aggregate parity rows through k=7) — COMPUTATIONAL

Extending D8 (k≤6) and A14 (k≤7), the parity rows through `k=7` are:
- `y`-count parity remains `1` for all `k=0..7`;
- root alternates `(0,2,1)` (even `k`) / `(2,1,0)` (odd `k`), fixed
  letter alternates `0` / `1`;
- suffix-image count vector `C_mod2` alternates
  `[1,1,0]` (even `k≥2`) / `[0,1,1]` (odd `k`);
- section parity vector `Q_mod2` alternates
  `[0,0,1]` / `[1,0,0]`;
- `Q_fixed(w_k)=0` for `k=1..7` (and `=1` at `k=0`).

The aggregate period-2 profile persists one more doubling step, but
the all-k proof remains **GOAL**.  Coordinated with A16: evaluating the
3-state suffix formula on a section requires the 9-state composite,
then 27 states, etc.; no fixed finite transducer closure is known.
D9-4 shows that no simple root/y-parity lemma can replace the
transducer induction.  Possible routes:
1. a global invariant on the return-word substitution `w_{k+1}=F(w_k)`
   (e.g. a linear recurrence over `F2` on aggregate parity statistics);
2. an orbit-specific transducer congruence (A12/A13/A16 open);
3. a direct solvability/type-richness argument for `a2t_a15`.

### D6-D status — CONDITIONAL / GOAL

D6-D (ternary persistent-spine split case is tame/solvable or
type-rich) remains unproved.  For `a2t_a15`, D9-4/D9-5 constrain the
parity analysis; even proving all-k `Q_fixed=0` would only establish
the all-k root-transposition property along the spine, not decide
tame versus type-rich.  The D7-4 finite-window ball-type data and D8
parity profile leave the decision open.

---

## 4. Adversarial audit summary

1. **D-C:** explicit level-6 new-type witnesses extracted (18 GS3,
   12 Hanoi); no obvious exponential family; D7-1 realizability
   obstruction stands.  Basilica: fixed conjugate generators fail;
   `B_n'` minimal generator data and small distortion ratios remain
   finite-level evidence only.  D-C OPEN.
2. **D-A′:** D9-3 PROVED: any infinite f.g. residually finite group
   acts faithfully level-transitively on its coset tree with trivial
   rigid stabilizers; `SL(3,Z)` gives a non-solvable,
   non-virtually-free counterexample with finite abelianization when
   finite-state/self-similar/fixed-alphabet is dropped.  Finite-state
   D-A′ remains OPEN; purely abstract finite-abelianization arguments
   are impossible.
3. **D-intrans/D6-D:** Q_fixed=0 is balanced versus Q_fixed=1 among
   short transposition-root words (63 vs 64), so no generic global
   property proof exists; aggregate period-2 parity profile verified
   through k=7 (`Q_fixed=0` k=1..7).  All-k parity proof and
   tame-vs-type-rich remain GOAL/CONDITIONAL.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD9_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD9_audit.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD9_report.md`
