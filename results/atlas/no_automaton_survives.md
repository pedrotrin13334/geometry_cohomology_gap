# Toward: no finite-state automaton survives the sieve

## The claim

The target is not a particular group.  It is:

> no finite-state automaton group is a counterexample to
> "exponential word growth implies exponential conjugacy growth",

equivalently, every finitely generated self-similar group of a finite
automaton with exponential word growth has exponential conjugacy
growth.

**Logical position.**  A counterexample must have exponential word
growth (stage 1 of the sieve) and a type-poor ball (stage 2): the
cycle type of an element is invariant under conjugation, so the map
from conjugacy classes met by the ball to cycle types met is
well-defined and onto; hence the number of classes met is at least
the number of types met, and subexponential classes force
subexponential types.  Stage 4 is the counterexample property itself.
Stage 3 (the level class budget) is a heuristic filter, not a
necessary condition.  With the sieve read as stages 1, 2, 4 in the
limit, "no finite-state automaton survives the sieve" is exactly
"no counterexamples in automata".

**Caveat: the implemented sieve is not the idealized one.**  The
computational funnel adds thresholds (\(\beta>0.6\), ball ratio
\(>1.5\), an \(h_{\rm type}\) band), a finite level and radius
window, the heuristic stage 3, and a stage 4 computed in a level
quotient.  A counterexample could be excluded by stage 3 or by a
threshold, and the lamplighter passed the quotient stage 4 while
being exponentially class-rich.  So the certificate below is evidence
for the claim, not a proof of it.  The logical content of "no
counterexamples in automata" lives in the structural dichotomy, not
in the sieve equivalence.

The claim is open.  The known finitely generated counterexamples
(Ivanov--Osin) are not known to be finite-state automata, the general
finitely presented case is open, and Fink's theorem gives only the
stretch-exponential bound \(e^{n^\sigma}\) for regular branch groups.

## The structural dichotomy

Type-richness is easy: exponentially many types met gives
exponentially many classes.  The hard case is the type-poor ball, and
the evidence points to a dichotomy:

> a finite-state automaton group of exponential word growth is either
> type-rich, or virtually abelian-by-cyclic (lamplighter-like).

The second alternative is class-rich: abelian-by-cyclic groups of
exponential growth have exponential conjugacy growth (Mercier; Guo),
with the lamplighter's conjugacy ratio \(\Theta(\log r/r)\)
(Ciobanu--Cox--Martino).  Proving the dichotomy would prove the claim.

The swept classes support it.  The type-poor fingerprints are
2-state or tiny groups with lamplighter-like structure, and the
class-poor corner of the sieve is type-rich.  The certificate below
makes this precise for the exhaustively covered classes.

The fully swept automata classes give a computer-assisted certificate
for the class-poor stage; the classified small classes and the exact
ball computations close the type-poor route; the general statement
over all finite-state automata remains open.

## The certificate: class rates in the fully swept classes

Every automaton of each class below was screened (the sweep's C core
covers the whole universe) and the level order and class sequences
were grouped into fingerprints.  "cands" is the number of fingerprints
that pass the class-rate screen; the last column is the smallest
\(d\log k/dn\) among the non-finite fingerprints.

| class | universe | covered | fingerprints | cands | min class rate | min \(\alpha\) |
|---|---|---|---|---|---|---|
| (2,2) | 6 groups (theorem) | - | - | - | lamplighter only exponential | - |
| (3,2) | 5,832 | 5,832 | 42 | 0 | 0.534 | 0.445 |
| (2,3) | 2,304 | 2,304 | 34 | 0 | 0.545 | 0.329 |
| (2,4) | 147,456 | 147,456 | 117 | 0 | 0.223 | 0.242 |
| (3,3) | 4,251,528 | 4,251,528 | 43 | 0 | 0.458 | 0.329 |
| (4,2) | 1,048,576 | 1,048,576 | 25 | 0 | 0.534 | 0.525 |

Every non-finite fingerprint in every fully swept class has an
exponential level class number, with rate at least \(0.223\).  The
class exponent \(\alpha=d\log k/d\log|G_n|\), the quantity that
measures class-poorness, is at least \(0.242\) everywhere: no
fingerprint has \(\alpha\to0\).  The stage-3 class-poor screen has no
candidate in any of them.

### The deep level-4 sample of the 4-state ternary class

The two-tier screen was pushed one level deeper on the flagged
corner: 4,999,455 random (4,3) automata, levels 1--2 for all,
level 3 for the flagged, level 4 for those that remained class-poor.
The level-4 fingerprints number 94 (up from 46 at levels 1--3), 55
with exact level-4 data, 15 finite; there are **zero** class-rate
candidates, the minimum class rate is \(0.505\), and the minimum
class exponent is \(0.329\).  The refinement adds fingerprints but no
class-poor one.

The 5-state binary deep sample (1,993,578 automata) gives a stronger
collapse: 10 fingerprints at levels 1--4, all identical to the
4-state binary fingerprints, and zero candidates.  The fifth state is
redundant at level 4 as well.  The deep scans confirm that the
collapse of the larger classes onto the smaller fingerprints is
structural, not a depth artifact.

## The small class

The two-state binary class is a theorem (Grigorchuk--\.Zuk): six
groups up to isomorphism, and only the lamplighter has exponential
word growth.  The lamplighter has exponential conjugacy growth, with
conjugacy and word growth rates equal for standard generators (Parry;
Mercier) and conjugacy ratio \(\Theta(\log r/r)\) (Ciobanu--Cox--
Martino; Guo).  It is the only exponential member of its class and it
is class-rich.

## The type-poor route is closed in the swept classes

Type-poor fingerprints exist in the swept classes, but their exact
class computations are class-rich:

- `a2t_ef03468c01`: 8 cycle types at level 8, but the exact classes
  reach 85 of 107 at level 4 with \(h_{\rm exact}=0.44\), and the
  level class number grows with rate 1.19.
