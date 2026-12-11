# Submersion Fisher metric: first computation

## What was computed

The three-axis profile was treated as the image of the product statistical
manifold

\[
\mathcal M_n
=\Delta(\mathcal C_n)\times\Delta(\mathcal S_n)\times\mathcal D(X^n)
\]

under the map

\[
\pi_n:\mathcal M_n\longrightarrow\mathbb R^3,
\qquad
m\longmapsto(H_{\mathrm{cl}},\iota,q).
\]

The metric on the image is the submersion Fisher metric

\[
g_{\mathcal P}(u,v)
=\inf\{g_{\mathcal M}(\tilde u,\tilde v):d\pi(\tilde u)=u,d\pi(\tilde v)=v\}.
\]

In the diagonal approximation the Gram matrix is

\[
G=\operatorname{diag}(g_{HH}^{\mathrm{cl}},g_{\iota\iota},g_{qq}^{\mathrm{Gibbs}}),
\qquad
g_{\mathcal P}=G^{-1}.
\]

The components were computed as follows.

- **Class.** Exact Fisher information of the Shannon class entropy on the
  class simplex:
  \[
  g_{HH}^{\mathrm{cl}}
  =\sum_c \frac{m_c c^2}{N}\bigl(\log_2 c-1\bigr)^2.
  \]
- **Gibbs.** Exact Fisher information of the heat capacity \(q\) under the
  Kubo-Mori metric, for levels with at most 64 vertices. All 234 campaign
  points use this exact computation.
- **Extension.** Gaussian approximation from the atlas variance of \(\iota\),
  because the full cocycle distribution is not stored for the campaign
  families. The value is \(g_{\iota\iota}=27.4\).

The path length is

\[
L_F=\sum_n\sqrt{\Delta\mathcal P_n^T G^{-1}\Delta\mathcal P_n}.
\]

The computation covers 78 paths and 234 points from the campaign.

## The result

The Shannon class Fisher information is not well scaled. Its range is

\[
g_{HH}^{\mathrm{cl}}\in[0,\ 12{,}820{,}736],
\]

while the Gibbs Fisher information is

\[
g_{qq}^{\mathrm{Gibbs}}\in[0.085,\ 12.3],
\]

and the extension component is \(27.4\).

The class entropy dominates the Gram matrix by up to six orders of magnitude.
The dual metric makes the class direction almost free. The submersion path
lengths are therefore a small fraction of the Gaussian lengths:

\[
\frac{L_F^{\mathrm{sub}}}{L_F^{\mathrm{Gauss}}}
\in[0.023,\ 0.121],
\qquad
\text{mean }0.053.
\]

The top submersion paths are:

| family | steps | Euclidean per step | Gaussian per step | submersion per step |
|---|---:|---:|---:|---:|
| a4b_c5751aa4af | 2 | 1.222 | 3.642 | 0.253 |
| a4b_60262579db | 2 | 1.938 | 2.872 | 0.207 |
| a3_dde4ea49f3 | 2 | 1.461 | 2.196 | 0.183 |
| a3_14129dfead | 2 | 1.375 | 1.957 | 0.183 |
| a3_06e87f49c2 | 2 | 1.329 | 2.278 | 0.183 |

The ranking by submersion length is not the ranking by Gaussian length. The
class term compresses the paths and lets the extension and Gibbs changes
dominate.

## Interpretation

The result is genuine but ill-conditioned. The Shannon class entropy is a
**stiff** coordinate: its Fisher information is huge because the class
distribution has many small probabilities \(p_C=1/c\). The dual metric makes
the class direction cheap, so the path length is dominated by the other two
axes. This is not a numerical error. It is a property of the Shannon entropy
as a coordinate on the class simplex.

This means the naive three-axis submersion metric is not the right working
metric for ranking towers. The Gaussian metric uses the sample covariance of
the coordinates and is more balanced. The submersion metric is a genuine
Fisher object, but the coordinate choice matters.

## The better cloud coordinate

The Shannon entropy is too sensitive to the small-probability classes. A
better cloud coordinate is the Rényi-2 entropy

\[
H_2=-\log_2\sum_C p_C^2
=-\log_2\sum_c \frac{m_c}{cN}.
\]

Its Fisher information on the class simplex is

\[
g_{H_2H_2}=\frac{4}{(\ln 2)^2\left(\sum_C p_C^2\right)^2}.
\]

Over the campaign spectra its range is

\[
g_{H_2H_2}\in[33.3,\ 63{,}705],
\]

which is much better conditioned than the Shannon range. The Rényi-2 entropy
is bounded, less sensitive to rare classes, and has a finite Fisher
information. It is the natural next cloud coordinate for the submersion
metric.

## Recommendation

- Keep the Gaussian metric as the working ranking. It is stable, computable,
  and already stored in `fisher_path`.
- Keep the submersion metric as the theoretical object. The first computation
  shows that the Shannon class entropy is the wrong coordinate for it.
- Replace the cloud coordinate with the Rényi-2 entropy, or with a smoothed
  class exponent, and recompute the submersion metric.
- The extension component remains a Gaussian approximation until the full
  cocycle distribution is stored. The Gibbs component is exact for the
  campaign levels up to 64 vertices.

## Tables

| table | contents |
|---|---|
| `submersion_path` | Euclidean, Gaussian and submersion lengths per family |
| `submersion_points` | the level points and the three metric components |
| `v_submersion_path` | ranked by submersion per step |
| `v_submersion_points` | the metric components at every level |

## Queries

```sql
select * from v_submersion_path limit 20;
select * from v_submersion_points where name = 'grig_12' order by n;
select min(g_class), max(g_class), min(g_gibbs), max(g_gibbs)
from submersion_points;
```

## Status

The partial submersion metric is computed and logged. The full intrinsic
product metric is open. The next step is the Rényi-2 cloud coordinate and a
recomputation of the submersion paths with a better-conditioned class term.
