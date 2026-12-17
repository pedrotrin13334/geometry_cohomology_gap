# G3g fork report: Mealy section-descent for delayed kernels, class-2 quotient census, M/O4/Mealy refinements

Date: 2026-12-17. Scope: continuation of G3 after G3f, targeting the
remaining F8-G3 gates in `docs/proof_ledger.md`: O6 (non-finite exclusion
of delayed kernel words 9..16), O8 (residual class-2 p=2,3 quotient and
gamma3-delay families), O1/O7 (non-finite structural g3 threshold), O2
(uniform M cap), O4 (decorated-orbit splitting, shared G1). Builds on
`docs/agent_g3f_report.md`, `docs/agent_g3e_report.md`,
`docs/agent_g3d_report.md`, `docs/proof_ledger.md` F8 section and the G3
worklog entries. No shared docs were edited.

Status labels: **PROVED**, **PROVED UNDER HYPOTHESES**,
**COMPUTATIONAL**, **GOAL/CONJECTURE**. Every new statement is audited
adversarially in Section 7.

New files:
- `scripts/g3g_mealy_descent.py` -> `output/g3g_mealy_descent.json`
- `scripts/g3g_o8_class2.py` -> `output/g3g_o8_class2.json`
- `scripts/g3g_o2_o4_structure.py` -> `output/g3g_o2_o4_structure.json`
- `docs/agent_g3g_report.md` (this file)

Notation: finite-state Mealy automaton with state set S, alphabet A,
depth-m action `phi_m(s) in Sym(A^m)`, level group
`G_m=<phi_m(s): s in S>`, root group `P=G_1`, root map
`pi_m:G_m->P`, kernel `K_m=ker(pi_m)`, projection kernels
`J_m=ker(G_m->G_{m-1})` for `m>=2` (so `J_2=K_2`), and word length in
the symmetric state alphabet `S cup S^{-1}`. Effective depth-m states
`S_m` and `g_m=|S_m|`. Tight budget at level m:
`E_cl^{G_m}(B_8(G_m)) = E_P(B_8(P))`. Non-finite means the tower
`G_m` does not eventually stabilize up to isomorphism.

## 1. O6: Mealy section-descent and short delayed kernel words

### Lemma G3g-1 (monotone depth, kernel-girth monotonicity, section descent) — PROVED

Let `A` be a finite-state Mealy automaton and let
`Phi_m:F(S)->G_m` be evaluation of words in `S cup S^{-1}` at depth m.
For a word `w` define
`d(w)=min{m>=1 : Phi_m(w)!=1}` (or `d(w)=infty`).

1. **(Monotone depth.)** If `Phi_m(w)!=1`, then `Phi_{m'}(w)!=1` for
   every `m'>=m`. Consequently each word `w` has a unique minimal depth
   `d(w)`, and `w` can represent a nontrivial element of `J_m` only for
   `m=d(w)` (and only if `d(w)>=2`).
2. **(Non-finite criterion.)** If `J_m={1}` for some `m>=2`, then
   `J_{m+1}={1}`; hence by induction the level tower stabilizes at
   `G_{m-1}` (projections `G_n->G_{n-1}` are isomorphisms for all
   `n>=m`). Conversely, if `J_m!={1}` for every `m>=2`, then
   `|G_m|>|G_{m-1}|` for every `m>=2`, so growth is non-finite.
   Therefore
   \[
   \text{non-finite}\iff J_m\ne\{1\}\ \text{for every }m\ge2.
   \]
3. **(Section descent.)** Let `w in J_m` (`m>=2`) be a word of length
   `l`. Then:
   - for `m=2`, some first-level section word `w|_a` has nontrivial
     root action in `P`;
   - for `m>=3`, some first-level section word `w_1=w|_a` has length
     `<=l` and lies in `J_{m-1}`.
   Iterating, there is a chain of words
   \[
   w=w_0,\ w_1,\ \ldots,\ w_{m-2}
   \]
   with `w_{i+1}` a first-level section of `w_i` (at a suitable letter),
   `|w_i|<=l`, `w_i in J_{m-i}`, and all `w_i` have root identity and
   are pairwise distinct (their minimal depths `m-i` are distinct).
4. **(Girth monotonicity and finiteness of new short kernels.)** Put
   `l_m = min{|w| : 1!=Phi_m(w) in J_m}` (`=infty` if `J_m=1`). Then
   `l_{m-1} <= l_m`, so `l_m` is nondecreasing. If the tower is
   non-finite then `l_m<infty` for all `m>=2` and `l_m -> infty`.
   More quantitatively, let `N_0(L)` be the number of root-identity
   words of length `<=L` in `S cup S^{-1}` (finite for fixed S). Any
   word `w in J_m` with `|w|<=L` produces `m-1` distinct root-identity
   words of length `<=L` (the chain in (3)), so
   \[
   m\le 1+N_0(L).
   \]
   Hence for every fixed finite L, new kernel elements of word length
   `<=L` occur in `J_m` only at finitely many depths `m`.
5. **(Tight lower bound.)** Assume level m is tight. By G3e-1 all
   levels `j<=m` are tight, so by Lemma 19/Corollary 19.1 no
   nonidentity kernel word of length `<=8` exists in `G_j` (`j<=m`).
   If `w in J_m` with `|w|=L<=16`, then all chain words `w_i` have
   lengths in `[9,L]` and, after reducing to the effective state
   alphabet `S_m` (size `g_m`; states with trivial root and duplicate
   roots act trivially/identically at levels `<=m` under tightness by
   G3e-1), the chain gives
   \[
   m-1\le N_{9..16}(g_m),\qquad m\le 1+N_{9..16}(g_m),
   \]
   where `N_{9..16}(g)` counts reduced words of length `9..16` in
   `g` generators and inverses.

