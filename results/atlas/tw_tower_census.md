# Class-poor wreath towers: ball census

The four stage-3 winners of the counterexample sieve from the
class-poor wreath-tower family, now measured at the ball level.

## Method

The tower is \(G_n=A\wr G_{n-1}\) with a fixed transitive group
\(A=\mathrm{TransitiveGroup}(d,i)\).  The compatible generators use
the recursion

\[
g_j^{(1)}=a_j,\qquad
g_j^{(\mathrm{lev})}(u,k)=
\bigl(g_j^{(\mathrm{lev}-1)}(u),\ a_j(k)\text{ if }u=0\text{ else }k\bigr),
\]

where \(a_j\) generate \(A\).  These generate the full \(G_n\): the
top projections generate \(G_{n-1}\), the block-zero sections are the
\(a_j\), and the top action is transitive on the blocks.  The level
action is built in `tw_tower_ball_census.py`; the generators of each
\(A\) were exported from GAP.

## Results at \(R=8\)

| tower | base | level | points | ball | types | \(\beta\) | \(h_{\text{type}}\) | margin |
|---|---|---|---|---|---|---|---|---|
| tw_3_2 | \(S_3\) | 4 | 81 | 3,336 | 58 | 1.014 | 0.508 | 0.182 |
| tw_4_4 | \(A_4\) | 3 | 64 | 4,673 | 63 | 1.056 | 0.518 | 0.280 |
| tw_5_2 | \(D_5\) | 3 | 125 | 11,936 | 72 | 1.173 | 0.535 | 0.173 |
| tw_6_2 | order 6 | 3 | 216 | 10,641 | 102 | 1.159 | 0.578 | 0.358 |

All four have exponential ball growth (ratio about \(2.5\) to \(2.9\))
and a positive margin.

The stage-3 flag was strong for `tw_3_2` (class rate \(1.992\),
`alpha_trend` \(-0.465\)) and `tw_4_4` (class rate \(2.970\),
`alpha_trend` \(-0.574\)).  At the ball level both still have positive
type margins, \(0.182\) and \(0.280\).  Class-poor level data do not
translate into a type-poor ball.

## Status

The class-poor wreath-tower family survives the sieve at the measured
levels.  The exact-class check has not been done; the level class
rates are the budget side, and the ball type margins are the sampled
side.  The counterexample search in the atlas has now covered:

- four named exponential families (all positive);
- the class-poor \(tw\) stage-3 winners (all positive);
- the 112 exponential automata presentations (all positive).

No counterexample has been found.  The data are in `ball_census`
under `named_tw_3_2`, `named_tw_4_4`, `named_tw_5_2`,
`named_tw_6_2`.
