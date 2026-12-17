# G3f fork report: delayed-kernel inflation, small-rank p-group reduction, slack M and decorated-orbit audits

Date: 2026-12-17. Scope: continuation of G3 after G3e, attacking the
remaining obligations `G3e-O6`, `G3e-O8`, `G3e-O4`, `G3e-O2`, with
structural comments on `G3e-O1/O7`. Builds on
`docs/agent_g3e_report.md`, `agent_g3d_report.md`, `agent_g3c_report.md`,
`agent_g3b_report.md`, `docs/no_automata_survives_dashboard.md` and the
G3 entries of `docs/analytic_proof_worklog.md`. No shared docs were
edited.

Status labels: **PROVED**, **PROVED UNDER HYPOTHESES**,
**COMPUTATIONAL**, **GOAL/CONJECTURE**. Every new statement is audited
adversarially in Section 5.

New files:
- `scripts/g3f_delayed_kernel.py` -> `output/g3f_delayed_kernel.json`
- `scripts/g3f_pgroup_audit.py` -> `output/g3f_pgroup_audit.json`
- `scripts/g3f_pgroup_census.py` -> `output/g3f_pgroup_census.json`
- `scripts/g3f_decorated_orbit.py` -> `output/g3f_decorated_orbit.json`
- `scripts/g3f_slack_cap.py` -> `output/g3f_slack_cap.json`
- `docs/agent_g3f_report.md` (this file)

## 1. O6: delayed kernel words of length 9..16 and tight ball inflation

Throughout write `G=G_m`, `P=G_1`, `pi=pi_m:G->P`, and assume the tight
zero-excess budget `E_cl^G(B_8(G))=E_P(B_8(P))`.

### Lemma G3f-1 (tight-budget delayed-kernel/fiber-inflation equivalence) — PROVED

Under the tight budget above, the following are equivalent:
1. there exists a nonidentity kernel word of word length `L` with
   `9 <= L <= 16` (necessarily `L >= 9` because `B_8(G) cap ker(pi)={1}`
   by Lemma 19 and tightness);
2. `pi` is not injective on `B_8(G)`;
3. `|B_8(G)| > |B_8(P)|` (strict ball inflation over the root ball).

Moreover in this case:
- for every split `k=u v` of a kernel word `k` with `|u|,|v|<=8`, the
  elements `u` and `v^{-1}` are distinct elements of `B_8(G)` with the
  same root image `p=pi(u) in B_8(P)`; they are `G`-conjugate
  (Corollary 27.1), hence have the same order and cycle type;
- conversely any two distinct `x,y in B_8(G)` with `pi(x)=pi(y)` give a
  nonidentity kernel word `x y^{-1}` of length `<=16`, and if
  `B_8(G) cap ker(pi)={1}` its shortest word length is in `[9,16]`;
- the shortest nonidentity kernel word length `L_min`, when `<=16`,
  equals the minimum over same-root pairs of the shortest word length
  of `x y^{-1}`; and each root fiber satisfies
  `|pi^{-1}(p) cap B_8(G)| <= #{factorizations p=ab in B_4(P)}`
  (G3e-3(4)), hence `|B_8(G)| <= |B_4(P)|^2`.

**Proof.** `(1)=>(2)`: split `k=u v` with `|u|,|v|<=8` (possible as
`L<=16`); then `pi(u)=pi(v)^{-1}`, so `u` and `v^{-1}` are in `B_8(G)`
with the same root `pi(u)`; if `u=v^{-1}` then `k=uv=1`, false.
`(2)=>(3)` uses `pi(B_8(G))=B_8(P)` (Lemma 18): a surjection
`B_8(G)->B_8(P)` which is not injective implies strict cardinal
inequality. `(3)=>(2)` is immediate from the same surjection.
`(2)=>(1)`: distinct `x,y in B_8(G)` with equal image give nonidentity
`k=x y^{-1}` of length `<=16`; tightness forbids `k in B_8(G)`, so its
word length is `>=9`. Conjugacy is Corollary 27.1. QED.

**Audit.** The lemma is an exact dichotomy; it does not say that such
inflation forces extra classes or saturation failure. Indeed the next
two examples show it does not.

### Counterexample/data G3f-2 (tight delayed kernel length 9..16 exists) — COMPUTATIONAL

`scripts/g3f_delayed_kernel.py`, output `g3f_delayed_kernel.json`:

**(A) Dihedral central extension `D_{2m} -> D_m`** with generating pair
of reflections `s,t`, kernel `<(st)^m>` of shortest word length `2m`.
Computed for `m=5..12`:
- `m=8` (`G=D_16` rotation order 16, order 32; `P=D_8`, order 16):
  kernel word `(st)^8` has length `16`; `|B_8(G)|=17` while
  `|B_8(P)|=16` (one inflated fiber), `E_cl^G(B_8)=7=E_cl^P(B_8)=7`
  (tight), ball sizes `[1,3,5,...,17]`. Stage-1 numerical conditions
  fail: `beta=log17/8=0.354<0.6`, `|B_8|/|B_7|=17/15=1.133<1.5`,
  saturation `17/32=0.531>1/2`.
- For `m=5,6,7` (kernel lengths 10,12,14) the extension is **not**
  tight: `E_cl^G=7 > E_cl^P=4,6,5` (the even rotation-order extension
  splits the root reflection class); `B_8(G)=17` still.
Thus tightness does not forbid delayed kernels in `[9,16]`, but this
family fails the stage window.

**(B) q11 pure-V Mealy level-2 group (the strongest stage-window
tight example).** Root `P=C11 ltimes F2^10` (order 11264) acting
faithfully on `A=22` letters; states `{I,H,M}` with root outputs
`1,h,m` (`h` rotates pairs, `m` flips pairs 0 and 1), transitions
`H -> M` on `A_H={0,2,3,6,11,13,14,15,16,18}` else `I`, and
`M -> M` on `A_M={7,8,9,10,12,13,15,16,17,18}` else `I`. Independent
verification in `g3f_delayed_kernel.py`:
- `|P|=11264`, `|B_8(P)|=466`, `E_cl^P(B_8)=16`;
- `|B_8(G_2)|=520`, ball sizes `[1,4,10,22,44,84,156,286,520]`,
  `|B_8|/|B_7|=520/286=1.818>1.5`, `beta=log520/8=0.7817>0.6`;
- saturation `520/11534336 = 4.5e-5 < 1/2` (using the GAP order
  `|G_2|=2^20*11=11,534,336` recorded in the worklog);
- `B_8(G_2) cap ker(pi_2)={1}` (no short kernel elements);
- `pi_2(B_8(G_2))` has size `466`; there are **54 fibers of size 2**,
  giving explicit nonidentity kernel words of lengths `12,14,16`
  (sample length-12 word stored in the JSON);
- `g_1=2`, `g_2=2` effective states (so this is also an O1/O7 datum:
  tight `E_cl=16`, all stage-1 numerical inequalities, `g=2`);
- exact `E_cl^{G_2}(B_8)=16` is the Expert B/worklog computation (the
  script records the source; our independent checks verify the `520`
  ball, kernel-free `B_8`, and the 54 size-2 fibers forcing strict
  inflation over the 466 root ball and `E_cl>=E_cl^P=16`);
- **finite stabilization, proved independently:** `M_2^2=1` as
  permutations of `A^2`, all transition sections of all states lie in
  `{I,M}`, and the root permutation of `M` is an involution. Hence
  Corollary 25.1 applies and gives `G_n ~= G_2` for all `n>=2`
  (levels stabilize finitely; the tower is not non-finite).

**Consequence for O6.** Under tight budget, delayed kernel words of
length `9..16` do **not** by themselves force `E_cl>=17` or violate
`beta`, `|B_8|/|B_7|` or saturation. The q11 pure-V table meets every
stage-1 numerical condition together with `E_cl=16` tight and an
explicit length-12 kernel word; it is excluded only by the non-finite
condition (proved here via Corollary 25.1). Thus any closure of O6 in
the non-finite window must use the Mealy/non-finiteness machinery
(G2 section-state stabilization), not a purely numerical class/ball
inequality. **GOAL remains:** show a non-finite tight candidate cannot
retain a delayed kernel word of length `9..16` at every level (or
force `>=17` classes / saturation failure using non-finiteness).

### Audit correction G3f-A1 (non-finite vs not-isomorphic-to-P) — PROVED