**Proof.** (1) The projection `G_{m'}->G_m` is a homomorphism sending
`Phi_{m'}(w)` to `Phi_m(w)`; if `Phi_m(w)!=1`, then its image under the
projection is nontrivial, so the element itself is nontrivial. (2) For
`g in J_{m+1}`, `Phi_m(g)=1` means the root action is trivial and every
first-level section `g|_a` acts trivially on depth `m-1`, i.e.
`g|_a in J_m`. If `J_m=1`, all sections are trivial and the root action
is trivial, so `Phi_{m+1}(g)=1`, i.e. `J_{m+1}=1`. (3) The section
formula for words is `(uv)|_a=u|_{v(a)} v|_a` and
`(s^{-1})|_a=(s|_{sigma_s^{-1}(a)})^{-1}`; each factor of a section of
a word of length `l` is a single state symbol or identity, so after
deleting identity symbols and freely cancelling, its length is `<=l`.
If `w in J_m`, then `Phi_{m-1}(w)=1` gives trivial root action and
`Phi_{m-2}(w|_a)=1` for all letters a; nonidentity of `Phi_m(w)` with
trivial root action forces some letter a with
`Phi_{m-1}(w|_a)!=1`. Thus `w|_a in J_{m-1}` for `m>=3`. The chain
properties follow by induction; `w_i` has minimal depth `m-i`, so
distinct `i` give distinct words. (4) Each `w_i` is a root-identity
word of length `<=L`, so `m-1` distinct such words exist; `N_0(L)` is
finite. Girth monotonicity is `l_{m-1}<=|w|` for a shortest `w in J_m`.
(5) The tight lower bound uses the same argument plus Lemma 19 at each
level `j<=m`. QED.

**Audit of phrasing for O6.** Part (4)/(5) excludes *new* short kernel
elements (new at their minimal depth `d(w)=m`) from occurring at
arbitrarily large depth. It does **not** exclude a fixed root-relator
word of length `9..16` from being a nonidentity element of `K_m=ker pi_m`
at every level: if `w` has root identity and `d(w)<infty` finite, then
`Phi_m(w)!=1` and `pi_m(Phi_m(w))=Phi_1(w)=1` for all `m>=d(w)`; it is
an "old lift" of the level-`d(w)` kernel element. Section 1.4 below
gives an explicit non-finite odometer where `a^{11}` (length 11) has
this persistent property at every `m>=2`. Thus the suggested statement
"a non-finite tight stage-window candidate cannot have delayed kernel
words of length 9..16 at every level" is **false** if "delayed kernel
word" means merely a nonidentity element of `ker(pi_m)` represented by
such a word. The valid statement is G3g-1/G3g-2: at tight levels only
bounded-depth new words exist, and `l_m->infty`; persistent words are
reductions of a bounded initial depth.

### Corollary G3g-2 (tight delayed-kernel inflation depth) — PROVED

Assume level m is tight (`E_cl^{G_m}(B_8)=E_P`) and `J_m` contains a
nonidentity word `w` of length `L<=16`. Then for every
`j=2,...,m`:
\[
|B_8(G_j)|\ge |B_8(G_{j-1})|+1,
\qquad\text{hence}\qquad
|B_8(G_m)|\ge |B_8(P)|+m-1.
\]
Combining with G3e-1 (tight at all `j<=m`) and G3e-3(2)
(`|B_8(G_m)|<=|B_4(P)|^2`) gives
\[
m\le 1 + |B_4(P)|^2 - |B_8(P)|.
\]
In particular, at every tight level `m > 1+|B_4(P)|^2-|B_8(P)|` there
is no new kernel element of length `<=16` in `J_m`.

**Proof.** Let `w_i=w_{m-j} in J_j` (`j=2,...,m`) be the chain word of
G3g-1(3); `|w_i|<=L<=16`. Split `w_i=u v` with `|u|,|v|<=8`. Since
`Phi_{j-1}(w_i)=1`, `Phi_{j-1}(u)=Phi_{j-1}(v^{-1})`, while
`Phi_j(w_i)!=1` gives `Phi_j(u)!=Phi_j(v^{-1})`. Thus `u` and `v^{-1}`
are two distinct elements of `B_8(G_j)` mapping to the same element of
`B_8(G_{j-1})` under the surjection `G_j->G_{j-1}`. Hence that fiber has
size at least 2 and `|B_8(G_j)|>=|B_8(G_{j-1})|+1`. Summing over
`j=2,...,m` from `|B_8(G_1)|=|B_8(P)|` yields the inflation bound. QED.

**Audit.** The bound uses tightness at level m; if only a lower level or
no level is tight, the weaker universal bound `m<=1+N_0(16)` of
G3g-1(4) still holds (with `N_0(16)` depending on the state count).
`G3f-2` q11 pure-V has a new length-12 word at `m=2`, consistent with
the bound (its `|B_4(P)|^2-|B_8(P)|` is positive). The corollary does
not rule out old lifts at large m, nor does it apply to non-tight levels
above a tight level; see Section 7.

### Computations G3g-3 (script `g3g_mealy_descent.py`) — COMPUTATIONAL

