# Fiber histograms in the tower balls

This note records the direct measurement of the cycle-type fiber
bound, which is the hypothesis of the conditional entropy-gap
theorem.

## Method

`ball_fiber_census.py` BFS the ball and builds the full histogram of
cycle types.  For a ball of radius \(R\):

\[
\beta=\frac{\log|B(R)|}{R},\qquad
\gamma_{\max}=\frac{\log(\max_\lambda |\{g:\ \text{type}(g)=\lambda\}|)}{R},
\]

and the margin is \(\beta-\gamma_{\max}\).  The identity type is
excluded from the histogram (its fiber is 1); this is why the type
counts below differ by one from the census type counts.

## The alternating tower

| model | R | ball | types | max fiber | mean fiber | \(\beta\) | \(\gamma_{\max}\) | \(\gamma_{\text{mean}}\) | margin |
|---|---|---|---|---|---|---|---|---|---|
| \(W_3\) | 6 | 1,457 | 78 | 128 | 18.67 | 1.214 | 0.809 | 0.488 | 0.405 |
| \(W_4\) | 8 | 13,121 | 534 | 326 | 24.57 | 1.185 | 0.723 | 0.400 | 0.462 |

The max fiber grows more slowly than the ball: the margin is
\(0.405\) at \(W_3\) and \(0.462\) at \(W_4\), and it grows while the
maximum fiber rate falls, \(0.809\to0.723\).  The mean fiber rate is
\(0.49\to0.40\).

The max-fiber bound gives the rigorous lower bound
\[
\text{types}\ \ge\ \frac{|B(R)|}{\max_\lambda |\lambda|}
= e^{(\beta-\gamma_{\max})R},
\]
which is \(e^{0.405R}\) at \(W_3\) and \(e^{0.462R}\) at \(W_4\).
The actual type counts are much larger (the type rates are
\(0.729\) and \(0.785\)), so the max-fiber bound is loose but
positive.

## Bishop--Schesler level 3

The radius-8 ball is capped at 2,000,000 elements:

| model | R | ball | types | max fiber | mean fiber | \(\beta\) | \(\gamma_{\max}\) | \(\gamma_{\text{mean}}\) | margin |
|---|---|---|---|---|---|---|---|---|---|
| BS level 3 | 8 | 2,000,000 | 2,202 | 76,344 | 908.27 | 1.814 | 1.405 | 0.851 | 0.408 |

Both the ball and the max fiber are lower bounds because of the cap,
but the margin agrees closely with the alternating values.

## Interpretation

The fiber bound \(\gamma_{\max}<\beta\) holds at both alternating
diagonals and at the Bishop--Schesler level 3, with margins
\(0.405\), \(0.462\) and \(0.408\).  The agreement across families is
striking and the margin is not shrinking with the level.  This is the
empirical form of the hypothesis (H3) of the conditional entropy-gap
theorem.  The
top-data entropy of the dual recursion is the theoretical route to
this bound; the measured \(\gamma_{\max}\) is its realized value.

Data: the `fiber_census` table of `atlas.sqlite` and the
`ball_fiber_*.json/.tsv` files.  Script: `ball_fiber_census.py`.
