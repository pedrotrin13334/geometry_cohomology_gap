# Agent G1s report: F8-H8 delayed-kernel branches — cyclic-section invariant, explicit non-finite H8 window lifts, and root screens

Date: 2026-12-18. Target gate: F8-H8 repair in `docs/proof_ledger.md` §8. No shared docs edited. Labels used: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **REFUTED**, **GOAL-HEURISTIC**.

## 0. Summary of the three attempts and outcomes

1. **Attempt 1 (analytical, branch (ii) tight non-finite delayed-kernel).** Proved a cyclic-section cycle-sum conjugacy invariant (Lemma G1s-1) for level-2 groups whose first-level sections lie in one cyclic subgroup of order `o`. Under the tight budget and `G3g-6` one-section case (`o>=9`, `s_2^o!=1`), this sharply constrains tightness: conjugacy can only merge elements whose P-root class and cycle-sum profile agree. No general contradiction with `E_cl<=16` was proved; tight non-finite one-section remains **OPEN**. All explicit non-finite H8 window examples found are non-tight and have invariant class counts far above 16.
2. **Attempt 2 (computational, branch (i) `E_P<=16` with delayed kernel length 9..16).** Constructed two explicit global-H8, non-finite, window-passing (`m=2`) automata with delayed kernel words of length 9 and 11: an A9 lift (`E_P=16`, `|B8|=12097`, `|B8|/|B7|=2.948`, `beta=1.175`, `E_cl>=582` **COMPUTATIONAL CERTIFICATE**) and a PSL2(11) lift (`E_P=8`, `|B8|=718`, ratio `1.956`, `beta=0.822`, `E_cl>=74`). Thus branch (i) is **nonempty even under global H8 + non-finiteness + window + tiny saturation**; it cannot be eliminated structurally. Both satisfy the desired conclusion `E_cl>=17`; neither refutes F8-H8.
3. **Attempt 3 (light root-screen/delayed enumeration, branch (iii)).** Showed that the root pairs underlying A7, A9 and PSL2(11) window balls have `N8` strictly smaller than the root kernel (ordinary quotients `C2*C7`, `Z*C4`, `C2*Z`, all infinite). Hence G1r's short-presentation criterion does **not** remove typical `E_P<=16` window root pairs; only short-presentation groups such as PSL2(7) `(2,3,7)` are removed. Finite screen, not universal (**COMPUTATIONAL**).

## 1. Lemma G1s-1 (cycle-sum invariant for cyclic-section level-2 groups) — PROVED

Suppose at depth 2 every first-level section of every state has depth-1 action in a single cyclic subgroup `C=<beta>` of order `o` on the alphabet `A`. Then `G_2` embeds in `C^A semidirect P`; write elements as `(v,sigma)` with `v in (Z/o)^A`, `sigma in P`, acting by `(a,b) -> (sigma(a), beta^{v_a}(b))`.

For `x=(v,sigma)` and any conjugator `g=(u,rho) in G_2`, `g x g^{-1}=(v',tau)` has
`tau = rho sigma rho^{-1}` and
`v'_a = v_{rho^{-1}(a)} + u_{sigma(rho^{-1}(a))} - u_{rho^{-1}(a)}` (mod `o`).
Summing over a cycle `D=rho(C)` of `tau` telescopes the `u`-terms:
`sum_{a in D} v'_a = sum_{c in C} v_c (mod o)`.
Therefore the following is a `G_2`-conjugacy invariant of `x`:
- the `P`-conjugacy class of `sigma`, and
- the cycle-sum profile of `v`: for each cycle length `L` of `sigma`, the multiset `{ sum_{c in C} v_c mod o : C cycle of sigma of length L }`.

Hence `E_cl^{G_2}(B_8(G_2))` is at least the number of distinct pairs (root `P`-class, cycle-sum profile) attained on `B_8(G_2)`. In the tight budget, Lemma 27/Corollary 27.1 requires all elements of `B_8` over one `P`-class to be `G_2`-conjugate, so their cycle-sum profiles must coincide. This is the exact collapse condition left open by G3g-6 one-section; it is not automatic, and the examples below violate it massively.