1. **q11 pure-V level 2 (A=22, states I,H,M).** Re-verified
   independently at the permutation level:
   - `|B_8(G_2)|=520`, ball sizes `[1,4,10,22,44,84,156,286,520]`,
     `|B_8|/|B_7|=520/286=1.818>1.5`, `beta=log(520)/8=0.7817>0.6`;
   - 54 size-2 root fibers; the shortest same-root pair word length is
     `12`; a stored kernel word of length 12 splits 6+6 into `u,v` with
     `u` and `v^{-1}` in `B_8(G_2)`, same root, distinct in `G_2`, and
     the concatenation evaluates to a nonidentity kernel element;
   - the first-level section-state alphabet is `{I,M}`, so
     `L_2=<M_2>` is cyclic of order 2 (`M_2^2=1`) with nontrivial root
     `m` of order 2; hence `L_2 cap J_2={1}` and Corollary 25.1 gives
     `G_n~=G_2` for all `n>=2` (finite stabilization). This gives the
     Mealy mechanism behind the G3f-2 example: the delayed word is new
     at depth 2 and the section-state subgroup meets the kernel
     trivially.
   - The exact value `E_cl^{G_2}(B_8)=16` is not re-derived here; it is
     attributed to the existing Expert B/worklog computation, as in
     G3f-2. The script verifies ball size, fibers and stabilization.

2. **11-adic odometer (A=11, states I,a; root a = 11-cycle; section a
   at letter 10, identity elsewhere).** Exact permutation checks:
   - `a^{11}` has root identity at level 1 and is nontrivial at levels
     2 and 3 (and at every level `m>=2` by the odometer recursion), so
     a non-finite automaton can carry the same delayed kernel word of
     length 11 at every level (old-lift persistence);
   - level 2 is cyclic of order 121; `|B_8(G_2)|=17`,
     `E_cl^{G_2}(B_8)=17` (abelian classes singleton), `E_P=11`,
     `beta=log(17)/8=0.354<0.6`, saturation/ratio fail.
   Thus this example refutes the overstrong O6 wording but is excluded
   by the class budget (`E_cl=17>16`) and stage window.

3. **3-adic odometer (A=3).** `a^9` has length 9, root trivial, level-2
   action trivial and level-3 action nontrivial (`a^9 in J_3`). Every
   first-level section word reduces to `a^3` (length 3) in `J_2`; the
   chain words `a^9, a^3` are distinct root-identity words of minimal
   depths 3 and 2, verifying G3g-1(3). Here lengths are below 9 because
   the level is not tight, as expected.

4. **A=4, root C2, single state T table (G3f-8).**
   `trans=[[0,0,0,0],[1,1,0,0]]`, `out=[id,(01)(23)]`:
   `g_1=1`, `T_2^2=1`, `|B_8(G_2)|=2`, `G_2` cyclic order 2 equals `P`,
   tight with `E_cl=2=E_P`, non-twin columns, finite stabilization by
   Cor 25.1. It supplies no class splitting and fails `beta`.

## 2. O8: residual class-2 p=2,3 quotient families

Recall G3f-5: in the residual rank cases the class-2 quotient
`Q=G/gamma_3(G)` has abelianization equal to `A=G^{ab}` and order
bounds `<=8,16,64,27`. The G3f-5 identities give a finite list of
possible `Q`.

### Data G3g-4 (exact class-2 quotient census, canonical generators) — COMPUTATIONAL

`scripts/g3g_o8_class2.py` (embedded GAP SmallGroups census; gap code
recorded in the JSON; a single short GAP run with `MinimalGeneratingSet`
per group; exact `B_8` ball and exact conjugacy classes):

| residual case | orders (group counts) | canonical `|B_8|` | canonical `E_cl(B_8)` |
|---|---|---|---|
| p=2,d=2,A=C2^2 | 4(1), 8(2) | = order | 4; 5 |
| p=2,d=2,A=C4xC2 | 8(1), 16(3) | = order | 8; 10 |
| p=2,d=3,A=C2^3 | 8(1), 16(3), 32(9), 64(10) | = order | 8; 10; 14; 22 |
| p=3,d=2,A=C3^2 | 9(1), 27(2) | = order | 9; 11 |

Total 33 groups. For every row the canonical minimal-generating-set
ball `B_8(Q)` equals all of `Q`, so `E_cl^Q(B_8)=k(Q)` (number of
conjugacy classes). Consequences:
1. **Order-64 p=2 candidates (10 groups).** Canonical
   `E_cl^Q(B_8)=22>16`. By quotient monotonicity
   `E_cl^G(B_8(G))>=E_cl^Q(B_8(Q))`, these are eliminated **provided
   the image of the actual generating set S contains a minimal
   generating tuple T whose ball `B_8(Q,T)` covers Q** (e.g. the
   canonical tuple). This is a computational/conditional elimination,
   not yet a proof for arbitrary images of S (see audit).
2. **Remaining 23 candidates (orders <=32 for p=2, <=27 for p=3).**
   Canonical `E_cl^Q(B_8)` is at most 14 (p=2 order 32) or 11 (p=3
   order 27), leaving slack `16-E_cl^Q >=2` (or >=5). Quotient
   monotonicity alone therefore does not clear them; O8 still needs
   the gamma3-delay/short-gamma3-class argument for these 23 groups.

### Check G3g-5 (generic order-64 minimal-triple test) — COMPUTATIONAL

In the generic class-2 group of order 64 with presentation
`<x,y,z | x^2=y^2=z^2=1, class 2, [x,y],[x,z],[y,z] independent order 2>`
(from `g3g_o8_class2.py` part 3, pure Python):
- canonical triple `(x,y,z)` has `B_8=64`, `E_cl=22`;
- 40 random minimal generating triples (basis of `Q/Phi(Q)=C2^3` with
  arbitrary lifts) all give `(B_8,E_cl)=(64,22)`;
