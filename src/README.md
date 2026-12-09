# C/C++ kernels

The GAP implementations are the reference implementation. The C/C++ kernels
are for the cases where the GAP enumerator is the bottleneck:

- `section_profile.c`: enumerate normalized sections and accumulate the
  centralizer profile for a nonsplit extension with a large kernel.
- `gibbs_barcode.c`: build the Gibbs state diagonal and compute the lower-star
  barcode by Kruskal's algorithm.

The kernels will be loaded through GAP's kernel extension interface. The
package loads without them. The reference implementation remains the
correctness oracle.
