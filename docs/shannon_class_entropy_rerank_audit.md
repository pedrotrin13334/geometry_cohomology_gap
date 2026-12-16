# Uniform-ball Shannon class entropy audit (2026-12-16)

Script: `scripts/shannon_class_entropy_rerank_audit.py`
Output: `output/shannon_class_entropy_rerank_audit.json`

Computed `H(Y)` for `X` uniform on `B_8` and `Y` its conjugacy class in the
120 ranked unsaturated exact-l3 cores.

- Overall: `H(Y) ≥ log 17` in **114/120** cores.
- The 6 failures are all tiny order-54, non-stage-1 cores:
  - `ball=17`, `E_cl=6`, `H_class=1.52847`, `proxy_stage1=false`.
- Among the **90 cores with `proxy_stage1=true`**: **90/90 pass**, with
  minimum `H_class = 2.96268 > log 17 = 2.83321`
  (`H_class/8 = 0.37034`).

This extends the earlier atlas audit: uniform-ball Shannon entropy is the
only current statistic that certifies all tested stage-1-unsaturated exact
cores, though no a priori proof exists yet.