## 2. Attempt 1: application to the tight non-finite one-section branch

Under G3g-6 one-section (two effective states `s,t`, only `s` occurs as a section, root `p` of `s` has order `o>=9`, `s_2^o!=1`), all first-level sections are state `s` (root `p`) or identity, so Lemma G1s-1 applies with `C=<p>`, order `o`. Tightness `E_cl=E_P<=16` forces at most `16` invariant profiles on `B_8`. The theorem does not follow from G3g-6 alone: one must show either that the window forces `>=17` distinct profiles or that non-finiteness contradicts tightness in another way. The explicit PSL2(11) and A9 one-section lifts below have `74` and `582` profiles respectively. **Outcome:** sharp reduction to an invariant-collapse criterion; tight branch remains **GOAL**. No rigorous counterexample and no general exclusion.

## 3. Attempt 2: explicit non-finite global-H8 window lifts (branch (i))

Both examples use the alphabet of the root action, a trivial identity state, and roots/sections stated below. Word length is in state generators and inverses; `B_R` is the radius-`R` Cayley ball of the level group with its effective states.

### 3.1 A9 lift (`E_P=16`, delayed word length 9) — **COMPUTATIONAL CERTIFICATE** + **PROVED** non-finiteness/H8

Alphabet `{0,...,8}`. States `1, s, t`. Roots (0-index arrays):
`s: p = (1,2,3,4,5,6,7,8,0)` (9-cycle),
`t: q = (5,7,3,1,6,4,8,0,2)` (9-cycle).
Sections: `s|_2=s`, `t|_2=s`, and all other sections at letters `0..8` are identity. (The letter 2 is a fixed point of `p^{-1}q`; the argument works with any common choice of section letter.)

- **Root group:** GAP computes `|Group(p,q)| = 181440 = |A9|` (`p,q` are even).
- **Root data:** root ball sizes `[1,5,17,53,159,461,1321,3763,10577]`; `B4(P)=159`, exact `E_P(B8(P))=16` (A9 split classes handled by cycle type + parity invariant; confirmed against conjugacy-orbit enumeration).
- **Short relations / global H8:** exhaustive enumeration of all 13121 reduced words of length `<=8` in `p^{+-1},q^{+-1}` finds exactly four root-kernel words, all cyclic conjugates/inverses of `(s^{-1}t)^4`: `(A b)^4`, `(B a)^4`, `(a B)^4`, `(b A)^4` (symbols `a=p,b=q`). With the displayed sections, the `(s^{-1}t)` section exponents are `alpha(a)-alpha(c(a))` (same one-hot `alpha=beta`), which sum to zero on every cycle of `c=p^{-1}q`; hence `(s^{-1}t)^4=1` in the infinite tree group (checked directly at depths 2 and 3). Therefore all short root-kernel words vanish at every depth: global H8 holds. Consistent finite check: `|B4(G_2)|=159=|B4(P)|`.
- **Non-finiteness (PROVED analytically):** `s_m` has root the 9-cycle `p` and one section `s` at letter 2. Then `s_m^9` has root identity and sections all equal to `s_{m-1}`, so `ord(s_m)=9*ord(s_{m-1})`; inductively `ord(s_m)=9^m`. Delayed kernel word `s^9` has length 9 and is nontrivial already at level 2 (`s_2` has order 81).
- **Level-2 window data:** ball sizes `[1,5,17,53,159,471,1391,4103,12097]`; `|B8|=12097`, `|B7|=4103`, ratio `2.94833>1.5`, `beta=log(12097)/8=1.17509>0.6`. `|G_2| >= 9*|A9| = 1,632,960` because `s_2^9` is a nontrivial kernel element of order 9; saturation `<=12097/1632960=0.00741<1/2` (GAP exact `|G_2|=181440*9^9=70,293,573,524,160`).
- **Class lower bound:** Lemma G1s-1 applies with `o=9`, `C=<p>`. Among the 12097 elements of `B8(G_2)`, there are **582** distinct (root A9 class, cycle-sum profile) signatures, so `E_cl^{G_2}(B8) >= 582 > 17`.