- the dependent triple `(xy,xz,yz)` has images summing to 0 in
  `Q/Phi(Q)`, generates only an order-32 subgroup (not a minimal
  generating triple of Q), and gives `(32,14)`. This confirms that any
  enumeration must test minimality; it also warns that smaller balls
  can arise from non-generating triples and must not be read as quotient
  survivors.

**Audit/caveat.** The G3f-6 census caveat applies also here: one
canonical minimal generating set is not all minimal generating triples.
The random minimal-triple check is evidence, not proof, for the nine
other order-64 groups. Therefore the order-64 elimination is labelled
**PROVED UNDER HYPOTHESES** (ball coverage by the actual image tuple) +
**COMPUTATIONAL**, not unconditional **PROVED**.

### Remaining O8 gate G3g-O8a — GOAL

For the 23 surviving `Q` (`E_cl^Q(B_8)<=14`) show that no finite
p-group `G` with `G/gamma_3(G)=Q`, generated by S, can satisfy
`E_cl^G(B_8(S))<=16`, `|B_8(G)|>=122`, saturation `<1/2`, using the
G3f-5 dichotomy:
- if `B_8(G) cap gamma_3(G) != {1}`, Lemma 35 charges at least one
  extra G-class over the `E_cl^Q` classes, leaving still up to
  `16-E_cl^Q-1` slack;
- if `B_8(G) cap gamma_3(G)={1}`, pigeonhole (`|B_8|>=122 > |Q|`,
  `|Q|<=32`) gives `z=x y^{-1} in gamma_3(G)` of word length `9..16`
  (delayed gamma3 word). This is exactly the O6/delayed-kernel
  configuration inside a p-group quotient; no new exclusion is proved
  here. Note the surviving `Q` are precisely the cases where the
  quotient class count has spare budget, so a sharper kernel-class
  splitting or uniform-`M`-type bound is needed.

## 3. O1/O7: Mealy section-state refinement of the g3 threshold

### Lemma G3g-6 (section-state dichotomy for small g under tight non-finite) — PROVED UNDER HYPOTHESES

Assume level m tight (`E_cl^{G_m}(B_8)=E_P`) and non-finite level
growth. Let `S_m` be the effective states (`g_m=g_1` by G3e-1) and let
`T` be the set of original state names occurring as first-level sections
of states (the global section-state set used in Lemma 25); let
`L_2=<phi_2(t):t in T> <= G_2`. Then:
1. `L_2 cap J_2 != {1}`; otherwise Lemma 25 gives `G_n~=G_2` for all
   `n>=2`, contradicting non-finiteness. Moreover tightness at level 2
   (from tightness at m) excludes nonidentity kernel words of length
   `<=8`, so any nonidentity element of `L_2 cap J_2` has section-state
   word length `>=9`.
2. If `g_m=1`, then `G_m` is cyclic generated by the single effective
   state, `|B_8(G_m)|<=17`, so the stage-1 beta condition fails; in
   addition, if the single root `p` has order `<=8`, tightness at level
   2 forces `s_2^{ord(p)}=1` and `L_2 cap J_2={1}`, giving finite
   stabilization.
3. If `g_m=2`, write `S_m={s,t}` with roots `p,q` generating `P`.
   Under tightness the depth-`j` actions of `s,t` are indexed by the
   same two roots for all `j<=m`. Consider which of `s_2,t_2` occur in
   `phi_2(T)`:
   - none: `L_2={1}`, finite stabilization, excluded;
   - exactly one, say `s_2`: `L_2=<s_2>` is cyclic. Let `o=ord_P(p)`.
     If `o<=8`, tightness at level 2 forces `s_2^o=1` (word `s^o` has
     root identity and length `o<=8`), and then
     `<s_2> cap J_2={1}` (if `s_2^k in J_2` then `p^k=1`, so `o|k`,
     hence `s_2^k=(s_2^o)^{k/o}=1`), so Lemma 25 gives finite
     stabilization; excluded. Thus non-finiteness requires `o>=9` and
     `s_2^o!=1`, producing a persistent delayed kernel word `s^o` of
     length `o>=9` (in `B_16` iff `o<=16`);
   - both: `L_2=G_2` and `L_2 cap J_2=J_2`; non-finiteness requires
     `J_2!=1`, whose shortest nonidentity word has length `>=9` by
     tightness at level 2.

**Proof.** Lemma 25 and Corollary 25.2 give (1); G3e-3(3) and cyclic
ball size give (2); (3) is the case split above using G3e-1 to identify
depth-2 states with the two roots and Lemma 19 at tight level 2 for
the length `<=8` exclusions. QED.

**Audit.** The hypothesis is tightness at one level plus non-finiteness;
no stage-1 numerical inequality beyond what (2) uses is included. The
conclusion is a structural reduction, not a `P`-independent numeric
threshold: G3g-6(3) shows a tight non-finite `g=2` candidate must have a
delayed section-state relation of length `>=9` (and persistent if only
one root appears as a section). The q11 pure-V example has `g=2`,
section states `{I,M}`, `L_2=<M_2>` cyclic of order 2 with `o=2` (root
`m` involution); by (3) its one-section case forces `M_2^2=1` and
stabilization, exactly as computed in G3g-3. No claim is made that the
remaining delayed branch is impossible; that is G1/G2/O1 territory.

**Consequence.** Within the tight + non-finite window, the `g_3=2`
threshold case is reduced to: (a) both effective states appear as
sections (so `L_2=G_2`, delay lives in `J_2`), or (b) a single section
state whose root has order `>=9` and whose `o`-th power is a nontrivial
kernel element. This sharpens G3e-3/O7 and cleanly separates the
stabilizing q11 pure-V instance from the open delayed branch.

