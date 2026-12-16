# Structure of the stage-2 near-miss automata (2026-12-16)

Analysed the near-miss seeds ingested from the Osin extrapolation:
`osin_01_4e11231e`, `osin_02_7b2ade7a`, `osin_03_6ccf71fc`,
`osin_06_658d1b44`, `osin_07_6819746a`, `osin_08_6fa2d888`.

## Minimal automata

Every near-miss reduces to a **2-active-state** Mealy automaton
(`k1_v2=2`, one trivial fixed identity state removed; raw tables have
`S=3-4`).  The two active states both have root permutation a 3-cycle
(`(0 1 2)`, fixing the fourth letter for `A=4`).  All level quotients are
**3-groups**: level orders are powers of 3 (e.g. 3, 27, 6561 for
`osin_01`; 3, 27, 729 for `osin_02`; 3, 9, 81 for `osin_03/07`).
The level class numbers already show exponential class growth, e.g.
`osin_01`: 3, 11, 81 classes for orders 3, 27, 6561; `osin_02`:
3, 11, 57 classes for orders 3, 27, 729.

## Why they reached the stage-2 boundary

At the ball census the type entropy is tiny because the ball is almost
an entire small 3-group quotient, not because the ball has few
conjugacy classes.

| seed | census m,R | degree | ball | types | max_fiber | max_fraction | margin | h_type |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `osin_01_4e11231e` | 3,8 | 64 | 5833 | 13 | 3906 | 0.6696 | 0.05013 | 0.3299 |
| `osin_02_7b2ade7a` | 4,8 | 81 | 8907 | 10 | 5928 | 0.6655 | 0.05089 | 0.2997 |
| `osin_03_6ccf71fc` | 4,8 | 81 | 2923 | 8 | 1934 | 0.6616 | 0.05163 | 0.2747 |
| `osin_07_6819746a` | 4,8 | 81 | 2923 | 7 | 1942 | 0.6644 | 0.05111 | 0.2599 |

The margin is `-(1/R) log(max_fraction)`.  At R=8, `margin <= 0.05`
is exactly `max_fraction >= e^{-0.4} = 0.6703`.  Every near-miss sits
just below that, with a dominant cycle-type fiber fraction of about
**2/3** (0.662–0.670).  The dominant cycle types are:

- `osin_01`: cycle multiset `{1:1, 3:3, 9:3, 27:1}` on 64 points
  (fiber 3906/5833 = 66.96%);
- `osin_02`: a single 81-cycle (fiber 5928/8907 = 66.55%);
- `osin_03/07`: nine 9-cycles on 81 points (fiber ~66.2–66.4%).

Thus the near-stage-2 status is a **dominant-cycle-type concentration**
of ~2/3 in saturated 3-group quotient balls, sitting on the threshold
`e^{-0.4}=0.6703`; it is not a genuine class-poorness phenomenon.

## Exact stage-4 at the next quotient level rejects them

Exact conjugacy-class counts in the level-3 quotient ball:

| seed | level-3 order | total classes | ball | exact classes met | h_exact | verdict |
|---|---:|---:|---:|---:|---:|---|
| `osin_01_4e11231e` | 6561 | 81 | 5833 | **79** | 0.546 | class-rich |
| `osin_02_7b2ade7a` | 729 | 57 | 729 | **57** | 0.505 | class-rich |
| `osin_03_6ccf71fc` | 81 | 17 | 81 | **17** | 0.472 | class-rich |
| `osin_07_6819746a` | 81 | 17 | 81 | **17** | 0.472 | class-rich |

The huge cycle-type fibers split into many conjugacy classes: e.g.
`osin_01` has only 13 cycle types but the ball meets 79 of the 81
classes of the level-3 group.  This is the same proxy-coarsening failure
seen earlier for `a2t_ef03468c01`: the cycle-type sieve nearly accepts a
small saturated 3-group quotient, while exact stage-4 shows exponential
class growth/class richness.

## Structural conclusion

The Osin-layer extrapolation found automata near the stage-2 threshold
because the mutation search drifted into the tiny 2-active-state
3-cycle automaton family, whose finite 3-group quotients saturate
quickly and have a dominant cycle-type fraction of almost exactly 2/3.
That is a **2-state 3-group quotient saturation effect**, not evidence
for a subexponential conjugacy-growth counterexample.  The exact class
counts confirm the class-rich side at the next level.