### 3.2 PSL2(11) lift (`E_P=8`, delayed word length 11) — **COMPUTATIONAL CERTIFICATE** + **PROVED** non-finiteness/H8

Alphabet `{0,...,11}` (projective line, 11 = infinity). States `1,a,b`. Roots (0-index arrays):
`a: [11,10,5,7,8,2,9,3,4,6,1,0]` (order 2),
`b: [4,5,6,7,8,9,10,0,1,2,3,11]` (order 11: 11-cycle on `0..10`, fixes 11).
Sections: all sections of `a` are identity; `b|_0=b`, all other sections of `b` are identity.

- **Root group:** `Group(a,b)=PSL2(11)` of order 660 (exact BFS/GAP check); `a` order 2, `b` order 11, product order 5.
- **Short relations / global H8:** exhaustive enumeration of reduced root-kernel words of length `<=8` gives 122 words; every one contains the contiguous subword `aa` or `AA` (`a^2`). Since `a` has trivial sections, `a^2=1` identically at every depth, so all short root-kernel words evaluate to identity at every level: global H8 holds. Finite check: `|B4(G_2)|=46=|B4(P)|` (`B4(P)=46` from the root ball).
- **Non-finiteness (PROVED analytically):** `b_m^{11}` has root identity and sections equal to `b_{m-1}` on the 11-cycle letters (identity at fixed letter 11), hence `ord(b_m)=11*ord(b_{m-1})` and `ord(b_m)=11^m`. Delayed kernel word `b^{11}` has length 11 and is nontrivial at level 2.
- **Root data:** ball sizes `[1,4,10,22,46,92,171,300,470]`; `E_P(B8(P))=8` (exact conjugacy orbits in PSL2(11)).
- **Level-2 window data:** ball sizes `[1,4,10,22,46,94,187,367,718]`; `|B8|=718`, `|B7|=367`, ratio `1.95640>1.5`, `beta=log(718)/8=0.82206>0.6`. Kernel contains `b_2^{11}!=1` of order 11, so `|G_2|>=660*11=7260` and saturation `<=718/7260=0.0989<1/2`.
- **Class lower bound:** Lemma G1s-1 applies with `o=11`, `C=<beta>`. Among `B8(G_2)` there are **74** distinct (root PSL2(11) class, cycle-sum profile) signatures, so `E_cl^{G_2}(B8) >= 74 > 17`.

**Outcome of Attempt 2.** Branch (i) (`E_P<=16`, non-finite, global H8, window, delayed kernel word in `[9,16]`) is genuinely realized with `E_P=16` and `E_P=8`, arbitrarily tiny saturation, and no short kernel word. Both examples are non-tight and exceed 17 classes via cycle-sum separation. Therefore any closure of F8-H8 must prove a class-splitting lower bound (or find a genuinely tight candidate); eliminating branch (i) by non-finiteness/H8/window/short-presentation is impossible.

## 4. Attempt 3: root screens and short-presentation ordinary quotients

Light single-threaded computations (`<=` a few seconds each after optimization; no parallel load):

- **A7 pair from G1r** (`g1=(0 6)(2 3)`, `g2=(05 6 4 3 1 2)`): all 124 reduced root-kernel words of length `<=8` are consequences of `a^2` and `b^7` (0 words avoid `aa/AA` and `b^7`); hence `N8=<<a^2,b^7>>` and `F/N8 = C2*C7` is infinite. G1r's finite A7 automaton failed H8 at `m=2`, but the root pair itself is not excluded by the short-presentation criterion.
- **A9 pair above:** the four short root-kernel words are consequences of `(a^{-1}b)^4`; `N8=<<(a^{-1}b)^4>>`, `F/N8 = Z*C4` (infinite).
- **PSL2(11) pair above** (fixed involution `S`, all 120 order-11 elements searched): 72 pairs pass the root window with `E_P=8`; chosen `b=T^4` has all 122 short words consequences of `a^2`; `N8=<<a^2>>`, `F/N8 = C2*Z` (infinite).
- **Standard `(2,3,p)` pairs:** PSL2(11) `(2,3,11)` and PSL2(13) `(2,3,13)` have the same radius-8 ball `[1,4,8,14,22,34,50,74,106]`, `beta=log(106)/8=0.58293<0.6`, ratio `106/74=1.43243<1.5`, so they fail the root ball window despite small `E_P` (8 and 9).