## 4. O2: structural cap on short kernel class intersections M

### Proposition G3g-7 (root-multiplicity bound for M_2; injective antipodal-free cap M=1) — PROVED

Let `S_m` be the effective depth-m state generators (`g_m=|S_m|`) with
root map `sigma:S_m->P`, and put
`b_q = #{s in S_m : sigma(s)=q}` for `q in P` (so `b_1=u` is the
number of root-identity effective states, and `sum_q b_q=g_m`). For
`q in P` let
\[
m(q)=b_q+b_{q^{-1}},
\]
the number of symbols of `S_m cup S_m^{-1}` with root `q` (a positive
symbol `s` with root `q`, or a negative symbol `s^{-1}` with
`sigma(s)=q^{-1}`).

1. For every `G_m`-conjugacy class `C subset K_m=ker(pi_m)` meeting
   `B_2(G_m)`,
   \[
   M_2(C):=|C\cap K_m\cap B_2(G_m)|
   \le 1 + m(1) + \sum_{q\in P} m(q)m(q^{-1}).
   \]
2. If the root map `sigma:S_m->P\setminus{1}` is injective (`b_q<=1`
   for all `q!=1`, `b_1=0`) and `R cap R^{-1}=empty` where
   `R=sigma(S_m)`, then `B_2(G_m) cap K_m={1}`; hence `M_2(C)=1` for
   all nonidentity kernel classes and there are no root-identity or
   duplicate-root effective states (`u=D=0`). Thus in this regime
   Lemma G3e-4(3) is vacuous and no `M` cap is needed.
3. More generally, if the root map is injective, `b_1=1` (one
   root-identity effective state) and `R cap R^{-1}=empty`, then
   `M_2(C)<=7` for every `C`; if `R cap R^{-1} != empty`, the only
   possible length-`<=2` nontrivial kernel words come from inverse-root
   pairs/involutions of roots, and the bound (1) controls `M_2` in terms
   of the root multiplicity profile.

**Proof.** Every word of length `<=2` in `S_m cup S_m^{-1}` with root
identity is either the empty word or its inverse (identity element), a
length-1 symbol with root 1 (`m(1)` symbols), or an ordered pair
`(x,y)` with `root(x) root(y)=1`. For each `q in P`, the number of
choices of `root(x)=q` is `m(q)` and of `root(y)=q^{-1}` is
`m(q^{-1})`; summing gives `sum_q m(q)m(q^{-1})` ordered pairs. All
these words evaluate into `B_2(G_m)`, and distinct elements of
`C cap K_m cap B_2(G_m)` are images of such words, giving (1) (words
reducing to identity or coinciding in the group only decrease the
distinct-element count). For (2), a reduced nonempty length-`<=2` word
with root identity would need either a symbol with root 1 (excluded by
`b_1=0`), an involution root `q=q^{-1}` in R, or two distinct symbols
with inverse roots; injectivity plus `R cap R^{-1}=empty` leaves only
`x x^{-1}`, which is not reduced. Thus in `S_m cup S_m^{-1}` every
length-`<=2` root-identity word represents the identity element. For
(3), with one root-identity state `b_1=1`, `m(1)=2` and
`m(q)=1` on `R cup R^{-1}`, so `1+m(1)+m(1)^2=7` (plus cross terms
only if `R cap R^{-1}` is nonempty; when `R cap R^{-1}=empty`, no
other `q` has `q^{-1} in R cup R^{-1}` contributing a nontrivial
pair). QED.

**Audit.** The bound (1) counts symbolic words, not group elements, so
it is an upper bound (often very loose: for q11 it gives 7 while
`B_2 cap K={1}`). It does not assume tightness. `M_2` is defined with
`B_2` in the effective generators `S_m`; if the original state set
contains non-effective states (trivial at depth m), they evaluate to
identity at depth m and omitting them only shortens the effective word.
The cap `M=1` regime is an improvement over G3f-7's central-kernel
`M=1` case: the kernel need not be central; it suffices that the root
map on effective states is injective and avoids inverse pairs. The
bound also shows why a uniform `M` cap cannot be proved from short-word
counting alone in the non-injective/duplicate-root regime: the count
grows with the root multiplicities `b_q`, i.e. with the number of
effective states and their duplication; controlling it is tied to
O1/O7 state bounds.

### Computations G3g-8 (script `g3g_o2_o4_structure.py` part A) — COMPUTATIONAL

- C3 root with a single effective state `s` of order 3: no nonempty
  reduced root-identity word of length `<=2`, so `B_2 cap K={1}`,
  confirming the antipodal-free injective regime.
- q11 roots `{H (order11), M (order2)}`: the only nonempty reduced
  root-identity words of length `<=2` are `M^2` and `M^{-2}=M^2`
  (the same element); since `M_2^2=1` (G3g-3), `B_2(G_2) cap K_2={1}`.

## 5. O4: decorated-orbit non-splitting obstructions

### Observation G3g-9 (inert fixed-letter extension of the tight stage-numerical q11 example) — PROVED observation + COMPUTATIONAL base

Adjoin to the q11 pure-V automaton (`A=22`, states `{I,H,M}`) one
`P`-fixed letter `*` (alphabet `A'=A cup {*}`, `|A'|=23`), extending
each root permutation by fixing `*` and setting every transition
section at `*` to the identity state `I`. Then:
1. The `P`-orbits are `A` (the q11 orbit) and `{*}` (size 1), so they
   are non-twin in the G3e-5 sense (no `P`-equivariant bijection between
   different orbit sizes).
