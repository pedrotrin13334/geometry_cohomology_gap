# The sieve in larger automata classes

The classified classes are exhausted: 2-state binary gives six groups
(Grigorchuk--\.Zuk) and 3-state binary gives 122 groups (Bondarenko et
al.).  The next classes are not classified: 5-state binary has
\(50^5=312.5\)M automata, 4-state ternary has \(384^4\approx2.2\times
10^{10}\).  This note records the screen and its optimization.

## The 5-state binary pilot collapses onto the 4-state fingerprints

A random sample of 200,000 of the 312,500,000 five-state binary
automata was screened at levels 1--3 with the C core.  The 38
fingerprints are the 25 already found in the exhaustive 4-state binary
sweep, with identical hashes and level order/class sequences, plus a
handful of sampling-duplication artifacts.  The dominant fingerprint,
covering 62% of the sample, has level sequence
\((2,2),(8,5),(128,20)\), exactly the dominant 4-state fingerprint.

Adding a fifth state does not enrich the level-1--3 fingerprint
variety: the extra generator is usually redundant at this depth.  The
pilot sampled with replacement, so repeated draws doubled some level
rows; the dominant class is unaffected, and the fixed sampler
(`sample_scan_c.py`) deduplicates.

## Optimization

The exact order/class enumeration at level 3 dominates the cost, and
its price is set by the order cap, not the class cap.  300 automata of
the 4-state ternary class:

| caps (order, class) | level 2 | level 3 |
|---|---|---|
| \(10^6,10^6\) | 0.02 s | 24.5 s |
| \(10^5,2000\) | 0.02 s | 1.7 s |
| \(10^4,500\) | 0.02 s | 0.08 s |

Moreover, most random automata are class-rich already at levels 1--2.
A two-tier screen -- levels 1--2 with tight caps for every automaton,
then level 3 only for the automata whose level-1--2 class rate is
\(\le0.8\) or decaying -- flags only 13 of 2,000 automata (0.65%) and
costs about 0.1 ms per automaton.  At that price a five-million
sample of the \(2.2\times10^{10}\) class is minutes, not hours.

## The main run: no new fingerprints

`sample_scan_c.py` screened 5,000,000 random 4-state ternary automata
(seed 4, 4,999,455 after deduplication) with the two-tier scheme:
levels 1--2 at caps \((10^5,2000)\) for all, level 3 at the same caps
for the flagged subset.  The run took 577 s and produced 46
fingerprints and **zero** class-rate candidates.

All 46 fingerprints are the already-known a3t/a4b fingerprints: the
hashes and the level order/class sequences coincide with the ones from
the smaller classes.  The 4-state ternary class does not add a new
level-1--3 fingerprint in a five-million sample.  The extra state and
the ternary alphabet are redundant at this depth, just as the fifth
binary state was.

## The level-4 deep scan

The flagged corner was then pushed to level 4: levels 1--2 for all
5,000,000 automata, level 3 for the flagged, level 4 for those that
remained class-poor after level 3.  The run took 733 s and produced
94 fingerprints at levels 1--4 (up from 46 at levels 1--3), of which
55 have exact level-4 data and 15 are finite.  There are still **zero
class-rate candidates**: the minimum class rate is \(0.505\) and the
minimum class exponent is \(0.329\).  The deeper look adds
fingerprints but no class-poor one; the collapse is not a depth
artifact at level 4.

The 5-state binary deep sample tells the same story more sharply:
1,993,578 random automata give only 10 fingerprints at levels 1--4,
all identical to the 4-state binary fingerprints, with zero
candidates.  The fifth state is redundant at level 4 too.  The
collapse of the larger classes onto the smaller fingerprints is
structural at the accessible depths.

## Ball census of the type-poor representatives

The twelve lowest-class-rate representatives were censused at level 5
(`sample_a4t3_m5` in `ball_census`).  Several generate only a small or
finite level group: 7f5049ac71 has a ball of 32 with 4 types,
69c4df08dd a ball of 128 with 33 types, e1caea0d97 a ball of 8,
87516832c3 a ball of 24, f4dd6405e3 a ball of 64 at level 5.

The two most type-poor representatives are the borderline cases:

| representative | level 5 ball at R=8 | types | \(h_{\rm type}\) |
|---|---|---|---|
| d50e0cd179 | 218 | 11 | 0.30 |
| 22a0fb4116 | 91 | 15 | 0.34 |

Their level-6 balls are *identical* (218 and 91, same types): the
level images stabilize, so these are finite or level-collapsing
groups.  They fail stage 1 (exponential word growth).

The genuinely exponential representatives are type-rich or are the
already-sieved a3t candidates: b20f84ea1d (ball capped at 200,000 by
R=7, 135 types), cc348c382f (capped, 69 types), e37ee12988 (capped,
187 types), 23cef0f824 (35,370 at R=8, 54 types, \(h_{\rm type}=0.50\)).

## Conclusion

The larger automata classes at levels 1--6 do not produce a new sieve
survivor.  The level-1--3 fingerprints collapse onto the fingerprints
of the smaller, already-swept classes, and the type-poor corner of the
larger class consists of finite or level-collapsing groups.  The
exponential members are type-rich or are the known a3t candidates.
The sieve's negative result is stable across the class hierarchy at
the depths that are computationally accessible.
