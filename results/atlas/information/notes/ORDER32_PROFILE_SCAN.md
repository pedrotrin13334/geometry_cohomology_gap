# Order-32 extension profile scan

## The question

Problem (ii) of the strict refinement paper. Given an extension
\(1\to N\to E\to Q\to1\) and a normalized section, does the cloud metric
on \(E\) together with the kernel-read profile of the mutation cocycle
determine the class in \(H^2(Q,N)\)? The profile is the full multiset of
centralizer sizes \(\lvert\Cent{E}{c_s(q_1,q_2)}\rvert\) over all
normalized sections.

## The scan

Every group of order 32, every abelian normal subgroup of order 8 with
quotient of order 4, every one of the 512 normalized sections, and the
16 cocycle values per section.

- 519 extension rows.
- 140 extension classes, the automorphism orbits of the kernel.
- 12 distinct full profile multisets.
- 0 orbits with an inconsistent profile, so the profile is well defined
  on extension classes.
- 12 of 12 profile buckets contain more than one class on the same
  centralizer spectrum of \(E\).

Validation against the paper: 32#9 gives \(16:4,32:12\) on all 512
sections, and the 32#24 witness gives
\(16:6,32:10\times256 \mid 32:16\times256\), both as stated.

## The counterexample

The 32#24 witness profile
\(16:6,32:10\times256 \mid 32:16\times256\) is shared by 40 extension
classes. Of these, 23 lie on the centralizer spectrum
\(16:24,32:8\).

That spectrum fixes the cloud distance matrix. The eight elements with
centralizer 32 are the center, the four cosets of the center are the
0-distance classes, and every pair in different cosets has ratio a
non-central element, hence centralizer 16 and distance \(1/2\). The
cloud metric is the complete four-partite graph with four blocks of
eight, distance 0 inside and \(1/2\) between. All 23 classes are
therefore cloud-isometric.

The 23 classes are distinct extensions. The groups 32#22, 32#23, 32#24,
32#25 and 32#26 are non-isomorphic, and the kernels in different
automorphism orbits give non-equivalent extensions. In particular
32#22 and 32#24 have the same cloud metric, the same full profile
multiset, and different classes.

The answer to problem (ii) is therefore negative, in the non-central
case as well as the central case. The \(D_8/Q_8\) pair is the same
blindness at the central level.

## The mechanism

On these groups the centralizer-size function of \(E\) takes only two
values, 32 on the center and 16 outside. The profile sees only whether
each cocycle value is central. The finer cohomological information,
which non-central element occurs, is invisible to the kernel. The cloud
metric sees only the coset partition of the center. Neither sees the
cohomology class.

## Consequence

The extension evaluation of the kernel descent is not cohomologically
complete. The kernel-read profile is strictly coarser than the
non-abelian \(H^2\) class, even after adding the cloud metric on the
total group. The open problem (ii) is resolved negatively. The paper is
not edited for this note, per the instruction.

## Files

- `expansion/order32_profile_scan.g`, `order32_spectra.g`
- `expansion/merge_order32_scan.py`
- `expansion/order32_scan_{1,2}.tsv`, `order32_spectra.tsv`
- `expansion/order32_profile_scan.json`, `order32_profile_scan.md`