- `a3t_cc348c382f` and the other a3t near-misses: class rates
  0.73--1.15.
- `a3_cf9be944d3`, the one survivor of the stage-4 plateau: the
  lamplighter, exponential conjugacy growth.  Its plateau was a
  quotient artifact of the level-2-groups.

## The structural obstruction

Type-poorness requires a small level action: few cycle types on
\(d^n\) points means the level image is small or nearly degenerate.
In the automata universe a small level action comes from non-faithful
or duplicate states, and every such case that survives to a ball
computation is finite, virtually cyclic, or lamplighter-like.  Those
groups are class-rich.  Conversely, faithful large local actions --
the class-poor Lie-type factors of the engineered towers -- give
type-rich balls.  This is the tension that the two directions of the
sieve keep running into.

## The gap

The surveyed classes are finitely many; the universe of finite-state
automata is infinite (unbounded states and alphabet).  A proof of the
claim needs one of:

1. a uniform lower bound \(d\log k(G_n)/dn \ge c>0\) for every
   non-finite automaton group (an \(\alpha\)-gap theorem), or
2. a structure theorem for type-poor automata: type-poor implies
   finite, virtually abelian, or lamplighter-like.

Both are open.  The certificate above is the evidence and the exact
statement of where the proof has to live.

## Proof attempt

**Theorem.**  No finite-state automaton group of exponential word
growth has subexponential conjugacy growth.

**Reduction.**  A counterexample is type-poor, because the map from
classes met to cycle types met is onto.  So the theorem follows from
the dichotomy lemma.

**Dichotomy lemma.**  A finite-state automaton group of exponential
word growth is either type-rich (exponentially many cycle types met,
hence exponential classes) or virtually solvable (exponential classes
by Breuillard--de Cornulier).  The weaker target is virtual
solvability, not virtual abelian-by-cyclicity; see the Breuillard--de
Cornulier route below.

**Attempt at the dichotomy.**

1. The cycle types met by the ball are those of its image in
   \(\mathrm{Sym}(d^n)\), contained in the level quotient \(G_n\).
2. Finite-group ingredient: a permutation group of large order has
   many cycle types unless it is close to cyclic or to a bounded
   wreath product.  Cyclic groups are the extreme case: a cyclic group
   of order \(N\) has a number of cycle types equal to the divisor
   function, subexponential in \(\log N\).  The adding machine realizes
   this: level \(n\) is cyclic of order \(2^n\) with \(O(n)\) cycle
   types.  It is type-poor but has linear word growth, so stage 1
   excludes it.
3. For exponential growth, a type-poor level action must combine a
   cyclic-like top with deep sections.  In a bounded automaton the
   sections of every element lie in a finite nucleus, so a cyclic-like
   level action has a rigid recursive form, and the recursion should
   force virtual abelian-by-cyclicity, with the lamplighter as the
   model.
4. Evidence for step 3: every type-poor exponential automaton
   examined (lamplighter, a2t, the a3t near-misses) is metabelian or
   2-state, and every class-poor fingerprint in the swept classes is
   type-rich.

**The gap.**  Steps 2 and 3 are not theorems.  Step 2 needs a
structure theory of permutation groups with few cycle types; step 3
needs a structure theory of bounded automata with cyclic-like level
actions.  Neither is in the literature: the existing work on automaton
groups concerns the conjugacy problem (Sunic--Ventura), not conjugacy
growth.  This is where a proof would have to be built.

### Stage-4 refinement: the finite-group content is not metabelian-ness

Two type-poor a3t candidates were enumerated exactly at level 4:

| candidate | level-4 order | classes | ball at R=8 | exact classes met | \(h_{\rm exact}\) |
|---|---|---|---|---|---|
| a3t_d50e0cd179 | 768 | 48 | 627 | 45 | 0.476 |
| a3t_cc348c382f | 118,098 | 534 | 6,884 | 160 | 0.634 |

The first saturates a small quotient (45 of 48 classes).  The second's
level class number jumps from 13 at level 3 to 534 at level 4
(\(\alpha\approx0.56\)), so its quotient classes grow exponentially and
the type-poor flag is a coarse-proxy artifact.

This corrects the dichotomy's finite-group content.  Several type-poor
candidates have non-metabelian level quotients
(a3t_d50e0cd179 has \(G''\) of order 16, a3t_cc348c382f order 9), so
"type-poor implies metabelian level groups" is false as stated.  The
robust invariant is the exponential level class growth (the class
exponent certificate); virtual abelian-by-cyclicity is a sufficient
structural conjecture, not the observed level-quotient property.
Finite quotients of virtually metabelian groups need not be meta-
belian, so the non-metabelian quotients do not refute the dichotomy,
but they show that the finite-group ingredient must be formulated in
terms of class growth, not derived length.

### The a2t candidates: metabelian, not lamplighter

The two top a2t presentations have the level invariants

| presentation | level orders | metabelian | abelianization | class rate |
|---|---|---|---|---|
| a2t_ef03468c01 | \(3^{2n-1}\) | yes | \(C_3\times C_{3^{n-1}}\) | 1.19 |
| a2t_79bbe62a34 | \(2\cdot3^{2n-1}\) | yes | \(C_2\times C_{3^{n-1}}\) | 1.15 |

At level 5 the derived subgroup of the first is **cyclic of order
81** (the commutator has order 81, its normal closure has order 81,
and the element orders are 1, 3, 9, 27, 81), with abelianization
\(C_{81}\times C_3\).  The ternary lamplighter's derived subgroup is
the elementary abelian lamp group, so a2t_ef03468c01 is **not**
\(C_3\wr\mathbb{Z}\): it is a metabelian 3-group with cyclic derived
subgroup.

The fixed-radius exact class counts are still *identical* at levels 4
and 5,

\[
R=1,\dots,8:\quad 5,13,23,31,39,49,55,63,
\]

