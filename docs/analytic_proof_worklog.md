# Analytic proof worklog: entropy-gap / quotient-witness programme

Date: 2026-12-16 (UTC). Working document for the analytical programme on the
effective-stratified-cloud entropy-gap bound. Not a proof of the universal
conjecture; records rigorous lemmas, computational audits, literature checks,
conjectures, and open gaps.

## Setup and target
For a finite-state automaton group on the A-ary rooted tree, level-m quotient
G_m, symmetric word ball B_R (words of length <= R in the state generators and
their inverses), define:
- E_cl(B_R) = number of G_m-conjugacy classes meeting B_R;
- K(G_m) = total number of conjugacy classes of G_m;
- beta(R) = log|B_R| / R;
- h_exact(R) = log E_cl(B_R) / R;
- saturation s = |B_R| / |G_m|.
At R=8 the exact-class-poorness threshold h_exact <= 0.35 is equivalent to
E_cl(B_8) <= floor(e^{2.8}) = 16; E_cl >= 17 implies h_exact >= log(17)/8 =
0.3541 > 0.35.

Empirical target (finite-level, R=8):
  In the unsaturated stage-1 window (s<1/2, beta>0.6, |B_8|/|B_7|>1.5,
  non-finite), every verified automaton level quotient has
  E_cl(B_8) >= 17 (observed minimum 27), and has a proper normal quotient Q
  with E_cl^Q(B_Q) >= 17 (observed minimum witness 23).

## Rigorous lemmas (proved)

### Lemma 1 (quotient monotonicity)
Let N triangleleft G, Q=G/N, pi:G->Q, B_Q=pi(B). Then
  E_cl^G(B) >= E_cl^Q(B_Q)   and   K(G) >= K(Q).
Proof. Conjugation in G maps to conjugation in Q, so there is a well-defined
map from the set of G-conjugacy classes meeting B to the set of Q-conjugacy
classes meeting B_Q: [g]_G -> [pi(g)]_Q. It is surjective because every
Q-class meeting B_Q contains pi(b) for some b in B, and [b]_G maps to it.
Cardinality follows. Applied to B=G gives K(G)>=K(Q). QED.
Consequence: a proper quotient with E_cl^Q(B_Q)>=17 certifies
E_cl^G(B)>=17. Contrapositive: if E_cl^G(B)<=16, then EVERY normal quotient
Q satisfies E_cl^Q(B_Q)<=16.

### Lemma 2 (central additive lift)
Let H <= Z(G) be central and suppose 1 in B (all word balls below satisfy
this). Then
  E_cl^G(B) >= E_cl^{G/H}(pi(B)) + |B cap H| - 1.
(If 1 is not assumed in B, one must handle the identity Q-class separately;
we only use word balls containing 1.)
Proof for 1 in B. The Q-conjugacy class of identity is the singleton {H}.
Its preimage in G is H; since H is central, every element of H is a singleton
G-class, so the classes met by B inside H are exactly |B cap H| distinct
G-classes (including {1}). Each other Q-class met by pi(B) has at least one
G-class meeting B (Lemma 1). These classes are disjoint from the central
ones, giving the count. QED.

### Lemma 3 (abelian elimination)
If G is abelian, every conjugacy class is a singleton and E_cl^G(B)=|B|.
If beta(8)>0.6, then log|B_8| > 4.8, so |B_8| >= 122 > 16 and E_cl(B_8) >= 122.
Hence any counterexample to E_cl(B_8)>=17 is necessarily nonabelian.
More generally for any abelian quotient Q of G: E_cl^Q(B_Q) equals the size of
the image of B_8 in Q.

### Lemma 4 (saturation-center bound)
For any finite group G and subset B (with identity):
  E_cl^G(B) >= |B| |Z(G)| / |G| = s |Z(G)|.
Proof. For every g in G, Z(G) <= C_G(g), so every conjugacy class has size at
most |G|/|Z(G)|. The E_cl classes met by B are distinct classes whose union
contains B; sum of their sizes <= E_cl |G|/|Z(G)|, hence |B| <= ... QED.

### Lemma 5 (pigeonhole and collision bounds)
Let a_C=|B cap C| for classes C met by B, E=E_cl(B).
(a) E >= |B| / max_C a_C.
(b) (Cauchy-Schwarz) E >= |B|^2 / sum_C a_C^2 = 1/P_2, where
    P_2 = sum_C (a_C/|B|)^2.
(c) There exists g in B with |C_G(g)| <= |G| E / |B|.
Proof. (a) sum a_C=|B| over E classes. (b) (sum a_C)^2 <= E sum a_C^2.
(c) max class size >= max a_C >= |B|/E; class size = |G|/|C_G(g)|. QED.

### Lemma 6 (ball cardinal/saturation consequences at R=8)
Stage-1 conditions beta>0.6, |B_8|/|B_7|>1.5, uncapped imply:
- |B_8| >= 122 (since e^{4.8}=121.51...);
- saturation<1/2 implies |G| > 2|B_8| >= 244, so |G| >= 245;
- E_cl(B_8)<=16 would force some conjugacy class to contain at least
  ceil(122/16)=8 elements of B_8, hence a noncentral class size>=8 and
  |C_G(g)| <= |G|/8 for some g in B_8.
These are elementary constraints for a hypothetical minimal counterexample.

## Empirical audits (not proofs)
- Atlas exact examples (210 completed level-3 groups): 26 stage-1 unsaturated;
  436 radius windows R=1..8 across all 210 exact balls with s<1/2, beta>0.6,
  last ratio>1.5 had min h_exact = 0.41198 and ZERO windows with h_exact<=0.35.
- Quotient witnesses: atlas 26/26 (min witness 23); exact-rerank 110/110
  (min 24, max 173); exhaustive small-core census 44/44 (min 36, max 117).
  Center quotient G/Z(G) works for 179/180 of the tested stage-1 unsatisfied
  cores; exception a2t4_0bb283416f (order 1296) is witnessed by quotient by
  an order-9 elementary abelian normal closure (Q order 144, 24 classes, ball
  meets 23).
- Full 408-core exact census center-quotient check (`output/center_quotient_census_all.json`):
  center quotient >=17 for 58/408; all 350 failures have order <=192 and
  ball <=192 (max); among the 6 unsaturated failures none are stage-1
  (all ball 17, beta .354); the 44 stage-1 unsaturated cores are all center
  witnesses (44/44, min 36).
- Collision bounds on 26 atlas stage-1 unsaturated examples: pigeonhole bound
  >0.35 for 14/26; Cauchy-Schwarz bound >0.35 for 23/26 (min 0.293); three
  exceptions: longrun_03/04 have K=37/40 with 95-97% class coverage,
  a2t4_0c3461efc1 has K=115 and one dominant class intersection.
- Literature check: powerful finite p-group bound k(G)>=(1-p^{-1})|G|^{1/d}
  (Jaikin-Zapirain 2003; Shalev survey Lemma 6.1); general finite p-group
  lower bound k(G)>c log_p|G| loglog/logloglog (Jaikin-Zapirain 2011);
  central-series lower bound k(G)>=1+sum(|Z_i/Z_{i-1}|-1) (Sherman 1979);
  conjugacy growth branch groups exp(cR^sigma) with sigma<1 (Fink 2014);
  uniform exponential conjugacy growth for virtually solvable non-nilpotent
  and linear non-virtually-solvable groups (Breuillard-Cornulier 2010;
  Breuillard-Cornulier-Lubotzky-Meiri 2013). No general theorem for
  arbitrary finite-state automaton groups found.

## Conjectures / open proof targets
1. Center-quotient witness: for every unsaturated stage-1 level quotient
   (within fixed finite-state cores), either E_cl^{G/Z}(B_Z)>=17 or G lies in
   a small exceptional family covered by a noncentral normal quotient.
2. Universal quotient witness: exists proper N triangleleft G with
   E_cl^{G/N}(B_N)>=17.
3. Quantitative collision conjecture: P_2(B_8)<=1/17 (or an explicit
   exponential bound P_2(B_R)<=e^{-cR}) for unsaturated stage-1 level balls.
4. Minimal-counterexample programme: assume E_cl(B_8)<=16 in the window; then
   every quotient has <=16 ball classes (Lemma 1). Split solvable/p-group
   branch (powerful vs non-powerful; central quotients; Sherman/Jaikin bounds)
   and non-solvable branch (root simple factors constrained by fixed A; e.g.
   A5). Reduce to finite classification plus centralizer/section estimates.

## Assumption audits / caveats
- Fixed-R thresholds are finite-level slices: h_exact and h_type can decay
  with R as the ball saturates a fixed quotient; final theorem should be
  stated either at explicit R=8 under saturation<1/2 or in diagonal form
  R_n->infinity with |B_n(R_n)|/|G_n| controlled.
- Level-3 C-core classes match independent exact enumeration on validated
  samples; ORDER_BOUND cases (order>50k) are excluded/bounded, not assumed.
- Quotient-witness audits use the quotient list {G/Z, G/G', gamma_k,
  cyclic normal closures}; absence of a witness in a general group is not
  equivalent to absence of any normal quotient witness.
- Center quotient fails on many tiny finite/saturated groups; the conjecture
  is restricted to unsaturated stage-1 balls, not all finite quotients.
- Fink branch-group estimates show fixed-R class-poorness is not asymptotic
  class-poorness; diagonal statement still needed for a fully analytic
  theorem.

## Conditional theorem (proved from Lemma 1)
Theorem A. Suppose a finite level quotient G_m and R=8 word ball B satisfy the
stage-1 unsaturated window (beta>0.6, |B|/|G|<1/2, uncapped, non-finite) and
admit a proper normal subgroup N triangleleft G_m such that the quotient
Q=G_m/N has E_cl^Q(pi(B)) >= 17. Then E_cl^{G_m}(B) >= 17 and
h_exact(B)=log E_cl(B)/8 >= log(17)/8 = 0.3541 > 0.35. In particular such an
automaton cannot pass the exact class-poorness gate h_exact<=0.35.
Proof. Lemma 1 gives E_cl^{G_m}(B) >= E_cl^Q(pi(B)) >= 17. Since 17 >
e^{0.35*8}=16.444..., log(17)/8 > 0.35. QED.

Theorem B (abelian exclusion). If G_m is abelian and beta>0.6 at R=8, then
E_cl(B)=|B| >=122>16 and h_exact=beta>0.6>0.35; no counterexample occurs in
the abelian stratum.

## Current empirical reduction (updated 2026-12-16 iteration)
- Verified quotient-witness statement (existence of a proper quotient Q with
  E_cl^Q(B_Q)>=17) holds on all 180 tested stage1-unsaturated exact cores
  (26 atlas + 110 exact-rerank + 44 exhaustive census; min witnesses 23/24/36).
- Center quotient G/Z(G) alone witnesses 179/180; failure a2t4_0bb283416f
  resolved by an order-9 elementary abelian normal closure quotient Q of order
  144 with K(Q)=24, E_cl^Q(B_Q)=23.
- Full 408 exact census center audit: center quotient >=17 for 58/408; all
  350 failures have order<=192 and ball<=192; the six unsaturated failures
  are non-stage1 (ball=17, beta=.354); all 44 stage1-unsaturated census cores
  have center witness >=17.
- Remaining proof gap: universal quotient-witness theorem (or direct
  E_cl(B_8)>=17) for arbitrary finite-state level quotients. Minimal
  counterexample would have every quotient <=16 ball classes; proof plan:
  central-quotient lifting (Lemma 2), class-size/collision bounds (Lemma 5),
  powerful/non-powerful finite p-group split, and finite classification of
  residual small groups.

## Theorem C (bounded exhaustive computational no-survivor statement)
Let C_small be the union of all Mealy tables with (A,S) in
{(2,2),(2,3),(3,2)} modulo state/alphabet relabeling (canonical Mealy
equivalence). Enumeration gives 64+5832+2304=8200 raw tables and 459
canonical cores (12 + 264 + 183 after cross-class Mealy identification).
For these 459 cores:
- 408 have exact level-3 group order <= 50,000 and were exact-checked; 51
  cores have level-3 group order > 50,000 (ORDER_BOUND at cap 50,000) and
  are excluded from the exact claim, not silently dropped.
- Stage-1 proxy passes for 151 cores: 100 are exact-OK, 51 ORDER_BOUND.
  Among the 100 exact-OK stage-1 cores, 44 are unsaturated
  (|B_8|/|G_3|<1/2) and 56 are saturated (>=1/2).
- For all 44 unsaturated stage-1 exact-OK cores, a proper quotient
  (in fact the center quotient G/Z(G)) has E_cl^Q(B_Q) >= 36 (min 36,
  max 117). By Lemma 1, E_cl^G(B_8) >= 36 and h_exact >= log(36)/8 =
  0.4479 > 0.35. No exact gate pass; no full-sieve pass.
- The 56 saturated cores fail the exact gate by the saturation condition
  (saturation >= 1/2), regardless of h_exact.
- The 51 ORDER_BOUND stage-1 cores are a bounded residual case: their exact
  level-3 class computation is outside the 50k cap, so the exhaustive
  theorem does not assert them.
This is a finite, explicitly quantified computational theorem over C_small;
it is not a universal theorem over all automata.

## Lemma 7 (abelian generator-order bound)
Let A be a finite abelian group generated by x_1,...,x_d, and let B_R be the
radius-R word ball in A with respect to {x_i^{+-1}}. If |B_R| <= 16 and
R >= 8, then ord(x_i) <= 16 for every i, hence |A| <= 16^d.
Proof. B_R contains x_i^k for all integers k with |k| <= R = 8. If
ord(x_i) >= 17, the 17 powers x_i^{-8},...,x_i^8 are pairwise distinct
modulo ord(x_i) (a difference of two exponents has abs value <=16 and cannot
be a nonzero multiple of ord >= 17). Thus |B_R| >= 17, contradiction. Hence
each ord(x_i) <= 16, and A generated by d elements of order <=16 has order
at most 16^d. QED.

Consequences for a minimal counterexample G (E_cl^G(B_8) <= 16):
- Every quotient Q has E_cl^Q(B_Q) <= 16; in particular for Q = G^ab,
  |B_Q| <= 16 (all classes in an abelian group are singleton), so
  |G^ab| <= 16^d(G) and the images of the state generators have order <= 16.
- For class-2 nilpotent G, Q=G/Z(G) is abelian; if G/Z has no >=17 witness,
  then |G/Z| <= 16^d(G) and each generator image has order <= 16. Every
  conjugacy class of G is contained in a coset of Z, of size <= |G/Z|. This
  bounds class sizes but does not yet contradict |B_8|>=122; the remaining
  gap is controlling class intersections inside cosets of Z.

