# Entropy-gap bound: literature check and analytic interpretation

## 1. Relation to conjugacy growth literature
For an infinite finitely generated group G with word ball B(R), the conjugacy
growth function is f(R) = #{conjugacy classes meeting B(R)} (Fink,
arXiv:1409.8222).  Our finite-level quantities
`h_exact(R) = log E_cl(B_m(R))/R` and `beta(R) = log|B_m(R)|/R`
mirror `log f(R)/R` and word-growth entropy when the level-m quotient
separates the R-ball and does not saturate.

Known bounds:
- Fink (2014), regular branch groups on d-regular tree:
  `f(R) >= exp(c R^sigma)` for some 0<sigma<1 (explicit); for Grigorchuk
  `exp(R^0.5) <= f(R) <= exp(R^0.767)`.  For these, `log f(R)/R -> 0`,
  so fixed-R class-poor thresholds are not asymptotic statements.
- Breuillard-Cornulier (arXiv:1011.2987): finitely generated virtually
  solvable, not virtually nilpotent groups have uniform exponential
  conjugacy growth (f(R) >= exp(cR)).  Breuillard-Cornulier-Lubotzky-Meiri
  (arXiv:1106.4773): same for finitely generated non-virtually-solvable
  linear groups.  This supplies a qualitative positive h_exact floor in
  those classes (constant not quantitative).

## 2. Finite p-group level quotients
Finite-state automata with S states generate each level quotient G_n by at
most S permutations, hence d(G_n) <= S.

- Powerful finite p-groups (Jaikin-Zapirain 2003; quoted as Lemma 6.1 of
  Shalev, arXiv:0910.0732): k(G) >= (1-p^{-1}) |G|^{1/d(G)}.  Thus
  `alpha_g = log k(G)/log|G| >= 1/d + O(1/log|G|)`.  For d=2, p=3 the
  reference floor is ~0.5; the observed plateau level-3 value is
  `log 99 / log 19683 = 0.4647`, close to but below 1/2 (the quotient is
  not powerful).
- General finite p-groups (Jaikin-Zapirain, Adv. Math. 2011):
  `k(G) > c log_p|G| (log log|G|)/(log log log|G|)`, with no d-dependent
  power bound.  This permits `log k/log|G| -> 0`; universal finite p-group
  bounds alone therefore cannot yield a positive alpha floor.
- General finite groups: Pyber/Keller/Baumeister-Maroti-Tong-Viet give
  `k(G) >= c log|G|/(log log|G|)^{3+eps}`; again sub-polynomial.

## 3. Cycle types vs conjugacy splitting
In a p-group action on N=A^m points, all cycle lengths are powers of p, so
the number of possible cycle types is at most the number of partitions of N
into powers of p.  For A=3, m=3, N=27 and p=3 this is at most 22; observed
ball types=14 (h_type=log14/8=0.330).  Conjugacy classes refine cycle types:
the plateau B(8) meets 85 classes, and the single (9,9,9) fiber splits into
30 classes.

## 4. What is proved vs conjectured
Literature gives: uniform exponential conjugacy growth in broad classes
(solvable non-nilpotent, linear), lower-bound families for branch groups,
and finite p-group class-number bounds (strong only for powerful groups).
No general conjugacy-growth/class theorem for arbitrary finite-state automata
groups was found.  The proposed bound (unsaturated stage-1 window implies
h_exact >= ~0.35-0.41 at R=8 across verified data) is an automaton-specific
finite-level conjecture; to make it analytic one must prove a self-similar
section/activity lower bound on conjugacy splitting or restrict to powerful
quotients where the |G|^{1/d} bound applies.