G3e-2 states in its opening notation: "Non-finite is equivalent to
`G_m` never being isomorphic to `P` via `pi_m` for any `m`." This
equivalence is **false**. The valid implication is
`(G_m ~= P for some m) => all higher levels stabilize at P`; hence
`non-finite => G_m not ~= P for every m`. The converse fails already
under tight budget at `E_P=16`: the q11 pure-V level group `G_2` above
is tight with `E_cl=16=E_P`, is **not** isomorphic to `P` (nontrivial
kernel), yet `G_n ~= G_2` for all `n>=2` by Corollary 25.1 (finite
stabilization at a larger group).

**Audit impact:** G3e-2 and G3d-4 proofs only use the valid direction
`non-finite => G_m not ~= P` (contradicting tight collapse `G_m~=P`),
so their conclusions remain valid. Only the stated equivalence and
the wording of the non-finite audit need correction when integrating.

## 2. O8: small-rank p=2,3 p-group quotient families

### Audit correction G3f-A2 (Corollary G3-E(3) generator-image order claim) — PROVED

Corollary G3-E(3) claims that in a surviving p-group quotient `Q`
(p=2, d<=4) the state-generator images in `Q` have order `<=16`
(and `<=9` for p=3), arguing that 17 powers of an order-`>=17` image
would give 17 classes. This argument works in an **abelian** quotient
(Lemma 7) but is **false in a nonabelian p-group**: the 17 powers can
be conjugate and occupy fewer classes.

**Explicit counterexample.** Let `Q=D` be the dihedral 2-group with
rotation order `32` (group order `64`, `d(Q)=2`, `|Q/Phi(Q)|=4`),
generated by `x=r` (order `32`) and a reflection `s` (order `2`).
`scripts/g3f_pgroup_audit.py` part A computes
`|B_8|=32` (sizes `[1,4,8,12,16,20,24,28,32]`) and
`E_cl^Q(B_8)=11 <= 16`. Thus an image of order `32 >=17` coexists with
`E_cl<=16`. The metacyclic group `C_{32} \rtimes C_8` (action `x->x^3`)
also illustrates the gap: the 17 powers `x^k`, `|k|<=8`, of a generator
of order 32 fall in only **8** conjugacy classes (`E_cl=34` on the
whole ball). p=3 analogues: `C_9 \rtimes C_3` (order 27, generator
order 9, saturated ball 27, `E_cl=11`), `C_{27} \rtimes C_3` (order 81,
generator order 27, saturated ball 81, `E_cl=33`).

**Valid surviving parts of Corollary G3-E(3):** `|Q/Phi(Q)|<=16` and
`d(Q)<=4` (p=2), `d(Q)<=2` (p=3); for `p>=5`, `d(Q)<=1` makes `Q`
cyclic/abelian, where Lemma 7 genuinely bounds generator orders and
gives `Q=1` or `C_p`; `p>=17` gives `Q=1`. The generator-order bounds
in nonabelian `Q` must be dropped from the shared lemma.

### Lemma G3f-3 (d=1 and p=2, d=4 elimination; rank reductions) — PROVED

Let `G` be a finite p-group generated by `S`, with
`E_cl^G(B_8(S)) <= 16`. Let `d=d(G)` be its minimal generator number,
and let `T subset S` be a minimal generating subset of size `d`.
1. `p=2, d=1` or `p=3, d=1`: `G` is cyclic, so `|B_8|<=17`, impossible
   in the stage-1 window `|B_8|>=122`.
2. `p=2, d=4`: either `|B_8|<=16` or `E_cl^G(B_8(S))>=17`.
   Indeed `Q=G/Phi(G)=C2^4`, `|B_8(Q)|=16`. `Phi(G)` is normally
   generated by `x_i^2` (length 2) and `[x_i,x_j]` (length 4),
   `x_i in T`, all lying in `B_4(T) subset B_8(S)`. If `Phi=1` then
   `|G|=16`, so `|B_8|<=16`. If `Phi!=1`, some such short word is a
   nonidentity element of `ker(G->Q) cap B_8(S)`; Lemma 19 applied to
   `G->Q` gives `E_cl^G(B_8(S)) >= E_cl^Q(B_8(Q))+1 = 17`.
3. The remaining rank cases are `p=2, d in {2,3}` and `p=3, d=2`.

**Proof.** Part 2 uses only `T subset S`, so it applies to any
generating set `S` of `G`. QED.

### Lemma G3f-4 (abelianization classification in the residual rank cases) — PROVED (with finite abelian checks)

