# Route C11 report: approximate-kernel H2-o criterion, solvable trivial-outer constraint, and all-n Basilica second-derived lower bound

Date: 2026-12-17. Scope: Route C11 follow-up to C10. Only light
single-threaded computations were used. No shared docs were edited.

Status labels: **PROVED** / **CONDITIONAL** / **COMPUTATIONAL** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC11_h2_hypotheses.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC11_o1_constraint.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC11_basilica_bound.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC11_h2_hypotheses.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC11_o1_constraint.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC11_basilica_bound.json`
- this report.

Notation as in C8-C10: fixed finite-state automaton with `r0` states and
alphabet `a`; `G` infinite group, `G_n` level quotients, `St_G(n)` level
stabilizer, `B_R(G)` word ball, `beta=lim_R log|B_R(G)|/R` (exists by
submultiplicativity). H2 is the C8-2 constant theta-ball criterion at
radius `C a^n`; H2-o is the C10-2 subexponential-fraction variant
`|B_{C a^n}(G_n)| >= e^{-o(a^n)}|G_n|`; H3 is critical-radius ball growth.

## 1. H2/H2-o for exponential-growth finite-state groups

### Theorem C11-1 (approximate-kernel H2-o criterion) — PROVED
Let `beta>0`, fix `C>0`, and let `n_j->infinity` be levels with bounded
gaps. Let `R_j=C a^{n_j}`. Suppose:
1. `log|G_{n_j}|/a^{n_j} <= beta C + o(1)`;
2. the short-ball intersection with the level stabilizer is
   subexponential:
   \[
   \log|B_{2R_j}(G)\cap St_G(n_j)|=o(a^{n_j}).
   \tag{1}
   \]
Then
\[
|B_{R_j}(G_{n_j})|\ \ge\
\frac{|B_{R_j}(G)|}{|B_{2R_j}(G)\cap St_G(n_j)|}
\ \ge\ e^{(\beta C-o(1))a^{n_j}},
\tag{2}
\]
so `|B_{R_j}(G_{n_j})|/|G_{n_j}| >= e^{-o(a^{n_j})}`: H2-o holds, and
H3 follows at `R_j=C a^{n_j}` with rate `beta-o(1)`:
\[
\log|B_{R_j}(G_{n_j})|\ge(\beta-o(1))R_j.
\tag{3}
\]
Moreover (1)-(2) together with `|B_{R_j}(G_{n_j})|<=|G_{n_j}|` force
`log|G_{n_j}|/a^{n_j} >= beta C - o(1)`, so under condition 1 the
entropy matching `log|G_{n_j}|/a^{n_j}=beta C+o(1)` is automatic.

Proof. The map `pi_n:B_R(G)->B_R(G_n)` is surjective. Fix `y in B_R(G_n)`
and `x in B_R(G)` with `pi_n(x)=y`. If `x' in B_R(G)` has the same
image, then `x' x^{-1} in St_G(n)` and
`|x'x^{-1}|<=|x'|+|x|<=2R`, so the fibre over `y` has size at most
`|B_{2R}(G) cap St_G(n)|`. Dividing `|B_R(G)|` by this uniform fibre
bound gives (2), using the definition of `beta`. Condition 1 then gives
the fraction and (3); comparison with `|G_n|` gives the forced lower
bound on entropy. QED.

Thus C10-2's strict injectivity (`|B_{2R} cap St(n)|=1`) is replaced by
the weaker condition that the *number* of short kernel elements is
subexponential in `a^n`. Short kernel words are allowed if they are
sparse. The condition is still strong: for a branch tower with
exponentially many short kernel elements it fails.

### Checking C10-2 / C11-1 on explicit branch towers — COMPUTATIONAL / CONDITIONAL
Using the exact shortest nonzero kernel word lengths from C5
(`output/routeC5_kernel_access.json`; `output/routeC11_h2_hypotheses.json`):

| family | `n` | `a^n` | shortest kernel word | word/`a^n` |
|---|---|---|---|---|
| basilica | 4 | 16 | 2 | 0.125 |
| basilica | 5 | 32 | 4 | 0.125 |
| basilica | 6 | 64 | 4 | 0.0625 |
| basilica | 7 | 128 | 8 | 0.0625 |
| basilica | 8 | 256 | 8 | 0.03125 |
| gs3 | 3 | 27 | 6 | 0.222 |

