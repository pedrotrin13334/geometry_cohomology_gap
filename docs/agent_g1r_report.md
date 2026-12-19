# Agent G1r report: F8-H8 level-local scope, root-class obstruction, and analytical branches

Date: 2026-12-18. Scope: three routes on repaired F8-H8 (beta>0.6, |B8|/|B7|>1.5, saturation<1/2, non-finite level growth, H8 = no nonidentity root-kernel word length<=8). No shared docs edited. Labels: **PROVED**, **PROVED UNDER HYPOTHESIS**, **COMPUTATIONAL**, **REFUTED (scope-conditional)**, **GOAL**.

## 0. Main findings
1. **REFUTED (literal level-local reading)** A 3-state degree-7 automaton with root group A7 counters F8-H8 at m=1: B8=554, B7=308, beta=0.78965, ratio=1.79870, saturation=554/2520<1/2, tower orders grow as 2^m, level-local H8 holds at m=1, and E_cl^{G1}(B8)=9<17. It fails H8 at m=2 and global H8 because a^2 is a length-2 kernel word. Any F8-H8 theorem must specify m>=2 (or m>=3) and/or global H8.
2. **Obstruction to root-level proof** Under H8 only kernel intersection with B8 is trivial; pi_m need NOT be injective on B8 (B8 elements can differ by a kernel word of length 9..16). Root conjugacy gives only E_cl>=E_P(B8(P)), and E_P can be 6-9 while |B8|>=122 and ratio>1.5 (PSL2(7), A6, PSL2(11), PSL2(13), A7 screens). No 17-class bound follows from root data alone.
3. **PROVED branch criterion under global H8** Let N8 be the normal closure in F_r of root-kernel words of length<=8. Global H8 makes the infinite state group a quotient of F_r/N8. If N8 equals the full root kernel (e.g. a short presentation with relators<=8), the infinite state group is finite, contradicting non-finite growth. This eliminates short-presentation root groups globally but leaves delayed-kernel/girth>8 groups open.
4. **GOAL** E_cl>=17 for m>=2 or global H8 remains unproved. The tight/non-tight delayed 9..16 branches and E_P<=16 splitting branch are not quantitatively closed; the finite d5 E_cl=14 example shows the tight delayed branch is real.

## 1. Structural facts under H8 (PROVED)
Let pi_m:G_m->P be root projection and K_m=ker(pi_m).
- H8 <=> pi_m injective on B4(G_m) <=> K_m intersect B8(G_m)={1}. Proof: a length<=8 kernel word splits into two length<=4 words with equal root; conversely equal-root B4 elements give a length<=8 kernel word. In particular no nonidentity state with root identity (length 1).
- **Correction to a stronger reading.** H8 does NOT imply injectivity of pi_m on B8 or |B8|<=|P|: if x,y in B8 have equal root, xy^{-1} is a kernel word of length<=16, not <=8. What holds is B8 subset B4*B4 and pi_m injective on B4, hence |B8(G_m)| <= |B4(P)|^2 (matches G1q).
- Every G_m-conjugacy orbit maps into one P-conjugacy orbit, so E_cl^{G_m}(B8) >= E_P(B8(P)).
- Under H8+beta>0.6, |B8|>=122 gives |B4(P)|>=12 and |P|>=12 (G1q). Direct |P|>=122 is NOT justified.
- Any root-kernel element of B8 is trivial; nontrivial kernel elements that can identify B8 elements have reduced length in [9,16].

## 2. Route 1: structured small-group checks and explicit A7 counterexample
### Root-ball screens (COMPUTATIONAL, finite samples)
Deterministic random/structured generating pairs on degrees<=16: A6 (order360, 7 classes), A7 (2520, 9), PSL2(7) (168, 6), PSL2(11) (660, 8), PSL2(13) (1092, 9). Each has pairs with |B8|>=122, beta>0.6, B8/B7>1.5; necessarily E_P(B8(P)) <= total class count <17 (6-9). Thus H8+window does not force E_P>=17. These are samples, not exhaustive; D3 exhaustive and D6/S4/A5 screens are in G1p/G1q.