2. Restriction to words whose digits all lie in `A` identifies the
   level-m permutation group `G'_m` with the q11 group `G_m` for every
   m (any word acting trivially on `A^m` fixes every word containing
   `*` as well, by induction using that roots fix `*` and sections at
   `*` are identity; conversely the action on `A^m` is the original
   one). Hence the extended automaton has the same `g_1=g_2=2`,
   `|B_8(G'_2)|=520`, `|B_7|=286`, `beta=0.7817`, ratio `1.818`,
   saturation `<1/2`, tight budget `E_cl=16=E_P`, and the same
   finite stabilization `G'_n~=G'_2` by Corollary 25.1 (all sections
   still lie in `{I,M}`, `M_2^2=1`).
3. It has **no class splitting** from the distinct non-twin orbit
   `{*}`; the orbit is inert (deleting it leaves every `G'_m` and every
   ball/class statistic unchanged).

**Audit.** This does not contradict any theorem conditional on
non-finiteness: it inherits the q11 finite stabilization and fails the
non-finite window. It strengthens G3f-2/G3f-8 by showing that even at
the strongest tight stage-1 numerical datum (`E_cl=16`, `g=2`, all
numerical inequalities, multi-orbit non-twin), non-twinness alone does
not imply splitting; however the non-twin pair here is degenerate
(inert fixed-letter orbit of different size), so a splitting lemma for
*non-degenerate, moving* decorated orbits under non-finiteness remains
open (G3e-O4/G1). Note G3e-5 is not affected: there is only one orbit
of size 1, so no twin pair is available; the orbit-count bound only
bounds repeated orbit types.

### Computations G3g-10 (script `g3g_o2_o4_structure.py` part B) — COMPUTATIONAL

- All `16` A=4 C2 tables (states `I,T`, root `tau=(01)(23)`, arbitrary
  T-sections): `g_1=1` for all; `4` are tight at level 2 (`T_2^2=1`),
  of which `2` are non-twin; every tight table has `T_3^2=1`, `G_2`
  cyclic order 2 equal to `P`, `|B_8|=E_cl=E_P=2`, and finite
  stabilization; no tight table splits classes.
- Adjoining an inert fixed letter to the explicit A=4 tight non-twin
  table (alphabet `A=5`, degree 16 vs 25 at level 2) preserves the
  level-2 group order (`2`) and `B_8` (`2`), while producing a second
  P-orbit of different size (non-twin), confirming G3g-9 at small
  scale.

## 6. Status ledger and integration pointers

### PROVED
- **G3g-1:** monotone depth `d(w)`; non-finite `<=>` `J_m!=1` for all
  `m>=2`; section-descent chain `w_0,...,w_{m-2}`; kernel girth
  monotonicity `l_{m-1}<=l_m`, `l_m->infty`; universal depth bound
  `m<=1+N_0(L)` for new words of length `<=L`; tight bound
  `m<=1+N_{9..16}(g_m)`.
- **G3g-2:** tight delayed-kernel inflation depth:
  `|B_8(G_m)|>=|B_8(P)|+m-1` and
  `m<=1+|B_4(P)|^2-|B_8(P)|` when `J_m` has a word of length `<=16`.
- **G3g-6:** section-state dichotomy for tight non-finite small `g`
  (`g=1` stage-fails/cyclic collapse; `g=2` requires a delayed
  section-state relation length `>=9`, in one-section case a persistent
  power `s^o` with `o=ord_P(p)>=9`).
- **G3g-7:** `M_2(C)<=1+m(1)+sum_q m(q)m(q^{-1})`; `M=1` and
  `u=D=0` in the injective root map + antipodal-free regime;
  `M<=7` if additionally one root-identity effective state; central
  kernel `M=1` from G3f-7 remains.
- **G3g-9 (observation):** inert fixed-letter extension of q11 pure-V
  gives a tight stage-numerical multi-orbit non-twin example with
  isomorphic level groups and no splitting (inherits finite
  stabilization).

### PROVED UNDER HYPOTHESES
- **O8 order-64 elimination:** the 10 order-64 p=2,d=3,A=C2^3 class-2
  quotients have canonical `E_cl=22>16` and are excluded if the actual
  image of S in `Q` contains a minimal generating tuple with
  `B_8(Q,T)=Q`.
- **G3g-6** assumes tight at level m plus non-finite growth.

### COMPUTATIONAL
- G3g-3: q11 pure-V level-2 ball/fiber/split/`L_2 cap J_2` verification;
  11-adic odometer persistent length-11 kernel word and `E_cl=17`;
  3-adic odometer section chain `a^9 -> a^3`; A=4 C2 tight non-twin
  table.
- G3g-4: exact GAP census 33 class-2 quotient candidates (canonical
  generating sets), `B_8` and `E_cl`.
- G3g-5: generic order-64 group canonical/40-random minimal triples;
  dependent triple counterexample warning.
- G3g-8: O2 short-word enumeration examples.
- G3g-10: A=4 C2 table exhaustion and inert-letter extension check.

### GOAL / OPEN
- **O6 closure:** rule out a non-finite tight stage-window candidate
  with an *old* persistent root-relator word of length `9..16` created
  at bounded depth (the 11-adic odometer shows the persistence
  phenomenon exists, but fails class/stage; q11 shows bounded-depth
  creation can meet stage numerically but stabilizes). New short words
  at unbounded depth are now excluded by G3g-1/G3g-2.
- **O8:** 23 surviving class-2 quotients (orders <=32 p=2, <=27 p=3)
  with gamma3-delay/short-gamma3-class; plus all-minimal-triple check
  for the 10 order-64 groups (G3g-O8a).
- **O1/O7:** `P`-independent numeric threshold/structural bound for
  `g_3` beyond G3g-6; the `g=2` delayed section-state branch remains.