**Outcome.** Short-presentation exclusion is weak for the surviving `E_P<=16` root-screen regime: typical pairs above have infinite `F/N8`. This is a finite screen of selected families, not a classification of all permutation root groups.

## 5. Adversarial audit

- **A9 invariant count correction.** An initial split-class helper used a non-order-preserving cycle representation and produced a non-invariant key (`15` root keys, count `613`); that number was discarded. The report uses the validated A9 conjugacy key (cycle type plus parity class for distinct-odd split types; tested invariant under generators on samples), giving `16` root classes and `582` distinct signatures. PSL2(11) root classes use exact conjugacy orbits of the order-660 group.
- **Invariant proof scope.** Lemma G1s-1 applies at level 2 when all first-level sections have depth-1 root in one cyclic subgroup. It is not a general theorem for non-cyclic/multi-state section modules; for higher levels `G_m` has iterated sections and the simple vector form does not directly apply.
- **Global H8 checks.** A9: all 13121 reduced words of length `<=8` enumerated; exactly four root-kernel words, all trivial because `(s^{-1}t)^4=1` in the infinite tree group (telescoping section exponents; depth 2 and 3 direct checks passed). PSL2(11): all 122 short root-kernel words contain `aa/AA`, and state `a` is an exact involution at every depth. Both finite checks match `|B4(G_2)|=|B4(P)|`.
- **Non-finiteness checks.** `ord(s_m)=9^m` and `ord(b_m)=11^m` are direct inductions from the recursive odometer sections, independent of BFS data. Saturation uses only the proved lower bounds `|G_2|>=9|A9|` and `|G_2|>=11*660`, so it does not rely on an unverified full group order; the GAP exact A9 level-2 order is consistent.
- **Scope honesty.** The two lifts pass the window at `m=2` and satisfy `E_cl>16`; they are **not** counterexamples to F8-H8. They refute only any structural claim that H8+non-finiteness+window excludes delayed kernels or forces tightness/tiny classes. Exact `E_cl` of the lifts was not computed; the reported 582 and 74 are lower bounds. The root screen is sample/structured, not exhaustive.

## 6. Exact open remainder

F8-H8 (with `m>=2` and/or global H8, and `E_P(B8(P))<=16`) remains **GOAL**:

1. **Branch (i) general:** prove `E_cl^{G_m}(B8)>=17` under global/level H8, non-finiteness, and the window whenever `E_P(B8(P))<=16` and a delayed kernel word of length `9..16` exists, or construct a counterexample with `E_cl<=16`. The two explicit non-finite H8 lifts show the branch is nonempty; only the cyclic-section level-2 class-splitting bound is proved, and general non-cyclic section modules and deeper levels are open.
2. **Branch (ii) tight non-finite:** exclude a non-finite tight window candidate with `E_cl=E_P<=16` and delayed kernel length `9..16`. The remaining G3g-6 cases are `g=2` one-section (`o>=9`, `s_2^o!=1`, governed by Lemma G1s-1 collapse), `g=2` both-section (`J_2` delay `>=9`), and `g>=3`; none is closed, and no non-finite tight example was found.
3. **Root classification:** the short-presentation criterion only eliminates root pairs with `N8=ker`; A7/A9/PSL2(11) window pairs have infinite `F/N8`. A complete classification of `E_P<=16` window root pairs or a universal class-splitting theorem for non-cyclic section modules is still missing.
4. **Scope caveat:** literal level-local `m=1` F8-H8 remains refuted by G1r; any repair must retain `m>=2` and/or global H8.