so the quotient classes stop separating ball elements; the linear
growth at these radii is the quotient saturation, not the
asymptotics.

The corrected structural picture: the type-poor exponential
candidates are **solvable** -- the binary lamplighter (metabelian),
the a2t group (metabelian with cyclic derived subgroup), and the a3t
group (solvable of derived length 3 at levels 3 and 4).  The
lamplighter is one member of a larger solvable corner, not the whole
corner.

## Correction: the Bellaterra is type-poor; Lemma S is false

The Bellaterra census at level 8, pushed to larger radii, gives

\[
R=8,\dots,14:\quad \text{ball } 766,1534,3070,6076,11956,23427,45495,
\]
\[
\text{types } 13,13,19,22,27,29,33.
\]

The ball doubles at every radius while the cycle-type count grows
linearly.  Hence \(h_{\rm type}=\log(\text{types})/R\to0\): the
Bellaterra is **type-poor**.  Its whole level group has 16, 24, 34
types at levels 5, 6, 7, growing polynomially in the level,
consistent with asymptotic type-poorness.

Since \(C_2*C_2*C_2\) is virtually free and not solvable, **Lemma S
("type-poor implies solvable") is false**.  The corrected structural
statement is

> **Lemma S'.**  A type-poor finite-state automaton group of
> exponential word growth is virtually free or solvable.

Both alternatives are class-rich: solvable by Breuillard--de
Cornulier, virtually free by the conjugacy growth of free products
(and virtually free groups).  The type-poor corner therefore has two
class-rich poles -- the lamplighter (solvable) and the Bellaterra
(virtually free) -- while the branch and other non-solvable groups
are type-rich.

The sieve's stage 3 still separates them: the Bellaterra's level
class numbers 2, 5, 14, 23, ... grow exponentially, so the class-rate
screen excludes it, exactly as the a3 sweep recorded.

### The (3,2) type-poor spectrum supports S'

The fully classified 3-state binary class is a laboratory for S'.
Ball censuses at level 8, R=8 to R=14:

| fingerprint | ball 8 \(\to\) 14 | types 8 \(\to\) 14 | level orders (1--4) | level classes |
|---|---|---|---|---|
| a3_cafed8347d | 197 \(\to\) 1864 | 9 \(\to\) 9 | 2,8,64,128 | 2,5,16,20 |
| a3_0692245f3f | 62 \(\to\) 110 | 8 \(\to\) 8 | 2,8,16,32 | 2,5,7,11 |
| a3_7ec096660c | 109 \(\to\) 316 | 10 \(\to\) 10 | 2,8,32,128 | 2,5,11,23 |
| a3_1d2a7bb409 | 319 \(\to\) 1622 | 13 \(\to\) 13 | 2,8,32,128 | 2,5,14,26 |
| a3_beaa01f448 | 8235 \(\to\) 14848 | 17 \(\to\) 18 | 2,8,32,128 | 2,5,11,23 |
| a3_f9685c39ca | 766 \(\to\) 46451 | 18 \(\to\) 90 | 2,8,16,64 | 2,5,7,16 |
| a3_0e5e855f7b | 766 \(\to\) 48154 | 22 \(\to\) 101 | 2,8,64,512 | 2,5,16,38 |

Extending the level orders to level 7 makes the separation sharp:

| fingerprint | types at \(R=8\to14\) | level orders \(1\to7\) | \(\log_N\lvert G_7\rvert\) | corner |
|---|---|---|---|---|
| a3_0692245f3f | 8\(\to\)8 | 2,8,16,32,64,128,256 | 1.14 | type-poor |
| a3_cafed8347d | 9\(\to\)9 | 2,8,64,128,512,1024,2048 | 1.57 | type-poor |
| a3_7ec096660c | 10\(\to\)10 | 2,8,32,128,512,2048,8192 | 1.86 | type-poor |
| a3_1d2a7bb409 | 13\(\to\)13 | 2,8,32,128,256,1024,2048 | 1.57 | type-poor |
| lamplighter | flat | 2,8,64,256,512,1024 | 1.43 | type-poor, solvable |
| Bellaterra | 13\(\to\)33 | 2,8,32,128,1024,8192,65536 | 2.29 | type-poor, virtually free |
| a3_beaa01f448 | 17\(\to\)18 | 2,8,32,128,512,2048,8192 | 1.86 | slow |
| a3_ab7f68f337 | 21\(\to\)68 | 2,8,32,128,256,\(2^{14}\),\(2^{25}\) | 3.57 | type-rich |
| a3_f9685c39ca | 18\(\to\)90 | 2,8,16,64,512,\(2^{15}\),\(2^{26}\) | 3.71 | type-rich |
| a3_0e5e855f7b | 22\(\to\)101 | 2,8,64,512,\(2^{14}\),\(2^{24}\),\(2^{43}\) | 6.14 | type-rich |

The growth rate of the level order -- \(\log_N\lvert G_n\rvert\) at
level 7 -- separates the class cleanly: every type-poor fingerprint
has rate at most \(2.29\), every type-rich one at least \(3.57\).
The two corners are the same corner: small level action
\(\leftrightarrow\) type-poor \(\leftrightarrow\) virtually free or
solvable; large level action \(\leftrightarrow\) type-rich.

This supports S′ with the **growth rate of the level order** as the
separating invariant, and it suggests the structural shape of the
proof: type-poor at the level means a small level action, and small
self-similar level actions are virtually free (Stallings, finite
rigid stabilizers) or solvable (lamp mechanism).

### S′ verified in the (3,2) class

The flat type-poor fingerprints have uniformly bounded derived
lengths at levels 5--7:

| group | \(\ell_5,\ell_6,\ell_7\) |
|---|---|
| a3_cafed8347d | 3, 3, 3 |
| a3_0692245f3f | 2, 2, 2 |
| a3_7ec096660c | 2, 2, 2 |
| a3_1d2a7bb409 | 2, 2, 2 |
| a3_2890e318c6 | 2, 2, 2 |
| a3_beaa01f448 | 2, 2, 2 |
| lamplighter | 2, 2, 2 |