In the residual cases of Lemma G3f-3, let `A=G^{ab}` with induced
generating images from `S`. By quotient monotonicity and Lemma 3/30,
`|B_8(A)| <= E_cl^G(B_8(S)) <= 16`. Also all generator-image orders in
`A` are `<=16` (p=2) or `<=9` (p=3) by Lemma 7. Exhaustive finite
checks over all generating tuples (script-exploratory exact
enumeration; recorded in audit JSON notes) give:
- `p=2, d=2`: `A=C2^2` (`|B_8|=4`) or `A=C4 x C2` (`|B_8|=8`).
  (`A=C8 x C2` and `A=C4 x C4` have `|B_8|=16`; then
  `E_cl^G >=16` and equality would force `B_8(G) cap G'={1}`. But `G'`
  is normally generated by the single commutator `[t1,t2]` of length 4
  in `B_4(T) subset B_8(S)`; if `G'!=1`, some conjugate/commutator is a
  nonidentity element of `G' cap B_8`, giving `E_cl>=17`. Hence
  `G'=1`, `G=A` has order 16, impossible with `|B_8|>=122`.)
- `p=2, d=3`: `A=C2^3` (`|B_8|=8`). (`C4 x C2^2` has `|B_8|=16`,
  similarly forcing `G'=1` and `|G|=16`; all larger rank-3 abelian
  2-groups have `|B_8|>=17`; checked exhaustively over generating
  triples up to order 128 and elementary counting above.)
- `p=3, d=2`: `A=C3^2` (`|B_8|=9`); `C9 x C3` and `C9 x C9` have
  `|B_8|=27,81 >16` for every generating pair (exhaustive over
  orders 9, 27, 81).

**Audit.** The abelianization classification is a finite abelian group
statement; the p=2 rank-2/rank-3 and p=3 rank-2 ranges were exhausted
over all generating tuples. It does not by itself eliminate the
residual rank cases; it prepares Lemma G3f-5.

### Lemma G3f-5 (class-2 quotient order bound and gamma-3 delay dichotomy) — PROVED

In the residual cases (`p=2, d in {2,3}`; `p=3, d=2`) with
`E_cl^G(B_8(S))<=16`, let `Q=G/gamma_3(G)` (nilpotency class `<=2`)
with quotient abelianization `A=G^{ab}`. Then:
1. Order bounds:
   - `p=2, d=2, A=C2^2`: `|Q|<=8`;
   - `p=2, d=2, A=C4 x C2`: `|Q|<=16`;
   - `p=2, d=3, A=C2^3`: `|Q|<=64`;
   - `p=3, d=2, A=C3^2`: `|Q|<=27`.
   Consequently `|Q|<=64` in all residual cases.
2. Therefore if `G` has nilpotency class `<=2`, then `G=Q` has order
   `<=64`, which contradicts saturation `<1/2` together with
   `|B_8|>=122` (which forces `|G|>244`). Every stage-window residual
   candidate must have nilpotency class `>=3` (`gamma_3(G)!=1`).
3. Since `|B_8(G)|>=122>64>=|Q| >= |pi_Q(B_8(G))|`, the map
   `pi_Q:B_8(G)->Q` cannot be injective. Thus there exist distinct
   `x,y in B_8(G)` with the same image in `Q`; `z=x y^{-1}` is a
   nonidentity element of `gamma_3(G)` of word length `<=16`.
   - If `z in B_8(G)`, then `B_8(G) cap gamma_3(G) != {1}` is a short
     kernel element for the quotient `G->Q`; Lemma 35/Lemma 19 charges
     at least one extra `G`-class over the `Q`-classes in `B_8`.
   - Otherwise the minimal word length of `z` is in `[9,16]`: a
     **delayed gamma-3 kernel word** over the class-2 quotient `Q`.
   Thus the small-rank p-group residual is rigorously reduced to a
   class-2 p-group quotient `Q` of order `<=64` together with either
   short gamma-3 classes or delayed gamma-3 kernel words of length
   `9..16` (the O6 branch).