## CRITICAL AUDIT CORRECTION (2026-12-16): universal proper quotient-witness is FALSE
Assumption audit caught that the earlier quotient-witness counts included
improper quotients:
- N=1 (quotient G itself) via derived/center when Z(G)=1 or G'=1;
- quotient by G/Z(G)=G when Z(G)=1.
Restricting to PROPER quotients (nontrivial normal N, Q_size < |G|):
- atlas 26: 15/26 have a witness >=17 in tested quotients {G/Z,G/G',gamma_k, cyclic closures};
- exact-rerank 110: 66/110;
- exhaustive census 44: 36/44.
Total 117/180, NOT 180/180. Center quotient is actually trivial/improper
whenever Z(G)=1.

Explicit counterexample to the universal proper quotient-witness statement:
G = longrun_03_d7a1e5a3 (order 41472, stage1 unsaturated, ball 8803,
K(G)=37, E_cl(B)=36, h_exact=0.448 > 0.35).
GAP reports G has a UNIQUE minimal normal subgroup M of order 64
(elementary abelian C2^6), also the fourth derived subgroup in the derived
series [41472,20736,6912,1728,64,1]. Since M is the unique minimal normal
subgroup, every nontrivial normal subgroup N contains M, so every proper
quotient of G is a quotient of G/M. The quotient G/M has order 648 and only
K(G/M)=14 conjugacy classes (ball meets 14), hence every proper quotient Q
has K(Q)<=14 and E_cl^Q(B_Q)<=14<17. Therefore NO proper quotient witness
>=17 exists for this stage1-unsaturated group, even though E_cl^G(B)=36>=17.
(The same issue affects longrun_04_14d9a2ab and other trivial-center
monolithic groups.)

Consequence for the proof programme:
1. Quotient monotonicity (Lemma 1) remains valid and still proves the final
   bound whenever a quotient witness exists.
2. The universal quotient-witness statement (and center-quotient witness
   lemma) is refuted; we must prove E_cl^G(B_8)>=17 directly in the
   monolithic/no-quotient-witness case, e.g. by collision probability P_2,
   centralizer/section bounds, or by a lifting/splitting lemma for classes
   over a minimal normal subgroup M (here G/M gives 14 classes but G has 36;
   conjugation by G splits cocycles/cosets over M, producing 22 additional
   classes).
3. The minimal-counterexample setup still applies: if a counterexample
   E_cl<=16 exists, all proper quotients have <=16 classes; but this
   condition is NOT contradictory by itself (longrun_03 satisfies the
   quotient condition yet has E_cl=36), so the lifting/splitting step is
   essential.

## Monolithic lifting/splitting analysis (longrun_03_d7a1e5a3, 2026-12-16)
Exact Python audit of G (order 41472, degree 27, ball 8803):
- K(G)=37; ball meets 36 classes.
- Unique minimal normal M of order 64 (C2^6); Q=G/M order 648, K(Q)=14,
  ball image meets all 14 Q-classes and 633/648 cosets.
- Splitting of G-classes over the 14 Q-classes (total G classes in the Q
  class -> number of Q classes): 1->3, 2->5, 3->2, 4->3, 6->1 (sums 3+10+6+12+6=37).
- Conjugation action of G on M has 4 orbits of sizes 1,9,27,27.
- Ball intersects M in 20 elements, meeting 3 of the 4 M-orbits/classes.
This shows the exact lifting mechanism missing from the quotient-witness
route: the quotient Q has only 14 classes, but each Q-class lifts to up to 6
G-classes (because conjugation acts nontrivially irreducibly on the minimal
normal M), giving 37 total G classes and 36 met by the ball.

### Revised proof target: lifting/splitting lemma
Let N be an abelian minimal normal subgroup of G, Q=G/N, B a symmetric word
ball, B_Q=pi(B). Need a lower bound of the form
  E_cl^G(B) >= E_cl^Q(B_Q) + sum_{Q-class D met} (split_D(B) - 1),
where split_D(B) counts G-classes in pi^{-1}(D) met by B.
For x in G, the conjugation action of the stabilizer of xN on the torsor xN
factors through its linear action on N (via the affine cocycle); when N is
minimal normal abelian, N is an irreducible F_p[Q]-module and nonidentity
orbits have size dividing/at least p. To force split_D>1 from ball data one
must use either:
(a) ball density in the cosets/preimage (longrun_03 ball occupies 633/648
    Q-cosets), or
(b) section/commutator activity of finite-state automata, giving explicit
    elements of B whose ratios lie in distinct stabilizer orbits on N.
This is now the principal open lemma for the monolithic branch. The quotient
monotonicity branch handles the other 117/180 verified examples; the
longrun_03/04 monolithic branch must use lifting/splitting directly.

## Information-theoretic lifting cloud (Lemma 8)
Let pi:G->Q=G/N be a quotient and B a finite subset of G with B_Q=pi(B).
Partition B by Q-conjugacy classes D met by B_Q; for each D let
  w_D = |B_D|/|B|,   B_D=B cap pi^{-1}(D),
  p_{C|D} = |B cap C| / |B_D|   for G-conjugacy classes C in the lift of D.
Define collision probabilities
  P2^G(B)=sum_C (|B cap C|/|B|)^2,
  P2^{push,pi}(B)=sum_D w_D^2,   w_D=|B cap pi^{-1}(D)|/|B|,
  P2_D=sum_C p_{C|D}^2.
(NOTATION AUDIT: the RHS is the push-forward collision using preimage
weights w_D, not the uniform collision of the image set B_Q; see audit
note below.)
Lemma 8 (collision lifting inequality). P2^G(B) = sum_D w_D^2 P2_D <= P2^{push,pi}(B),
with equality iff each lifted fiber is carried by a single G-class.
Proof. Expand P2^G: each C lies over a unique D, and
sum_C (|B cap C|/|B|)^2 = sum_D (|B_D|/|B|)^2 sum_C (|B cap C|/|B_D|)^2.
Since p_{C|D} are nonnegative summing to 1, P2_D=sum p_{C|D}^2 <= (sum p_{C|D})^2=1.
Summing gives P2^G <= sum_D w_D^2=P2^Q. QED.

Shannon lifting decomposition (chain rule):
  H(Y) = H(X) + H(Y|X),
where X=Q-conjugacy class distribution w_D, Y=G-conjugacy class
distribution, H(Y|X)=sum_D w_D H(p_{.|D}) is the conditional splitting
entropy. In particular log E_cl^G(B) >= H(Y) = H(X)+H(Y|X)
(Shannon entropy <= log number of support points). Collision lifting is the
Renyi-2 analogue; both quantify how much information about conjugacy classes
is lost by passing to a quotient.

### Longrun_03 lifting cloud (exact values)
E_G=36, E_Q=14; H_G=2.9583, H_Q=2.3632, H(Y|X)=0.5951; log E_G=3.5835,
log E_Q=2.6391; P2^G=0.07597, P2^Q=0.10748; 1/P2^G=13.16 vs 1/P2^Q=9.31.
The 14 Q-classes have (ball mass, #G-classes in lift, |D| cosets, weight):
(1332,1,72,.1513), (1220,1,72,.1386), (1282,2,72,.1456), (1184,2,108,.1345),
(868,3,54,.0986), (484,2,54,.0550), (480,2,54,.0545), (160,1,8,.0182),
(578,4,54,.0657), (438,4,54,.0498), (216,2,12,.0245), (441,6,27,.0501),
(100,3,6,.0114), (20,3,1,.0023).
The lifting inertia is precisely the gap between quotient entropy H_Q and
class entropy H_G; the monolithic splitting lemma should bound the
conditional support/collision of these fiber clouds using the linear action
of G on the minimal normal subgroup M.

## Lemma 9 (coset orbit correspondence / fiber support bound)
Let N triangleleft G be abelian (e.g. an abelian minimal normal subgroup M)
and fix x in G. For h in G with h x h^{-1} in xN, write h x h^{-1}=x n_h
with n_h in N. Then conjugation by h on the coset xN is the affine map
  x n  |-> x (n_h + rho(h) n),   rho(h) in Aut(N).
The G-conjugacy classes contained in the coset xN are in bijection with
orbits of the affine action of H_x={h: h x h^{-1} in xN} on N:
  x n and x n' are G-conjugate  <=>  n,n' in the same H_x-orbit.
Consequently, for any subset S subset xN,
  #{G-classes meeting S in xN} >= |S| / rho_x,
where rho_x is the maximum H_x-orbit size on N. CAUTION: summing this over
all cosets double counts G-classes spread over conjugate cosets; the raw
sum_cosets formula in the original note is INVALID (audited below). The
valid global form partitions by Q-conjugacy classes D met by B_Q: with
B_D=B cap pi^{-1}(D), c_D=#cosets of N in D, and
rho_D=max_{z in D} rho_z, every G-class over D meets at most c_D cosets
and at most rho_D elements in each coset, so
  E_cl^G(B) >= sum_{D met by B_Q} |B_D| / (c_D rho_D).
See the audit note below for the numerical counterexample to the raw
coset-sum form and for the corrected per-coset incidence refinement
(Lemma 10).

Longrun_03 check: N=M=C2^6 has G-conjugation orbit sizes 1,9,27,27
(max 27); the 14 quotient classes lift to 1-6 G-classes, total 36 met by
ball (37 total). The exact fiber cloud in the previous section gives the
distribution (ball mass, k_D, |D|): the largest-mass quotient classes
(1332,1,72) and (1220,1,72) are single-orbit lifts, while classes with
mass 441 and |D|=27 split into 6 G-classes; the maximum orbit/affine size
bound alone is not yet enough without controlling how ball elements spread
through the affine orbits. This is the remaining estimate for the
monolithic branch.

## AUDIT of Lemma 8 / Lemma 9 / lifting-cloud claims (2026-12-16)
1. Lemma 8: algebra is correct with RHS interpreted as the PUSHED-FORWARD
   quotient-class collision
     P2^{push,pi}(B) = sum_D w_D^2,  w_D=|B_D|/|B|, B_D=B cap pi^{-1}(D).
   It is NOT in general equal to the uniform collision probability of the
   image set B_Q=pi(B):
     P2^{uniform}(B_Q)=sum_D (|B_Q cap D|/|B_Q|)^2.
   In longrun_03: P2^G=0.075973, P2^{push}=0.107483, P2^{uniform}=0.101802
   (cosets met 633; class coset counts max list [104,72,72,72,54,54,52,
   52,47,27,12,8,6,1]). The inequality P2^G<=P2^{push} is valid; do not
   claim P2^G<=P2^{uniform} without proof (not established here).
   Chain rule H(Y)=H(X)+H(Y|X) and log E_cl^G >= H(Y) are correct.
2. Lemma 9: the orbit correspondence is correct in corrected form:
   H_x={h: h x h^{-1} in xN} acts affinely on xN, and its orbits on xN
   are the nonempty intersections C cap xN of G-conjugacy classes C with
   xN (NOT necessarily whole G-classes contained in xN; a G-class can
   spread over several conjugate N-cosets). Proof: g maps a point of xN
   into xN iff g x g^{-1} in xN, i.e. g in H_x.
   For S subset xN, the number of G-classes meeting S in xN is
   >= |S|/rho_x (rho_x=max H_x-orbit size in xN), but summing this over
   all cosets DOUBLE COUNTS classes spread across conjugate cosets. The
   sum COSET formula in the original note is therefore INVALID:
   raw sum_cosets |B cap xN|/|N| = |B|/|N| = 8803/64 = 137.55 > E_G=36
   for longrun_03, an explicit contradiction.
   Correct global consequence: for each Q-class D, with c_D=#cosets in D
   and rho_D=max_{xN subset D} rho_x, any G-class over D meets at most
   c_D cosets with at most rho_D elements in each coset intersection, so
      E_cl^G(B) >= sum_{D met} |B_D| / (c_D rho_D).
   This is valid (classes are partitioned by D, no double count).
3. Longrun_03 orbit claim: computed G-orbits on M=C2^6 by conjugation
   (linear action) are indeed sizes 1,9,27,27 (max27). This does NOT prove
   max27 for the affine H_x-orbits on other cosets xM; those affine orbit
   sizes were not computed and must not be replaced by the linear value
   without proof. The numerical values E_G=36,E_Q=14,H_G=2.9583,
   H_Q=2.3632,H(Y|X)=0.5951,logE_G=3.5835,logE_Q=2.6391,P2^G=0.075973,
   P2^{push}=0.107483 are verified.
4. Conclusion: Lemma 8 stands after notation fix; Lemma 9's coset
   bijection stands but its summed coset lower bound must be replaced by
   the Q-class sum above; the affine-orbit bound for longrun03 remains
   open.

## Audit of information-theoretic / group-theoretic inequalities (2026-12-16)
Threshold: E_cl(B_8)>=17  <=>  log E_cl >= log 17 = 2.833213...
List of inequalities in the proof chain and status:

(1) Quotient monotonicity E_cl^G(B) >= E_cl^{G/N}(pi B): TRUE, but fails to
    certify for monolithic groups with insufficient quotient classes
    (longrun_03: E_Q=14 <17, E_G=36). Cannot be the universal route.
(2) Collision / Renyi-2 bound E_cl >= 1/P2^G = exp(H_2): TRUE, but LOOSE.
    Need P2 <= 1/17 = 0.0588. Across the 26 atlas stage-1 unsaturated exact
    examples, log(1/P2^G)/8 exceeds 0.35 for only 23/26; min 0.2929
    (longrun_03 P2=0.075973 -> 1/P2=13.16<17), while actual E_cl(B)=36.
    This is the first inequality that FAILS to certify the bound.
(3) Pigeonhole bound E_cl >= |B|/max_C |B cap C|: TRUE, but only 14/26
    atlas stage-1 unsaturated examples exceed 0.35; min h 0.167. Even looser.
(4) Shannon support entropy bound log E_cl >= H(Y), where Y is the class
    distribution of a uniform random ball element: TRUE (H<=log support).
    New audit: H(Y)>=log17=2.8332 for ALL 26/26 atlas stage-1 unsaturated
    examples, minimum H(Y)=2.901441 (h=H/8=0.3627>0.35). For longrun_03
    H(Y)=2.9583>2.8332 while H_2=log(1/P2)=2.5779<2.8332. Thus Shannon
    entropy is strictly stronger than collision/Renyi-2 for this data and
    repairs the three collision failures.  The proof should target the
    Shannon chain rule H(Y)=H(X)+H(Y|X) rather than only P2.
(5) Shannon lifting chain H(Y)=H(X)+H(Y|X): TRUE. However H(X)<=log E_Q is
    an upper bound, not a lower bound; E_Q>=17 or even logE_Q large does not
    imply H(X)>=log17 (mass can concentrate in one quotient class). Need
    control H(X) and conditional entropy H(Y|X); longrun_03 values H(X)=2.3632,
    H(Y|X)=0.5951, sum 2.9583.
(6) Coset-orbit bound summed over cosets: FALSE (double counts classes over
    conjugate cosets; fixed to Q-class sum with c_D factor in audit above).
(7) Powerful p-group bound k(G)>=(1-1/p)|G|^{1/d}: TRUE only for powerful
    p-groups; fails in general non-powerful case (atlas a2t_fcc0fc2e96 is
    11% below the bound; k=83 vs93.5), and applies to total k(G), not ball
    classes. General finite p-group lower bounds are only logarithmic
    (Jaikin-Zapirain), so no universal fixed-d polynomial theorem follows.
(8) Saturation-center bound E_cl >= s|Z(G)|: TRUE but weak (plateau s=.331,
    |Z|=3 gives1.0). Abelian generator-order Lemma7 only bounds quotient
    orders in absence of witnesses, not E_cl directly.
(9) Affine orbit bound for monolithic branch: H_x-orbits on xN can have
    size up to |N| (unknown affine orbit sizes; linear G-orbits on M for
    longrun_03 are 1,9,27,27 but that does not bound affine orbits on other
    cosets). If conditional splitting entropy H(Y|X) is too small, the
    Shannon bound could fail; this is the remaining unpinned inequality.

Summary: the inequality most likely to break the bound is the collision /
Renyi-2 inequality (and, worse, pigeonhole); Shannon entropy H(Y)>=log17
currently holds on all 26 stage-1 unsaturated atlas examples and is the
preferred target. The weakest link in moving to general automata is the
conditional lifting/splitting inequality H(Y|X) (or its affinely-orbit
lower bound) for monolithic groups, plus the lack of universal powerfulness
in finite p-group quotients.

## Engineering attempt: low-class mutants around longrun_03 (2026-12-16)
Script `scripts/engineer_lowclass_counterexample.py`: mutated the 4-state A=3
longrun_03 table (random mutations + structured variants) and screened 684
unique tables via C-core levels 1..3; 183 non-finite candidates with
completed level 3.
Result:
- 8 tables have total level-3 class count K3<=16, but all have tiny
  level-3 orders (<=96) and fail stage-1/saturation (no unsaturated
  stage-1 hit with K3<=25).
- 53 stage-1 unsaturated mutants exist, all with the same profile K3=37
  (longrun_03 family) and ball sizes 3050..14499; none approaches the
  E_cl<=16 barrier (K3 itself is already 37; the original member has
  E_cl(B)=36).
No engineered barrier-breaking mutant found in this local search; the
low-class outcomes are the small saturated strata already covered by the
exhaustive small-core census. Output:
`output/engineer_lowclass_counterexample.json`.

## Random-walk / random-process and graph-inequality routes (2026-12-16)
Goal: certify E_cl(B_8)>=17 via a lower bound on conjugacy-class support.
Let mu be the symmetric step measure on a finite quotient G induced by the
generator states, X_R~mu^{*R}, Y_R=class(X_R), C_R=cycle-type(X_R).

Random-walk candidates:
1. Support-entropy route: H(Y_R) <= log |supp(Y_R)| = log E_cl(B_R).
   Chain rule H(Y_R)=H(X_R)-H(X_R|Y_R). Need a lower bound on the entropy of
   the random-walk endpoint and an upper bound on the conditional entropy
   inside a class/cycle type. This is the random-walk analogue of the
   uniform-ball Shannon audit (which already passes 26/26 atlas examples).
2. Entropy growth on automaton groups: Nekrashevych's wreath-recursion
   entropy inequalities (h(G,mu) <= h_i <= |X| h(G,mu), Kaimanovich
   Munzhausen method), Bartholdi-Virag amenability/entropy criterion, and
   Liouville/entropy bounds for bounded-activity automata. These bound
   endpoint entropy through sections and levels; not yet a bound on class
   entropy, but they are the natural tool for replacing finite enumeration.
3. Spectral gap / mixing on quotients: existing q-distortion layer already
   stores generating-set Laplacian data (q, gap, mixing bridge). If the walk
   on a quotient Q=G/N mixes within R steps, then its support meets all
   Q-classes and quotient monotonicity certifies E_cl^G>=K(Q). More
   usefully for monolithic cases (K(Q)<17), rapid mixing on Q turns the
   problem into the conditional lift entropy over N; need mixing/entropy of
   the affine action on cosets xN (stabilizer/section walk).
4. Return-probability / collision: for symmetric mu,
   sum_x mu_R(x)^2 = mu_{2R}(e) = (1/|G|) sum_rho d_rho Tr(hat mu(rho)^{2R}).
   Coarsening to classes gives P_conj=sum_C p_C^2; Cauchy gives
   P_conj <= C_max * mu_{2R}(e), so E_cl >= 1/(C_max mu_{2R}(e)), which is
   usually weak because C_max is large (max class size). Useful only with
   a class-size/centralizer bound (commuting-graph identity below).
5. Cycle-type random permutation process: cycle type is coarser than
   conjugacy class, so E_type<=E_cl; a lower bound on cycle-type entropy
   certifies E_cl once it reaches 17, but stage-2 type-poor survivors have
   E_type<=16, so this cannot finish those cases. Cycle-index Markov chains
   from wreath recursion can nevertheless supply the H(C_R) layer.

Graph-inequality candidates (conjugacy/commuting graphs):
6. Commuting graph: vertices G, edges xy=yx. Exact identities:
   average degree = k(G)-1, and commuting probability
   cp(G)=k(G)/|G| (since k(G)=sum_x |C_G(x)|/|G|). A ball/induced commuting
   graph version gives degree/centralizer information for B_R, but does not
   itself count G-conjugacy classes met by B_R because conjugacy classes are
   not cliques in the commuting graph.
7. Conjugacy graph (classes as vertices; or conjugation Schreier graph on
   G with edges x--sxs^{-1}): its connected components are exactly the
   conjugacy classes. A conjugacy-diameter bound D for classes met by B_R
   places those classes in B_{R+2D}; graph isoperimetry/expansion between
   the Cayley ball and the conjugation graph could relate component count
   to ball growth. This is a genuine two-graph inequality to test, not yet
   proved.
8. Affine orbit graph for monolithic lifting: for G=M⋊H with M minimal
   normal, the unknown splitting entropy is the orbit count of the affine
   action H_x on cosets xM. Graph/linear-algebra orbit bounds for the affine
   action (Burnside/fixed-space rank, orbit graph expansion) are the
   concrete target for replacing the missing uniform bound on affine orbit
   sizes.
Status: none of these is yet a proved universal bound for automata; the
random-walk entropy chain and the affine orbit graph are the two most
promising additions to the existing Shannon/quotient framework. Literature
checked: Salez entropic concentration and character-ratio/Diaconis-
Shahshahani bounds (arXiv:2503.12735), Nekrashevych self-similar entropy
(math/0612421), Bartholdi-Virag automata amenability (0802.2837),
Liouville bounded-activity (hal-04152100); no paper located treating
conjugacy-class entropy of finite-state automaton groups directly.

## Targeted audits: random-walk endpoint entropy and affine orbits (2026-12-16)
Scripts: `scripts/random_walk_class_audit.py`,
`scripts/affine_orbit_audit_longrun03.py`.
Outputs: `output/random_walk_class_audit_all26.json`,
`output/affine_orbit_audit_longrun03.json`.

### Random-walk endpoint audit on the 26 stage-1 unsaturated atlas examples
Set-up: lazy symmetric step measure uniform on {id} union generators union
inverses; level-3 group; X_R endpoint, Y_R=conjugacy class of X_R. For all
26 examples, the lazy R=8 support equals B_8 exactly (so the support
comparison is valid). Non-lazy symmetric step support is smaller than B_8
in 20/26 examples, so the lazy step is needed to represent the ball.
Results at R=8:
- H(Y_R) >= log17=2.833213 holds in only 20/26 examples (fails in
  a2t4_0c3461efc1, a2t4_0bb283416f, counterex_03_27537034,
  longrun_04_14d9a2ab, osin_05_7ecf8567, counterex_11_f8945264);
  minimum H(Y_R)=2.278161 (osin_05_7ecf8567, hY/R=0.28477).
- By comparison, uniform-ball Shannon entropy H_class passed 26/26.
  H(Y_R) is strictly smaller than the uniform-ball H_class in every
  example (differences -0.0357 to -1.1010). Thus the natural random-walk
  endpoint distribution is systematically more concentrated than the
  uniform distribution on the ball, and its entropy cannot replace the
  uniform-ball Shannon audit without an additional lower bound on entropy
  production.
- Conjugacy collision bound log(1/P2_conj) >= log17 holds in only 15/26
  (minimum 1.95285, osin_05_7ecf8567); endpoint element collision P2_elem
  is 0.00450..0.02709, and P2_conj is 0.02338..0.14187.
- Chain rule: H_X is 4.056..6.497 (always >= log17), but conditional
  entropy H(X|Y)=H_X-H_Y is 1.489..3.593, so H_X alone is far too large a
  target and no simple subtraction yields the class bound.
- Sampled commuting-probability inside B_8 (4000 uniform pairs from
  support) ranges 0.00175..0.0395; it is not directly controlled by the
  global identity cp(G)=K(G)/|G| because B_8 is far from conjugation-
  invariant. No ball-level commuting-graph inequality was established.
Conclusion/assumption audit: the uniform-ball Shannon statistic is
strictly stronger than the naive random-walk endpoint entropy on the
current atlas; a random-walk proof would need a mixing/anti-concentration
or entropic-concentration estimate (or a different step/stopping measure),
not merely support growth.

### Affine orbit audit for longrun_03 (Lemma 9 status)
GAP derived series confirmed orders 41472,20736,6912,1728,64,1; M is the
last nontrivial derived subgroup of order 64=C2^6, Q=G/M order 648,
Q has 14 classes, G has 37 classes. For each coset xM, the intersections
of G-conjugacy classes with xM are exactly the affine L-orbits on xM
(L=pi^{-1}(C_Q(pi x))). The max-intersection-size distribution over all
648 cosets is:
  size 24: 135 cosets
  size 27:   1 coset
  size 32: 270 cosets
  size 36:   6 cosets
  size 48:  84 cosets
  size 64: 152 cosets  (the whole coset is a single G-class intersection).
Thus affine orbit sizes attain the full |M|=64 on 152 cosets, confirming
that the linear G-orbit max 27 on M does NOT bound affine orbit sizes.
Applying the corrected Lemma 9 global Q-class sum
E_cl^G(B) >= sum_D |B_D|/(c_D rho_D)
with exact c_D and exact rho_D gives only 5.68326 for longrun_03, far below
the actual E_cl(B_8)=36 and below the target 17. The inequality is valid
but too lossy in the monolithic case: worst-case per-class overlap
c_D rho_D discards the actual distribution of classes over cosets.
Status: Lemma 9 remains valid as a conditional support inequality but is
not a viable certification route for longrun_03; a distributional/entropy
version of splitting (not a per-class maximum) is required.

### Lemma 10 (coset-incidence refinement of Lemma 9)
Let N normal in G, Q=G/N, and for a Q-class D let c_D be its size (number
of cosets xN in D). For a coset z=xN, let r_z(B) be the number of
G-conjugacy classes meeting B cap z. Each G-class over D can meet at most
c_D cosets of N (indeed its coset orbit lies inside the Q-class D).
Therefore the number of incidences (G-class, coset it meets in B) is at
most c_D times the number E_D of G-classes over D met by B, while it equals
sum_{z in D} r_z(B) if counted per coset, giving
    E_D >= (1/c_D) sum_{z in D} r_z(B),
and hence the global valid bound
    E_cl^G(B) >= sum_D (1/c_D) sum_{z in D} r_z(B).
Since r_z(B) >= |B cap z| / rho_z, where rho_z is the maximum size of a
G-class intersection with z (affine orbit max), one also has
    E_cl^G(B) >= sum_D (1/c_D) sum_{z in D} |B cap z| / rho_z.
For longrun_03 the per-coset rho bound still gives 5.68326 (rho_z is
constant on a Q-class, so it equals the Lemma 9 value), whereas the exact
coset-incidence count sum_D (1/c_D) sum_z r_z(B) is 29.64815 > 17 and
certifies the target for this one group. This does not give a universal
proof because r_z(B) was measured from the computed classes; the remaining
task is to lower bound r_z(B) without class enumeration (e.g. via affine
orbit graph expansion or a cycle-type/quotient refinement).

### Graph-inequality literature check
Cameron, "Aspects of the commuting graph" (arXiv:2305.07301) confirms the
exact identity average degree of the commuting graph = k(G)-1 and commuting
pairs = |G| k(G); known lower bounds for k(G) are only logarithmic in |G|
(Erdos-Turan, Pyber, Keller, Baumeister-Maroti-Tong-Viet) and are global
constraints on G, not ball-conjugacy-class lower bounds. A survey on
conjugacy class graphs (arXiv:2403.09423) treats class-graph parameters;
no inequality giving E_cl(B_R) from graph expansion of the induced ball
was located. The commuting graph identity is therefore useful only when
combined with a separate centralizer/class-size bound inside B_R.

## Geometric-group-theory audit: ball isoperimetry and conjugation saturation (2026-12-16)
Script `scripts/geometric_ball_audit_longrun03.py`; output
`output/geometric_ball_audit_longrun03.json`.
For longrun_03 level-3 Cayley graph with symmetric generator set:
- Edge-boundary fraction of B_R decreases from 0.556 (R=1) to 0.234 (R=8)
  (directed edge boundary / (|S||B_R|)); vertex-boundary fraction at R=8 is
  0.652. Thus B_8 still has a large Cayley boundary (saturation 0.212).
- Conjugation saturation Sat_1(B_R)=union_{s in S} s B_R s^{-1}: at R=8
  |Sat_1(B_8)|=16180 = 1.838 |B_8|. The basic containment
  Sat_1(B_R) subset B_{R+2} was verified for all R<=8 (indeed B_10 has
  21360 elements).
- Fraction of conjugation-generator edges staying inside B_R rises from
  0.556 (R=1) to 0.805 (R=8).
- Classes met: R=1..10 gives 4,8,12,18,24,32,33,36,36,37. B_8 meets 36 of
  the 37 total classes; B_10 meets all 37.
No direct inequality follows yet: the conjugation saturation is moderate
relative to B_{R+2}, so the two-graph containment alone is too loose. It
does provide clean geometric audit data and confirms the section/orbit
picture for monolithic lifting.

### Geometric group theory literature check
- E. Fink, "Conjugacy Growth and Conjugacy Width of Certain Branch Groups"
  (2014): for a finitely generated regular branch group acting on a
  d-regular rooted tree, the conjugacy growth f(n) (# conjugacy classes in
  the word ball of radius n) satisfies
  (1/p(n)) 2^{n^sigma} \precsim f(n) with p degree <=2(d-1), 0<sigma<1
  (sharper for Grigorchuk group). This is the closest GGT result: it gives
  a branching/section-based lower bound on ball conjugacy growth, but for
  infinite branch groups and subexponential scale, not for the finite-level
  E_cl(B_8)>=17 threshold. Its section-decomposition method is the relevant
  template for a recursive finite-level bound.
- Self-similar/Sushchansky p-group growth inequalities relate word growth
  of G to sections P by gamma_G(n) \precsim (gamma_P(n))^{|X|^k}; they
  control word growth, not conjugacy-class splitting.
- Varopoulos / Coulhon-Saloff-Coste isoperimetric profile inequality
  |partial A| >= |A|/(2 r(2|A|)) relates ball growth to isoperimetry, but
  gives boundary lower bounds from growth rather than class-support bounds.
- Conjugacy class growth in virtually abelian groups (arXiv:2309.06144)
  uses quasi-isometry ball transport inequalities, but that regime is
  essentially abelian and already eliminated by Theorem B.
Status: geometric group theory supplies useful recursive/isoperimetric
templates, but no published theorem directly implies E_cl(B_8)>=17 for
finite-level automaton quotients. The next proof target remains an a priori
lower bound on r_z(B) or affine-orbit entropy, possibly by importing the
section-recursion method of Fink/Brieussel into finite level quotients.

## Section-recursion audit: 26 atlas + 44 census cores (2026-12-16)
Script `scripts/section_recursion_audit.py`; output
`output/section_recursion_audit.json`.
All 70 stage-1 unsaturated exact examples (26 atlas + 44 census (A=3,S=2))
analyzed; all status OK.

Definitions: P = section subgroup at level 2 generated by first-level
sections of level-3 generators/inverses; the level-3 stabilizer of
first-level vertices has section image Im(psi_stab) <= P^A; independence
ratio = |P|^A / |Im(psi_stab)|. Section distortion is the maximum word
distance in G_2 of sections of elements of B_8.

Findings:
- Section subgroup P order: atlas 18..648 (median 81); census 54,81,162.
  P=G_2 (index1) in 22/26 atlas and 44/44 census. The four atlas exceptions
  are counterex_03 (P=18,index36), longrun_03 (P=24,index27), longrun_04
  (P=24,index27), counterex_11 (P=18,index36).
- Level-3 independence ratio |P|^A/|Im|: atlas 2..644,972,544 (median 648);
  census 24..648 (median81). No example has full direct product
  Im=P^A. Nontrivial single-support section tuples occur in 21/26 atlas
  (5 atlas have only identity, all census have 7 or25); the monolithic four
  have ratio2 and 34 single-support tuples (longrun_03).
- Section distortion max: atlas 5..8 (median6); census 4..7 (median5).
  Mean section distance in B_8: atlas 1.70..5.42; census 2.49..4.11.
  No missing sections.
- Level-2 ball class counts c(R0), R0=1..8, and ideal Fink-style multiset
  numbers C(c+A-1,A) were computed. At cost A*R0<=8, best multiset numbers
  range 35..1001 (atlas) and 120..220 (census), all >=17.
  HOWEVER, the ideal multiset number is larger than the actual
  E_cl(B_8) in all 70 examples (actual/ideal ranges 0.111..0.943 atlas,
  0.300..0.975 census). Thus the naive Fink multiset count is an upper
  heuristic, not a valid lower bound in these finite groups: the groups
  are not full regular branch groups and conjugacy merges tuple classes.
- Empirical section-class multisets of B_8 (distinct sorted tuples of G_2
  class ids of sections): with trivial root permutation, >=17 distinct
  tuples in 18/26 atlas and 40/44 census; including root permutation,
  >=17 in all 70 (minimum 32 atlas, 55 census).
Assumption audit: Fink's theorem cannot be invoked without a genuine
branching subgroup K with K^A<=Im(psi_stab). The index data make this
concrete: longrun_03 has [P:...] image index2 in P^3, suggesting a possible
index-2 (or small-index) K; the census examples have much larger image
indices (24..648). Next step is to search for the maximal K<=P with
K^A<=Im, and compute class counts of K rather than P.

## Cohomological algebra route (user suggestion, 2026-12-16)
For the monolithic extension 1->M->G->Q->1 with M elementary abelian
minimal normal and conjugation action phi:Q->Aut(M):
- Extension class epsilon in H^2(Q,M) governs whether the extension splits.
- For a coset xM over q in Q, the map c_q(g)=[g,x] (suitably normalized)
  is a 1-cocycle on L=pi^{-1}(C_Q(q)) with values in M; changing the base
  coset shifts c_q by a 1-coboundary. Affine orbits on xM and whether the
  affine action has fixed points are controlled by [c_q] in H^1(L,M).
  Fixed points/existence of complement correspond to vanishing cohomology;
  nonvanishing classes produce the large/full affine orbits observed
  (e.g. 64-element orbits on 152 cosets of longrun_03).
- Cohomological tools to import: inflation-restriction/five-term exact
  sequence, Lyndon-Hochschild-Serre/spectral sequence, Schur-Zassenhaus
  for coprime parts, Tate cohomology norm/transfer, and linear-algebra
  computation of H^1(L,M) over F_2 when M is elementary abelian.
Potential uses to kill cases:
- Show c_q is a coboundary for enough cosets/classes, reducing affine
  splitting to linear orbit counting where existing bounds apply.
- Show the extension class forces a small-index coupling (as suggested by
  index2 in longrun_03); combined with branching subgroup K this determines
  which section tuples are conjugate and tightens the Fink count.
- Restrict to Sylow subgroups: if H^1(L,M)=0 on the relevant Sylow part,
  the affine cocycle is forced to vanish/split there.
Cohomology classifies/eliminates algebraic cases but does not by itself
give a class-number inequality; its concrete next audit is to compute
extension-splitting and [c_q] in H^1(L,M) for longrun_03 over F_2 and
compare with the measured affine orbit sizes.

## Small-state concentration hypothesis (2026-12-16)
Data from `output/exact_class_rerank_results.json` (2453 canonical cores):
- proxy_stage1 cores occur only at reduced_states 2,3,4 (counts 86,372,24);
  none at reduced_states >=5.
- proxy_stage2 cores occur only at reduced_states 2,3 (7,10).
- stage1 & stage2 cores only at reduced_states 2,3 (3,2).
- exact class_poor verdicts occur only at reduced_states 2,3 (7,20).
- all 120 ranked unsaturated exact-l3 cores have reduced_states in {2,3,4}.
The 26 atlas stage1-unsaturated tables have raw S in {2,3,4}; the 44
saturated census survivors are all (A=3,S=2).
This strongly supports a small-reduced-state concentration phenomenon for
filter survivors, but it is not yet a theorem. Two caveats:
(1) raw state count is non-monotone: duplicate/unreachable states can pad S
without changing level-3 invariants;
(2) depth-D twins (states agreeing through level D, differing deeper) can
inflate truncated minimal states while preserving all level-D filter
values. Any small-state theorem must be stated for the D-truncated minimal
core (or under a non-redundancy assumption), and the depth-D truncation
lemma / twin counterexample should be made explicit. Target dichotomy:
for a reduced truncated core of size >=5, either E_cl(B_8)>=17 or the stage
1/2 filters fail; small truncated cores (<=4) can be handled by exhaustive
census plus cohomology/branching-subgroup arguments.

### Ramsey/state-threshold formulation
For fixed alphabet A and truncation depth D, state actions on the depth-D
tree lie in the finite set Aut(A^D), so a minimal D-truncated core has
s_D <= |Aut(A^D)|; an absolute ceiling exists, but it is astronomically
large for A>=3,D=3. A Ramsey/pigeonhole argument could sharpen this:
color pairs/tuples of states by their depth-k transition/output patterns
and section relations; a large monochromatic/homogeneous subset would
either (i) produce D-equivalent states (contradicting minimality) or
(ii) yield a rich synchronized subsection forcing enough classes/tuples.
Hales-Jewett/Ramsey bounds are expected to be non-sharp, so the practical
aim is an effective modest threshold (data suggest s_D<=4 for stage1 and
<=3 for stage2/class-poor on current pools), proved via structural
classification of the homogeneous patterns rather than raw Ramsey numbers.
No threshold can hold for untruncated minimal Mealy states because depth-D
twins can be adjoined without changing depth-D filter values.

## Split-extension / affine orbit formula audit (2026-12-16)
GAP check (`ComplementClassesRepresentatives`) shows:
- longrun_03: G order 41472, last derived M order 64, Q=G/M order 648;
  G splits over M, one complement class, complement H of order 648.
- longrun_04: same (M=64,H=648), one complement class.
- counterex_03 and counterex_11: G order 17496, last derived subgroup order
  729 = 3^6, quotient order 24; both split, one complement class.
So in all four monolithic atlas exceptions the extension class in H^2(Q,M)
vanishes and there is a unique complement class.

For a split extension G=M semidirect H (M abelian, Q=H), choose a Q-class
representative h in H. The elements in the coset hM are parametrized by
m in M as h m. Conjugation by m' in M sends (additive notation in abelian M)
  m' (h m) (m')^{-1} = h ( m + (phi(h^{-1})-1)m' ),
so the translation subgroup of the affine action on hM is
  T_h = im(phi(h^{-1})-1) <= M.
(AUDIT CORRECTION: the earlier text wrote +1; that is equivalent only in
characteristic 2, where -1=+1. The general correct sign is -1; image of
1-phi is the same subgroup, but image of 1+phi is not in odd
characteristic.)
The centralizer C_H(h) acts linearly on the quotient M/T_h (because it
commutes with phi(h) and hence preserves T_h). Therefore:
Lemma 11 (split-extension affine orbit formula):
  #G-classes over Q-class[h] = #(C_H(h)-orbits on M/T_h),
  and affine orbit sizes are |T_h| times the C_H(h)-orbit sizes on M/T_h.
Consequently K(G)=sum_{Q classes [h]} r_h.
Verified exactly for longrun_03 by script
`scripts/split_affine_orbit_audit_longrun03.py`, output
`output/split_affine_orbit_audit_longrun03.json`:
- 14 Q classes; sum r_h = 37 = K(G) (matches worklog splitting
  distribution {1:3,2:5,3:2,4:3,6:1} exactly).
- ranks of T_h: 0,2,3,4,5,6; quotient dims 6..0; centralizer orders
  6..648; affine orbit sizes [1,9,27,27] for identity class and [64] for
  three classes with rankT=6 (8,72,72 cosets in Q).
Cohomological interpretation: because H^2 obstruction vanishes, remaining
affine cocycles are exhausted by the linear algebra of T_h and C_H(h) on
M/T_h. This gives a concrete algebraic formula for the monolithic lifting,
but not yet a bound on classes met by the ball (the formula counts all
classes over a Q class, while B_8 only probes part of each coset).
Next targets: (i) bound r_h from dim M/T_h and |C_H(h)| (e.g. orbit-count
inequalities for linear actions over F_2); (ii) combine with the ball
support and with the branching subgroup K construction for longrun_03.

### Lemma 12 (linear-action orbit lower bound)
If a finite group C acts linearly on an F_2-vector space V of dimension v:
- v=0 implies r=1 orbit;
- v>=1 implies 0 is fixed and every nonzero orbit has size <= |C|, so
  r >= 1 + ceil((2^v - 1)/|C|).
For a split extension G=M semidirect H, Lemma 11 therefore gives
  K(G) >= sum_{Q classes [h]} ( 1 if M/T_h=0 else
        1 + ceil((2^{dim(M/T_h)} - 1)/|C_H(h)|) ).
For longrun_03 this evaluates to 25 (actual K(G)=37), so the algebraic
formula already certifies K(G)>=17 for the whole group. It does NOT yet
certify E_cl(B_8)>=17, because the ball probes only part of each coset and
not every lift class is guaranteed to meet B_8.

## Branching subgroup K audit (2026-12-16)
Script `scripts/branching_subgroup_audit.py`; output
`output/branching_subgroup_audit.json`.
For all four monolithic atlas examples, P has minimal generators 2 or 3 and
exactly one nontrivial homomorphism chi:P->C2; K=ker(chi) is index 2 in P,
and K^A <= Im(psi_stab) holds exactly:
- longrun_03, longrun_04: |P|=24, K order 12, |Im|=6912=|P|^3/2,
  K^3 subset Im verified (1728 tuples).
- counterex_03, counterex_11: |P|=18, K order 9, |Im|=2916=|P|^3/2,
  K^3 subset Im verified (729 tuples).
Thus the finite-level Fink branch hypothesis Im=P^A fails only by a single
C2 parity constraint, and a genuine branching subgroup K index 2 exists in
all four monolithic cases. Next: compute conjugacy classes of K and the
word-length realization of K-section tuples inside B_8 to run the Fink
multiset argument with K (not P).

### K-class and ball-realization audit (assumption audit)
Script `scripts/branching_K_class_audit.py`; output
`output/branching_K_class_audit.json`.
- longrun_03: |K|=12, 4 K-conjugacy classes (sizes 1,4,4,3); K^3 tuples
  (1728) have level-3 word-length distribution max18; only 496/1728 lie
  in B_8. Distinct K-class multisets realized in B_8: 19/20 possible.
  Distinct P-class multisets in B_8: 9. Actual G_3-conjugacy classes of
  those K-section elements in B_8: only 9 (10 for all K^3).
- longrun_04: same K order12/4 classes; max K^3 word length12; 650/1728 in
  B_8; 18 K-class multisets, 8 P-class multisets, actual G_3 classes 9
  (11 for all K^3).
- counterex_03/11: |K|=9 abelian (9 singleton K-classes); max K^3 word
  length24; only 61/729 in B_8; 20 K-class multisets, 7 P-class multisets,
  actual G_3 classes 7 (39 for all K^3).
Thus the naive K-multiset count overestimates G-conjugacy classes by a
factor ~2 (19 vs 9; 20 vs 7) because P-conjugation (not just K) merges
K-class tuples, and only a fraction of K^3 fits in B_8. The direct
finite-level Fink multiset route does NOT certify E_cl(B_8)>=17 for the
monolithic cases; many classes met by B_8 come from elements with
nontrivial root permutations/cosets. This route should be downgraded; the
cohomological/split-extension orbit formula (Lemma 11-12) and ball-support
interaction remain the stronger algebraic handles.

## Ball-side orbit incidence audit and literature check (2026-12-16)
Script `scripts/ball_affine_orbit_incidence_audit.py`; output
`output/ball_affine_orbit_incidence_audit.json`.
For longrun_03:
- B_8 meets 633 of 648 cosets; max |B_8 cap z| = 28 (< |M|=64);
  no full coset is contained in B_8.
- Lemma 13 (valid incidence bound): for a Q-class D with c_D cosets and
  affine orbit spectrum s_1>=...>=s_r, define k_z = minimal k with
  sum_{i<=k} s_i >= |B cap z|. Since each G-class over D meets at most c_D
  cosets, E_D(B) >= ceil(sum_{z in D} k_z / c_D).
- Computed bound for longrun_03: k_z = 1 for every met coset (because
  |B cap z| <= max orbit size), hence E_D bound = 1 for each of the 14 met
  Q classes; total lower bound = 14 < 17. So this incidence refinement is
  valid but does not certify the target; it confirms ball cosets are too
  small relative to affine orbit sizes.

### Lemma 13' (single-coset orbit-hit correction, 2026-12-16)
Correction/strengthening: every G-class over a Q-class D intersects EVERY
coset z in D (not merely at most c_D cosets: for q'=g q g^{-1}, conjugating
a representative by g places it in coset q'M). Hence in any fixed coset z
in D, distinct affine L-orbits hit by B cap z correspond to distinct
G-classes over D. Therefore the valid sharpened bound is
  E_D(B) >= max_{z in D} o_z(B),
where o_z(B)=# distinct affine L-orbits hit by B in z.
This avoids the /c_D loss. A computable weaker version uses T_h-cosets:
  E_D(B) >= max_z ceil( t_z(B) / max_V_orbit_size ),
where t_z(B)=# distinct T_h-cosets of M hit by B cap z and max_V_orbit_size
is the largest C_H(h)-orbit on M/T_h.
Computed for longrun_03 (`scripts/ball_affine_orbit_incidence_audit.py`,
output `output/ball_affine_orbit_incidence_audit.json`):
- sum-incidence old bound = 14;
- single-coset affine orbit hits (using orbit labels) = 36 = actual
  E_cl(B_8);
- T_h-coset occupancy bound = 22 > 17 (after fixing the coset-coordinate
  conjugator bug described below), which certifies longrun_03 using only
  T_h linear algebra and ball M-coordinates (no class enumeration).
For every non-identity Q class, some ball coset hits all r_h classes; the
identity Q class hits 3 of 4 linear orbits (missing one class, matching
36/37 total). The universal gap remains: bounds on t_z(B) or o_z(B) from
ball/automaton structure are not yet proved a priori.

### Lemma 13' for longrun_04 (2026-12-16)
Ran the same script on longrun_04 (hash 14d9a2ab; A=3, M=64, Q=648,
ball B8 size14499, meets all 648 cosets, max |B cap z|=32, no full cosets):
- old sum-incidence bound: 19 (already >=17);
- single-coset affine orbit hit bound: 38 = actual E_cl(B_8)=38;
- T_h-coset occupancy bound: 30 > 17.
So the corrected single-coset/T-coset bound certifies both longrun_03
(36 exact / 22 T-coset) and longrun_04 (38 exact / 30 T-coset) without
class enumeration at the T-coset level. Note this is still a per-example
linear-algebra computation; an a priori bound on t_z(B) remains open.
Output: `output/ball_affine_orbit_incidence_audit_longrun04.json`.

### Coset-coordinate conjugation bug fix and counterex_03/11 (2026-12-16)
During the p=3 extension we found a bug in the earlier ball M-coordinate
mapping: for a coset z=q'M in a Q-class D with representative hM, the ball
element must be conjugated back by the tracked conjugator g_z (with
g_z h g_z^{-1} M=z) before applying h^{-1}; using the local H element h' of
z with the T_h/orbit partition of h was wrong. Fixed in both the p=2 script
and the new Z/9 script. Corrected p=2 results: longrun_03 single36/T22;
longrun_04 single38/T30. (Previous 26 for longrun_03 T-bound was invalid
and is corrected to22; all conclusions still hold.)
The new script `scripts/ball_affine_orbit_incidence_audit_p3.py` handles
counterex_03/11 where M is abelian C9^3 (order729, exponent9, invariants
[9,9,9]) over Z/9^3. Results for both counterex_03 and counterex_11:
- sum r_h = 67 = actual K(G) (matches class count);
- B8 size1137, meets all 24 cosets, max |B cap z|=63, no full cosets;
- old sum-incidence bound = 7;
- single-coset affine orbit hit bound = 27 = actual E_cl(B_8);
- T_h-coset occupancy bound = 23 > 17.
Thus the corrected single-coset/T-coset bound certifies all four monolithic
examples: longrun_03 (36/22), longrun_04 (38/30), counterex_03 (27/23),
counterex_11 (27/23). Outputs:
`output/ball_affine_orbit_incidence_audit_counterex03.json`,
`output/ball_affine_orbit_incidence_audit_counterex11.json`.

### Literature check: conjugacy classes of affine/semidirect groups
Found directly relevant finite-group results:
- For G=HV with abelian normal V and complement H, Clifford theory gives
  k(HV)=sum_{v_i} k(C_H(v_i)) over orbit representatives, and the simple
  lower bound k(HV) >= k(H) + n(H,V) - 1 where n(H,V) is the number of
  H-orbits on V (arXiv:2310.09459).
- Coprime/faithful orbit bounds k(HV) >= k(H)+(|V|-1)/|H|, and the k(GV)
  problem/theorem k(GV)<=|V| (coprime case), plus recent lower bounds
  k(GV)>=2n,3n,5n for p=2,3,>=5 (Gao-Yang 2024; HHKM groups with few
  conjugacy classes).
For longrun_03, k(H)=14 and n(H,M)=4 (linear orbits 1,9,27,27), so the
simple inequality gives k(G)>=17; the stronger Lemma 12 calculation gives
25 vs actual37. These literature bounds are total-group bounds and do not
directly constrain E_cl(B_8); they reinforce that total class-count lower
bounds are now well in hand, while the ball-restricted gap remains the
central open problem.

## Small reduced-state evidence and truncation/twin assumption audit (2026-12-16)
Higher-state synthetic pool (`output/higher_state_synthetic_results.json`):
3707 unique tables, 3385 with k1>=3, 350 ball-evaluated; 13 stage1-proxy
records (S=5:11, S=6:2), all with reduced_states 3 (6) or 4 (7), none >=5;
0 stage2-proxy. This reinforces the reduced-state concentration hypothesis.

Truncation/twin caveat correction:
The earlier worklog claim that depth-D twins can be adjoined freely while
preserving all depth-D filter values is TOO STRONG. Explicit test on
longrun_03 (A=3, base S=4): built a depth-3-truncated twin chain
t3->t2->t1->q (q=state1 with nonidentity root output), adding three states
with identity root output. At level 3:
- t3 acts as identity (duplicates identity generator);
- t1 and t2 are nonidentity at depth 3 and their level-3 permutations are
  NOT in the base G_3 (order 41472).
Because every automaton state is itself a generator, t1/t2 enlarge G_3 and
can change B_8/class counts. So one cannot inflate reduced states with
depth-D twins without controlling the depth-D actions of all auxiliary
states. Raw table padding by trivial/duplicate states still does not
increase reduced_states. Consequently the small-reduced-state theorem is
more plausible than previously thought, but the truncation/minimality
notion must be defined via Mealy reduction of all nontrivial states and
the auxiliary-state action audit is required in any proof.

### Consolidated small-state audit across all output pools (2026-12-16)
Script `scripts/small_state_threshold_audit.py`; output
`output/small_state_threshold_audit.json`.
Scanned all accumulated output JSON files. Among records with a
reduced-state field:
- stage1: reduced_states counts {2:349, 3:1226, 4:98}, none >=5;
  234 stage1 records lack the field (census/ball audit records, where
  state counts are known separately).
- stage2: reduced_states counts {2:14, 3:40}, none >=5; 37 lack field.
Per-file breakdown confirms stage1 survivors occur only at reduced states
2-4 and stage2 only at 2-3 across atlas, rerank, nearmiss, higher-state,
synthetic, and two-axis pools. This is now strong cross-corpus evidence
for the small reduced-state dichotomy, still not a theorem.
Periodic literature check (query: conjugacy classes in balls finite groups
word metric lower bound number generators) found the general conjugacy
growth literature (Hull-Osin, Fink, abelian-by-cyclic ratios) but no
finite-group ball lower bound in terms of generator/state count.

### Lemma 14 (level-m generator reduction invariance) and audit
For a Mealy automaton with states S and alphabet A, let phi_m(s) be the
permutation induced by state s on A^m leaves, and define
  g_m = |{ phi_m(s) : s in S, phi_m(s) != id }|.
Then deleting duplicate or identity level-m generator permutations does
not change the generated group G_m, the ball B_R (as a support set),
cycle-type counts, or the number of conjugacy classes of G_m met by B_R.
Thus, for fixed (A,m), every level-m filter statistic depends only on the
reduced set {phi_m(s)} of distinct nontrivial state permutations (not on
raw S or on behavior deeper than level m). AUDIT CORRECTION: it does NOT
depend only on the numerical count g_m; the actual distinct permutations
matter. g_m is the cardinality of the reduced generator set.
Script `scripts/level_state_reduction_audit.py`; output
`output/level_state_reduction_audit.json`:
- atlas26 stage1-unsaturated: g1 dist {1:4,2:18,3:4}; g2 dist {2:20,3:6};
  g3 dist {2:20,3:6}; max g3=3; 6 examples have g3<S.
- census44 stage1-unsaturated (A=3,S=2): g3=2 for all 44.
So across all 70 exact stage1 unsaturated examples, the level-3 distinct
nontrivial generator count is at most 3 (and 2 or 3 in every case); zero
have g3>=4 or >=5. Since g_m is rigorous and invariant (unlike raw S), the
small-state threshold should be formulated in terms of g_3 (or the
analogous filter-depth reduced generator count), not infinite Mealy
states. Target dichotomy: g_3>=4 or >=5 forces either stage-filter failure
or E_cl(B_8)>=17; g_3<=3 strata can be handled by exhaustive census and
cohomological arguments. Note g_m ignores states that agree at depth m but
differ deeper, which is sufficient because all level-m filter statistics
are unchanged.

### g3 audit on exact rerank and higher-state pools (2026-12-16)
Further computation:
- Higher-state synthetic stage1-proxy records: 7 of13 recoverable tables
  from `data/synthetic_best_seed_batch_raw.json`: g3=4 in 6, g3=3 in 1;
  so g3<=3 is NOT universal for stage1-proxy records before exact l3.
- All 120 `ranked_unsaturated_exact_l3` cores in
  `output/exact_class_rerank_results.json`: g3 distribution
  {2:78, 3:40, 4:2}. The two g3=4 cores are:
  * core 6d8bf16dd2b9: A=3, order39366, ball4003, E_cl=52, h_exact=0.494,
    class_rich_exact;
  * core d43cff8e0445: A=3, order39366, ball6958, E_cl=57, h_exact=0.505,
    class_rich_exact.
  Thus all exact survivors have g3<=3; g3=4 appears only at two already
  class-rich (E_cl>=17) exact cores, and higher-state stage1 proxies with
  g3=4 were either class-rich after exact l3 or not exact survivors.
Revised empirical threshold: g3<=4 among all stage1 proxy records;
exact unsaturated survivors have g3<=3. Any theorem of the form "g3>=4
forces E_cl>=17 or filter failure" would need to handle g3=4 (tested
exact cores all pass the target with E_cl 52/57), while g3>=5 has no
observed stage1 survivor at all.

## Abelianization quotient audit (2026-12-16)
Script `scripts/abelianization_ball_audit.py`; output
`output/abelianization_ball_audit.json`.
Applied quotient monotonicity to G -> G_ab = G/G': since abelian classes
are singletons, E_cl^G(B_8) >= |image(B_8) in G_ab|. Across the 120 ranked
unsaturated exact-l3 cores:
- only 7/120 are certified >=17 by abelianization;
- 113/120 fail, with abelianization ball image as low as 2 (max 27);
- typical orders 17496/39366 have abelianization order 2 or 4 and image
 2 or 4.
Thus abelianization alone is far too weak for the main survivor family;
the obstruction is genuinely in the derived/nonabelian layers. This is
consistent with the monolithic cases where all proper quotients have
<=14 classes. Quotient-chain methods need nonabelian quotient/normal
subgroup structure (or cohomological split-extension formulas), not just
the abelianization.

## Uniform-ball Shannon entropy audit on exact-rerank cores (2026-12-16)
Script `scripts/shannon_class_entropy_rerank_audit.py`; output
`output/shannon_class_entropy_rerank_audit.json`.
Uniform-ball class entropy H(Y) computed for all 120 ranked unsaturated
exact-l3 cores:
- Overall: H(Y)>=log17 holds 114/120; the 6 failures are all tiny
  order-54 non-stage1 cores with ball17, E_cl6, H=1.528 (all proxy_stage1
  false).
- Restricting to the 90 cores with proxy_stage1=true: H(Y)>=log17 holds
  90/90; minimum H_class=2.96268 > log17=2.83321 (h_H/R=0.37034).
This extends the earlier 26 atlas results: the uniform-ball Shannon
certificate holds on every tested stage1-unsaturated exact core (90/90
rerank + atlas/census), but still has no a priori proof. The gap is
narrower than for random-walk entropy (which failed 6/26) and total class
bounds.

### Ball-total class gap audit (2026-12-16)
Across the 90 stage1 exact-rerank cores: ball class count E_cl(B_8) ranges
24..85 (min24, max85); total K(G) minus E_cl(B_8) ranges min2, median27.5,
max116; 63/90 have gap>=20 and 0/90 have gap<=1. Thus total-class bounds
(K(G)>=17 via Lemma 12 etc.) cannot be transferred to ball classes without
a strong control on missed classes; the ball never comes within 1 class of
the total in this corpus. Atlas26 stage1 exact E_cl ranges 27..256.
This makes the ball-restricted Shannon/entropy gap the central remaining
target rather than total class counting.

## Proof programme status snapshot (2026-12-16)
See `docs/proof_programme_status.md` for the consolidated list of proved
general lemmas (Lemmas 1-14), Theorems A-C, empirical certificates,
downgraded/failed routes, and the open monolithic/ball lifting problem.

## g3>=5 random higher-state probe (2026-12-16)
Script `scripts/g3_high_state_probe.py`; output `output/g3_high_state_probe.json`.
Generated 6000 random tables for (A,S) in {(2,5),(2,6),(3,5),(3,6)} with
mixed root outputs; 1146 had g3>=5 and nontrivial minimized states>=5;
ball proxies evaluated for the top 500 (A=3 at m=4, A=2 at m=3). Result:
0 stage1, 0 stage2; random g3>=5 tables either fail the growth ratio/beta
(filter failure) or saturate/cap the ball quickly. This is further (biased
random) evidence for the g3 small-state threshold: no stage1 survivor with
g3>=5 was found, and no stage2 candidate with g3>=4 was found in this probe.

## Periodic literature check: automaton-group computation (2026-12-16)
Searched Mealy automaton groups / finite quotients / growth inequalities.
Relevant items:
- Klimann-Mairesse-Picantin, "Implementing Computations in Automaton
  (Semi)groups" (arXiv:1310.4856): algorithms for growth, order and
  finiteness of Mealy automaton groups.
- "To Infinity and Beyond" (arXiv:1708.06173): bireversible Mealy automata
  with infinite-order states and exponential growth bounds via connected-
  component ratios.
- Klimann/Picantin HDR material on finiteness criteria, helix graphs,
  bounded-order elements and Nerode minimization.
No source found giving conjugacy-class growth/ball inequalities for finite
quotients of Mealy automata or an automaton state-count bound for class
support. This supports the novelty of the small-g3 / conjugacy-class ball
problem. `docs/proof_programme_status.md` updated with Lemma 13' and the
corrected four monolithic bounds.

## Exhaustive A=4, S=2 census extension (2026-12-16)
Script `scripts/exhaustive_A4S2_census.py`; output
`output/exhaustive_A4S2_census.json`.
Raw enumeration: 147,456 tables -> 3,181 canonical cores; all analyzed
(elapsed 512.7s with 4 nice workers). Counts:
- stage1 pass: 2435; stage2 pass: 21; stage1&2 pass: 0; stage3: 1151.
- exact_l3 status: OK 973, ORDER_BOUND 2208; exact_gate_pass 0;
  full_sieve_pass 0.
- Among the 227 stage1 cores with exact_l3 OK:
  E_cl(B_8) ranges 24..320 (min24); 0 have E_cl<=16;
  min h_exact=0.39726; 208 unsaturated stage1 exact cores, min E_cl=24.
- The 21 stage2 exact-OK cores are not stage1 (min E_cl=1); they are small
  class-poor cores failing stage1.
This extends Theorem C's exhaustive universe with (A,S)=(4,2) and finds no
barrier-breaking survivor; all stage1 exact cores satisfy E_cl(B_8)>=17
(min24). The 2208 ORDER_BOUND exact-3 cores remain bounded, not
classified, consistent with previous census reporting.

## Additive-combinatorics / sumset strategy for t_z(B) (2026-12-16)
The remaining gap in Lemma 13' is an a priori lower bound on the number
t_z(B) of T_h-cosets hit by B_R in a coset z=qM of a split extension
G=M⋊H (M abelian). A natural new route is additive combinatorics in the
finite abelian quotient V=M/T_h:
- Ball decomposition: B_{2R} contains B_R B_R (in fact equals product set
  support). For quotient elements q1 q2=q, M/T-coordinates of products
  combine by affine addition: n = n1 + phi(...) n2 (mod T_q).
- Thus the T-coset set of B_{2R} in a fiber q contains a union of sumsets
  of the T-coset sets of B_R fibers q1,q2.
- Kneser's theorem/Cauchy-Davenport gives lower bounds on |A+B| in finite
  abelian groups in terms of |A|,|B| and the stabilizer (period) of A+B.
  If the sumset is small, it has a nontrivial period subgroup P/T_q;
  passing to V/P and iterating the ball-product recursion may reduce to a
  smaller abelian quotient where quotient-witness/affine-orbit bounds
  apply. If no large period, the sumset grows and forces many T-cosets
  hit, yielding t_z(B_8) large enough for Lemma 13'.
This is a concrete inequality-rich target replacing heuristic computation
of t_z by a Kneser/periodic-subgroup dichotomy. An audit to test it would
compute B_4 fiber T-coset sets and their pairwise sumsets for the four
monolithic examples and compare the Kneser lower bound with actual t_z(B_8)
(planned; not yet run).

### Kneser feasibility audit (2026-12-16)
Script `scripts/kneser_feasibility_audit.py`; output
`output/kneser_feasibility_audit.json`.
For all four monolithic examples B_4 cap M has exactly 5 elements
(longrun_03/04: |B4|=278, |B4 cap M|=5; counterex_03/11: |B4|=104,
|B4 cap M|=5). Therefore a Kneser sumset using only single-kernel
translations from B4 cap M cannot produce 17 T_h-cosets; the naive
kernel-translation version of the sumset route is too weak. The workable
version must use the full factorization B_8=B_4*B_4 across all quotient
fibers q1*q2=q and combine the resulting affine sumsets in M/T_q; this is
more involved because the quotient Q is nonabelian and coordinate
transitions depend on q1,q2. Recorded as the refined Kneser target.

### B4 fiber size audit for pair sumsets (2026-12-16)
For longrun_03, B_4 has 278 elements over 648 quotient cosets with fiber
size distribution {0:544,1:11,2:52,3:3,4:36,5:2}; every B4 fiber has size
<=5. Thus any single pair of B4 fibers has |A|+|B|<=10, so its Kneser
lower bound cannot reach 17 unless period/full-group effects dominate;
single-pair B4*B4 sumset Kneser is also insufficient.
For counterex_03, B_4 has 104 elements over 24 cosets with fiber
distribution {2:6,3:4,4:2,5:4,6:6,7:1,9:1}, max fiber9; pair |A|+|B| up
to18, borderline.
Conclusion: Kneser must be applied to a larger-radius split
B_R * B_{8-R} with larger fibers, or to the union of factorization sumsets
with an overlap/period control, not to a single B4 pair. This route needs
more structural work before it can give an a priori t_z bound.

### Radius-split fiber audit for Kneser (2026-12-16)
Computed ball fiber maxima over quotient cosets for longrun_03:
R=1..7: |B_R| and max fiber = (6,2),(24,2),(86,4),(278,5),(824,10),
(2130,12),(4681,20). Possible splits B_R * B_{8-R}:
- B4*B4: max pair fiber sum 5+5=10 (<17);
- B3*B5: 4+10=14 (<17);
- B2*B6: 2+12=14 (<17);
- B1*B7: 2+20=22 (>17, first viable split).
For counterex_03, B_1..B_7 max fibers: 1,2,4,9,17,25,41; splits
B1*B7 gives 1+41=42, B2*B6=27, B3*B5=21, B4*B4=18. Thus the B1*B7
(or B2*B6 for counterex) Kneser split is the first viable possibility for
longrun_03; B1 has only 6 elements (fibers size 1-2), so it requires
affine-coordinate transport of B7 fibers and a period analysis. Next
concrete Kneser audit: test B7*B1 coordinate sumsets in M/T_h for
longrun_03, and B1*B7/B2*B6 for counterex_03.

### Kneser B1*B7 single-pair audit (2026-12-16)
Script `scripts/kneser_B1B7_audit_longrun03.py`; output
`output/kneser_B1B7_audit_longrun03.json`.
For longrun_03, evaluated Kneser sumsets in M=F_2^6 for pairs of B1/B7
source cosets whose product is the representative coset of each Q class:
- best period-stabilizer Kneser lower bound |S| >= |A|+|B|-|Period(S)|
  reaches 17 in a few Q classes but after dividing by |T_h| and m_V the
  resulting class lower bound is only 1 per Q class;
- total class lower bound = 14 (<17), so single-pair Kneser on
  representative cosets does NOT certify longrun_03.
Details: qclass0 |A|=1,|B|=17,|S|=17,|Period|=1 gives t_lb17 but
maxV=27 -> class bound1; similarly other classes. This confirms that
a union-over-factorization/period-reduction argument is essential; single
sumsets are too small or lose too much when divided by T_h and m_V.
Recorded as a negative feasibility result for the crude Kneser version.

## Wreath cycle-product conjugacy invariant audit (2026-12-16)
Script `scripts/wreath_invariant_audit.py`; output
`output/wreath_invariant_audit.json`.
For g in G_3 acting on A^3 leaves, root perm sigma on A and sections g_a
in the section subgroup P<=G_2; define invariant
  I(g) = multiset over cycles of sigma of
         (cycle length, P-conjugacy class of cycle-product section).
G_3-conjugate elements have equal I(g), so count of distinct I-values met
by B_8 is a valid lower bound on E_cl(B_8).
Across the 120 ranked unsaturated exact-l3 cores:
- I>=17 in 107/120 overall; among the 90 stage1 cores 83/90 pass;
- 7 stage1 cores fail (invariant counts 11,14,15,16), all with P order
  162 or648 and P_class counts 13-14; 6 nonstage small order54 cores have
  invariant count6.
Thus this single-level wreath cycle-product invariant is a genuine but
incomplete lower bound: the failing stage1 cores have elements conjugate
in the full wreath product G_2 wr S_A but not in the subgroup G_3, so
subgroup-level splitting remains invisible. This downgrades the simple
root-cycle invariant as a universal certificate; refining it requires
subgroup normalizer/orbit invariants within the stabilizer cocycle
(exactly the hard splitting issue already seen in the monolithic cases).

## Relative conjugacy-entropy profile and six-core verification (2026-12-16)
Script `scripts/relative_conjugacy_entropy_profile.py`; output
`output/relative_conjugacy_entropy_profile.json`; write-up
`docs/relative_conjugacy_entropy_profile.md`.
Formalization: for X uniform on B_R, Y=[X]_G, D=class_Q(piX), C=piX:
  H(Y)=H(D)+H(Y|D)  (Y determines D),
  H(Y)=H(C)+H(Y|C)-H(C|Y),
  H(Y|D)=H(C|D)+H(Y|C,D)-H(C|Y,D).
In a split extension G=M semidirect H, H(Y|D) is the conditional entropy of
the C_H(h)-orbit label on M/T_h under the ball measure. Thus the target is
a relative entropy chain-rule inequality across the chief-factor tower.
Computed profiles (all B_8 uniform):
- longrun_03: H(Y)=2.9583, H(D)=2.3632, H(Y|D)=0.5951, H(C)=6.3835,
  H(Y|C)=0.4746, H(C|Y)=3.8999.
- longrun_04: H(Y)=3.0443, H(D)=2.3749, H(Y|D)=0.6694, H(C)=6.4558.
- counterex_03/11, 35172bffeb7b, dcd13be98ecf: identical profile
  H(Y)=2.9627, H(D)=1.4367, H(Y|D)=1.5260, H(C)=3.1541,
  H(Y|C)=1.5155, H(C|Y)=1.7069.
All six have H(Y)>log17; H(D) alone is below log17 in every case, so the
conditional affine-orbit entropy is essential.
Also, p3 Lemma 13' audit on 35172bffeb7b and dcd13be98ecf gives:
M=C9^3, sum r_h=67=actual K(G), E_cl(B8)=27, single-coset bound 27,
T_h-coset bound 23 >17 (same as counterex_03/11). Thus two of the seven
wreath-invariant failing stage1 cores (35172bffeb7b and dcd13be98ecf) are
now explicitly handled by Lemma 13' cohomological/split-extension bounds,
in addition to the four previously certified monolithic examples (six
certified total); the remaining five wreath-failure cores were not yet
audited structurally because the GAP batch timed out.

## Generic Lemma 13' audit of the five remaining wreath-failure cores (2026-12-16)
Script `scripts/lemma13_generic_nonsplit_audit.py`; output
`output/lemma13_generic_nonsplit_audit.json`; write-up
`docs/lemma13_generic_audit.md`.
GAP structure results:
- 904f3ce2e274: G17496, derived [17496,8748,2916,729,1], M=C9^3,
  splits with complement order24.
- 6ac5a1bccf03: G4374, derived [4374,2187,81,1], M=C9^2, NON-SPLIT.
- cb2754f581ed: G4374, derived [4374,2187,243,3,1], M=C3, NON-SPLIT.
- 1d264d4bba99, db3a93a40507: G39366, derived
  [39366,19683,2187,27,1], M=C3^3, NON-SPLIT.
Generalized Lemma 13' to arbitrary abelian M/non-split extensions:
M acts on coset xM by translations T_x=im(m -> x^{-1}m x m^{-1})<=M;
class intersections in coset are unions of T_x-cosets; with
qmax=max affine orbit size in a coset / |T_x| and t_z = # T_x-cosets hit
by B8 in coset z (in D), E_D(B)>=max_z ceil(t_z/qmax); also exact
single-coset class-hit bound max_z o_z(B).
Results (all certified >=17):
- 904f3ce2e274: actual E_cl29, single29, Tcoset25.
- 6ac5a1bccf03: actual31, single31, Tcoset29.
- cb2754f581ed: actual30, single28, Tcoset28.
- 1d264d4bba99: actual28, single28, Tcoset27.
- db3a93a40507: actual28, single28, Tcoset27.
Thus all seven stage1 wreath-invariant failure cores are now certified by
Lemma 13' (two C9^3 split earlier + these five). Caveat unchanged: these
per-example bounds use exact class data for qmax/single hits; a priori
bounds on t_z/qmax remain the central open problem.

## Relative entropy T-coset ladder (Lemma 15, 2026-12-16)
Script `scripts/relative_entropy_tcoset_profile.py`; output
`output/relative_entropy_tcoset_profile.json`.
General fact (valid for any abelian normal M, split or not):
For a coset xM in a Q-class D, every T_x-coset in xM is contained in a
single G-conjugacy class over D (because M acts by the translations T_x
and M is contained in the stabilizer L_x of the coset). For a fixed
representative coset per D, the affine-orbit label O is therefore a
deterministic function of the T_x-coset label V, and the exact chain
identity is
  H(O|D) = H(V|D) - H(V|O,D).
Let qmax_D = max number of T_x-cosets in a G-class intersection over D.
Then H(V|O,D) <= log qmax_D, giving the rigorous bound
  H(Y) = H(D)+H(O|D) >= H(D)+H(V|D)
        - sum_D P(D) log qmax_D.
Computed for five examples:
- longrun_03: H(Y)=2.9583, H(D)=2.3632, H(V|D)=0.8384,
  H(V|DO)=0.2433, avg log qmax=0.5043, lower bound 2.6972 (<log17=2.8332);
- longrun_04: H(Y)=3.0443, H(D)=2.3749, H(V|D)=1.0018,
  H(V|DO)=0.3324, avg log qmax=0.4786, lower bound 2.8982 (>log17);
- counterex_03 and 35172bffeb7b: H(Y)=2.9627, H(D)=1.4367,
  H(V|D)=1.8153, H(V|DO)=0.2893, avg log qmax=0.3997, bound 2.8522;
- 904f3ce2e274: H(Y)=3.0977, H(D)=1.4535, H(V|D)=1.9335,
  H(V|DO)=0.2893, bound 2.9769.
V_to_O bad count is 0 in all five, confirming the deterministic relation.
Thus the crude entropy-ladder bound certifies 4/5 tested monolithic examples
and misses longrun_03 by 0.136; refining the H(V|O,D) entropy bound (or
lower-bounding H(V|D) via ball convolution) is the next concrete step.
Also H(O|D,V)=0 in all examples, confirming O is determined by V.

## Counterexample engineering attempt (2026-12-16)
Blueprint and group-level tests recorded in `docs/counterexample_engineering.md`.
Target: split monolithic G=M⋊Q with T_h=M for h!=1, so each nonidentity
Q-coset is one class and E_cl(B8) = (# nonid Q-elements in B8) + (#Q-orbits
on M hit by identity part of B8), aiming <=16 with stage1 growth.
Tests:
- AGL(1,16)=F16⋊C15: B8=226, beta.678, ratio1.209, sat.94, E_cl16;
  fails last-ratio and unsaturation.
- Extra same-orbit translations do not improve growth ratio.
- (F8)^k⋊C7 with k translation states: k=2 saturated/E16; k=3 ratio1.276,
  sat.926,E80; k=4 ratio1.796,beta1.222,sat.614,E360.
Obstruction: increasing growth requires translations in multiple irreducible
Q-submodules, which populates multiple Q-orbits in the identity coset and
inflates E_cl; keeping one line keeps E_cl16 but group too small and
saturates. Next designs: nonabelian Q with short relation keeping quotient
ball small + one large irreducible translation orbit; non-split cocycle
twisting to concentrate identity-ball M-orbits; limited
non-fixed-point-free cosets; then Mealy/level-3 embedding constraints.

## Counterexample engineering round 2: fixed-free Q8 vs unipotent Jordan (2026-12-16)
Group-level tests (details in docs/counterexample_engineering.md):
- Q8 over F_p^2 (fixed-point-free irreducible): p=3..7 E_cl 9..14 but
  ball saturated/ratio1; p=11..23 E_cl grows 23..58, at p23 ratio1.494
  still saturation .892.
- Unipotent Jordan F_p^d ⋊ C_q: achieves stage1 ball growth, e.g.
  (p,q,d)=(2,16,8): B8=489, beta.774, last ratio1.759, sat.119, but
  E_cl=47; (3,9,6) E_cl=61; (3,27,9) E_cl=91.
Obstruction sharpened: fixed-point-free Q keeps one class per nonid
coset but a single translation vector spans only one irreducible copy
and small Q caps growth; unipotent cyclic modules are spanned by one
translation but fixed spaces split each quotient coset into multiple
classes. Next mechanisms: non-split cocycle twists, nonabelian Q with
short relation + large irreducible module, or selective low-fixed-space
elements in ball.

## Counterexample engineering round 3: non-split Q8 affine lifts (2026-12-16)
Tested two affine lifts a=(J,u), b=(j,v) of Q8 over F3 with random
translations in M=(F3^2)^k (k=2,3), yielding non-split/cocycle-twisted
extensions. Results: B8=588, linear quotient all8, identity-coset Q8-orbits
hit=11, E_cl=18; last ratio1.246 and subgroup order~648 so ball saturated.
Two translation lifts span at most two copies of the irreducible Q8-module
(multiplicity obstruction persists); E=18 appears only in saturated regime.
No counterexample; recorded in docs/counterexample_engineering.md.

## Major counterexample candidate at group level: C11⋉F2^10 (2026-12-16)
Found abstract monolithic split group G=F2^10 ⋊ C11 (order11264), C11
acting by companion matrix J of Phi_11 (irreducible degree10 over F2), with
generators h=(J,0) order11 and one translation m.
Ball data: sizes R1..8 = 4,10,22,44,84,153,270,466; beta=.7680>0.6;
last ratio1.7259>1.5; saturation .0414<.5; ball meets all11 quotient
elements (10 nonid classes, each nonid coset single class by fixed-free
action) plus 6 identity-coset classes (0 + 5 C11-orbits) => E_cl(B8)=16.
Uniform-ball Shannon entropy H(class)=2.4457<log17=2.8332 as well.
Output: output/counterexample_candidate_C11_F1024.json.
This is a genuine abstract group counterexample to the observed pattern
stage1 => E_cl>=17. Automaton realization is the next hurdle: Mealy
self-similarity requires root output group primes to contain all level
quotient primes; quotients of G are C11 (odd) or G, so faithful root
action needed. A=22 faithful action exists (11 pairs, C11 cycles pairs,
M=even-weight flips); trivial sections realize G at all levels with
E_cl16 but finite heuristic true (stage1 fails). Need nontrivial sections
making level2/3 grow while keeping level3 ball class count<=16. Recorded
in docs/counterexample_engineering.md.

## Mealy realization search for C11 candidate: constant sections (2026-12-16)
Tested the 9 constant-section assignments th,tm in {I,H,M} for the A=22
faithful root action of G=F2^10⋊C11. Orders at levels1..3:
(I,I),(H,I),(H,M) => [11264,11264,11264];
(I,M),(M,I),(M,M) => [11264,22528,22528];
(I,H),(H,H),(M,H) => >60000 at levels2/3.
No constant-section choice gives level3>level2 within the 50000 exact cap
while keeping small kernels; nonconstant transitions needed. Recorded in
counterexample_engineering.md.

## Three-state constant-section Mealy test for C11 candidate (2026-12-16)
Extended the constant-section search to states H,M,T (T root identity) on
the A=22 faithful root action; 5 choices give level orders
[11264,22528,45056] (finite heuristic false) and pass stage1 ball growth:
e.g., (T,I,M): B8=768, beta.830, ratio1.774, saturation.017; but
E_cl(B8)=41 (H=3.361); other choices E=51. Explicit Mealy candidates pass
stage1 but fail class bound because the third-state kernel generator
enlarges B8 support. Recorded in counterexample_engineering.md.

## Four-state constant-section Mealy search (2026-12-16)
Enumerated all 4^4 constant transition assignments on states I,H,M,T,U for
the A=22 C11⋊F2^10 root action. 28 assignments have stage1 ball growth and
E_cl(B8)=16 but group order stays 11264 (T,U trivial at level3, finite
heuristic true). No non-finite constant-section choice with E_cl<=16 was
found (3-state nonfinite E=41/51). Constant-section route appears exhausted;
next try nonconstant transitions or smaller/modified root action/kernel.

## Lemma 16 (root prime-recursion constraint, 2026-12-16)
Let a finite-state Mealy automaton have alphabet A, finite state set S, and
root output permutations sigma_s in S_A. Let P=<sigma_s : s in S> <= S_A
be the level-1 group and G_m the group generated by states on depth m.
Then every prime divisor of |G_m| is a prime divisor of |P| for all m>=1.
Proof by induction. m=1 is G_1=P. For m>=2, the action on the first digit
gives a surjection pi_m:G_m -> G_1=P (states generate both, and their root
outputs generate P). The kernel K_m acts trivially on the first level, so
its sections give an injective homomorphism K_m -> G_{m-1}^A. By induction
every prime of |G_{m-1}|, hence of |G_{m-1}^A|=|G_{m-1}|^A, divides |P|.
Therefore primes of |G_m|=|P||K_m| divide |P|. QED.
Consequences:
- An automaton all of whose state root outputs generate an odd-order group
  (e.g. C11) can never have an even-order finite level quotient at any
  depth. In particular the group-level C11⋉F2^10 candidate cannot have a
  C11-only root action; a faithful root action seeing prime 2 is necessary.
- More generally, the prime set of every level quotient is constrained by
  the root output group, sharply limiting which monolithic affine groups
  can be realized by finite-state Mealy automata.
This proof-side constraint emerged from the failed constant-section Mealy
realization searches and is recorded in docs/counterexample_engineering.md.

## Multi-copy/diagonal Q-module counterexample tests (2026-12-16)
- C5 diagonal on F_p^2: E_cl 29..135 for p=11..151, no candidate.
- C9 on two F2^6 copies with two translation states: order36864,
  B8=3275,beta1.012,ratio2.113,sat.089,E_cl=8+44=52.
Multiplicity again inflates identity orbits; next focus nonconstant Mealy
transitions/redundant kernel designs on C11 group-level candidate.

## Nonconstant 2-state Mealy search (2026-12-16)
h trivial sections, m sections to itself on subset S of 22 letters.
M-invariant S: level2 orders 11264/22528 and m^2=id all levels (finite
heuristic true); non-M-invariant small S explode >60000 at level2 due
kernel normal closure. No controlled nonfinite E_cl<=16 automaton.
Recorded in counterexample_engineering.md.

## Abstract group seed cloud (2026-12-16)
Script `scripts/abstract_group_seed_cloud.py`; output
`output/abstract_group_seed_cloud.json`; write-up
`docs/abstract_group_seed_cloud.md`.
Enumerated 52 scalar fixed-free affine group seeds
G=F_p^d semidirect C_q (q=3..15, roots of Phi_q factors over F_p).
13 pass stage1 ball-growth thresholds; exactly ONE has E_cl(B8)<=16:
(q,p,d)=(11,2,10): G=F2^10⋊C11, B8=466, beta.768, ratio1.726,
sat.041,E_cl16,H=2.446.
All 13 stage1 seeds have H<class < log17=2.833 (Shannon fails broadly in
this family). E<=16 near misses are saturated or ratio<1.5 (e.g. C9 on
F2^6: E13, ratio1.462, sat.594; C13 on F2^12: E18).
This new group-datum seed cloud isolates C11⋉F2^10 as the unique positive
stage1+E_cl<=16 seed in the cyclic fixed-free family.

## Lifting known good 2-state A3 automata over C11 root (2026-12-16)
Tested 5 stage1 exact A3S2 bases lifted via 4 letter maps and 2 output
assignments onto A=22 faithful C11 root action; all 40 level-2 group orders
exceeded 60000 (kernel explosion). Naive lifting of good datum does not give
controlled extension; need equivariant small-normal-closure kernel design.

## Bit-dependent transition search and transitivity obstruction (2026-12-16)
Exhausted 81 bit-dependent 2-active-state transition configs on A=22:
75 explode >30000 at level2; 6 small cases are all bit-constant/reduce to
constant sections. Transitivity obstruction: letter-dependent section
tuples spread under diagonal G-action over all 22 coordinates; without
central/diagonal cancellation normal closure explodes (G has trivial
center). Controlled cases are constant/diagonal and fail either finite
heuristic or E_cl<=16. Engineering limitation sharpened; recorded in
counterexample_engineering.md.

## Lemma 17 (finite collapse criterion, 2026-12-16)
Let A be the input alphabet, S the state set, P=<sigma_s:s in S> <= S_A
the root output group, and G_m the level-m group generated by the states.
Let pi_2:G_2 -> P be the root action map, K_2=ker(pi_2). If K_2=1, then
G_m is isomorphic to P for every m>=2 (in particular every level has the
same order |P|; the finite heuristic is true).
Proof. Write J_m=ker(G_m -> G_{m-1}) for the projection kernel (elements
acting trivially on the first m-1 levels). For w in J_m, its first-level
sections w_a (a in A) act trivially on the first m-2 levels of the
corresponding subtree, so as elements of G_{m-1} they lie in the root
kernel ker(G_{m-1}->P). Inductively assume G_{m-1}≅P via root action.
Then ker(G_{m-1}->P)=1, so every section w_a=1 in G_{m-1}; combined with
trivial root action, w=1 in G_m. Hence J_m=1 and G_m≅G_{m-1}≅P. Base
m=2 is the hypothesis K_2=1. QED.
Consequences:
- Any genuinely non-finite Mealy automaton with faithful root action must
  have K_2 != 1 already at level 2.
- For the exceptional abstract seed G=C11⋉F2^10, any faithful root action
  realizing G at level 1 and having non-finite level growth must have a
  nontrivial level-2 kernel; the kernel cannot be hidden until higher
  levels.
This lemma is integrated into docs/full_proof_architecture.md as the
Mealy-level collapse rung.

## Full proof architecture synthesis (2026-12-16)
Wrote docs/full_proof_architecture.md organizing:
Layer 1: universal conjugacy-class inequalities Lemmas 1-15.
Layer 2: Mealy constraints: Lemma 16 (root prime recursion), Lemma 17
(finite collapse), transitivity normal-closure obstruction.
Layer 3: closure paths: (A) global relative-entropy/orbit lower bound;
(B) structural elimination of small-class monolithic affine survivors;
(C) explicit finite-state counterexample.
The document records the current bridge: all tested stage-1 exact cores
pass; the unique abstract seed C11⋉F2^10 has E_cl(B8)=16 but no
controlled non-finite Mealy realization found. The missing lemma is a
Mealy-realization/entropy inequality or a relator-delayed kernel
construction.

## Lemma 18 (root-image ball reduction, 2026-12-16)
Let G_m be the level-m group generated by state generators s, P the root
output group generated by sigma_s, and pi_m:G_m->P the root map. Then for
every R>=0, pi_m(B_R(G_m)) = B_R(P) (with word metric over the state
generators and their inverses). Consequently, by Lemma 1,
  E_cl^P(B_R(P)) <= E_cl^{G_m}(B_R(G_m)).
In particular any counterexample with E_cl(B_R(G_m))<=16 forces its root
permutation group P itself to be class-poor on B_R(P). Together with
Lemma 16, both the prime set and the radius-R class-poorness of a
counterexample are inherited by the root permutation group.

## Lemma 19 (kernel-ball excess, 2026-12-16)
Keep the notation of Lemma 18. If B_R(G_m) contains a nonidentity element
of K=ker(pi_m), then
  E_cl^{G_m}(B_R(G_m)) >= E_cl^P(B_R(P)) + 1.
Proof. The quotient map pi_m sends each G_m-conjugacy class meeting
B_R(G_m) into a single P-conjugacy class, and every P-class meeting
B_R(P) has a preimage class. The P-class of the identity is {1}; a
nonidentity element k in B_R(G_m)∩K lies in a G_m-class distinct from
{1} and also maps to the identity class. Thus at least two G_m-classes
lie over the identity P-class, plus at least one over every other
P-class. QED.

### Corollary 19.1 (relator-delayed realization criterion)
Suppose pi_3:G_3->P is the root map and E_cl^P(B_8(P))=16. Any Mealy
realization with E_cl^{G_3}(B_8)<=16 must satisfy
  B_8(G_3) ∩ ker(pi_3) = {1}.
Equivalently, every group-word of length<=8 in the state generators and
their inverses that equals the identity in P must lift to the identity in
G_3. Since Lemma 17 forces K_2!=1 for any non-finite realization, the
shortest nontrivial kernel word must have length >=9: the kernel must be
strictly relator-delayed beyond radius 8. For the degree-22 faithful
C11⋉F2^10 root action, the shortest relations m^2 (length 2) and the
commutator [m,m^h] (symmetric length 8) must therefore lift trivially,
while a longer relation (e.g. h^11, length 11) may carry the kernel.
This turns the bridge into a concrete short-relator lifting constraint.

## Lemma 20 (two-state involution rigidity / finite stabilization, 2026-12-16)
Consider the faithful degree-22 root action of P=C11⋉F2^10 generated by
h (root 11-cycle) and m (even pair-flip of order 2). Let the Mealy state
set be {I,H,M} with root outputs 1,sigma_h,sigma_m, all sections of H
equal to I (H is root-only), and sections of M taking values in {I,H,M}.
If the word M^2 (a root relator of length 2) lifts to the identity in G_3,
then:
 (i) every M-section lies in {I,M} and is constant on each sigma_m-orbit
     of letters;
 (ii) M^2=1 at every level;
 (iii) the level groups G_m for m>=2 are all isomorphic to the same
     subgroup of C2^A semidirect P generated by (sigma_h,0) and
     (sigma_m,f), where f is the 0/1 vector of M-sections.
Hence |G_2|=|G_3|=... (the word-level order stabilizes at level 2; the
finite heuristic is true), so this template cannot produce a genuinely
non-finite relator-delayed counterexample.
Proof. For a in A, the first-level section of M^2 at a is
delta_m(sigma_m(a)) delta_m(a) as an element of P. With
delta_m(a) in {I,H,M}, this product is the identity in P only for I*I or
M*M (H has order 11 and neither H^2 nor H^{-1} is among {I,H,M}).
Thus delta_m values are I/M and are sigma_m-invariant. Induction on depth
gives M^2=1 at all levels. Every element of G_m (m>=2) has root in P and
sections at first level that are products of I and the involution M_{m-1},
hence a vector in C2^A; multiplication is vector addition twisted by the
root permutation of P, and the two generators are always
(sigma_h,0),(sigma_m,f) with the same f. Thus G_m embeds as the same
subgroup L of C2^A semidirect P for every m>=2. QED.
Corollary: if M^2 does not lift trivially in G_3, it is a nonidentity
kernel element of word length 2 in B_8, so Lemma 19 gives
E_cl^{G_3}(B_8)>=E_cl^P(B_8)+1=17. Therefore every automaton of this
template either fails E_cl<=16 already via M^2 or has finite-stabilizing
level orders and fails the non-finite stage-1 condition. (This assumes
the minimal section alphabet {I,H,M}; allowing nonconstant H-sections or
additional states such as H^{-1} remains the relator-delayed case.)
Remark: sigma_m-invariant non-pair-union f can still generate a large
finite subgroup L (order >60000 at level 2), but its level orders
stabilize at level 2 by the same embedding argument; earlier "explode"
observations at level 2 are finite order growth, not non-finite level
growth.

## Lemma 21 and relator-delayed candidate obstruction (2026-12-16)
Engineering the relator-delayed escape of Corollary 19.1 produced explicit
Mealy automata over the degree-22 faithful C11 root action: states
{I,H,M}, M sections M everywhere (M a global involution), H sections H on
a pair subset T and I elsewhere. For pair subsets T, the length-2 and
length-8 root relators lift trivially on depth 3, while T proper gives
non-finite level growth. For T={0}, B8 sizes are
4,10,22,44,84,155,278,490 (beta .774, ratio1.763), only 6 depth-3
cycle types, 16 root P-classes, and the P-base recursive wreath invariant
gives no split. Nevertheless:
Lemma 21 (abelianization quotient invariant). If pi:G_m -> G_k is a
group homomorphism (e.g. level projection) and chi:G_k^ab -> A a
homomorphism, then chi composed with pi is constant on conjugacy classes
of G_m. Thus each distinct value on B_R of (root P-class, chi(pi(x)))
forces a distinct G_m-conjugacy class.
Certificate for T={0}: GAP gives G_2^ab=C_121. M has order 2, so its
image in C_121 is trivial; H maps to a generator of order 121. On B8,
(root P-class, H-exponent mod 121) takes 22 distinct values (the j=3..8
classes each split into two residues mod 121). Therefore
E_cl^{G_3}(B8) >= 22 > 16, so this candidate fails. Non-finite level
growth is certified by H^121=1 at level 2 but H^121!=1 at level 3,
so |G_3|>|G_2|.
Audit script `scripts/relator_delayed_C11_pairT0_audit.py`, output
`output/relator_delayed_C11_pairT0_audit.json`. The relator-delayed route
must additionally kill the kernel contribution in G_2^ab; short-relator
delay alone does not suffice.

## Structured root-template audit: dihedral D11 and S4 (2026-12-16)
Applied the same self-similar section template to non-C11 root actions:
(a) Dihedral D11 on A=11, states {I,R,S}, R root 11-cycle, S root
reflection root-only, R sections R on subset T and I elsewhere. For T
empty or full, ball growth fails the ratio/stage threshold. For every
tested nonempty proper T, B8 sizes are
4,10,22,46,94,190,375,731 (beta .824, last ratio 1.949, stage-1 ball
growth passes). Root D11 has 7 conjugacy classes hit, but the lower bound
from (root P-class, depth-3 cycle type) ranges 17..21 in the sampled
T's, already >16 before any abelianization refinement; all sampled
progressions fail the exact class budget.
(b) S4 on A=4, states {I,A,B}, A root 4-cycle, B root transposition
root-only, A sections A on subset T. Proper nonempty T gives B8=415/416
(beta .754, ratio1.59) and P-class/cycle-type lower bound 23..30; full
T gives B8=92 with ratio1.057 (stage-1 fail).
This is evidence for a partial-self-section class-splitting dichotomy:
concentrating self-sections on a proper support creates branching and
kernel collisions, but the resulting depth-3 cycle types / abelian lifts
split the small root conjugacy classes beyond the 16-class budget; only
full-support diagonal sections keep classes low and then level growth
collapses or stays finite. Not yet a universal lemma; recorded as an
engineering obstruction and proof-side heuristic.
Literature check (2025-2026): Bondarenko word-problem/growth (J Algebra
677, 2025); Bishop-Schesler unsolvable conjugacy branch group (IMRN
2026); Russyev almost-decidable finiteness (TCS 1052, 2025); no
ball-indexed conjugacy-class inequality matching this setting found.

## C9 near-miss seed realization attempt (2026-12-16)
The abstract seed cloud has a near-miss G = F2^6 semidirect C9 (order576,
faithful degree18 via 9 pairs; translation mask w=0b1001 in the degree-6
irreducible even-flip submodule): B8=342, beta.729, ratio1.462, E_cl=13.
Built the faithful degree-18 Mealy template: states {I,H,M}, M sections
M everywhere (global involution), H sections H on pair0 and I elsewhere.
All nonempty proper pair supports gave B8=490 (sizes
4,10,22,44,84,155,278,490; beta.774, ratio1.763; ker8=0), passing
stage-1 ball growth with root P classes hit13 and depth3 cycle-type lower
bound only14 (one M-orbit split into two cycle types). However GAP gives
G2^ab = C81; M has order2 (maps trivially) and H maps to a generator, so
(root P-class, H-exponent mod81) takes 21 distinct values on B8. Hence
E_cl^{G3}(B8) >= 21 > 16. Non-finite level growth is certified by
H^81=1 at level2 but nontrivial at level3. Audit script:
`scripts/relator_delayed_C9_degree18_audit.py`; output:
`output/relator_delayed_C9_degree18_audit.json`.
This confirms the abelianization obstruction is not special to C11: a
delayed power relation H^q (q>8) produces a C_{q^2} abelianization factor
unless its lift becomes a commutator.

## Random A=4, S=3 structured Mealy search (2026-12-16)
3000 biased random tables over A=4, S=3 (state self-sections, identity
sections, random permutations in S4) found 126 stage1-ball-like
candidates, 23 with <=16 distinct depth-3 cycle types. Exact
ball-intersecting conjugacy-class counts were computed by conjugation-
orbit BFS in G3 for representatives (group orders 1024..39366). All
tested had E_cl(B8) in 24..61 (examples: T68=27, T282=38, T460=61,
T474=55, T1951=56, T2796=24, T2900=24, T2950=61). Thus even in small
alphabet A=4, stage-1 ball growth plus low cycle-type count is far from
enough: same-cycle-type elements split into many G3-conjugacy classes.
This does not contradict the target (they fail E_cl<=16), and reinforces
that a proof based only on cycle-type/entropy lower bounds is insufficient
without controlling exact class splitting.

## Small affine root P=C7⋊C3 degree-7 search (2026-12-16)
Constructed the faithful degree-7 action of P=AGL(1,7) (order21):
H:x->2x (order3), M:x->x+1 (order7). Root P has E_cl(B8)=5 (whole
group21 saturated), leaving class budget room. Scanning binary
self-section patterns over states {I,H,M}: the best stage-1 ball-growth
case was M root-only (sections I), H sections H only at letter0 (or on
letters1..6): B8 sizes 5,15,41,105,265,617,1355,2729, beta~.991,
ratio2.014, P-class+cycle-type lower bound 14 or16. However exact level
orders are 21,15309,15309,15309 (levels stabilize at level2, finite
heuristic true), and exact ball-conjugacy orbit computation gives
E_cl(B8)=33 >16. Random scans with mixed H sections mostly exceeded the
5000 ball cap; no nonfinite low-class candidate emerged. This confirms
that stage-1 ball statistics plus low cycle-type bound can occur in
finite/saturated-in-level groups and still fail exact class budget.

## Lemma-by-lemma audit and finite-core reduction (2026-12-16)
A full statement/proof audit of Lemmas 1-21 is recorded in
`docs/lemma_audit_2026-12-16.md`. No invalidating error was found in the
core inequalities; six statements were corrected/qualified in this log:
- Lemma 2 assumes 1 in B (automatic for word balls);
- Lemma 6 arithmetic: s<1/2 and |B8|>=122 gives |G|>=245, not 243;
- Lemma 8 RHS is the push-forward collision `P2^{push,pi}` with preimage
  weights, not uniform collision on the image set;
- Lemma 9 raw per-coset sum is invalid (double counting); use the Q-class
  c_D-sum `E_cl >= sum_D |B_D|/(c_D rho_D)`;
- Lemma 11 translation subgroup is `T_h=im(phi(h^{-1})-1)`, not +1 in odd
  characteristic (p2 unaffected; p3 scripts already used minus);
- Lemma 14 statistics depend on the actual reduced set of level-m
  generator permutations, not on the numerical count g_m alone.

Finite-core reduction proposition:
Fix depth D and alphabet size A. Let `phi_D(s) in Sym(A^D)` be the depth-D
action of state s and define the D-core as the subset
`{phi_D(s) : s in S, phi_D(s) != 1}`. Every statistic computed from
`G_D`, the symmetric word ball `B_R(G_D)`, cycle-type distribution,
`K(G_D)`, and `E_cl(B_R)` depends only on this D-core. There are at most
`2^{|Sym(A^D)|}=2^{(A^D)!}` D-cores for fixed A,D. For bounded alphabet
and state set `A<=A0, S<=S0`, the number of labelled invertible Mealy
tables is finite, explicitly
`sum_{A<=A0,S<=S0} (A! S^A)^S`.
However across unbounded A or S, raw tables are infinite and no finite
raw-automaton theorem is possible: padding by trivial states (identity
root output, self-loops) or fixed alphabet letters with trivial sections
leaves the D-core and all level-D statistics unchanged. Even ignoring
trivial padding, unbounded A gives infinitely many different D-cores
because Sym(A^D) grows with A. Therefore a global finiteness statement for
the unproven categories requires an a priori bound on the effective
alphabet size A and effective generator count g_D (a small-state/alphabet
dichotomy), or a reduction theorem decomposing a minimal counterexample
to such a bounded core. No such bound is proved yet; the current data
support g_3<=4 but do not establish it universally.

## Large state/alphabet attack: short-relation tariff (2026-12-16)
A concrete way to make large effective state count/alphabet costly:
Let E_P=E_cl^P(B_R(P)) and let k be the number of distinct G_m-conjugacy
classes of nonidentity kernel elements meeting B_R(G_m). Then
  E_cl^{G_m}(B_R) >= E_P + k
(each nontrivial kernel class over the identity P-class adds one class
beyond the single identity class; Lemma 19 is the k=1 case). Hence
  k <= 16 - E_P
for any E_cl(B_R)<=16 candidate. In particular, if E_P=16, k=0:
(i) no state with trivial root output is allowed;
(ii) distinct effective level-m generator states must have distinct root
outputs (otherwise st^{-1} is a length-2 nontrivial kernel element);
(iii) every root relation word of length<=R lifts to identity, so pi_m is
injective on B_{R/2}: two words of length<=4 with the same root output
represent the same element of G_m.
This is a quantitative short-relation tariff: any extra effective
generator, duplicate root image, or alphabet/orbit multiplicity that
manufactures more than 16-E_P short kernel classes is automatically
eliminated. For general E_P<16, only a bounded number of short kernel
classes can be hidden; large generator/support families must be
conjugate within those classes or merge via alphabet/orbit compression.
Combined with Lemma 14 (effective generator set) and an alphabet
compression lemma for identical transition columns/root orbits, this is
the intended route to explicit bounds on effective A and g_3.

## Alphabet-bound refutation and refined large-orbit family test (2026-12-16)
A naive bound `A <= A(E_P)` from E_cl^P(B8)<=16 alone is FALSE:
the dihedral groups D_m (m odd, m>16) in their faithful degree-m action
with generators r (rotation) and s (reflection) have
E_cl^{D_m}(B8)=10 independent of m (9 rotation classes + one reflection
class), while A=m is unbounded. Cyclic C_m is borderline: one-generator
symmetric ball has 17 elements/classes for m>=17, so it is excluded by
E_cl(B8)<=16 unless saturated; large-degree obstruction specifically
requires conjugate collapse as in dihedral groups.

Tested the same partial-self-section template on D_m for m=13,17,19:
states {I,R,S}, S root-only, R sections R on subset T and I elsewhere.
- T empty: B8=|B8(P)|=26,32,32, stage-1 fails ratio.
- T full: B8=194 (m=13),202 (m>16), beta~.66, ratio1.31-1.35, fails.
- every nonempty proper T tested: B8=731, beta .824, ratio1.949, but
  the (root P-class, depth-3 cycle type) lower bound grows with root
  degree and is already 17..22 for D13 (Pclasses8), 21..25 for D17
  (Pclasses10), 22..25 for D19 (Pclasses10). Thus the large-dihedral
  family does not survive; cycle-type splitting grows with the number
  of rotation classes hit.
Refined target statement (conjectural):
For fixed R=8 and budget K=16, any class-poor Mealy candidate must have:
(i) effective generator count g_3 bounded (data: g_3<=4);
(ii) either effective alphabet A bounded, OR its root action lies in a
sparse large-orbit family with conjugate generator collapse (cyclic/
dihedral/affine rank-one/large-degree monomial type), in which case
lift cycle types or the short-relation tariff split classes to >=17
unless level growth stabilizes finitely.
So alphabet boundedness is not a standalone lemma; it must be paired
with a classification/cost theorem for large-orbit root families.

## Nonabelian fixed-point-free Q=SL(2,3) seed test (2026-12-16)
Constructed the binary tetrahedral group Q=SL(2,3) in GL(2,F_49) acting
faithfully and fixed-point-free on F_7^4, plus one translation state.
Ball sizes grow to B8=17728; identity-coset part has 480 nonzero vectors
meeting 38 distinct nonzero Q-orbits. Identity-coset classes alone give
E_cl(B8)>=39>16. So fixed-point-free nonabelian Q with a single
translation generator still fails via identity-coset orbit proliferation.
A5 degree-5 partial-self-section scans likewise gave either >1200 ball
explosion or ratio1.0 stage failure.

## State/alphabet bound refinements (2026-12-16)
Two naive bounds fail already at the abstract root-group level:
1. `A <= f(E_P)` is false: large dihedral D_m has E_cl(B8)=10 with A=m
   unbounded.
2. `g <= f(E_P)` for the number of distinct root generators is also false:
   S4 has only 5 conjugacy classes and any generating subset has diameter
   small enough that B8=S4, so E_cl(B8)=5 even with a generating set
   containing up to many distinct elements of S4. Thus a bound on
   effective state count cannot come from the root class budget alone.
In the dihedral generator-set test (m=1009, reflection generators
s r^{a_i}), clustered sets a_i=0..g-1 gave:
g=2: E=6; g=3: E=10; g=4: E=14; g=5: E=18; g=6: E=22; spread sets
increase E much faster. Exhaustive choices of g distinct indices in
{0,...,9} for m=1009 give minima:
g=4: E=14 (ball47, indices0..3);
g=5: E=18 (ball62, indices0..4);
g=6: E=22 (ball77, indices0..5).
So E_P<=16 permits effective root generator count up to 4 in this
family, matching the empirical g_3<=4 ceiling for stage-1 survivors. This supports g_3<=4 as a threshold, but the proof
must use the Mealy lift/short-relation tariff rather than E_P alone:
states with distinct root outputs over a small saturated root group
(S4) are allowed at root level; their deeper sections must still avoid
creating more than 16-E_P short kernel/class splits.

## C5 degree-10 candidate audit (2026-12-16)
Faithfully realized the near-miss seed F2^4⋊C5 on 10 letters (5 pairs,
translation mask 0b00011) and tested states {I,H,M} with M sections M
everywhere and H sections H on pair0. Proper pair-support patterns give
B8=490 (beta.774, ratio1.763), root P classes8, depth3 cycle-type bound
13-14, and 4 nontrivial kernel elements in B8 (within the 8-class
budget). Single-letter supports give B8=544/731/766. But GAP gives
G2^ab=C25, M maps trivially, H generates, and (root P-class, H-exp
mod25) takes 26 values on B8. Hence E_cl(B8)>=26>16; candidate fails.
Audit script `scripts/relator_delayed_C5_degree10_audit.py`, output
`output/relator_delayed_C5_degree10_audit.json`. This is another
confirmation of the q^2 abelianization split for delayed power H^q even
when the root class budget E_P=8 has room 8 for short kernel classes.

### Exact structure of the C5 automaton (2026-12-16)
Further analysis shows this automaton is lamplighter-type, not a
subexponential-growth candidate. Exact level orders:
  |G1|=80=2^4*5, |G2|=419430400=2^24*5^2,
  |G3|=2^124*5^3.
GAP: G2 derived subgroup is elementary abelian of order2^24, index25.
At level3, the 125 conjugates H^i M H^-i (i=0..124) are pairwise
commuting involutions, their product is identity, and their F2-rank is
124; so G3≅C2^124 semidirect C125. H has order5^n at level n; M
order2. Mechanistically, H acts only on pair-index digits (5-adic
odometer order5^n), while M and all its H-conjugates flip bits and leave
pair-index digits unchanged; hence they commute exponent2. Level n is
the even-weight lamplighter quotient C2^{5^n-1} semidirect C_{5^n}; the
infinite group is even-weight lamplighter-type (quasi C2 wr Z), which has
exponential word growth. It fails the class-poor finite window already at
E_cl(B8)>=26 and is not a subexponential candidate.

### Exponential conjugacy-class growth (not just word growth)
The conjugates c_i=H^i M H^{-i} (i in Z) are commuting involutions with
finite-support independence: for any finite nonempty subset S of Z,
choose n with 5^n>|S| and reduce indices modulo 5^n; in G_n the only
relation among the 5^n conjugates is the full product, so a proper subset
product c_S is nontrivial. Thus N=<c_i> is an infinite elementary abelian
normal subgroup, and G=N semidirect <H> with H shifting c_i to c_{i+1}.
For S subset {0,...,r} of even size k<=r, write
  c_S = H^{i1} M H^{i2-i1} M ... M H^{-ik}
(sorted indices i_j), giving word length <= 2r+k <=3r. There are ~2^r
such subsets. Conjugacy inside N is trivial (N abelian) and conjugation
by H only translates S; translation orbits of subsets of length-r
intervals still number ~2^r/(2r), exponential. Hence the word-metric
conjugacy growth of the lamplighter-type group is exponential, not
subexponential. The finite-level total class number is also exponential:
for G_n=C2^{q-1} semidirect C_q, q=5^n, fixed-free action gives
K(G_n)=(q-1)+1+(2^{q-1}-1)/q, of order 2^{q-1}/q, so log K(G_n) is
linear in log|G_n|. Under every relevant notion of class growth this
C5 automaton fails subexponential class growth.

## A4 degree-4 partial-self-section template audit (2026-12-16)
Root A4 on 4 letters (H=(012), R=(01)(23)); R root-only, H self on
subset T. Proper nonempty T gives stage-1 ball growth (B8=504..742,
beta .778-.826, ratio1.60-1.94) and cycle-type/P-class lower bounds
12-14, looking promising; but exact G3 orders are 8748-26244 and exact
ball-conjugacy counts are E_cl(B8)=32..53 (T1=43,T01=53,T013=32).
Confirms exact class splitting far exceeds cycle-type bound in A4 too.

## C5 derived-kernel escape test (2026-12-16)
Following the q^2 abelianization obstruction, tested whether the C5
template could put H^5 into the derived subgroup via M-inversion.
Exhaustive 3^10 level-2 scan of ternary H-section maps (M sections M
everywhere): among 51,240 maps with H^5 nontrivial and H^25=1, none
satisfies M H^5 M = H^{-5}, the direct inversion mechanism that would
force H^5 to vanish modulo commutators. Partial M-section scans and
random mixed searches still gave G2^ab=C25. No derived-kernel escape
found in this template.

## Lemma 23 (derived-kernel / inversion reduction, 2026-12-16)
Statement. Let G be generated by H,M with M^2=1 and H^{q^2}=1 (q odd),
and let w=H^q. If M w M^{-1}=w^{-1}, then [H]^q=1 in G^ab.
Proof. In G^ab the conjugation relation becomes
[M][w][M]^{-1}=[w]^{-1}; since G^ab is abelian this is [w]=[w]^{-1},
so [w]^2=1. Also w^q=H^{q^2}=1, so [w]^q=1. Because q is odd,
gcd(2,q)=1, hence [w]=1. Thus [H]^q=1. Since G is generated by H,M
(with [M]^2=1), G^ab is a quotient of C_q x C_2. QED.
Consequences (audited):
- Cases satisfying the inversion relation escape the specific C_{q^2}
  H-exponent obstruction of Lemma 21; other abelianization invariants
  coming from additional generators would still have to be checked via
  Lemma 21.
- For a delayed kernel word w in ker(pi_m) cap B_R(G_m) with
  length(w)<=R: if w is nontrivial, Lemma 19 applies independently of
  whether w is derived, so w still consumes at least one kernel class in
  the budget k<=16-E_P.
- If w is derived and length(w)>R (e.g. q=9 or 11 with R=8), w itself is
  not in B_R, and being derived means [w]=[H]^q=1 in G^ab, so the
  specific q^2 exponent split is absent. Such derived delayed kernels
  are the genuinely residual escape from the two obstructions (other
  abelianization classes and exact class splitting remain possible). 
Empirical note (not part of the lemma): the C5 exhaustive inversion scan
found no level-2 configuration of that ternary template satisfying
M H^5 M=H^{-5}, so the C_{25} split there cannot be removed by this
specific inversion route.

## Dihedral inversion-template test (2026-12-16)
Tried to realize a derived delayed kernel through the natural dihedral
inversion relation s r s=r^{-1}: root D13, states {I,R,S}, R self on
random supports, S self on random sigma_s-invariant supports (ensuring
S^2 lifts trivially). 80 random patterns: all either exceeded B8 cap900
or failed stage-1 ratio, or had cycle-type/root-class lower bound >18;
no controlled low-class derived-inversion template emerged. Combined
with earlier D11/D13/D17/D19 tests, the naive dihedral self-section
family does not yield a counterexample.

## Two-reflection D13 derived-delay test (2026-12-16)
Tried generating D13 by two reflections x(i)=-i, y(i)=1-i so the long
rotation relation (xy)^13 lies in the derived subgroup. Random binary
self-section supports on both states mostly exceeded B8 cap900. One
stage-1 hit (X root-only, Y self on {0,1,2,8,11,12}) had B8 sizes
4,9,17,30,51,82,128,198 (beta.662, ratio1.547, cycle LB11), but exact
level orders are 26,106496,106496,106496 (levels stabilize at level2,
finite heuristic true). No non-finite derived-delay counterexample.

## A5 ternary section search (2026-12-16)
To test a perfect root quotient (where P^ab trivial and no abelian root
split exists), searched 400 random ternary self-section tables over the
A5 degree-5 action (5-cycle + 3-cycle roots, transitions among I,H,R).
Every table exceeded the B8 cap 1200; no controlled stage-1 candidate
emerged. Perfect-root templates with dense self-sections ball-explode
rapidly.

## Visible-derived-kernel tariff and residual stress examples (2026-12-16)
Let k_ker be the number of distinct Gm-conjugacy classes of nonidentity
kernel elements meeting B_R, and k_der the number of those represented
by elements of K cap Gm'. The Lemma 19 argument gives
  E_cl^{Gm}(B_R) >= E_P + k_ker >= E_P + k_der.
Thus any nontrivial derived kernel element visible in B_R still costs at
least one class; if E_P=16 it immediately forces E_cl>=17. This is the
only general derived-kernel extension available without new hypotheses.

Length>8 derived kernels remain open: they are outside B_R, vanish in
Gm^ab, and neither Lemma 17 nor finite-state recursion currently bounds
the girth. Two stress examples delimit the statement:
1. Abstract D_M with M=mq odd >16 generated by two reflections x,y:
   N=<r^m> lies in G' and quotient D_M/N=D_m; the kernel word r^m has
   length2m>8. Yet two-reflection ball B8 has17 elements and E_cl=6<17,
   showing long derived kernel alone does not force 17 (stage-1 beta
   fails here).
2. Mealy D13 two-reflection candidate A=13, X(i)=-i, Y(i)=1-i,
   X-sections all I, Y-sections Y on {0,1,2,8,11,12} else I:
   level orders 26,106496,106496,106496; B8 sizes
   4,9,17,30,51,82,128,198 (beta.662, ratio1.547); exact E_cl(B8)=13
   <=16! It fails only the non-finite level-growth condition (levels
   stabilize at level2), so the non-finite hypothesis is essential.
No universal exact-class-splitting proof for the residual length>8
derived case is yet obtained; it requires either forcing a short
derived kernel word into B8 or a new conjugacy/centralizer argument
detecting the long word through sections.

## Route 1 concrete progress: C11 central C2 extensions closed (2026-12-16)
Following the agreed expert route, audited the central C2 minimal-kernel
layer for the C11 root P=V⋊C11, V=even-weight F2^11 (dim10), reduction
mod α. A central C2 extension of P is encoded by a C11-invariant
quadratic form q on V (polar b alternating). Linear algebra over F2:
- invariant quadratic forms space dimension 5, matching
  H^2(P,C2)≅(Λ²V)_{C11} dimension5;
- imposing short root relators length<=8: q(e)=0 for m²,
  b(e,αe)=0 and b(e,α^{-1}e)=0 for the length-8 commutators
  leaves dimension3 (7 nonzero forms).
For each of the 7 forms we constructed a C11-invariant bilinear cocycle
B with diagonal q and built the central extension E (order22528)
generated by lifts h,m. Exact B8 generation and conjugacy-orbit BFS gave:
  solutions 1..7: E_cl(B8) = 26,22,24,24,24,24,26 (B8 sizes
  516,470,520,466,516,470,520 respectively; h^11=1 and m²=1 checked).
All 7 central C2 extensions have E_cl(B8)>=22>16. Thus the central C2
stem-kernel layer for C11 is closed; the next layers are noncentral
natural F2 module (dim10) and the odd-order kernel H^11 (derived
delayed), per expert route Steps 2-4.

### Central C2 layer for q=5 and q=9 (same audit)
- q=5: invariant quadratic forms on V=F2^4 have dimension2 (3 nonzero
  forms). All three central extensions (order160) have B8=160 saturated
  (full group) and E_cl=13<=16; they fail stage-1 saturation/finite
  condition, not a counterexample. They also arise without imposing
  short-relator vanishing (short relations lift nontrivially for two
  forms, m2id false), which is allowed by the E_P=8 budget but the full
  group is still saturated.
- q=9: invariant quadratic forms on V=F2^6 (degree6 Φ9 module) have
  dimension3 (7 nonzero forms). Exact central extensions have:
  E_cl=22 for forms 1,2,3,5,7; E_cl=22 for form6; E_cl=21 for form4;
  all >16 (B8 sizes 402,520,524,684 depending form; h^q=1 verified,
  m2 trivial for forms2,4,6).
Thus the entire central C2 stem layer across the budget ladder
q=11,9,5 is closed: q11/q9 exceed 16 in ball classes; q5 falls in a
saturated finite extension of order160.

## Expert A: odd-order derived kernel parity obstruction (2026-12-16)
For cyclic fixed-free seeds P=V⋊C_q (q=5,9,11, faithful degree2q), let
H have root quotient1 and w=H^q in K_2. The root permutation sigma_H has
two orbits O0,O1 of length q. Elements of P preserve each O_epsilon
because translation vectors have even weight (no parity swap). The
C_q-coordinate vector pi_A(w) is constant k_0 on O0 and k_1 on O1 and
is permuted only within each orbit by conjugation. Hence z w z^{-1}=w^{-1}
requires k_0=-k_0, k_1=-k_1 mod q; q odd forces k_0=k_1=0.
Corollary: if M w M^{-1}=w^{-1} and w!=1, then pi_A(w)=0, all coordinate
sections lie in V, so w^2=1; if also H^{q^2}=1 then w^q=1 and odd q
gives w=1. Thus direct inversion cannot put a nonzero q-primary H^q in
G_m'; remaining cases drop to the 2-primary C2/natural module layers.
Gap noted: need to verify the q-primary K_2 relation module is normally
generated by lifts of h^q (including length>8 2-primary relator sections
for q=9 and extra states), and check arbitrary root generators with
nonzero translation component. Dihedral asymmetric defect spike remains
separate.

## Expert B: noncentral natural-module q=11 abstract candidate (2026-12-16)
For P=V⋊C11, K=natural F2^10 module (isomorphic to V as C11-module,
V acting trivially on K), work over F1024=F2[x]/(x^10+...+1), zeta=x,
translation generator m=1. C11-equivariant F2-bilinear cocycles
B(u,v)=sum a_t u^{2^i} v^{2^j} with 2^i+2^j≡1 mod11:
- invariant bilinear maps dim90, coboundaries40, H^2(P,K) dim50;
- short relators B(1,1)=0 (m^2) and B(1,zeta)+B(zeta,1)=0 (length-8
  commutator) leave 70 bilinear maps, hence 30 nonzero H^2 classes.
- q=9: invariant dim18, H^2 dim12, delay equations leave only the
  6-dim coboundary space (all delay-valid classes split).
- q=5: invariant dim12, H^2 dim8, delay leaves only the 4-dim
  coboundary space.
Explicit q=11 candidate: 9 terms with exponent pairs
(1,5),(2,3),(3,2),(4,7),(5,1),(6,8),(7,4),(8,6),(9,9) and hex
coefficients [0x140,0x2e2,0x388,0x04c,0x28a,0x086,0x0c9,0x145,0x3e6].
These satisfy B(1,1)=0 and the commutator equation; alternating part
B(1,zeta^2)+B(zeta^2,1)=0x1fa nonzero and spans K. Independent check:
extension E of order 2^20*11 has B8 sizes
4,10,22,44,84,156,286,520 (beta .7817, ratio1.818, saturation |B8|/|E|
4.5e-5), B8 cap ker(E→P)={1}, root projection hits 10 nonzero
j-classes + 6 identity-coset C11-orbits = 16 classes. Conjugacy analysis
mod W_v=<B(v,w)+B(v,w)^T> collapses every fiber over nonzero j to one
E-class and every hit identity-coset orbit to one coset mod W_v, giving
exact E_cl^E(B8)=16. This is a genuine non-split noncentral abstract
extension (K_{C11}=0 so K⊂E') passing the local window. It is NOT yet
Mealy-realized; next required test is realization of this cocycle B by
state sections inside G_2≤P^22⋊P and then non-finite level-3 growth.

## Lemma 24 (orbit-parity obstruction, audited 2026-12-16)
Let q be odd, P=V⋊C_q acting faithfully on 2q letters (pairs i,b),
with V contained in even-weight bit flips. Let H be a state whose root
permutation has rotation part of order q and no quotient triviality:
sigma_H has two q-cycles O_0,O_1 of the form b=f(i)+epsilon. Let
w=H^q in K_2=ker(G_2->P) and let pi:P->C_q be the cyclic quotient.
Then:
(i) elements of P preserve each of O_0,O_1 (an element with rotation d
and even-weight translation u changes graph parity by parity(u)=0);
(ii) the C_q-coordinate vector pi_A(w) is constant on each orbit,
with values k_0,k_1 in C_q;
(iii) conjugation by any z in G_2 permutes coordinates within each
O_epsilon and preserves pi of sections (inner conjugation in P is
trivial on C_q); hence z w z^{-1}=w^{-1} implies
k_0=-k_0, k_1=-k_1 in C_q;
(iv) q odd therefore k_0=k_1=0. If M w M^{-1}=w^{-1} and w!=1, all
sections of w lie in V, so w^2=1; if also H^{q^2}=1 then w^q=1 and
gcd(2,q)=1 forces w=1.
Audit caveat: the proof uses that sigma_H has full order q (rotation
part a generator; standard C_q seed generators satisfy this). If a
state has quotient image of order a proper divisor of q (possible for
composite q=9), its root permutation has shorter cycles and needs a
separate orbit analysis. The remaining gap for using this to close
q=9 is to verify the q-primary relation module of K_2 is normally
generated by w (no extra length>8 2-primary relator sections).

## Mealy realization of the q=11 natural-module extension (2026-12-16)
Expert B solved the level-2 linear delay equations for pure-V sections
(transitions among I,M; roots h,m). The relevant pure-V section space
has dimension33; generic solutions have relator C11-character F-rank1,
giving kernel K of dimension10, realizable as the order2^20*11
extension E with E_cl(B8)=16. Explicit 3-state table:
states I,H,M (indices 0,1,2); A=22 letters 2*i+b.
  H transitions to M on A_H={0,2,3,6,11,13,14,15,16,18}, else I;
  M transitions to M on A_M={7,8,9,10,12,13,15,16,17,18}, else I.
Independent check gives B8 sizes 4,10,22,44,84,156,286,520 and
B8 cap ker={1}. GAP gives |G2|=11,534,336 exactly.
However GAP gives |G3|=11,534,336=|G2|: the levels stabilize at level2.
All tested random pure-V rank-1 solutions and sparse solutions likewise
have G3=G2. Structurally H is root-only and M-sections lie in V; the
kernel K is generated by one commutator and its 11 H-conjugates, and at
level3 all level2 defining relations already hold, so E is a quotient
of G3 and level projection forces equality. Thus the pure-V two-state
family gives a genuine stage-1 ball-growth, E_cl(B8)=16 Mealy
candidate but fails only the required non-finite level-growth condition.
Remaining escapes: H-sections with C11-components (sections H/H^{-1})
and/or extra root-identity states, subject to short M², length-8
commutator, and class budget16 constraints.

## Single H-component perturbations of q11 realization (2026-12-16)
All 22 single-letter changes of an H-section from M/I to H (state1)
around the explicit q11 pure-V table were scanned for B8:
- letters 2..21 give (mostly) B8=544, ker0; sample a=2 has root
  classes16 and depth3 cycle-type/root lower bound 28>16.
- letters 0,1 give B8=766, ker4; sample a=0 has LB=37>16.
No single H-component perturbation survives the class budget by the
cycle-type bound; multiple H-sections or extra root-identity states
remain the untested escape.

## Pair H-sections and root-identity-state exclusion (2026-12-16)
All 231 pairs of H-self transition letters around the q11 pure-V table:
191 give B8=544 ker0, 40 (exactly one of letters0,1) give B8=766 ker4;
none gives B8<=520 with ker0, and representatives have cycle/root bound
28/37>16. Extra root-identity states are impossible for E_P=16: a
nonidentity root-trivial state is a length-1 kernel element in B8, so
Lemma19 forces E_cl>=17; if its level3 action is trivial it is a
redundant generator.

## Lemma 25 (section-subgroup stabilization criterion, 2026-12-17)
Let `S` be the active finite state set, `A` the alphabet, and
`G_n = <phi_n(s) : s in S>`. Let `T = {s|_a : s in S, a in A}` be the
set of state names that occur as first-level sections (the identity is
allowed in `T`; the subgroup below is unchanged). Define
`L_2 = <phi_2(t) : t in T> <= G_2` and
`J_2 = ker(G_2 -> G_1) = ker(G_2 -> P)` (the root-action kernel).
Then:
(i) For every `n >= 2`, every first-level section of every element of
`G_n` lies in `L_{n-1} = <phi_{n-1}(t) : t in T> <= G_{n-1}`.
Indeed this holds for state generators by definition, passes to
inverses via `(s^{-1})|_a = (s|_{sigma_s^{-1}(a)})^{-1}`, and passes to
products via the section multiplication law
`(uv)|_a = u|_{v(a)} v|_a`.
(ii) **Stabilization criterion.** If `L_2 cap J_2 = {1}`, then the level
projection kernels `J_n = ker(G_n -> G_{n-1})` are trivial for every
`n >= 3`; hence `G_n ≅ G_2` for all `n >= 2` and the automaton group is
finite (levels stabilize at level 2).
Proof. Let `g in J_3 = ker(G_3 -> G_2)`. Its root action is trivial and
each first-level section `g_a in G_2` acts trivially on depth 1, so
`g_a in J_2`; by (i) also `g_a in L_2`. Hence `g_a in L_2 cap J_2 =
{1}` for every letter `a`, and with trivial root action `g = 1` in
`G_3`. Thus `J_3 = 1` and `G_3 ≅ G_2`. For `n >= 4`, every element of
`J_n` has sections in `J_{n-1}`, so `J_{n-1} = 1` implies `J_n = 1` by
induction. QED.

This criterion is a bottom-up companion to Lemma 17: it replaces
`K_2 = 1` by the smaller condition that the **section-state subgroup**
`L_2` intersects the root kernel trivially.

### Corollary 25.1 (involutive-section / pure-V collapse)
Suppose all transition sections of all states lie in `{1, T}` for a
single state `T` whose root permutation `tau` has order 2 (thus
`T_1^2 = 1`).
- If `T_2^2 = 1` in `G_2` (the word `T^2`, length 2, lifts trivially at
  depth 2), then `L_2 = {1, T_2} ≅ C_2` maps injectively to `<tau>` via
  the root map (since `tau` has order 2 and is nontrivial), so
  `L_2 cap J_2 = {1}`; Lemma 25 gives `G_n ≅ G_2` for all `n >= 2`
  (finite stabilization at level 2).
- If `T_2^2 != 1`, then the word `T^2` of length 2 is a nonidentity
  element of `ker(G_2 -> P) cap B_2`, so Lemma 19 at level `G_2` gives
  `E_cl^{G_2}(B_8) >= E_P(B_8) + 1` (and the same via level 3). In
  particular if `E_P(B_8) = 16`, then `E_cl >= 17`.
Thus every pure-V transition family (all transition entries in
`{I, M}` with `sigma_M` an involution) is analytically excluded as a
non-finite `E_cl <= 16` candidate: either it is level-2 stabilizing
or it pays a length-2 kernel class. This closes the entire pure-V
two-state q=11 natural-module realization family (and the same
`{I,M}` families over q=9, q=5 or any involution-root action) without
case enumeration. The explicit q11 pure-V table (`A_H`, `A_M` from the
previous section) satisfies `M^2 = 1` at depth 2 and hence stabilizes at
`G_3 = G_2`, matching the GAP computation.

### Corollary 25.2 (section-state relator delay)
Assume `E_cl^{G_3}(B_8) <= E_P(B_8) + b` with `b = 16 - E_P` (in
particular the tight budget `b = 0` when `E_P = 16`). If a nonidentity
`w in L_2 cap J_2` is represented by a word in `T ∪ T^{-1}` of length
`l <= 8`, then that word represents a nonidentity kernel element of
`ker(G_3 -> P) cap B_l`, so Lemma 19 forces at least one additional
`G_3`-class in `B_8` beyond the `E_P` root classes. Consequently a
class-tight candidate (`E_cl^{G_3}(B_8) = E_P = 16`) must have
`L_2 cap J_2 = {1}` on all section-state words of length `<= 8`; any
nontrivial element of `L_2 cap J_2` must require a section-state word of
length `>= 9`. If moreover all relators of the section-state subgroup
have length `<= 8`, then `L_2 cap J_2 = {1}` and the levels stabilize by
Lemma 25. This extends Corollary 19.1 from root relators in the state
generators to relators among the section states: a non-finite
class-tight candidate must delay a **section-state** kernel relation
past radius 8. In the q11 relator-delayed `T={0}` candidate,
`L_2 = <H_2,M_2>` has `H_2^11 != 1` in `J_2` with section-state word
length 11 > 8, exactly the delayed case not removed by the tariff; its
abelianization splitting is then handled by Lemma 21.

## Lemma 26 (zero-budget word lifting, effective state and alphabet reductions, 2026-12-17)
Keep the notation of Lemma 19/25. Let `pi : G_m -> P` be the root map
and suppose `E_cl^{G_m}(B_R) = E_P(B_R)` (no class excess over the
root; in particular the tight budget `R=8`, `E_P=16`). Then:
(a) The root map is injective on `B_{floor(R/2)}(G_m)`: if two words
`u,v` of length `<= floor(R/2)` have the same image in `P`, then
`u v^{-1}` is a root relator of length `<= R`, and if it were
nonidentity in `G_m` it would be a nonidentity element of
`ker(pi) cap B_R`, contradicting Lemma 19. Hence `u=v` in `G_m` and
`pi : B_{floor(R/2)}(G_m) -> B_{floor(R/2)}(P)` is a bijection. For
`R=8`, `|B_4(G_m)| = |B_4(P)|` and every root relation of length `<= 8`
lifts to the identity in `G_m`.
(b) **State reduction.** Let `S_eff` be the reduced set of distinct
nonidentity state permutations at depth `m`. Then `pi|_{S_eff}` is
injective and avoids the identity: if `pi(s)=1` for `s in S_eff`, the
word `s` (length 1) is a nonidentity kernel element in `B_R`, impossible;
if `pi(s)=pi(t)` for distinct `s,t in S_eff`, the word `st^{-1}`
(length 2) is a nonidentity kernel element in `B_R`. Thus under the
tight budget `g_m = |S_eff|` equals the number of distinct nontrivial
root outputs and `S_eff` embeds into `P\\{1}`. With general budget
`b = 16-E_P`, each such short kernel word consumes one of the at most
`b` kernel classes in `B_8`.
(c) **Alphabet reduction.** Call a letter `a in A` inert if it is fixed
by every state root permutation `sigma_s` and every transition section
at `a` is the identity. Deleting all inert letters gives a Mealy
automaton with the same level groups `G_n` up to isomorphism (the inert
letters contribute only trivial fixed subtrees). Thus a minimal
counterexample has no inert letters. Non-inert letters can still be
many when the root action is a sparse large-orbit family (e.g. dihedral
`D_m`), so alphabet minimality alone does not bound `A`; it only removes
padding.
(d) Combining with Lemma 25: for a non-finite class-tight automaton,
`L_2 cap J_2` must be nontrivial and every nonidentity element of it
must require a section-state word of length `>= 9`. In particular the
effective section-state subgroup `L_2` and its root presentation must
have girth/relation length `> 8` on the kernel side; adding more
effective states or more preimage letters can only shrink these
relation lengths (more words of bounded length with the same root
image), so high state/alphabet counts are obstructed unless the root
action itself is sparse/conjugate-collapsed and the extra section
directions stay in `J_2` only via long relations.
This packages the rigorous part of the "higher states / more alphabets"
obstruction. What is still not proved is a universal numerical bound on
`g_3` or on effective `A`: high state count in a small saturated root
group such as `S_4` does not violate the root class budget by itself,
and large dihedral root actions keep root `E_P` bounded while raising
`A`. The remaining screen must pair (b)-(d) with the sparse large-orbit
cycle-type/abelianization splitting (Section "Alphabet-bound
refutation..." and dihedral/D11 audits) and with the class tariff for
short section-state relations; data support `g_3<=4` but a proof needs
either a bounded-presentation theorem for the section-state subgroup
or a general class-splitting bound for sparse large-orbit root families.

### Atlas / census check of the section-subgroup criterion (2026-12-17)
Using the 70 stage1-unsaturated exact cores audited in
`output/section_recursion_audit.json` (26 atlas examples + 44 canonical
small census cores; A,S pairs (3,2):51, (4,2):12, (3,4):5, (3,3):1,
(4,3):1):
- all 70 have `order2 > order1` and `order3 > order2` (non-finite level
  growth at the first two steps);
- the section-state subgroup `L_2` equals the whole level-2 group `G_2`
  in 66/70 cases; the remaining four have index 27 or 36 in `G_2`.
  Hence `L_2 cap J_2 = J_2 != 1` in all 66, so Lemma 25's stabilization
  hypothesis fails exactly as it must for genuine growth; the four
  index>1 cases still have a nontrivial section-state kernel.
- all 70 have exact `E_cl(B_8)` in 27..256, far above 16, and are
  certified by the existing orbit/cycle-type/abelianization bounds.
This confirms empirically that non-finite automata must keep a
nontrivial section-state kernel `L_2 cap J_2`, and that the lemma is a
sharp family-sieve criterion rather than an empirical accident. The
pure-V q11 natural-module family is the clean case where
`L_2=<M_2>` is a single involution, so either it injects into the root
group (stabilization) or a length-2 section word lands in `J_2` and
pays the Lemma 19 tariff.

## Further consequences of Lemma 25 (2026-12-17)
- **Corollary 25.3 (finite-image section criterion).** Since
  `L_2 cap J_2` is exactly the kernel of the root projection
  `L_2 -> P`, Lemma 25 says levels stabilize at level 2 whenever the
  depth-2 action of the section-state subgroup `L_2` maps injectively
  (equivalently isomorphically onto its root image) in `P`. This is a
  finite level-2 check for any candidate automaton: all hypotheses and
  the intersection can be computed inside the finite group `G_2`.
  It also analytically closes the two-reflection D13 finite hit
  (`X` root-only, `Y` self-sections; `T={Y}`, `root(Y)` an involution):
  `Y_2^2=1` at level 2 gives `L_2={1,Y_2}` injective into the root
  reflection subgroup, hence level-2 stabilization, matching the exact
  computation `E_cl(B_8)=13` and `G3=G2=G4=...`.
- **Twin fixed-letter alphabet compression.** Suppose two letters
  `a != b` are fixed by every state root permutation and have identical
  transition columns `(s|_a = s|_b for all states s)`. Then forgetting
  the `b`-coordinate at every level (the two subtrees have identical
  action recursively) gives an isomorphism of all level groups `G_n`.
  Thus a minimal counterexample has no twin fixed letters. If the root
  group fixes `f` letters individually, their transition columns must be
  pairwise distinct, so `f <= (|S|+1)^{|S|}` (or `<= (g_m+1)^{g_m}`
  after Lemma 14 reduction). Combined with inert-letter deletion this
  bounds the fixed-letter part of the alphabet by the effective state
  count. Moving letters can still be numerous only through genuinely
  sparse root orbits (dihedral/cyclic/affine rank-one/monomial), which
  are handled by the cycle-type/abelianization splitting and the
  short-relation tariff, not by padding compression.
- **Connection to existing sieve/quotient lemmas.** Lemmas 25-26 sit in
  Layer 2 (Mealy constraints) beside Lemmas 16-21; they do not replace
  the Layer 1 inequalities or the stage sieves. A counterexample must
  simultaneously satisfy: root-image class-poorness (Lemma 18), the
  kernel tariff (Lemma 19), short root-relator lifting (Corollary
  19.1), the abelianization invariant (Lemma 21), section-state
  relator delay (Corollary 25.2), and the zero-budget state/alphabet
  reductions (Lemma 26). The quotient-witness implication (Theorem A)
  remains a closure route: any proper quotient with `E_cl >= 17`
  kills the candidate, so a surviving counterexample must have every
  quotient class-poor (`<=16`), including the center quotient and the
  maximal-normal-chain quotients used in the stage sieves.
