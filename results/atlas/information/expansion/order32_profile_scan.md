# Order-32 extension profile scan

Rows: 519 extensions (abelian N of order 8, quotient of order 4, all 51 groups of order 32).
Extension classes (Aut(E)-orbits): 140.
Distinct full profile multisets: 12.
Split extensions: 302.
Orbits with inconsistent profiles: 0.
Profile buckets with more than one class: 12.
Buckets with more than one class on the same E spectrum: 12.

## Validation against the paper certificates

The 32#24 and 32#9 rows (E ids 24 and 9):

- 9: profile 16:4,32:12x512, 1 kernel(s)
- 24: profile 16:4,32:12x128|16:6,32:10x256|32:16x128, 4 kernel(s)
- 24: profile 16:6,32:10x256|32:16x256, 6 kernel(s)
- 24: profile 32:16x512, 1 kernel(s)

Expected for 32#24: 32:16x256 | 16:6,32:10x256.
Expected for 32#9: 16:4,32:12x512.

## Collisions

- profile 16:6,32:10x256|32:16x256: 40 classes
    - E id 22, orbit hash 849f
    - E id 22, orbit hash b83d
    - E id 23, orbit hash 849f
    - E id 23, orbit hash b83d
    - E id 24, orbit hash 849f
    - E id 24, orbit hash cd28
- profile 32:16x512: 33 classes
    - E id 1, orbit hash 9538
    - E id 2, orbit hash 9538
    - E id 3, orbit hash 7857
    - E id 3, orbit hash b83d
    - E id 3, orbit hash 9538
    - E id 4, orbit hash 9538
- profile 32:16x256|8:6,32:10x256: 16 classes
    - E id 27, orbit hash 4087
    - E id 27, orbit hash f166
    - E id 28, orbit hash e250
    - E id 28, orbit hash 7b7a
    - E id 29, orbit hash e250
    - E id 29, orbit hash 7b7a
- profile 16:4,32:12x128|16:6,32:10x256|32:16x128: 15 classes
    - E id 2, orbit hash 3e53
    - E id 4, orbit hash 7857
    - E id 4, orbit hash b83d
    - E id 5, orbit hash efae
    - E id 5, orbit hash 6e79
    - E id 12, orbit hash efae
- profile 16:4,32:12x512: 10 classes
    - E id 9, orbit hash 9538
    - E id 10, orbit hash 9538
    - E id 11, orbit hash 9538
    - E id 13, orbit hash 9538
    - E id 14, orbit hash 9538
    - E id 15, orbit hash 9538
- profile 16:4,32:12x256|16:7,32:9x256: 5 classes
    - E id 18, orbit hash 9538
    - E id 19, orbit hash 9538
    - E id 20, orbit hash 9538
    - E id 43, orbit hash 9538
    - E id 44, orbit hash 9538
- profile 16:4,32:12x128|16:6,32:10x192|16:7,32:9x128|32:16x64: 5 classes
    - E id 39, orbit hash c921
    - E id 40, orbit hash c921
    - E id 41, orbit hash c921
    - E id 42, orbit hash 297
    - E id 42, orbit hash f834
- profile 16:4,32:12x32|16:6,32:10x64|32:16x32|8:4,16:2,32:10x128|8:6,16:1,32:9x128|8:6,16:2,32:8x64|8:6,32:10x64: 4 classes
    - E id 6, orbit hash efae
    - E id 6, orbit hash 6e79
    - E id 7, orbit hash 28a2
    - E id 8, orbit hash 28a2
- profile 16:4,32:12x32|16:6,32:10x128|16:7,32:9x192|16:8,32:8x64|16:9,32:7x64|32:16x32: 4 classes
    - E id 13, orbit hash 28a2
    - E id 14, orbit hash 28a2
    - E id 15, orbit hash efae
    - E id 15, orbit hash 6e79