**Proof.** In `Q` (class 2) `Q'` is central and generated by the
commutators `[t_i,t_j]` of the minimal generators `t_i`. From Lemma
G3f-4's abelianization forms, all squares (p=2) or cubes (p=3) of the
relevant generators lie in `Q'`; for `A=C4 x C2` the order-2 generator
`t_2` has `t_2^2 in Q'` central, so
`1=[t_2^2,t_1]=[t_2,t_1]^2`, giving `|Q'|<=2`; in the other p=2
cases all `t_i^2 in Q'`, giving `[t_i,t_j]^2=1` and `Q'` elementary of
rank `<=C(d,2)`; in p=3 all `t_i^3 in Q'`, giving
`[t_i,t_j]^3=1` and `|Q'|<=3`. Hence `|Q|=|A||Q'|` is bounded by the
listed values. The rest is pigeonhole and Lemma 35. QED.

### Computational census G3f-6 (bounded exact p-group checks) — COMPUTATIONAL

`scripts/g3f_pgroup_census.py` -> `output/g3f_pgroup_census.json`
(GAP SmallGroups, one canonical `MinimalGeneratingSet` per group; this
scope is explicit and does not replace Lemma G3f-3/4/5):
- **p=3, order 729** (all 504 groups): 22 groups have
  `|B_8| in [122,364]` with saturation possible (`<1/2`); **0** of
  these have `|B_8|/|B_7| > 3/2` (all ratios are too small). No exact
  E_cl call was needed since the ratio filter removes all.
- **p=2, order 256** (all 26972 groups with `d(G)<=4`): **0** groups
  have canonical-minimal-generator ball size in `[122,127]` (which is
  the whole saturation-allowed window `|B_8|<128`), hence 0 ratio or
  class hits. (Running time ~243 s in GAP.)
- Dihedral 2-groups `N=2^e`, `e=3..8`, all minimal generating pairs:
  whenever `E_cl<=16`, max `|B_8|=32`; 0 stage-window pairs
  (`g3f_pgroup_audit.py` part B).

### Lemma G3f-7 (slack class-intersection cap M; O2) — PROVED trivial parts; COMPUTATIONAL corpus; GOAL remains

Let `G=G_m`, `pi:G->P`, `E=E_cl^G(B_8)<=16`, `E_P=E_cl^P(B_8(P))`,
`b=16-E_P`, `K=ker(pi)`, and for a kernel class `C` put
`M_2(C)=|C cap K cap B_2(G)|`.
1. **PROVED (trivial cap):** `M_2(C) <= |B_2(G)| <= (2g_m+1)^2`
   (symmetric words of length `<=2` in `g_m` effective state generators
   and inverses). Hence Lemma G3e-4(3) always yields the explicit
   bounds `u <= b(2g_m+1)^2` and `D <= r b(2g_m+1)^2` (polynomial in
   `g_m`, not P-independent).
2. **PROVED (central kernel):** if `K` is central in `G`, every
   `K`-class is a singleton, so `M_2(C)=1` for every nonidentity
   kernel class; then Lemma G3e-4(3) gives `u<=b`, `D<=r b` (with the
   correct per-root base `1+b`).
3. **COMPUTATIONAL (rerank corpus, level 3):** on all 120 exact cores
   of `output/exact_class_rerank_results.json`,
   `scripts/g3f_slack_cap.py` computes exact `G_3`, conjugacy classes,
   `B_2`, `K cap B_2` and the witness set:
   - `M_all` distribution `{0:20, 1:46, 2:47, 4:7}`; **max M=4**
     (54/120 cores have `M_all>1`);
   - `M_witness` distribution `{0:62, 1:56, 2:2}`; two cores
     `6d8bf16dd2b9`, `d43cff8e0445` have `M_witness=2` (both have
     `g_3=4, g_1=2, u=0, d_extra=2, E_P=3, E_cl=52/57`);
   - `q_ker(B_8) <= E_cl - E_P` holds for all 120/120 cores (the
     sharper E<=16 statement `q_ker<=b` is not applicable because all
     rerank cores are non-tight with `E_cl>16`; `q_ker<=b` is false
     on many of them exactly because of the class excess).
   Thus `M>1` genuinely occurs in small exact automata; no cap `M=1`
   holds in the noncentral slack regime. No core is in the stage-1
   `E_cl<=16` window (rerank `E_cl>=24` except six non-stage order-54
   cores with `E_cl=6`, all of which have `M_all=0`).