### Explicit A7 automaton (COMPUTATIONAL + PROVED non-finiteness)
Alphabet A={0,...,6}; states e,a,b, e trivial, roots
a: g1=(0 6)(2 3) = (6,1,3,2,4,5,0),
b: g2=(0 5 6 4 3 1 2) = (5,2,0,1,3,6,4), both even.
BFS verifies <g1,g2>=A7, order2520. Sections: b all e; e trivial; a has section a at letter 0 and e at letters 1..6.
Level counts in G1=A7 (generators g1,g2 and inverses): B8=554, B7=308, beta=log(554)/8=0.78965>0.6, ratio=554/308=1.79870>1.5, saturation=554/2520=0.21984<1/2. Full-group orbit decomposition on B8 gives 9 orbits (intersection sizes sum to 554), all 9 A7 classes meet B8, so E_cl^{G1}(B8)=9<17.
Non-finite tower (**PROVED**): write a_m for a at depth m. ord(a_1)=2. Since g1 swaps 0 and 6, the sections of a_m^2 at 0 and 6 are both a_{m-1} and all others trivial. Hence ord(a_m)=2*ord(a_{m-1}) and ord(a_m)=2^m, so |G_m|>=2^m unbounded. At m=1, G1=P and pi_1 is an isomorphism, so level-local H8 holds (K_1={1}); all window conditions hold at m=1. Hence level-local F8-H8 is refuted at m=1.
Scope check: at m=2, g1^2 has root identity and nontrivial section g1 at letters 0 and 6, so a^2 is a nonidentity length-2 kernel element in G2; H8 fails at m=2 and globally. This is not a counterexample to an m>=2 or global-H8 repair.

## 3. Route 2: analytic case analysis (tight/delayed machinery)
Assume m>=2 or global H8 unless stated.
- Branch A: E_P(B8(P))>=17. Then E_cl>=E_P>=17 immediately (**PROVED**, no tight argument needed).
- Branch B: E_P(B8(P))<=16. Nonempty even with |B8|>=122 and ratio>1.5 (Route 1 screens). Here E_cl>=17 requires G_m-conjugacy to split P-classes or B8 lifts; H8 alone gives no splitting lower bound.
  - Tight (E_cl=E_P): observed examples give E_cl<=16. The known tight delayed-kernel d5 table has E_cl=14 but finite G3=G2=2560 (G1p/G1q); G3f/G3g give no non-finite exclusion of the tight delayed branch. Tight+non-finite+E_P<=16 remains an open potential counterexample branch.
  - Non-tight: H8 permits kernel words only in lengths 9..16. G3f-1/G3g apply with B4-injectivity, but bound girth/depth and state injection, not the number of conjugacy classes. No argument found forces >=17 classes; the delayed non-tight branch is uncovered.
- Short-presentation criterion (**PROVED under global H8**). Let F=F_r and rho:F->P the root map. Global H8 gives ker(rho) intersect B8(F) subset ker(F->G_infty). With N8 its normal closure, G_infty is a quotient of F/N8. If N8=ker(rho), then |G_infty|<=|P|, contradicting non-finite growth. Example: standard PSL2(7) (2,3,7) presentation has relators of lengths 2,3,7<=8, so a global-H8 non-finite lift must use a pair with no full short presentation (or a delayed relator length>=9). Necessary condition only.
- G3e/G3f/G3g/G1-D' case split leaves two unclosed branches: (i) E_P<=16 with non-finite delayed kernel 9..16 and insufficient class splitting; (ii) tight non-finite delayed kernel (or m=1 level-local scope hole). No quantitative theorem in the allowed reports closes either.