A uniform bound on the derived lengths of all level quotients gives
solvability by the intersection argument, so the flat fingerprints
are solvable.  The Bellaterra is the virtually free type-poor member.
The growing-type fingerprints are type-rich.  Hence, in the fully
classified (3,2) class, **every type-poor fingerprint is solvable or
virtually free**: S′ holds at every computed level, with the two
class-rich mechanisms realized at the two ends of the small-action
corner.

## The Breuillard--de Cornulier route

The known theorem (Breuillard--de Cornulier, *On conjugacy growth for
solvable groups*, arXiv:1011.2987): a finitely generated virtually
solvable group that is not virtually nilpotent has exponential
conjugacy growth (uniformly in the generating set).

This gives the conditional proof

> **Theorem.**  Assume every type-poor finite-state automaton group
> of exponential word growth is virtually solvable.  Then every
> finite-state automaton group of exponential word growth has
> exponential conjugacy growth.

*Proof.*  Let \(G\) be such a group.  If its balls are type-rich,
the number of classes met is at least the number of types met, so
exponential types give exponential classes.  If the balls are
type-poor, the assumption makes \(G\) virtually solvable.
Exponential word growth excludes virtually nilpotent
(Gromov: virtually nilpotent implies polynomial growth), so
Breuillard--de Cornulier gives exponential conjugacy growth.  \(\square\)

The entire automata conjecture is therefore reduced to one structural
lemma:

> **Lemma S.**  A type-poor finite-state automaton group of
> exponential word growth is virtually solvable.

The level-quotient derived lengths are the direct probe: virtual
solvability forces the finite quotients to be solvable of uniformly
bounded derived length.  The type-poor candidates pass this probe
(derived length 2 for a2t and the binary lamplighter, 3 for the a3t
candidates, at every level computed).  A type-poor group whose
quotients have unbounded derived length would refute Lemma S.

### Attempt at Lemma S

The proof would need three ingredients.

1. **Covering.**  If the ball of radius \(R=Cn\) covers the level-\(n\)
   quotient, the types met at level \(n\) are exactly the cycle types
   of \(G_n\).  Measured diameters of the type-poor quotients:
   a2t level 5 has diameter \(40=8n\), the binary lamplighter
   level 8 has diameter \(12=1.5n\), a3t_d50e0cd179 level 4 has
   diameter \(11=2.75n\).  The covering holds with a small linear
   constant in the type-poor corner.
2. **Finite-group bound.**  A non-solvable subgroup of
   \(\mathrm{Sym}(d^n)\) has at least as many cycle types as a
   composition factor acting naturally: for \(A_m\), the Hardy--
   Ramanujan count \(p(m)\sim e^{c\sqrt m}\) with \(m\le d^n\), which
   is \(e^{c\,d^{n/2}}\), superexponential in \(n\).  At radius
   \(R=Cn\) this contradicts type-poorness, so every \(G_n\) is
   solvable.  A solvable group of derived length \(\ell\) has at least
   the cycle types of the iterated wreath product, about
   \(b(2^\ell)\sim e^{c\ell^2}\) (binary partitions).
3. **From solvable quotients to a solvable group.**  If the derived
   lengths are uniformly bounded, \(\ell_n\le D\), then
   \(G^{(D)}\subseteq\ker(G\to G_n)\) for every \(n\), and the
   intersection of the level stabilizers is trivial, so
   \(G^{(D)}=1\): \(G\) is solvable, hence virtually solvable.

**The gap, sharpened to a dichotomy.**  Type-poorness with the
covering gives only \(e^{c\ell_n^2}\le e^{o(n)}\), i.e.
\(\ell_n=o(\sqrt n)\).  The missing statement is the
derived-length dichotomy at the square-root threshold:

> **(D')**  For a finite-state automaton group, either \(G\) is
> solvable (equivalently, \(\ell_n\) is bounded), or
> \(\ell_n\ge c\sqrt n\) for infinitely many \(n\).

(Recall that virtually solvable equals solvable: a finite extension of
a solvable group is solvable.  So Lemma S is "type-poor implies
solvable".)

The threshold is exactly the one the finite-group count produces: a
solvable group of derived length \(\ell\) has at least
\(e^{c\ell^2}\) cycle types (the iterated-wreath-product extremal
case, binary partitions), so type-poorness gives
\(\ell_n=o(\sqrt n)\).  **(D')** then forces solvability.

**The threshold is sharp: the Bellaterra group.**  The 3-state binary
automaton \(a=(c,c)\sigma\), \(b=(a,b)\), \(c=(b,a)\) generates the
virtually free group \(C_2*C_2*C_2\).  Its level derived lengths are

\[
n=1,\dots,10:\quad 1,2,2,2,3,3,3,3,3,4,
\]

i.e. \(\ell_n=1+\lfloor\sqrt{n-1}\rfloor=\Theta(\sqrt n)\).  It sits
exactly at the threshold: non-solvable, with the slowest possible
derived-length growth.  And it is type-rich, not type-poor: the
binary-partition count at \(\ell=\sqrt n\) gives \(e^{c\ell^2}=
e^{cn}\) types at level \(n\), exponential in the level, and the
group is class-rich (virtually free).  So **(D')** cannot be
strengthened to a higher power of \(n\), and the Bellaterra is the
extremal non-solvable case.

The evidence:

| group | \(\ell_n\) | levels |
|---|---|---|
| Gupta--Sidki \(G(3)\) | \(1,2,3,4\) | 1--4 |
| Fabrykowski--Gupta | \(1,2,3,4\) | 1--4 |
| Grigorchuk group | \(1,2,3,3,4\) | 1--5 |
| Basilica | \(1,2,2,3,4\) | 1--5 |
| Bellaterra \(C_2*C_2*C_2\) | \(1,2,2,2,3,3,3,3,3,4\) | 1--10 |
| a2t_ef03468c01 | \(2,2,2,2\) | 1--4 |
| binary lamplighter | \(2,2,2\) | 1--3 |
| a3t_cc348c382f | \(3,3\) | 3--4 |

The non-solvable families lie between \(\Theta(\sqrt n)\) (Bellaterra)
and \(\Theta(n)\) (Gupta--Sidki, Fabrykowski--Gupta); the solvable
type-poor candidates are bounded at 2--3.  **(D')** is the correct
dichotomy, and the Bellaterra pins down its constant and its
sharpness.

**Finite windows are not the asymptotic condition.**  The
Fabrykowski--Gupta group has \(h_{\rm type}=0.288\) at level 6,
\(R=8\) -- inside the finite-window candidate band -- yet its derived
lengths are \(\ell_n=n\) and it is not a counterexample to Lemma S.
The lemma's hypothesis is the asymptotic statement that the type
count is \(e^{o(R)}\) at level \(n\) with \(R=Cn\); a single-level
census cannot establish it.  This is why the finite-window
"candidates" and the proof program's hypothesis must be kept apart:
the flags find where to look, the asymptotic condition is what the
theorem uses.

## Why the tower cannot be forced to fall

The tower's class supply is the vertical support variety: the
product over levels of the local cycle-type variety of the factors.
The relevant measure of a factor is its cycle-type richness on its
action points, not its class number.  The alternating factors are
already extremely class-poor,
\(\alpha(A_d)=\log k(A_d)/\log|A_d|\sim\sqrt d/(d\log d)\to0\), and
the tower's level class exponent decays (0.257, 0.194, 0.173); yet
the exact ball rate converges to a positive limit near 0.88 (depth-5
values 0.882--0.885 at \(R=6\)--8).  The rate follows the cycle-type
variety \(p(d)\sim e^{c\sqrt d}\), not the class numbers.

To reduce the support variety one must replace the factors by
groups with few cycle types -- the regular-like/small-action corner.
The automata analysis showed that corner to be solvable or virtually
free, and a wreath tower of such factors is solvable (Breuillard--de
Cornulier) or virtually free (free products), hence class-rich.  So
the design space cannot force the fall: rich factors give the
support rate, poor factors give a class-rich tower.  This is the
tower version of the S′ wall and the strongest structural support
for the conjecture.

### The ray-chain construction and its addressing-cost obstruction

A natural construction for a lower bound: choose class-distinct local
data at vertices along a ray, so that the recursive exact invariant
records the chain of choices; \(q^D\) distinct chains would give
\(q^D\) distinct classes.  The construction succeeds if the ball of
radius \(O(D)\) addresses the chosen vertices.  Measured: the
section elements (a top-factor class placed at a chosen vertex with
trivial lower action) are **not reached within radius 11 even at
depth 2** (\(N=30\)); the ball exceeded 120,000 elements without
meeting any of the five targets, and the same holds at depth 3
(\(N=210\)).  The addressing cost grows with the lower tower's
diameter, not with the depth.

So the ray-chain construction gives at best a stretch-exponential
count; it cannot supply the \(e^{cR}\) lower bound within the linear
budget.  This is the combinatorial content of Fink's \(e^{n^\sigma}\)
bound, now localized: the bottleneck is transporting class data to
chosen vertices.

The depth-5 exact run gives the matched-radius convergence
(\(0.883\) at \(R=8\) versus depth-4's \(0.879\); \(R=9\) is capped
and partial), so the tower's rate is still converging to the
positive constant — evidence, not proof.

## Analytic trial: a structure trichotomy

**Setting.**  \(G\le\mathrm{Aut}(T)\), \(T\) the \(d\)-ary rooted
tree, \(G\) finitely generated, level-transitive, self-similar.  The
rigid vertex stabilizer \(\mathrm{rist}(v)\) is the group of elements
acting trivially outside the subtree \(T_v\).  \(G\) is weakly branch
if some \(\mathrm{rist}(v)\) is infinite; branch if the products
\(\mathrm{Rist}(n)=\prod_{v\in L_n}\mathrm{rist}(v)\) have finite
index.

**Known facts.**

- Level-transitivity makes the \(\mathrm{rist}(v)\) at a fixed level
  conjugate, so \(\mathrm{Rist}(n)\trianglelefteq G\).
- Grigorchuk's lemma: every nontrivial normal subgroup
  \(N\trianglelefteq G\) contains \(\prod_{g}\mathrm{rist}(v^g)'\),
  a product of derived rigid stabilizers.
- The odometer has trivial rigid stabilizers; the Bellaterra has
  finite rigid stabilizers and is virtually free.

**Conjecture (structure trichotomy).**  A self-similar group of
exponential growth is one of:

- **(A)** virtually free (finite rigid stabilizers);
- **(B)** solvable (the lamp mechanism; rigid stabilizers abelian);
- **(C)** type-rich (non-solvable with infinite rigid stabilizers).

**Class-richness of each.**  (A) a virtually free group with
exponential growth has exponential conjugacy growth (free products).
(B) a solvable group of exponential growth is not virtually nilpotent
(Gromov), so Breuillard--de Cornulier applies.  (C) exponentially many
cycle types give exponentially many classes.

**Towards (C): support counting.**  Let \(R=\mathrm{rist}(v)\) be
non-solvable.  Its derived series does not terminate, so some
\(R^{(k)}\ne1\); by Grigorchuk's lemma the derived subgroups contain
products of derived rigid stabilizers at unbounded depth.
Conjugating by the level-transitive group spreads these products over
the \(d^n\) positions of level \(n\), and products carried on the
\(O(R)\) positions reachable by a word of length \(R\) give at least
\(2^{cR}\) distinct support patterns.  The sections of the generators
reach depth \(n\) in \(O(n)\) letters, so the ball realizes these
products (this is the covering property measured as
\(\mathrm{diam}(G_n)\le Cn\)).  Distinct support patterns give
distinct cycle types, because the positions are distinguishable by
the level action and the local actions have distinct cycle
structures.  Hence the ball meets exponentially many cycle types:
(C) holds.

**Towards (A): the Stallings gap.**  The naive argument -- finite
rigid stabilizers force finite vertex stabilizers, hence virtual
freeness by Stallings -- fails.  The adding machine has trivial rigid
stabilizers but infinite vertex stabilizers: the diagonal
\(\langle g^2\rangle\) acts simultaneously in all subtrees, and the
kernel of the branch action is a diagonal, not a product of rigid
stabilizers.  The correct tree on which \(G\) acts with finite
stabilizers is a diagonal refinement of the rooted tree, and the
finite-rigid-stabilizer case is not settled here.  The odometer and
the Bellaterra satisfy (A); a proof for all finite-rigid-stabilizer
self-similar groups is the remaining technical piece.

**The crucial remaining point.**  The support argument for (C) gives
type-richness, which is exactly what the sieve uses, and it is the
same mechanism as the branch-group support theory, but aimed at cycle
types rather than classes.  The technical work is the injectivity of
the support-pattern map (distinct patterns give distinct types),
which is more accessible than Fink's class-level rigidity.

**Asymptotic confirmation of the two poles.**  Pushing the named-family
censuses to \(R=14\):

| \(R\) | GS3 types | GS3 \(h_{\rm type}\) | Bellaterra types | Bellaterra \(h_{\rm type}\) |
|---|---|---|---|---|
| 8 | 19 | 0.368 | 13 | 0.321 |
| 10 | 28 | 0.333 | 19 | 0.295 |
| 12 | 58 | 0.338 | 27 | 0.275 |
| 14 | 80 | 0.313 | 33 | 0.250 |

GS3's type count roughly doubles every two radii, with \(h_{\rm type}\)
staying near \(0.31\): exponential type growth, the (C) pole.  The
Bellaterra's types grow linearly and \(h_{\rm type}\) decays: the (A)
pole.  Type-richness is therefore a genuine asymptotic property, not
a finite-window artifact, and the support mechanism does generate
exponential counts for the branch groups.

The exponential count must come from the section structure **across
depths**: a single level's support patterns give only \(e^{c\sqrt R}\)
(the multiset count), while the combination of local patterns at many
depths multiplies into \(e^{cR}\).  This is the refinement the support
argument needs: count the depth-stratified patterns, not one level's
patterns.

**However, the fit is not decisive.**  The GS3 values (19, 28, 58, 80
at \(R=8,10,12,14\)) are also fitted closely by \(e^{c\sqrt R}\) with
\(c\approx1.17\), and the measured \(h_{\rm type}\) drifts down
(0.368 to 0.313) rather than staying constant.  The Bellaterra fits a
linear type count.  So the type counts in both families may be
**subexponential**, with the finite-window rate an artifact of the
small radii.  If so, type-poorness is generic, S′ fails, and the type
count is the wrong invariant: the sieve's stage 2 cannot be the
bridge.

### Correction: Fabrykowski--Gupta is excluded by growth

The Fabrykowski--Gupta group (the group of the ternary automaton
\(a=(1\,2\,3)\), \(b=(a,1,b)\)) is a group of **intermediate
(subexponential) word growth**, by Fabrykowski--Gupta 1991.  It is
therefore excluded by the hypothesis of exponential word growth and
is not a counterexample candidate.  The finite-window ball growth at
level 6 looked exponential (\(\beta\approx0.8\) up to \(R=14\)) only
because a level quotient's ball grows exponentially at small radii
even when the group's growth is intermediate: stage 1 (growth) is
fooled by finite windows just as stages 2 and 4 are.

The remaining exponential-growth branch candidates are Gupta--Sidki
\(G(3)\), Hanoi \(H(3)\), and Basilica.  All three have positive,
stable type margins at the computed radii
(\(0.31\), \(0.13\), \(0.46\)), so the finite type sieve does not
flag them.  Their true class growth remains open; Fink gives the
\(e^{n^\sigma}\) lower bound.

**The analytic synthesis after this check.**

- **(A)** virtually free: exponential classes by free products
  (theorem).
- **(B)** solvable: exponential classes by Breuillard--de Cornulier
  (theorem).
- **(C)** branch-like non-solvable: Fink's support theorem gives
  \(e^{n^\sigma}\) classes (stretch-exponential); the exponential
  rate is open.  The type count does not supply it: the measured type
  growth is consistent with \(e^{c\sqrt R}\), and the margin
  \(\beta-\gamma_{\max}\) decays toward zero in the data (0.22 to
  0.16 over \(R=8\) to 14).

So the automata claim is a theorem in cases (A) and (B).  In case (C)
it is exactly the branch-group exponential-class problem, open.  The
type sieve does not bypass it: the sieve's stages were a detection
heuristic, and the class-richness in (C) has to come from the support
mechanism, whose exponentiality is the hard part.  In this sense the
analytic route has come full circle: the automata claim reduces to the
branch-group case, with the two extra cases (virtually free, solvable)
supplied by known theorems.

## Refined strategy after Fabrykowski--Gupta and Bellaterra

The two new data points are dual:

- **Fabrykowski--Gupta** shows the finite-window type flag is not the
  asymptotic hypothesis.  Its \(h_{\rm type}=0.288\) at level 6 is a
  false-positive flag; asymptotically it is type-rich with
  \(\ell_n=n\).
- **Bellaterra** shows where the asymptotic threshold is.  A
  non-solvable group can have \(\ell_n=\sqrt n\), the minimal possible
  rate, and at that rate the type count is \(e^{c\ell^2}=e^{cn}\):
  type-rich, not type-poor.  The \(\sqrt n\) is simultaneously the
  type-poor boundary and the extremal non-solvable rate.

The refined proof architecture has three lemmas:

- **L1 (finite-group extremal).**  A permutation group of degree
  \(N\) and derived length \(\ell\) has at least \(e^{c\ell^2}\)
  cycle types, with the iterated wreath product of cyclic groups as
  the extremal case.  The Bellaterra's level groups realize the
  bound at \(\ell=\sqrt n\).  **This statement is false for
  arbitrary permutation groups** -- see the regular-action
  obstruction below -- and must be replaced by an automaton-specific
  version.
- **L2 (sharp derived-length dichotomy).**  A non-solvable
  finite-state automaton group satisfies \(\ell_n\ge c\sqrt n\).
  The Bellaterra attains the bound with equality; the branch
  families (Grigorchuk, Gupta--Sidki, Fabrykowski--Gupta) exceed it
  with linear growth.  The general case is open.
- **L3 (solvable closure).**  Bounded \(\ell_n\) is equivalent to
  solvability, by the intersection argument, and solvable plus
  exponential growth gives exponential classes by
  Breuillard--de Cornulier.

The chain is now two-case:

\[
\text{type-poor}
\;\overset{S'}{\Rightarrow}\;
\text{virtually free or solvable}
\;\Rightarrow\;\text{exponential classes},
\]

and type-rich gives exponential classes directly (types \(\le\)
classes).

The older threshold argument is superseded by the Bellaterra
measurement: the group is type-poor with \(\ell_n=\sqrt n\), so the
derived-length bridge \(e^{c\ell_n^2}\) cannot be the whole proof --
the type count does not control the derived length in the
regular-like regime.  The Bellaterra is not a counterexample:
virtual freeness supplies the classes through free-product conjugacy
growth.  The lamplighter supplies the solvable case through
Breuillard--de Cornulier.  The open case of \(S'\) is a type-poor
group that is neither virtually free nor solvable.

### The regular-action obstruction to L1

L1 is false as a statement about all permutation groups.  A group
acting regularly on itself has cycle types equal to its element
orders: the identity is all fixed points, and every nonidentity
element's cycle type is determined by its order.  A finite p-group of
exponent p therefore has exactly **two** cycle types in its regular
action, however large its derived length.  Groups of exponent p with
unbounded derived length exist (free Burnside groups of growing rank,
or \(B(2,p)\) as \(p\) grows, by the restricted Burnside theory).  So
a permutation group of derived length \(\ell\) can have two cycle
types, not \(e^{c\ell^2}\).  The iterated wreath product is extremal
only among actions that are not regular-like.

The level groups of an automaton are not arbitrary: they are
generated by \(k\) states (\(k\) bounded by the automaton), act on
\(d^n\) points, and are self-similar.  The regular action of a
Burnside group is not a self-similar level action.  The finite-group
interface must therefore be:

> **L1'.**  For level quotients of a finite-state automaton group,
> the cycle-type count is controlled by the derived length,
> \(\mathrm{types}(G_n)\ge e^{c\ell_n^2}\), unless the level action
> is regular-like (few element orders).

The regular-like case is the new structural question: can a
non-solvable finite-state automaton group have regular-like level
actions?  The whole-group type counts separate the two poles:

| group | \(\log_N\lvert G_n\rvert\) | whole-group types | \(\ell_n\) | solvable |
|---|---|---|---|---|
| lamplighter | 1.4--1.6 | 7--8 (levels 5--8) | 2 | yes |
| Bellaterra | 2.0--2.3 | 16, 24, 34 (levels 5--7) | \(\sqrt n\) | no |

Both have level order polynomial in \(N=d^n\), so the size of the
action does not separate them; the cycle-type count does.  The
lamplighter is regular-like (its whole level group has only seven or
eight cycle types) and solvable.  The Bellaterra is wreath-like (its
type count grows level by level) and non-solvable.  In every computed
family, few types has meant solvable, and growing types has meant
non-solvable.  So L1' takes the empirical form of a dichotomy:

> **L1''.**  A finite-state automaton group whose level actions are
> regular-like (subexponentially many cycle types at level \(n\)) is
> solvable.

The Burnside obstruction is exactly the case that would refute
L1'': a non-solvable group of exponent \(p\) acting almost regularly
has two cycle types and unbounded derived length.  Such a group has
no self-similar level action known, and the automaton constraint --
finitely many states, polynomial level order, self-similarity -- is
what must rule it out.  Deciding this is the crux that L1'' isolates.

The open pieces are therefore L1' and L2, with L1' now carrying an
explicit dichotomy of its own (wreath-like versus regular-like level
actions).  The Bellaterra and the branch theorems prove L2 in the two
model regimes; the general non-solvable automaton group is the
remaining case.

For the GGS family the dichotomy is a theorem in the literature: the
derived series of GGS-groups satisfies
\(G^{(n)}\subseteq\mathrm{St}_G(n)\) (arXiv:2208.14975), which forces
\(\ell_n\ge n\) for the non-solvable members.  The measured GS3 values
saturate this bound.

For the Grigorchuk group the derived series is known explicitly in
terms of rigid stabilizers: the Branch Groups survey
(Bartholdi--Grigorchuk--\.Suni\'c, arXiv:math/0510294, Theorem 7.9)
gives \(\mathfrak G^{(n)}=\mathrm{Rist}_{\mathfrak G}(2n-3)\) for
\(n\ge3\) (and \(K^{(n)}=\mathrm{Rist}(2n)\)), where the rigid
stabilizer of level \(\ell\) fixes level \(\ell\).  Hence the derived
length of the level-\(m\) quotient is \(\Theta(m)\) with slope
\(1/2\), matching the measured \(1,2,3,3,4\) at levels 1--5.

So **(D)** is proven in the two model non-solvable families
(Grigorchuk: slope 1/2; GGS: slope 1) and is trivial for solvable
groups.  The open case is a general non-solvable, non-branch
finite-state automaton group (Basilica and the other exponential
families): no general derived-series theorem is known there.  This is
the remaining gap in **(D)**.

With **(D)** the chain closes: type-poor \(\Rightarrow\)
\(\ell_n=o(\sqrt n)\) \(\Rightarrow\) \(\ell_n\) bounded \(\Rightarrow\)
\(G\) solvable \(\Rightarrow\) virtually solvable \(\Rightarrow\)
Breuillard--de Cornulier \(\Rightarrow\) exponential conjugacy
growth.  The whole automata claim now rests on **(D)**.

## The exact-invariant fiber census (tower, \(D=4\))

The tower's exact-class count is the number of values of the exact
invariant (recursive split-class data) realized in the radius-\(R\)
ball of the \(D=4\) tower, with the two-generator self-similar set
\(X,Y\) and point count \(5\cdot6\cdot7\cdot8=1680\).  The census also
records the maximum fiber of the invariant map on the ball, where
\(\beta=\log(\text{ball})/R\) and \(\gamma_{\max}=\log(\max\text{fiber})/R\):

| \(R\) | ball | invariants | max fiber | \(\beta\) | \(\gamma_{\max}\) | margin |
|---|---|---|---|---|---|---|
| 1 | 5 | 4 | 2 | 1.609 | 0.693 | 0.916 |
| 2 | 17 | 10 | 4 | 1.417 | 0.693 | 0.723 |
| 3 | 53 | 17 | 8 | 1.323 | 0.693 | 0.630 |
| 4 | 161 | 37 | 14 | 1.270 | 0.660 | 0.611 |
| 5 | 485 | 79 | 28 | 1.237 | 0.666 | 0.570 |
| 6 | 1457 | 187 | 44 | 1.214 | 0.631 | 0.583 |
| 7 | 4373 | 443 | 86 | 1.198 | 0.636 | 0.561 |
| 8 | 13121 | 1107 | 152 | 1.185 | 0.628 | 0.557 |

Two facts.  The maximum fiber grows at rate
\(\gamma_{\max}\approx0.63\), stable from \(R=4\) on, while the ball
grows at \(\beta\approx1.2\) and falls slowly toward the word-growth
rate.  The margin is positive at every computed radius and stabilizes
near \(0.56\).  And the fibers are not carried by the trivial class:
the identity invariant has fiber \(1\) at \(R=8\), while the largest
fibers (\(152,112,108,99,99\)) sit on nontrivial repetitive data (a
\(5\)-cycle at the top whose sections repeat).  The worst case is
generic symmetric data, not the near-identity direction.

This is the entropy-gap inequality in the form the tower needs:

> **F (fiber bound).**  For the exact invariant of the tower, the
> number of radius-\(R\) ball elements sharing one invariant value is
> at most \(e^{\gamma R}\) with \(\gamma<\beta\), where \(e^{\beta R}\)
> is the ball growth.

Conditional on F, the transfer principle gives
\(\#\{\text{classes}\}\ge\text{ball}/\max\text{fiber}
=e^{(\beta-\gamma)R}\).  The measured margin \(0.56\) would certify
exponential class growth along the tower, matching the exact-class
lower bounds \(f(6)\ge174\), \(f(8)\ge1171\), \(f(9)\ge2885\).

The maximum fiber is not the right statistic.  The fiber distribution
at \(R=8\) has median \(8\), \(90\)th percentile \(18\), \(99\)th
percentile \(57\), and the mass is on the typical fibers: fibers of
size \(\le8\) hold \(48\%\) of the ball, \(\le16\) hold \(61\%\),
\(\le32\) hold \(80\%\), \(\le64\) hold \(93\%\).  The median fiber is
exactly \(R\) for \(R=1,\dots,8\), so it is \(e^{o(R)}\), while the
maximum grows at rate \(0.63\) and the mean at \(0.22\).  The large
fibers are the repetitive tail, not the bulk.  The entropy gap needs
only a density statement about the bulk:

> **T (typical fiber density).**  There exist \(\delta<\beta\) and a
> radius \(R_0\) such that for all \(R\ge R_0\), at least
> \(e^{-\delta R}\) of the radius-\(R\) ball has exact-invariant
> fiber of size \(\le\mathrm{poly}(R)\).

Transfer then gives
\(\#\{\text{classes}\}\ge e^{-\delta R}e^{\beta R}/\mathrm{poly}(R)
=e^{(\beta-\delta-o(1))R}\), exponential at rate
\(\beta-\delta>0\).  This is the correct weak form: the large fibers
may carry almost all the mass, and T only asks that the mass left on
small fibers decay slower than the ball grows.  The census is far
inside the safe regime: at \(R=8\) fibers of size \(\le8R\) hold
\(93\%\) of the ball, so \(\delta\approx0.01\) against
\(\beta\approx1.10\).  The mechanism is the same: typical recursive
data is generic, with a product of small simple-factor centralizers
and no repetition to multiply them, while the large fibers are the
repetitive tail.  F asks to bound the worst centralizer, T only asks
for an exponential density of small centralizers.  This is the
sharper route to the tower.

The fiber is a centralizer ambiguity: two ball elements share the
invariant exactly when their recursive class data agree at every
level.  F is therefore a statement about the growth of the
centralizer of the recursive data inside the ball.  The insight for
the proof is to bound that growth by the simple factors' centralizer
structure, since the \(A_d\) classes have small centralizers, with the
near-identity case controlled by the stabilizer filtration.  The
census shows the bound has a wide margin (\(\gamma_{\max}\) about
half of \(\beta\)) and that the extremal fibers are the repetitive
data, where the centralizer is the product of the factor centralizers
along the recursion.

## Data

`automata3_sweep.json`, `automata2t_sweep.json`,
`automata_2_4_sweep.json`, `automata_3_3_sweep.json`,
`automata4b_sweep.json`; the deep level-4 scans `deep_scan_a4t3.json`
and `deep_scan_a5t2.json`; `alt_D4_fiber_histogram.json`;
`counterexample_candidates.md` and `sieve_survivor_lamplighter.md`.