4. **GOAL remains:** a P-independent/class-size bound on `M_2(C)` (or
   on `D=g_3-g_1-u`, the number of duplicate-root effective states)
   under `E_cl(B_8)<=16` and
   stage hypotheses. The trivial `(2g_m+1)^2` cap is not enough
   because `g_m` is unbounded (O1/O7); central kernel is the only
   structural case where `M=1` is proved. A class-intersection bound
   remains an independent missing input of Lemma G3e-4(3).

## 3. O4: decorated-orbit class splitting under tight/stage hypotheses

### Observation G3f-8 (tight section-column homomorphism; tight non-twin examples) — PROVED observation + COMPUTATIONAL

Under the tight budget `E_cl^G(B_8)=E_P(B_8(P))`, Lemma G3e-1 gives
`S_m <-> R` (distinct nontrivial root outputs) and `g_{m-1}=g_m`.
1. **PROVED observation.** For every letter `a in A`, the section map
   `s |-> phi_{m-1}(s|_a)` from effective states `s in S_m` to
   `G_{m-1}` extends to a group homomorphism
   `psi_a : H -> G_{m-1}`, where
   `H = F(S_m) / << root-relators of length <=8 >>` is the truncated
   presentation: if `w` is a root relator of length `<=8`, then
   `w=1` in `G_m` (tightness/Lemma 19), so its section at any fixed
   letter `a` (which `w` fixes because `pi(w)=1`) evaluates to `1` in
   `G_{m-1}`. Consequently the root map `pi_{m-1} o psi_a` factors
   through `H -> P`. If `H ~= P` (all root relators normally generated
   by length-`<=8` words), then Lemma G3d-2 gives `G_m ~= P` (finite
   stabilization). Thus a tight non-finite candidate has `H` strictly
   larger than `P`, i.e. genuinely delayed root relators, matching O6.
2. **COMPUTATIONAL tight non-twin examples (no splitting).**
   `scripts/g3f_decorated_orbit.py`:
   - explicit C2 root on `A=4` with two 2-orbits
     `O_0={0,1}, O_1={2,3}`, `tau=(01)(23)`, state `T` with sections
     `T` on `O_0` and `I` on `O_1` (`trans=[[0,0,0,0],[1,1,0,0]]`):
     the decorated orbits are non-twin (columns differ), yet
     `E_cl(G_2,B_8)=2=E_P` is tight, `G_2` has order 2 and `B_8=2`
     (no class splitting; finite, stage-1 ball fails).
   - exhaustive `A=4`, states `{I,T}` (16 tables): 4 tight, **2 tight
     non-twin**, 0 tight splitting, max tight `|B_8|=2`;
     exhaustive `A=6`, three 2-orbits (64 tables): 8 tight,
     **6 tight non-twin**, 0 tight splitting, max tight `|B_8|=2`;
   - random `V4` root-injection tables on two 4-orbits (`A=8`,
     60 tables, level 2): 0 tight, 0 stage-1 ball.
   Thus tightness alone neither forces twin compressibility nor
   decorated-orbit class splitting; the single-orbit q11 pure-V tight
   stage-numerical example (G3f-2 B) is transitive on `A=22`, so it
   does not test multi-orbit decoration either.
3. **GOAL remains (shared G1).** No proof that non-twin decorated
   orbits under the full tight + stage-1 + non-finite hypotheses force
   `>=17` depth-m cycle types/classes. The truncated-presentation
   homomorphism `psi_a` is a useful structural frame, but a splitting
   lemma for distinct homomorphisms/columns is still missing.

## 4. O2/O6/O8/O1 integration pointers and remaining open obligations

Updated status of G3e-O1..O8:
- **O1/O7 (structural g3 threshold):** still open. New datum G3f-2(B):
  the tight q11 pure-V level group has `g_1=g_2=2`, `E_cl=16=E_P`,
  `|B_8|=520`, `beta=0.782`, ratio `1.818>1.5`, saturation `<1/2` —
  every stage-1 numerical condition with `g=2` — yet it is finitely
  stabilizing. Thus no purely numerical/tight-stage argument can prove
  `g_3>=3` or a `P`-independent threshold; the non-finite condition is
  essential. Existing analytic bounds `g_3<=|P|/2-1` (and
  `(|P|-2)/4` without inverse pairs), diameter `>=3`, girth `>8`
  remain the only proved constraints.
- **O2 (slack M):** see G3f-7. Trivial polynomial cap and central
  `M=1` proved; rerank exact data has `M_all` up to 4 (`M_witness` up
  to 2); uniform cap remains open.
