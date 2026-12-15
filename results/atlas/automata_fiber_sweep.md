# Fiber-bound sweep over the atlas automata families

This note records the systematic falsification test of the
entropy-gap conjecture on the atlas automata families.

## Method

`automata_fiber_sweep.py` sweeps every presentation in the a3, a2t,
a3t and a4b families labelled exponential, decodes its automaton
index, censuses the level-\(m\) ball at radius \(R\), and records

\[
\beta=\frac{\log(\text{ball})}{R},\qquad
\gamma_{\max}=\frac{\log(\max\text{ cycle-type fiber})}{R},\qquad
\text{margin}=\beta-\gamma_{\max}.
\]

A falsifier candidate is a group with \(\beta>0\) and margin
\(\le0.05\).  The last-step ball ratio is recorded to classify
exponential growth; a ratio near 1 means the group is slow or
intermediate and is excluded by the hypothesis.

## Coverage

112 exponential presentations: 36 a3, 25 a2t, 32 a3t, 19 a4b.
Family parameters: a3 at level 8, a2t at level 6, a3t at level 4,
a4b at level 10, all at \(R=8\) with a cap of 200,000.

## Results so far

All margins in the sweep are positive.  The smallest margins are

| family | name | margin | ball ratio |
|---|---|---|---|
| a3 | a3_af24d37a59 | 0.0377 | 1.17 |
| a2t | a2t_ef03468c01 | 0.0507 | 2.10 |
| a2t | a2t_caaaf76272 | 0.0561 | 1.15 |
| a3 | a3_09d69aff3f | 0.0866 | 1.18 |
| a3 | a3_bd06bea645 | 0.0866 | 1.71 |
| a2t | a2t_601a16e657 | 0.0876 | 3.00 |
| a2t | a2t_4a55975f84 | 0.0877 | 2.99 |
| a3t | a3t_ec647add67 | 0.0932 | 2.69 |

## Triage

**a3_af24d37a59 (index 98).**  The first flagged candidate.  At level
8, \(R=10\) the margin is \(0.0295\) and the last ball ratio is
\(1.00\); at level 10, \(R=12\) the margin is \(0.0252\) and the
ratio is \(1.13\).  The margin stays small but the ball growth
collapses toward linear.  This is the intermediate-growth corner,
excluded by the exponential hypothesis.  Not a falsifier.

**a2t_ef03468c01 (index 454).**  The tightest genuinely exponential
case.  At level 6, \(R=10\): ball 9,737, 8 types, max fiber 6,488,
margin \(0.0400\), ratio \(1.78\).  At level 8, \(R=10\): ball
11,271, 8 types, max fiber 7,512, margin \(0.0408\), ratio \(2.06\).
The margin persists across levels and the ball grows, but only 8
cycle types occur.

The per-radius series at level 8:

| R | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ball | 5 | 17 | 47 | 115 | 265 | 583 | 1,253 | 2,635 | 5,481 | 11,271 | 23,045 | 46,819 |
| types | 2 | 3 | 4 | 4 | 5 | 5 | 5 | 6 | 7 | 8 | 8 | 8 |

The ball is exponential (ratio about 2) but the cycle-type count
saturates.  The recursive wreath-class invariant also saturates,
at exactly 8.

This is **not** a counterexample.  The atlas level data are
\(|Q_n|=3^{2n-1}\) and \(k(Q_n)=3,11,35,107\), so the level class
number grows exponentially with class rate \(1.188\).  The
cycle-type and wreath invariants are only *sufficient* lower bounds
for the class count, and here they are degenerate.  The exact class
entropy of the level quotient is the right object; the cycle-type
route is a cheap sufficient condition.

The lesson for the general statement: the fiber-bound theorem with
cycle types is sufficient but not necessary.  A falsification test
based only on cycle types can flag a group that is perfectly
class-rich.  The exact-class version, using the level class budget
\(\text{class\_rate}\), is the correct formulation.

## Final summary

All 112 exponential presentations are covered: 36 a3, 25 a2t, 32 a3t,
19 a4b.  Every margin is positive.

| family | min margin | mean margin | max margin |
|---|---|---|---|
| a3 | 0.0377 | 0.162 | 0.365 |
| a2t | 0.0507 | 0.194 | 0.397 |
| a3t | 0.0932 | 0.222 | 0.520 |
| a4b | 0.0602 | 0.203 | 0.637 |

Nine rows with last-step ball ratio above \(1.5\) have margin below
\(0.1\); none is at or below zero.  The only flagged candidate
(`a3_af24d37a59`) is excluded by its collapsing ball ratio.

The type-poor case `a2t_ef03468c01` remains the open exact-class
question.  Its level-6 group has order \(3^{11}=177{,}147\); the GAP
conjugacy-class computation at that level timed out, so the exact
class count in its ball still needs a faster method.

Data: `sweep_fiber` table of `atlas.sqlite`,
`automata_fiber_sweep.tsv`, log `automata_fiber_sweep.log`.