- **O2:** uniform `P`-independent `M` cap in the non-injective /
  duplicate-root / inverse-pair root regimes; G3g-7 gives the
  structural `M=1` injective antipodal-free regime and exact
  multiplicity bound otherwise.
- **O4:** splitting for genuinely non-degenerate (non-inert, moving)
  non-twin decorated orbits under tight+stage+non-finite (shared G1);
  inert/trivial decorations must be excluded from the statement.

### Integration corrections/additions for the parent
1. **O6 wording correction:** distinguish "new kernel word in `J_m`"
   from "persistent root relator in `ker pi_m`". Replace any claim
   "non-finite tight stage candidate cannot have delayed kernel words
   9..16 at every level" by G3g-1(4)-(5)/G3g-2 (new words only at
   bounded depth; `l_m->infty`), plus the observation that old lifts may
   persist (odometer G3g-3(2)).
2. **O8 caveat:** G3f-6/G3g-4 canonical-minimal-generating-set census
   is not all generating tuples; order-64 elimination is conditional on
   ball coverage; the generic-group check warns that non-minimal triples
   can have smaller balls/E_cl.
3. **O2 addition:** add G3g-7 injective antipodal-free `M=1` and
   multiplicity bound; note central kernel `M=1` is not the only
   structural cap.
4. **O4 addition:** add G3g-9 inert-letter extension and G3g-10 small
   table data; require non-inert/non-degenerate orbit hypotheses in any
   future splitting statement.
5. **O1/O7 addition:** add G3g-6 section-state dichotomy for `g=1,2`
   as a proved reduction under tight+non-finite.

## 7. Adversarial audit of new claims

- **G3g-1(1):** uses only that `G_{m'}->G_m` is a homomorphism and
  maps `Phi_{m'}(w)` to `Phi_m(w)`; if `Phi_m(w)!=1`, its image is
  nontrivial so `Phi_{m'}(w)!=1`. No finite-state assumption needed.
- **G3g-1(2):** `J_m=1 => J_{m+1}=1` proof: for `g in J_{m+1}`,
  `Phi_m(g)=1` gives trivial root and all first-level sections act
  trivially on depth `m-1`; these sections are elements of `G_m` lying
  in `J_m` (their depth-m projection is trivial on depth `m-1`). If
  `J_m=1`, all sections are trivial and root is trivial, so `g=1` in
  `G_{m+1}`. Inductively all higher kernels vanish; projections are
  surjective by definition (image of states generates same), so level
  groups become isomorphic. Conversely `J_m!=1` for all `m>=2` gives
  strict order increases, so non-finite. Correct.
- **G3g-1(3):** section length bound relies on each section of a state
  being a single state symbol or identity; for inverses,
  `(s^{-1})|_a=(s|_{sigma_s^{-1}(a)})^{-1}` has length 1; products
  concatenate and free reduction only shortens. Distinctness of chain
  words: `w_i` has root identity and minimal depth `d(w_i)=m-i`; a
  fixed word has unique `d`, so `w_i!=w_j` as words for `i!=j`. Could
  two chain words be literally equal if the same word appears at two
  different minimal depths? No, `d` is a function of the word.
  Subtlety: `w_i` might be the empty word? `w_i in J_{m-i}` is
  nonidentity in `G_{m-i}` by construction (`Phi_{m-i}(w_i)!=1`), so
  length >=1. Correct.
- **G3g-1(4)-(5):** `N_0(L)` is finite for fixed finite S, but depends
  on S; this is a per-automaton depth bound, not uniform across
  families. Under tightness the reduction to effective states
  `S_m` uses G3e-1 (states with trivial root act trivially at levels
  `<=m`; duplicate-root states have identical depth-m actions and at
  each lower tight level identical actions), so a chain word can be
  shortened/relabelled in `S_m` without changing its level-`j` action
  for `j<=m`; the length bound `<=L` is preserved. `N_{9..16}(g_m)`
  counts literal words, so the bound is finite but astronomically
  large; it is a structural finiteness result, not a numerical tool.
  The claim `l_m->infty` follows: if `l_m<=L` for infinitely many m,
  then `m<=1+N_0(L)` infinitely often, contradiction. It does not
  claim a rate.
- **G3g-2:** requires tight at level m to (i) get intermediate
  tightness and the ball bound, and (ii) ensure `w_i` has length >=9
  (though the inflation argument itself works for any `w_i` length
  `<=16` split into `<=8` halves). At `j=2`, `Phi_{j-1}=Phi_1`; the
  split pair `u,v^{-1}` have same image in `G_1=P` (same root) and are
  distinct in `G_2`; the map `B_8(G_2)->B_8(G_1)` surjective by Lemma
  18 (image of ball = ball of image). For `j>=3` same with
  `G_j->G_{j-1}`. The ball bound `|B_8(G_j)|<=|B_4(P)|^2` is G3e-3(2)
  applied at level `j=m` (need tight at m; yes). It does not apply to
  non-tight levels above m; the audit note states this.
- **G3g-3:** All computations are exact finite permutations; q11 BFS
  only enumerates the B_8 ball (520 elements), no full G_2 group BFS.
  The exact `E_cl^{G_2}(B_8)=16` is NOT independently verified here
  (inherited as in G3f). The min same-root pair length 12 is computed
  from shortest BFS word lengths in B_8; the sample split verifies
  `u,v^{-1}` distinct same-root and kernel element nonidentity under
  the BFS word evaluation convention. The 11-adic odometer `a^{11}`
  nontriviality is checked at levels 2,3 and follows at all higher
  levels from the odometer recursion (order 11^m at level m); the
  script does not enumerate level-4 permutations. The 3-adic section
  chain records both raw section track (length 9, including identity
  symbols) and reduced section word `a^3` (length 3). The A=4 table
  computation is finite degree 8/16/64.