- **O4 (decorated splitting):** see G3f-8. Tight non-twin examples
  exist without splitting; splitting under tight+stage+non-finite
  remains open/shared G1.
- **O6 (delayed kernel 9..16):** see G3f-1/G3f-2. Exact equivalence
  with strict ball inflation proved; q11 pure-V tight level group
  shows no numerical obstruction, only finite stabilization; the
  non-finite elimination remains GOAL.
- **O8 (small-rank p=2,3):** see G3f-A2 and G3f-3/4/5/6. Cor G3-E(3)
  generator-order claim corrected; p=2 `d=1,4` and p=3 `d=1`
  eliminated; residual p=2 `d=2,3`, p=3 `d=2` reduced to class-2
  quotients `Q=G/gamma_3` of order `<=8,16,64,27` plus gamma-3
  short/delayed kernel words of length `9..16`. Exact canonical
  minimal-generator census over orders 256 (all 26972 `d<=4`) and 729
  (all 504) finds no stage-ratio survivor. Full elimination of the
  residual class-2 quotient/gamma3-delay families remains open
  (connected to O6/G2).
- **O5:** not attacked here; S3 caveat unchanged.
- **O9 integration list for parent:** (i) add audit correction G3f-A1
  (non-finite equivalence) to G3e-2 wording; (ii) add audit correction
  G3f-A2 (drop nonabelian p-group generator-order claim from Cor
  G3-E(3), retain rank/Frattini and p>=5 cyclic consequences); (iii)
  integrate G3f-1,3,4,5,7,8 and computational data.

## 5. Adversarial audit of new claims

- **G3f-1:** The equivalence `(1)<=>(2)<=>(3)` requires tightness
  throughout (`B_8 cap ker={1}`, `pi(B_8(G))=B_8(P)`). It does not
  require non-finiteness or `E_P=16`; it holds for any tight
  `E_cl^G(B_8)=E_P(B_8(P))`. The statements about shortest length
  `>=9` use Lemma 19; conjugacy uses Corollary 27.1. No hidden claim
  that inflation forces extra classes (false: G3f-2).
- **G3f-2:** `D_{16}->D_8` numbers are exact finite group computations
  from `g3f_delayed_kernel.py`; the q11 table verification recomputes
  ball sizes/logs/fibers from the actual level-2 permutations on `A^2`
  (`A=22`), and `M_2^2=1` plus pure-V sections are checked directly
  before applying Corollary 25.1. The equality `E_cl^{G_2}=16` is
  attributed to the existing Expert B computation (not re-derived
  independently here); what is independently verified is the strict
  inflation `520>466`, kernel-free `B_8`, and `E_cl>=E_P=16` plus 54
  size-2 fibers. Saturation uses the GAP order `11,534,336` recorded
  in the worklog; the order itself was not recomputed in this script.
- **G3f-A1:** The only logical error is the `<=>` direction; G3e-2's
  proof of `|B_1(P)|<=|P|/2` uses `G_m~=P => stabilization`, which is
  valid. No lemma conclusion changes.
- **G3f-A2:** The D_64 example has an explicit generating set
  `{x,s}` with `x` order 32 and `E_cl(B_8)=11` computed over the full
  dihedral group (not a permutation-action artifact). Thus the stated
  nonabelian generator-order consequence is genuinely false, not
  merely a proof gap. The ranks/Frattini assertions are untouched.
- **G3f-3:** Part 2's `d=4` proof considers `T subset S` and uses
  `B_4(T) subset B_8(S)`; no assumption that `S=T` or that state
  generators are a minimal set. If `Phi!=1`, Burnside basis gives a
  nontrivial short generator `x_i^2` or `[x_i,x_j]`; its image in `Q`
  is trivial, so applying Lemma 19 to `G->Q` with the actual generating
  set `S` is valid and gives `E>=16+1`. If `Phi=1`, `|G|=16` and
  `|B_8|<=16`.
- **G3f-4:** The p=2 rank-3 abelianization classification was checked
  exhaustively over all generating triples for orders `<=128` (all
  rank-3 abelian 2-groups up to order 128 with exponent constraints
  and all generating triples); larger orders/exponents have `|B_8|>=17`
  (count of 0/1 sums plus power translates; script records the
  finite checks). p=3 rank-2 exhaustive for orders 9,27,81. The
  `B_8=16` elimination `G'=1` uses that `G'` is normally generated by
  length-4 commutators of a minimal generating set, all in `B_8(S)`.
