# Structure of the round-3 stage-1+stage-2 survivors

Final round-3 run (`data/osin_extrapolation_round3_results.json`): 600 stored
records, 402 with both stage-1 and stage-2 flags. All 402 come from parent
`sml_43df4acbcc` (`smart_large`, `A=3`, `S=4`, originally an insertion into
`a2t_ef03468c01`), have `A=3`, `S in {4,5,6}`, and **the same four-axis
profile**:

- level rows `(1,3,3), (2,81,17), (3,19683,99)` (orders `3, 3^4, 3^9`);
- `class_rate=1.74825`, `order_rate=4.39445`, `alpha_class=0.397832`,
  `alpha_trend=-0.53526`, `comp_rate=1.58496` (`comp_lengths 1,4,9`);
- `k1_v2=2` in all but one 3-state member.

## Five canonical minimized cores (two essential groups)

Mealy minimization of the 402 tables yields 5 canonical cores:

1. **Reverse-core group (371 records)**: 2 states, transitions
   `[[0,1,0],[1,0,0]]`, outputs `[[0,1,2],[2,0,1]]`;
   ball B(8)=6547, types=14, max_fiber=4466 `(9,9,9)`, margin=0.047814,
   h_type=0.329882. Includes 6 records with an added trivial identity state.
   Recursion: `x = (x,y,x)` (root id), `y = sigma^-1 (y,x,x)`.
2. **Forward-core group (31 records)**: 2-state forward core
   `[[0,1,0],[1,0,0]]` with outputs `[[0,1,2],[1,2,0]]`; ball=5849,
   max_fiber=3954 `(9,9,9)`, margin=0.048943. The same level-3 group also
   appears as a 2-state same-transition core (1 record) and a 3-state
   extra-generator core (1 record, ball=18233, types=16, max_fiber=12346,
   margin=0.048738, h_type=0.346574).
3. Parent `sml_43df4acbcc` minimizes to 2 states
   `[[0,1,0],[0,0,0]]` with outputs `[[0,1,2],[1,2,0]]`; ball=909,
   margin=0.1064, h_type=0.2997 (fails stage 2).

These cores (parent, reverse, forward) are distinct subgroups of the level-3
permutation group, all with order 19683 and 99 conjugacy classes. The level
profile plateau is therefore insensitive to the mutation; the ball geometry
and generator set change while the four-axis profile stays fixed.

## Group invariants (GAP probe, reduced reverse core)

- orders: `|G_1|=3`, `|G_2|=3^4`, `|G_3|=3^9`, `|G_4|=3^24` (so the `3^{n^2}`
  fit through level 3 breaks at level 4);
- abelianizations: `C3`, `C3 x C3`, `C3 x C3`, `C3 x C9` at levels 1..4;
- level-3 exponent 9, nilpotency class 7, minimal generator rank 2.

## Ball cycle-type concentration vs exact classes

Level-3 B(8) cell census (reverse core, 6547 elements): 13 non-identity cycle
types + identity = 14; dominant type `(9,9,9)` has 4466 elements (~68.2% of
the ball; cutoff `e^{-0.4}=0.67032` is just exceeded). Exact stage 4 at level
3: 85 conjugacy classes met by the ball, `h_exact=log(85)/8=0.555331`
(99 classes total; class-rich rejection). Parent ball meets 55 classes
(`h_exact=0.501`); 3-state ball18233 meets 95 classes (`h_exact=0.569`).
Thus the 68% cycle-type fiber splits into dozens of genuine conjugacy
classes: the stage-2 pass is a cycle-type proxy artifact, not class-poorness.