- **G3g-4:** The GAP census table is exact for the listed canonical
  `MinimalGeneratingSet` of each `SmallGroup`; the script embeds the
  output rather than re-running GAP on every invocation (CPU-light
  policy); the exact GAP code is stored in the JSON for reproduction.
  The class-2 filter `NilpotencyClassOfGroup(G)<=2` and abelianization
  filter are explicit. The residual-case list matches G3f-5: `Q` is a
  class-2 quotient of a p-group `G`, so `Q^{ab}=G^{ab}=A` and
  `|Q|` obeys the listed bounds; the table covers all orders `<=`
  bounds. The inference `E_cl^G>=E_cl^Q` is quotient monotonicity
  (Lemma 1) with the actual image generating set; it requires
  `E_cl^Q` computed for that image tuple, not the canonical one. Hence
  order-64 elimination is conditional/hypothesis-labelled, not
  unconditional.
- **G3g-5:** Pure-Python multiplication for the generic class-2 group
  was spot-checked for associativity on 60 random triples and by
  checking conjugacy classes total/classes; it is not a proof of the
  presentation's consistency beyond the explicit normal-form rule.
  The random minimal-triple histogram is evidence only. The dependent
  triple `(xy,xz,yz)` indeed generates an index-2 subgroup (their
  `Q/Phi` images sum to 0), so its `B_8=32,E_cl=14` is not a minimal
  triple of `Q`; this is explicitly flagged so it cannot be misread as
  an order-64 survivor.
- **G3g-6:** Uses Lemma 25 with the global section-state set `T`;
  under tightness at level m, states with trivial root act trivially at
  level 2 too, and duplicate-root states have identical level-2
  action by G3e-1; hence the case split on which of `s_2,t_2` occur is
  well-defined. In the one-section case `L_2=<s_2>` cyclic: `o<=8`
  gives `s_2^o=1` because `s^o` is a root-identity word of length
  `o<=8` and Lemma 19 forbids nonidentity kernel words in `B_8(G_2)`.
  Then `<s_2> cap J_2={1}` as shown, so Lemma 25 finite stabilization;
  contradiction. If `o>=9`, non-finiteness requires `s_2^o!=1`
  (otherwise the subgroup maps injectively to `P` and Lemma 25
  applies); `s^o` is then a persistent kernel word (nontrivial at level
  2 implies nontrivial at all higher levels by projection). No claim
  that "both states appear as sections" or "`o>=9`" is impossible;
  those are the open branch. `g=1` beta exclusion uses `|B_8|<=17`
  for a cyclic group generated by one element; even if `G_m` is cyclic
  with hidden root-identity original states acting trivially at level
  m, `G_m` itself is cyclic generated by single effective state, so
  ball size bound holds.
- **G3g-7:** `m(q)` counts symbols in `S_m cup S_m^{-1}`; the identity
  words `x x^{-1}` are included in the symbolic pair count but collapse
  to the identity element, so the bound overcounts. `M_2(C)` counts
  elements in one nonidentity class; the identity class term `1` in
  the formula covers the empty word; if `C` nonidentity, actually the
  `1` is unnecessary, making the bound even looser; harmless. In the
  injective antipodal-free regime, reduced nonempty root-identity
  words of length<=2 are ruled out; note `R` excludes root 1 because
  `b_1=0`. If `b_1=1`, `m(1)=2`, `1+2+4=7`, but some pairs `s s^{-1}`
  reduce to identity and `s^2` maybe nontrivial; 7 is still an upper
  bound. The formula does not prove uniform M; it isolates the exact
  dependence on root multiplicities.
- **G3g-9:** Restriction isomorphism: roots preserve `A` and fix `*`;
  sections at `*` are identity. For any word `w`, its action on a word
  `a_1...a_m` with all digits in `A` is the q11 action; if all such
  words are fixed and `w` also fixes words containing `*` (induction on
  first occurrence of `*`: root fixes `*`, and at the `*` prefix the
  section is identity; if the `*` occurs later, trace the automaton
  along the initial digits until reaching `*`, which is fixed by the
  state's root at that point because every state root fixes `*` and
  section at `*` identity), then `w` is trivial as a depth-m
  permutation on `A'^m`. Thus restriction is injective on the
  permutation group and matches the q11 group. Tight/stage numbers
  inherited; `E_cl=16` inherited from q11 attribution; finite
  stabilization from Cor25.1 because sections still in `{I,M}` and
  `M_2^2=1`; the extra fixed letter introduces no new root outputs or
  sections. It is a valid multi-orbit non-twin witness to
  non-splitting, but degenerate/inert; non-degenerate splitting remains
  open.
- **G3g-10:** A=4 table exhaustion recomputes `T_2^2` and `T_3^2` for
  all 16 transitions with identity state I; `g_1=1` because only one
  nontrivial root output. Tight tables finite-stabilizing by Cor25.1;
  the script checks `T_3^2=1` directly (max level-3 order 2). Inert
  extension order check uses cyclic permutation order of T_2 on degree
  16 and 25; exact.

## 8. File manifest

- `scripts/g3g_mealy_descent.py` -> `output/g3g_mealy_descent.json`
- `scripts/g3g_o8_class2.py` -> `output/g3g_o8_class2.json`
- `scripts/g3g_o2_o4_structure.py` -> `output/g3g_o2_o4_structure.json`
- `docs/agent_g3g_report.md` (this file)