- **G3f-5:** Order bounds use only `Q` class-2 identities
  `[t_i^p,t_j]=[t_i,t_j]^p` (in class 2); for `A=C4 x C2` it is
  important that only one generator has square in `Q'` (the order-2
  generator), yielding `|Q'|<=2`. The pigeonhole step uses only
  `|Q|<=64`; the map `B_8(G)->Q` has domain `>=122`, so two distinct
  elements share an image; their difference lies in `gamma_3` and has
  word length `<=16` (not necessarily `<=8`), which is exactly why
  either a short kernel class or a delayed kernel word `9..16`
  appears. No claim that this alone contradicts `E_cl<=16`.
- **G3f-6:** The census tests only one canonical
  `MinimalGeneratingSet` per group; another minimal generating set or
  a redundant generating set could have different ball data. Hence it
  is labelled COMPUTATIONAL support only; the analytic elimination of
  `d=1,4` is independent. The GAP `BallCapped` cap values match the
  saturation limits (`128` for order 256, `365` for order 729) and
  ratio tests use exact integer cross-multiplication (no floating
  comparison).
- **G3f-7:** `M_all` counts nonidentity elements of `ker cap B_2` per
  `G_3`-conjugacy class; `M_witness` restricts to the Lemma G3e-4
  witness set (root-identity effective states plus duplicate-root
  differences `t s_p^{-1}`). The corpus has `E_cl>16`, so the
  `E<=16` inequality `q_ker<=16-E_P` is not a valid test there; the
  audit records it as false and records the valid general
  `q_ker<=E_cl-E_P` (120/120 true). The trivial cap `|B_2|<=
  (2g_m+1)^2` assumes `B_2` is generated by the `g_m` distinct
  effective states and their inverses, matching G3e-4's `S_m`.
- **G3f-8:** The tight C2 non-twin check uses columns differing
  (`T` vs `I`), so no P-equivariant column-preserving bijection exists;
  the exhaustive A=4/A=6 tables fixed state 0 as identity with trivial
  sections and varied only state `T` transitions (a restricted but
  explicit family), not all possible automata with two states. The
  random V4 check is level-2 only and `m=2`; no claim about level 3.
  The truncated-presentation observation only says `psi_a` factors
  through `H`; it does not assert that distinct `psi_a` split
  conjugacy classes.

## 6. Status summary

**PROVED:** G3f-1 tight delayed-kernel/fiber-inflation equivalence;
G3f-A1 non-finite equivalence correction; G3f-A2 generator-order
counterexample and corrected Cor G3-E(3) scope; G3f-3 elimination of
p=2 `d=1,4` rank cases; G3f-4 abelianization classification (with
finite abelian checks); G3f-5 class-2 quotient `Q=G/gamma_3` order
bounds `<=8,16,64,27` and gamma-3 delayed-kernel `9..16` dichotomy;
G3f-7 trivial `M` cap and central `M=1`; G3f-8 tight
section-column homomorphism observation.

**PROVED UNDER HYPOTHESES:** G3f-8 homomorphism factorization assumes
tight budget; the non-finite implication in G3f-8 relies on G3d-2.

**COMPUTATIONAL:** G3f-2 dihedral `m=5..12` tight table and q11
pure-V level-2 verification (`B_8=520`, 54 size-2 fibers, explicit
length-12 kernel word, finite stabilization via Cor 25.1); G3f-6 GAP
census order 729 (504 groups, 22 ball windows, 0 ratio hits) and
order 256 (`d<=4`, 26972 groups, 0 ball-window hits), dihedral
minimal-pair scan; G3f-7 120-core slack/M audit (`M_all<=4`,
`M_witness<=2`); G3f-8 exhaustive C2 small-table checks and random
V4 check.

**GOAL/CONJECTURE (open):** O6 non-finite exclusion of delayed kernel
`9..16`; O8 full elimination of residual class-2 quotient/gamma-3
delay families; O2 uniform class-intersection cap `M`; O4
decorated-orbit class splitting under tight+stage+non-finite
(shared G1); O1/O7 genuine non-finite structural `g_3` threshold.
G3/F8 remain open.
