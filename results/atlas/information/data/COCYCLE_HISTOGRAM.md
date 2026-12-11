# Section-averaged cocycle histogram

The cocycle value is `s(a)s(b)s(ab)^-1` for a normalized section
`s` of `E -> Q`. The histogram pools all normalized sections and all
pairs `a,b` in `Q` different from the identity. It is therefore a
canonical distribution attached to the extension, not to a chosen
presentation.

| group | level | kernel | sections | support | entropy (bits) | fraction of log2 kernel | status |
|---|---|---|---|---|---|---|---|
| basilica | 3 | 8 | 2,097,152 | 8 | 2.9980 | 0.9993 | complete |
| grigorchuk | 3 | 16 | 2,000,000 | 16 | 3.9841 | 0.9960 | prefix |

The full bins are stored in `cocycle_histogram_bins`. In every
computed case the support equals the kernel order, so the pooled
cocycle reaches every element of the kernel.