For Basilica, injectivity on `B_{C a^n}(G)` requires
`shortest_kernel_word > C a^n`, i.e. `C < word/a^n`. At `C=1` this
already fails at levels 4-8. Under the C5-5 pattern
`shortest_kernel_word ~ 2^{n/2}=sqrt(a^n)` (verified n=4..8, all-`n`
formula open), `word/a^n -> 0`, so C10-2 injectivity fails for **every**
fixed `C>0` along large levels. For GS3, level 3 has `6/27=0.222<1`,
so C=1 injectivity fails there; later levels are uncomputed. Lamplighter
also fails injectivity at `C a^n` because its short kernel words have
length `O(n)<<2^n` (and its critical level entropy is zero anyway).

Consequently neither C10-2 nor C11-1 is verified on any explicit
branch tower: Basilica decisively violates the injectivity condition;
whether the weaker kernel-ball condition (1) holds is open (the kernel
contains short elements but their number could still be subexponential
or exponential — not determined). This leaves H2/H2-o for
exponential-growth finite-state groups **GOAL**.

### Non-product obstruction — still GOAL
No new non-product obstruction to H2 was found. C10-1 already rules out
coordinate-product and level-split product constructions (they lose
positive critical entropy), and the C10 root-fixing lift is blocked
under the standard all-states-generate convention (see C11-2 below for
a further derived-layer constraint). A counterexample, if it exists,
must be an integrated automaton whose short kernel elements collapse
most of `B_{C a^n}(G)` without the level entropy vanishing; no such
example is known.

## 2. Finite-state realization / constraint for the wreath obstruction