## 4. Route 3: strengthening and obstruction status
- **R1 (scope):** require m>=2 (conservatively m>=3) AND define H8 globally on all levels (no nonidentity root-kernel word length<=8 in the infinite state group), not merely pi_m injective on B4(G_m). Removes the A7 m=1 counterexample and enables the N8 criterion.
- **R2 (safe class repair):** add E_P(B8(P))>=17. Then E_cl^{G_m}(B8)>=E_P>=17 is immediate (**PROVED UNDER HYPOTHESIS**); drops PSL2(7)/A6/PSL2(13)/A7-like root data.
- **R3 (tentative delayed/girth repair):** under R1 require N8 strictly smaller than ker(rho), i.e. root Cayley girth/delayed kernel length in [9,16]. Retains the delayed branch but does not itself give the class count; GOAL.
- **R4:** tightness or finite-state count restrictions do not repair E_P<=16 by themselves: tight gives E_cl=E_P, and the finite d5 E_cl=14 row meets tightness.

Delayed global-H8 attempt: arbitrary sections preserve global H8 if root generators have Cayley girth>8 (no nonempty reduced root-kernel word length<=8); a recursive section can then produce unbounded orders. Degree<=16 sparse candidates with <17 classes include M12 (order95040, 15 classes). A 60-pair GAP screen of random M12 pairs with both generator orders>8 found no pair with |B4|=161 (free radius-4 ball, equivalent to girth>8); exploratory only, not a certificate. M11 (10 classes, degree11) has only order 11 >8 among large orders, making two-generator girth>8 unlikely; not exhausted.

## 5. Adversarial audit
- **H8 bound correction checked.** The A7 m=1 case has E_cl=E_P=9 and |B8|=554<|P|=2520, so it does not test fiber size; the d5 H8 row with |B8|=219 illustrates why pi_m injectivity on B8 cannot be inferred. Only K_m intersect B8={1} and |B8|<=|B4(P)|^2 are valid.
- **A7 computations.** g1 is even (two transpositions), g2 is a 7-cycle (even); BFS generated all 2520 A7 elements. Ball counts include generators and inverses to radius 8. Conjugacy count 9 uses full-group orbit decomposition on all 554 elements (sum 554) and matches NrConjugacyClasses(A7)=9 in GAP.
- **Non-finiteness.** The recursion a_m^2 has sections a_{m-1} at exactly letters 0 and 6 (root swap of g1), giving ord(a_m)=2^m analytically, independent of ball computations.
- **Scope honesty.** The A7 example refutes only the level-local m=1 reading; it fails H8 at m=2 and globally, not a counterexample to m>=2/global F8-H8.
- **Small screens.** A6/A7/PSL2 screens are finite samples; only the explicit A7 pair is a certificate for that row. M12 girth search (60 pairs) is non-exhaustive. No shared docs edited; scripts were ephemeral (/tmp).

## 6. Status summary
**PROVED**
- H8 <=> K_m intersect B8={1} <=> pi_m injective on B4; NOT injective on B8. Factorization |B8|<=|B4(P)|^2 and G1q count bounds; E_cl>=E_P(B8(P)).
- Global-H8 short-presentation criterion N8=K => finite root-cover.
- A7 automaton non-finite tower ord(a_m)=2^m.

**COMPUTATIONAL**
- A7 pair: order2520, B8=554, B7=308, beta0.78965, ratio1.79870, saturation0.21984, E_cl^{G1}(B8)=9.
- Small root screens show E_P(B8(P)) can be 6-9 in the root-ball window; 60 random M12 pairs found no girth>8 pair (non-exhaustive).

**REFUTED (scope-conditional)**
- Literal level-local F8-H8 at m=1 is refuted by the A7 automaton.

**PROVED UNDER HYPOTHESIS**
- Adding E_P(B8(P))>=17 yields E_cl>=17 immediately.

**GOAL**
- F8-H8 with m>=2 (or global H8): prove E_cl>=17 or construct a delayed-kernel/girth>8 counterexample; close tight and non-tight delayed 9..16 branches.