- profile 16:6,32:10x256|16:7,32:9x256: 3 classes
    - E id 6, orbit hash 9538
    - E id 7, orbit hash 9538
    - E id 8, orbit hash 9538

## Same-spectrum collisions

The centralizer spectrum is the coarse cloud invariant.  For the spectrum 16:24,32:8 the cloud distance matrix is fixed: the eight centralizer-32 elements are the center, and the four cosets of the center have within-coset distance 0 and between-coset distance 1/2.  Groups with this spectrum are cloud-isometric.

- profile 16:6,32:10x256|32:16x256: 40 classes, 2 spectra, same-spectrum groups {'16:24,32:8': 23, '8:16,16:12,32:4': 17}
- profile 32:16x512: 33 classes, 2 spectra, same-spectrum groups {'16:24,32:8': 15, '32:32': 18}
- profile 32:16x256|8:6,32:10x256: 16 classes, 1 spectra, same-spectrum groups {'8:16,16:12,32:4': 16}
- profile 16:4,32:12x128|16:6,32:10x256|32:16x128: 15 classes, 1 spectra, same-spectrum groups {'16:24,32:8': 15}
- profile 16:4,32:12x512: 10 classes, 1 spectra, same-spectrum groups {'8:16,16:12,32:4': 10}
- profile 16:4,32:12x256|16:7,32:9x256: 5 classes, 2 spectra, same-spectrum groups {'4:16,16:14,32:2': 3, '8:24,16:6,32:2': 2}
- profile 16:4,32:12x128|16:6,32:10x192|16:7,32:9x128|32:16x64: 5 classes, 1 spectra, same-spectrum groups {'8:16,16:12,32:4': 5}
- profile 16:4,32:12x32|16:6,32:10x64|32:16x32|8:4,16:2,32:10x128|8:6,16:1,32:9x128|8:6,16:2,32:8x64|8:6,32:10x64: 4 classes, 1 spectra, same-spectrum groups {'8:24,16:6,32:2': 4}
- profile 16:4,32:12x32|16:6,32:10x128|16:7,32:9x192|16:8,32:8x64|16:9,32:7x64|32:16x32: 4 classes, 1 spectra, same-spectrum groups {'8:16,16:12,32:4': 4}
- profile 16:6,32:10x256|16:7,32:9x256: 3 classes, 1 spectra, same-spectrum groups {'8:24,16:6,32:2': 3}
- profile 16:6,32:10x384|32:16x128: 3 classes, 1 spectra, same-spectrum groups {'16:30,32:2': 3}
- profile 16:4,32:12x128|16:6,32:10x64|32:16x64|8:6,16:1,32:9x128|8:6,32:10x128: 2 classes, 1 spectra, same-spectrum groups {'8:24,16:6,32:2': 2}

## The commutator pairing

The pairing is the transversal commutator pairing, one section-dependent representative of the class.  Distinct pairings in one profile bucket mean the profile does not determine this representative.

- profile 32:16x512: 4 distinct pairings
- profile 16:4,32:12x512: 3 distinct pairings
- profile 16:6,32:10x256|32:16x256: 3 distinct pairings
- profile 16:4,32:12x256|16:7,32:9x256: 2 distinct pairings
- profile 16:6,32:10x384|32:16x128: 2 distinct pairings
- profile 16:4,32:12x128|16:6,32:10x256|32:16x128: 1 distinct pairings
- profile 16:4,32:12x32|16:6,32:10x64|32:16x32|8:4,16:2,32:10x128|8:6,16:1,32:9x128|8:6,16:2,32:8x64|8:6,32:10x64: 1 distinct pairings
- profile 16:6,32:10x256|16:7,32:9x256: 1 distinct pairings
- profile 16:4,32:12x32|16:6,32:10x128|16:7,32:9x192|16:8,32:8x64|16:9,32:7x64|32:16x32: 1 distinct pairings
- profile 32:16x256|8:6,32:10x256: 1 distinct pairings