### Theorem C11-2 (solvable derived-layer trivial-outer constraint) — PROVED
Let `Q` be a finite **solvable** group and suppose `N=Q'` is nonabelian.
Then
\[
o_N=[Q:N C_Q(N)]>1.
\tag{4}
\]
Proof. Assume `o_N=1`. Then `Q=N C_Q(N)=N C`, and `N` commutes
elementwise with `C=C_Q(N)`. Hence
\[
Q'=[NC,NC]=[N,N][C,C]=N'[C,C].
\]
Since `Q'=N`, we get `N=N'[C,C]`. Also `[C,C]<=C` and
`[C,C]<=Q'=N`, so `[C,C]<=N cap C=Z(N)`. Therefore `N=N' Z(N)`. Passing
to `N/Z(N)`,
\[
N/Z(N)=(N'Z(N))/Z(N)=(N/Z(N))',
\]
so `N/Z(N)` is a finite solvable perfect group, hence trivial. Then
`N=Z(N)` is abelian, contradicting the hypothesis that `N` is
nonabelian. QED.

**Scope.**
- Every level quotient of a binary or ternary finite-state automaton
  whose images are `p`-groups (in particular the binary branch examples
  Basilica, Grigorchuk, `a2t_e18bc378b8` when its level quotient is the
  relevant solvable group, and the 3-group GS3) is solvable; also
  `W_n(a)` is solvable for `a=2,3,4` since `S_a` is solvable. For `a>=5`
  `W_n(a)` is not solvable and a nonabelian perfect derived factor could
  in principle occur.
- The C8-6 wreath family `Q=N x C_p` has `o_N=1`, but `N=W_m` is a
  **non-derived** normal subgroup: `Q'=N'=B_0` is abelian. Thus it does
  not violate (4) and does not give a Route C derived-layer example.
- The small branch derived layers in C8/C10 all have nonabelian `N=G'`
  and `o_N>1`: basilica L4 `o_N=16`, grig012 L3 `8`, grig012 L4 `8`,
  gs3 L3 `9`, a2t L2 `4` (`output/routeC11_o1_constraint.json`). This
  is consistent with (4).

The constraint only says `o_N>=2` for nonabelian derived layers in
solvable quotients; it does not bound `o_N` polynomially at supercritical
depth or exclude large inner classes with `o_N=2`. Combined with the
C10 root-lift and entropy-dilution barriers, the finite-state
realization of the exact `o_N=1`/large-inner wreath phenomenon under the
standard all-states-generate convention remains **GOAL**. Finding an
integrated solvable quotient with `o_N>1` small and provably exponential
inner defect would also realize the relevant Route C obstruction, and
is likewise open.

## 3. Basilica all-`n` `G_n''` lower bound

### Theorem C11-3 (Basilica second-derived weak-branch recurrence) — PROVED deduction; CONDITIONAL on the standard weak-branch property
Assume the standard weak-branch inclusion for the Basilica group `G`:
\[
\psi(G'\cap St_G(1))\supseteq G'\times G',
\tag{5}
\]
where `psi` is the first-level section map of root-fixing elements.
Then `G''=[G',G']` satisfies
\[
|G_n''|\ \ge\ |G_{n-1}''|^2\qquad(n\ge5),
\tag{6}
\]
and, using the exact base value `|G_4''|=16=2^4` (C10 GAP
computation),
\[
\log_2|G_n''|\ \ge\ 2^{n-2},\qquad
\frac{\log_2|G_n''|}{2^n}\ge \frac14
\quad\text{for all }n\ge4.
\tag{7}
\]
In particular `log|G_n''| = Omega(2^n)` and the C8-8 hypothesis
`log|G_n''|=o(2^n)` fails for all `n>=4`; the second-derived chief-layer
route cannot close the Basilica tower at critical radius.

Proof. Every element of `G''` is a product of commutators of elements of
`G'`. Take `x,y in G''`; write `x=prod_i [u_i,v_i]` and
`y=prod_i [u_i',v_i']` with `u_i,v_i,u_i',v_i' in G'`. By (5), for each
`i` there exist `alpha_i,beta_i in G'` with
`psi(alpha_i)=(u_i,u_i')` and `psi(beta_i)=(v_i,v_i')`. Then
`psi([alpha_i,beta_i])=([u_i,v_i],[u_i',v_i'])` and the product
`gamma=prod_i [alpha_i,beta_i]` lies in `G''` and has
`psi(gamma)=(x,y)`. Hence `psi(G'') supseteq G'' x G''`: `G''` is weakly
branch over itself. Passing to depth-`n` quotients gives
`|G_n''| >= |G_{n-1}''|^2`, and induction from `|G_4''|=16` gives (7).
QED.

**Data check** (`output/routeC11_basilica_bound.json`, C10 GAP):

| `n` | `a^n=2^n` | actual `|G_n''|` | lower `log2|G_n''|` | actual `log2|G_n''|` | actual ratio |
|---|---|---|---|---|---|
| 3 | 8 | 1 | - | 0 | 0 |
| 4 | 16 | 16 | 4 | 4 | 0.250 |
| 5 | 32 | 4096 | 8 | 12 | 0.375 |
| 6 | 64 | not computed | 16 | - | - |
| 7 | 128 | not computed | 32 | - | - |
| 8 | 256 | not computed | 64 | - | - |

Level 6 (`|G_6|=2^45~3.5e13`) was not computed: it is heavier than the
light budget. The weak-branch recurrence already proves the all-`n`
lower bound (7) under (5); the actual level-5 value `4096` exceeds the
bound `2^8=256`.

**Status of (5).** The weak-branch-over-`G'` property of the Basilica
group is standard (and was noted in the Route D/C5 context: Basilica is
weakly branch over the infinite-index `B'=G'`, not regularly branch over
a finite-index subgroup). It is not re-proved here from the automaton
recursion; the deduction (6)-(7) from (5) is elementary and proves the
all-`n` lower bound conditional on this standard property. Even if the
inclusion (5) required a fixed depth/extra index, a two-step or constant
factor recurrence would still give `log2|G_n''|>=c 2^n` with `c>0`.

## 4. C-MH coverage after C11

- **Hcrit-const / Hcrit-exp:** H2 (constant fraction) and H2-o
  (subexponential fraction loss) remain unproved for exponential-growth
  finite-state groups; C11-1 gives a weaker approximate-kernel
  sufficient condition, and Basilica is shown to violate C10-2's
  injectivity at critical radius. C10-1 entropy-dilution barriers and
  C11-2 derived-layer constraint rule out the simplest constructions of
  a non-product obstruction, but no obstruction in the target class is
  known.
- **Hsuper:** unaffected; lamplighter remains covered by conjugation
  paths. For Basilica, the second-derived chief criterion is now
  provably unavailable all-`n` (C11-3), so any closure of the Basilica
  SD/T must use a different mechanism (e.g. direct class growth or a
  non-derived layer/access argument).
- **C-MH2 derived second-order route:** refuted for Grigorchuk/GS3
  (C9-3) and now for Basilica (C11-3 conditional on weak branch).
- **Wreath obstruction:** remains abstract; C11-2 adds the solvable
  `o_{Q'}>1` constraint.

## 5. Status summary

- **PROVED:** C11-1 approximate-kernel H2-o criterion; C11-2 solvable
  derived-layer constraint `o_{Q'}>1`; C11-3 recurrence deduction
  `|G_n''|>=|G_{n-1}''|^2` and lower bound from weak branch (the
  deduction is proved; the weak-branch hypothesis is standard
  literature, hence the combined statement is CONDITIONAL below).
- **CONDITIONAL:** C11-3 all-`n` Basilica lower bound under the standard
  weak-branch inclusion (5); C11-1 applied to any explicit tower
  satisfying its kernel-ball and entropy conditions (none verified).
- **COMPUTATIONAL:** C10-2 hypothesis check table for Basilica n=4..8
  and GS3 n=3; branch outer indices for nonabelian derived layers
  (all >1); Basilica lower-bound table reproducing exact n=4,5 values.
- **GOAL:** H2/H2-o for exponential-growth finite-state groups; a
  non-product obstruction; finite-state realization or full constraint
  for the wreath trivial-outer/large-inner phenomenon; all-`n` proof of
  Basilica weak-branch inclusion if desired; closure of
  C-MH1'/C-MH2a/C-MH2b.

## 6. Adversarial audit

1. **C11-1 may be hard to satisfy / vacuous on branch towers.**
   The subexponential kernel-ball condition (1) is not checked for any
   group; Basilica has very short kernel words (`sqrt(a^n)`), and the
   number of such short kernel elements may well be exponential in
   `a^n`. The theorem is a strictly weaker sufficient criterion than
   C10-2, not a proof of H2-o for branch towers. Its entropy condition
   also forces approximate matching with `beta C`.
2. **Basilica failure of C10-2 uses the C5-5 pattern for general C.**
   At `C=1`, failure is computational for n=4..8 (`shortest <=8<2^n`);
   for arbitrary fixed `C>1`, the conclusion uses extrapolation of the
   observed `2^{floor((n-1)/2)}` pattern, whose all-`n` proof remains
   open per C5-5. GS3 is checked only at level 3. No all-`n` girth lower
   bound is proved here.
3. **C11-2 scope.** The theorem requires `Q` finite solvable and
   `N=Q'`. For alphabets `a>=5`, `W_n(a)` is not solvable, so a
   nonabelian perfect quotient of a derived layer is not excluded by
   this argument. It also only says `o_N>1`, not that `o_N` is
   polynomial or that inner classes are small; `o_N=2` with huge inner
   defect is not excluded.
4. **Wreath obstruction still not tied to Route C derived layer.**
   C8-6's `Q=N x C_p` has `Q'=N'` abelian; its trivial-outer
   phenomenon concerns a non-derived normal subgroup. A finite-state
   tower with `N=G_n'` and `o_N=2` (or any small value) and provably
   exponential inner defect remains unknown. The C10 root-lift barrier
   and C11-2 constraint do not together constitute a no-go theorem.
5. **C11-3 depends on the standard Basilica weak-branch inclusion.**
   The inclusion `psi(G' cap St(1)) >= G' x G'` is assumed from
   literature; it is not re-derived from the Mealy recursion here.
   If it holds only after a fixed number of levels or with an index
   factor, the recurrence gains a constant factor and still yields
   `log2|G_n''| >= c 2^n` for some `c>0`; the exact constant `1/4`
   depends on the depth-1 form. The base value `|G_4''|=16` is exact
   from C10 GAP; level 6 was not computed.
6. **Small-level bias.** All exact branch/derived checks remain at
   levels `<=5`; the all-`n` assertions are either conditional on
   literature weak-branch/just-infinite properties or open.
7. **No closure.** C-MH1', C-MH2a and C-MH2b remain open. C11 supplies a
   weaker H2-o sufficient criterion, explicit failure of C10-2 on
   Basilica, a solvable-group constraint on trivial outer action for
   derived layers, and an all-`n` Basilica second-derived lower bound
   conditional on the standard weak-branch property.
