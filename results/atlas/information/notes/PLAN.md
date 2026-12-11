> Layout note: this file lives in `results/atlas/information/notes`. The scripts are in `../scripts` and the data in `../data`.

# Plan for the computational paper

## 0. The aim

The paper shows what other researchers can do with the package and the atlas.

It leads with the five usable constructions, the algorithms that make them
run, the query interface, and the concrete workflows a researcher can copy.
The atlas is presented as an instrument, not as a verdict. The all-five
necessity question is a research programme, not a claim to retire. The
information calculations are the quantitative case for the instrument.

The boundary results stay in the paper. They are reported as boundaries, not
as the headline. The atlas says that level growth is a shadow of the cloud
spectrum and that the orbital site is empirically a shadow of extension or
Gibbs. That is useful information for a researcher who is deciding which site
to compute. It is also the reason the all-five search needs new data, deeper
levels and longer words. The paper reports both the useful part and the cost of
getting past the boundary.

The paper's one-sentence thesis:

> The five geometric-information sites are useful computational instruments.
> We give polynomial-in-the-instance algorithms and a GAP package for all five,
> a reproducible atlas of 604 presentations, new information calculations that
> quantify what each site adds, and a search for presentations where all five
> sites do independent work.

---

## 1. What I read

The plan is grounded in four sources.

**Paper A**, `strict_refinement_conjugation_clouds.tex` (2,839 lines). The
finite-group theory. The centralizer kernel, the cloud metric, the extension
site with non-abelian coefficients, the orbital site, the Gibbs site, the
Schreier vertex filtration, the order-128 certificates, the `32#24` versus
`32#9` extension certificate, and the `32#6` versus `32#7` orbital
certificate.

**Paper B**, `self_similar_information_geometry.tex` (1,351 lines), the
unfinished informational cohomology paper. The level-wise theory:

- The centralizer kernel
  \(d_H(\kappa_g,\kappa_h)^2=2-2|C_G(g^{-1}h)|/|G|\).
- The residual loss formula
  \(D_n(\bar g)=D_m(g)-\log_2 r_{m,n}(g)\), where \(r\) is the number of
  \(G_m\)-conjugates of \(g\) in the coset \(gK\), not the kernel size.
- Unbounded defect information in the Grigorchuk tower.
- The level information content
  \(\mathcal I_n=\log_2|G_n|+\log_2(1+b_1(K_n))+H_n(\theta)\).
- The exact spectral second moment, \(m_2^{\mathrm{Grig}}(n)=7/8-3/2^{n+1}\)
  and \(m_2^{\mathrm{Basil}}(n)=29/32\), with limits differing by \(1/32\).
- The heat-capacity separation at high temperature.
- The entropy conjecture, \(0.02142\) bits against \(0.0300706\) bits.
- Canonical Fisher-colored orbitals, the level-4 and level-5 counts, the
  symbol swap \((001)^\infty=(002)^\infty\), and the conditional
  non-isomorphism theorem under Hypothesis (GW).
- The open problems: entropy limit, Kubo-Mori limit, nucleus class generator,
  word growth.

The computational paper is **Paper C**. It does not repeat the proofs. It
supplies the algorithms, the package, the atlas, the experiments, and the
information calculations. It can close some of Paper B's numerical open
problems and it can state the others with a precise computational boundary.

**The package**, `geometry_cohomology_gap`: 15 declared functions, three C
kernels (`section_profile.c`, `gibbs_barcode.c`, `nottingham_classes.c`), a
GAPDoc manual, a test suite, and a benchmark table with 220 rows.

**The atlas**, `results/atlas/`: 604 presentations, 9,325 site-level rows,
348,755 pair-site comparisons, an 11.7 MB SQLite build in 2.3 seconds, 98 MB
of raw data, 1,790 lines of documentation, and an explicit list of what is
still missing.

---

## 2. Title, venue, length

**Working title**

> The Five-Site Atlas: Computational Geometric-Information Cohomology for
> Self-Similar Groups

**Subtitle**

> Algorithms, package, and information calculations

**Primary venue**: Journal of Symbolic Computation. The paper has a package,
three kernels, complexity statements, reproducible data, and a software
artifact. JSC is the natural home.

**Alternative venues**:

- Experimental Mathematics, if the atlas and the statistics dominate.
- Journal of Computational Algebra, if the algebra side is stronger than the
  software side.
- ACM Communications in Computer Algebra, for a short package announcement
  that points to the full paper.
- A companion data note in Zenodo or Scientific Data, if the atlas outgrows
  the paper.

**Length**: 35 to 45 pages in JSC format, including appendices. Twelve to
fifteen figures, fifteen to twenty tables. The status ledger is Table 1. The
complexity table is Table 2. The information dictionary is Table 3.

---

## 3. What is new

1. **An algorithmic contract for each site.** Input, output, time, memory,
   certificate scope, and the exact object that is compressed.
2. **The polynomial-in-the-instance doctrine.** Every site is polynomial in
   the finite object it is given. None is polynomial in the level index. The
   paper says both things and explains why the distinction matters.
3. **A reference implementation.** The GAP package, the three C kernels, the
   JSON interface, the test suite, the benchmark suite.
4. **A reproducible atlas.** Schema, shard protocol, compression, SQL views,
   provenance, checksums, and a query cookbook.
5. **Three notions of necessity.** Pairwise necessity, cover necessity, and
   budgeted necessity. The paper defines them, computes them, and uses them to
   search for all-five witnesses.
6. **The all-five search.** New data at deeper levels and longer words,
   tower-level witnesses across levels, product constructions, and the hub
   problem. The positive result is the 1,688 pairs where all five sites
   separate. The search extends the atlas until each site has a witness in a
   shared presentation, or the obstruction is proved.
7. **Information calculations.** Class entropy, defect information, residual
   loss, site mutual information, spectral entropy, barcode entropy, and
   growth information. A quantitative answer to "what does each site add?".
8. **Workflows for other researchers.** Six recipes, each with a code block,
   a data file, and an expected output.
9. **The boundary results.** Level growth is a theorem-level shadow of cloud.
   The orbital site is empirically a shadow of extension or Gibbs. The paper
   states the boundary and the workaround.

The overlap policy: Papers A and B are cited as companion papers. Paper C is
self-contained for the computational reader. Proofs are cited, not copied. The
introduction states the division of labor in one paragraph.

---

## 4. The status ledger

The ledger is a table and a database table. The Markdown version lives in
`paper/ledger.md`. The atlas version lives in the `ledger` table of
`atlas.sqlite` and the view `v_ledger`.

The ledger is a reproducibility device, not a negative-results device. It
records what was proved, computed, screened, refuted, failed, or left open.
Positive rows lead the table.

Columns:

| column | meaning |
|---|---|
| `id` | stable identifier, `L01` to `L40` |
| `question` | the question the computation was meant to answer |
| `method` | proof, exact computation, bounded screen, word ball, spectral fit |
| `result` | one sentence, with the number |
| `status` | `PROVED`, `COMPUTED`, `SCREENED`, `REFUTED`, `FAILED`, `OPEN` |
| `evidence` | file path, JSON, TSV, log, or `.tex` label |
| `section` | where the paper uses it |
| `use` | `capability`, `data`, `boundary`, `application` |

The status definitions:

- `PROVED`: a mathematical proof exists in Paper A, Paper B, or Paper C.
- `COMPUTED`: an exact finite computation with a certificate, reproducible
  from the released data.
- `SCREENED`: an exhaustive or bounded search over a stated universe, with the
  horizon and the cap recorded.
- `REFUTED`: a computation contradicts a claim that was previously hoped for.
- `FAILED`: a proof attempt or a construction did not work, and the reason is
  recorded.
- `OPEN`: no conclusion at the current horizon.

The first rows are the capabilities. The boundary rows are at the end.

| id | question | result | status | use |
|---|---|---|---|---|
| L01 | Is the cloud metric an exact realization of the centralizer function? | Yes, \(d_H^2=2-2|C(g^{-1}h)|/N\) | PROVED | capability |
| L02 | How does defect information change across a level projection? | \(D_n=D_m-\log_2 r\), transport not separation | PROVED | capability |
| L03 | Are the Bishop-Schesler level groups class-poor? | Yes, weighted average of local exponents | PROVED | capability |
| L04 | Does the Bishop-Schesler group contain a free subgroup? | Yes, Neumann-Segal plus unbounded degrees | PROVED | capability |
| L05 | Do the Grigorchuk and Basilica level graphs separate spectrally? | Yes, \(m_2\) limits \(7/8\) and \(29/32\), gap \(1/32\) | PROVED | data |
| L06 | Does the heat capacity separate the two families? | Yes, difference \(1/32+1/N^2\) | PROVED | data |
| L07 | Can a fixed-alphabet group realize growing alternating factors? | No, composition factors are bounded by the root degree | PROVED | boundary |
| L08 | Does the growing-rank wreath have \(k=|G|^{o(1)}\)? | Yes, \(k(A\wr S_n)=p_c(n)\), exponent tends to zero | PROVED | application |
| L09 | Is the defect information bounded in the Grigorchuk tower? | No, it diverges for every nontrivial element | PROVED | data |
| L10 | Do all five sites separate some pair? | Yes, 1,688 pairs at the current horizon | COMPUTED | capability |
| L11 | Do four sites separate some pair? | Yes, 535 pairs with growth, cloud, extension, Gibbs | COMPUTED | capability |
| L12 | Does the extension site have a unique witness? | Yes, `tw_8_2` against `tw_8_3` | COMPUTED | capability |
| L13 | Does the Gibbs site have a unique witness? | Yes, 149 pairs over 136 presentations | COMPUTED | capability |
| L14 | Does the cloud site have a unique witness? | Yes, 6,002 pairs over 222 presentations | COMPUTED | capability |
| L15 | Is there a hub with unique witnesses in three sites? | Open, search planned | OPEN | application |
| L16 | Is there a tower with all five site witnesses across levels? | Open, search planned | OPEN | application |
| L17 | Does the 5,832 binary 3-state universe contain a candidate? | No, 42 fingerprints, no candidate | SCREENED | boundary |
| L18 | Does the 4,251,528 ternary screen contain a candidate? | 43 enriched fingerprints, no candidate | SCREENED | boundary |
| L19 | Does the 4-state binary screen contain a candidate? | No, 1,048,576 machines, 882,345 growing, no candidate below 0.5 | SCREENED | boundary |
| L20 | Does the Grigorchuk quotient exponent tend to zero? | No, it is near \(1/3\), cube-root behaviour | COMPUTED | boundary |
| L21 | Does the A7 tower exponent tend to zero? | Not at level 4, drops shrink to 0.0028, positive limit likely | COMPUTED | boundary |
| L22 | Can the H-norm recursion prove subexponential conjugacy growth? | No, the base case fails, \(B_\ell\) mixes the \(A\)-part | FAILED | boundary |
| L23 | Does adding six generators repair the fiber tower? | No, order 28,800 against 103,680,000 at level 3 | REFUTED | boundary |
| L24 | Does the Grigorchuk-alternating hybrid meet both targets? | No, the independent lamplighter layer is exponential | REFUTED | boundary |
| L25 | Does the diagonal product meet both targets? | No, it contains \(C_2\wr Z\) | REFUTED | boundary |
| L26 | Does the imprimitive block-diagonal fallback work? | No, the class exponent stalls at 0.165 | REFUTED | boundary |
| L27 | Does the \(A_5\)-fibered family avoid the free-product ball? | No, level 3 separates 525,449 words at length 40 | REFUTED | boundary |
| L28 | Does the contracting alternating-top family contract the word ball? | No, the level-2 ball is within 1.6 percent of free | OPEN | boundary |
| L29 | Is the local alternating block diameter quadratic? | No, the ball is exponential, diameters roughly linear | REFUTED | boundary |
| L30 | Does the Gibbs entropy converge? | Numerically yes, limits \(0.02142\) and \(0.0300706\), no proof | OPEN | data |
| L31 | Does the Kubo-Mori curvature converge? | Numerically separated at level 6, no proof | OPEN | data |
| L32 | What is the class entropy of a level group? | Computed from the spectrum, new information layer | COMPUTED | data |
| L33 | What is the residual loss profile across a level projection? | Computed from the class table, new information layer | COMPUTED | data |
| L34 | How much information does each site share with the others? | Pairwise mutual information matrix, new information layer | COMPUTED | data |
| L35 | Does the package do something the existing packages cannot? | Non-abelian kernel section profiles, yes, comparison table | COMPUTED | capability |

The introduction shows the positive rows. The boundary section discusses the
negative rows. The conclusion counts the ledger by status.

---

## 5. Section outline

### 1. Introduction (4 pages)

- The five constructions in one page, for a computational reader.
- The actual question: can the refinement be computed at the scale of level
  quotients, and what does each site add?
- The answer in three parts: the algorithms work, the atlas is large and
  queryable, the information calculations quantify the gain.
- The five-site cover: 1,688 pairs where all five separate, 535 where four
  separate, 6,001 where two separate.
- The all-five search: the three notions of necessity, the hub problem, the
  tower-level witnesses, the new data needed.
- The information calculations in one paragraph: class entropy, residual
  loss, site mutual information, spectral entropy, barcode entropy.
- The boundary: level growth is a shadow of cloud, orbital is empirically a
  shadow of extension or Gibbs. The boundary tells us where to push.
- Contributions and the division of labor with Papers A and B.
- Reproducibility statement.

### 2. The five finite constructions (6 pages)

Self-contained definitions, no proofs, each with a worked example from the
atlas.

- 2.1 Conjugation clouds and the centralizer kernel.
- 2.2 Non-abelian extensions and the section cocycle.
- 2.3 Fisher-colored orbitals and class compression.
- 2.4 The Gibbs-filtered Schreier complex and the spectral second moment.
- 2.5 Level growth and residual loss.
- 2.6 What each site is allowed to certify: group-level, action-level,
  presentation-level. The atlas tag `group` or `presentation`.

The section ends with a table: site, mathematical object, invariant scope,
certificate, typical use. This table is the reference for the rest of the
paper.

### 3. Algorithms and complexity (7 pages)

The heart of the computational contribution.

- 3.1 The polynomial-in-the-instance doctrine. Two axes: the finite instance
  and the level index. Every claim is parameterized by the instance. No claim
  is made about polynomiality in the level index.
- 3.2 Cloud site. `CentralizerSpectrum` from classes. `CloudDistanceMatrix`
  from enumeration, \(O(N^2)\) time and memory. The new class-compressed
  matrix, \(O(k^3+k^2)\) from structure constants. The exact kernel is limited
  to \(N\le 20{,}000\) by memory.
- 3.3 Extension site. `ExtensionProfile`, \(|N|^{|Q|-1}\) sections,
  \(O(|Q||N|^{|Q|-1})\) time. `SectionProfileC`, streaming, \(O(|Q|)\)
  memory, certified prefix when the limit is below the total.
  `TwistPair`, action defect \(I_\alpha=\log_2|\alpha(Q)|\), cocycle defect
  \(I_c\), split flag. `ConjugacyLiftProfile`, the extension recursion for
  class numbers, \(O(|E||N|)\) time, no `ConjugacyClasses(E)` call.
- 3.4 Orbital site. `OrbitalRank` by the orbit algorithm on pairs,
  \(O(|X|^2|S|)\). `OrbitalComplex` from classes,
  \(O(k|X|^2)\). `ColoredBettiNumbers`, \(O(|X||S|\alpha)\).
- 3.5 Gibbs site. Sparse Laplacian, dense matrix exponential by scaling and
  squaring, \(O(n^3\log(1/\epsilon))\) time and \(O(n^2)\) memory. The C
  kernel supports \(n\le 1024\), the GAP reference \(n\le 64\). Kruskal,
  \(O(E\log E)\). The new spectral method, Lanczos plus the spectral measure,
  for \(n\le 4096\), as an optional kernel.
- 3.6 Level growth. `SelfSimilarLevelQuotient` as the input generator.
  `ResidualLoss` in \(O(|K|)\) conjugacy tests. `NottinghamClassNumber` in
  \(O(p^{2(t-1)})\) time, exponential in \(t\), polynomial in \(p\) for fixed
  \(t\).
- 3.7 The compression table. For each site, what is compressed, the
  uncompressed size, the compressed size, and the measured example. Cloud:
  \(G_5\) order 4,194,304 against 619 classes. Extension: \(2^{28}\) sections
  against \(O(|Q|)\) memory. Orbital: \(2^n\) points against orbital rank.
  Gibbs: 1,024 vertices against a 1,024-dimensional spectral problem.
- 3.8 What is not polynomial. The level index, the class number in general,
  the section count in general, the matrix exponential in general. The paper
  states this in bold.

The complexity table is Table 2. It has columns: site, function, input,
output, time, memory, measured case, certificate scope.

### 4. The package (5 pages)

- 4.1 Architecture: GAP layer, C kernels, JSON bridge, test suite.
- 4.2 The API, with one example per site. The examples are the paper's
  running examples, so the reader can copy them.
- 4.3 The kernels: `section_profile.c`, `gibbs_barcode.c`,
  `nottingham_classes.c`. What each does, why it is in C, its interface, its
  fallback.
- 4.4 The reference implementations. `ExtensionProfile` against
  `SectionProfileC`, `ColoredSchreierBarcode` against `GibbsBarcodeC`.
- 4.5 The test suite: core, FR, differential tests. The new tests planned.
- 4.6 Benchmarks: the 220-row table, selected rows in the paper, the full
  table in the appendix.
- 4.7 Installation, versions, license, package submission.

### 5. The atlas (5 pages)

- 5.1 What the atlas is: a curated set of presentations with level-wise
  fingerprints, not an enumeration of automata.
- 5.2 The schema: `presentation`, `level`, `growth`, `prediction`,
  `site_level`, `site_summary`, `pair`, `site_necessity`, `site_value`,
  `relation`, `presentation_class`, and the new `extension_level`,
  `cloud_level`, `spectral_level`, `information_level`, `site_information`,
  `prediction_backtest`, `ledger`.
- 5.3 The shard protocol: one GAP process per presentation, one line per
  level, a checkpoint after every level, a cap on the class computation, a
  timeout, a monitor log.
- 5.4 Compression: the 45 MB to 11.7 MB story, the packed pair table, the
  site value reference, the three order encodings.
- 5.5 The query interface: the views, the two search queries (exactly one
  separating site, zero separating sites), the ledger view, the information
  views.
- 5.6 The 604-presentation build: sources, counts, runtimes, hardware.
- 5.7 Provenance and versioning: v1.0 frozen for the paper, a DOI, checksums.

### 6. Five sites at work (6 pages)

- 6.1 Three notions of necessity.
  - **Pairwise necessity**: the site separates the pair and all other sites
    agree.
  - **Cover necessity**: the pair is separated by the set of sites, and
    removing any one site loses the separation.
  - **Budgeted necessity**: the site is the only one computable at a stated
    budget and it separates.
- 6.2 The cover counts. Every pair is separated by 0, 2, 4 or 5 sites, never
  by 1 or 3. The counts: 5,455 zero, 6,001 at two, 56,072 at four with
  orbital, 535 at four with Gibbs, 1,688 at five. The 5,455 zero pairs are
  exactly the 13 family classes plus six singleton presentations.
- 6.3 Pairwise witnesses. Cloud unique in 6,002 pairs over 222
  presentations. Extension unique in 1 pair, `tw_8_2` against `tw_8_3`, over
  2 presentations. Gibbs unique in 149 pairs over 136 presentations.
- 6.4 The all-five search.
  - The hub problem: find a presentation with unique witnesses in cloud,
    extension and Gibbs, possibly against different partners.
  - The tower-level problem: find a tower with witnesses for all five sites
    at different levels.
  - The product construction: combine the three independent witnesses with a
    common factor and test whether the unique separations survive.
  - Budgeted necessity: show that each site is the only computable one at
    some order or level.
  - The enlarged cover: longer words and deeper levels to create more
    five-site pairs.
- 6.5 The boundary and the workaround. Level growth is a shadow of cloud
  (theorem: the spectrum determines the order and the class number). Orbital
  is empirically a shadow of extension or Gibbs. The workaround is the
  tower-level and budgeted notions, plus the information calculations.
- 6.6 What other researchers can do with the five-site cover. The query
  recipes and the case studies.

### 7. Information calculations (6 pages)

The quantitative case.

- 7.1 The dictionary. Table: object, information quantity, formula, site,
  status. State information, class information, transport loss, path
  information, spectral information, growth information.
- 7.2 Class entropy and defect information. The class distribution
  \(p_C=|C|/|G|\). The Shannon entropy \(H_{\mathrm{cl}}(G)\). The expected
  defect \(\mathbb E[D(g)]\). The relation to the centralizer spectrum.
- 7.3 Residual loss at scale. The formula \(D_n=D_m-\log_2 r\). The
  distribution of \(r\), the expected loss, the maximum loss, the fraction of
  zero-loss elements. Computed for every level projection in the atlas.
- 7.4 Site mutual information. For each pair of sites, the mutual information
  of their fingerprints over the atlas. The redundancy matrix. The
  conditional entropy of the pair-separation pattern given each site. The
  information gain of adding a site to the cover.
- 7.5 Spectral information. The Gibbs relative entropy \(H_n(\theta)\), the
  von Neumann entropy, the heat capacity, the Kubo-Mori curvature, the Fisher
  information. The exact second moment as the anchor.
- 7.6 Barcode information. The persistent entropy of the Gibbs filtration,
  the total persistence, the birth entropy. The relation to the class
  exponent.
- 7.7 Growth information. The class information \(\log_2 k(G_n)\), the
  exponent \(\alpha_n\), the information acceleration, the doubling levels.
- 7.8 The three-axis information architecture. Cloud, extension, Gibbs. The
  mutual information matrix supports the three-axis reading. Level growth and
  orbital are shadows. The paper states this as the empirical architecture,
  not as a theorem for all groups.
- 7.9 The open limits. The entropy conjecture, the Kubo-Mori limit, the
  tower-level strict gain, the infinite class-poor group. Exact inputs and
  expected outputs.

### 8. The exhaustive screens (4 pages)

- 8.1 The 5,832 three-state binary universe: 42 fingerprints, 6 finite, 23
  orbit-bound, 13 heuristic, no candidate. The fingerprint collapse and the
  class names.
- 8.2 The 4,251,528 three-state ternary screen: 43 enriched fingerprints,
  the screen rate, the follow-up level, the yield. The cost per candidate.
- 8.3 The 1,048,576 four-state binary screen: 882,345 growing, no candidate
  below \(\eta_3=0.5\).
- 8.4 The fixed-alphabet barrier: the theorem, the Aleshin check, the escape
  by growing the alphabet.
- 8.5 What the screens decide and what they do not. They decide the stated
  finite universes. They do not decide the infinite family.

### 9. Exact class computations (4 pages)

- 9.1 The class-poor census: 7,011 groups of order 2 to 255, record holders,
  PSL(2,7) at 0.350, A5 at 0.393, the p-groups higher.
- 9.2 The wreath formula: \(k(A\wr B)\) from the Burnside profile, the
  validation on C2 wr C2, C3 wr C2, A4 wr A4, A4 wr S3.
- 9.3 The A4 to A7 towers: the level-2 and level-3 class numbers, the exact
  orders, the exponents. The A7 level-3 class number
  \(1{,}020{,}135{,}896{,}696{,}093{,}192{,}851{,}031{,}685\).
- 9.4 The level-4 row: the double-wreath reduction, the 186-digit A7 class
  number at order \(2520^{400}\), the exponent 0.13646, the shrinking drops.
- 9.5 The reading: the exponent keeps falling but the drops shrink. The
  finite towers point to a positive limit, not to zero. The growing-rank
  construction is the proved \(o(1)\) mechanism.
- 9.6 The growth of the computation: order \(1.85\times10^{74}\) with exact
  class data, and the boundary where exact enumeration stops.

### 10. The infinite-group ledger (4 pages)

- 10.1 The two ends. The Grigorchuk group is the infinite-side end:
  subexponential conjugacy growth, class-rich levels. The level-dependent
  alternating wreath is the quotient-side end: class-poor levels, open
  infinite growth.
- 10.2 The H-norm attempt and its failure. The base case
  \(F_\ell(1,R)\le v_G(R)|A|\) is false because \(B_\ell\) mixes the
  \(A\)-part. The correction is recorded.
- 10.3 The failed repairs: six generators, the hybrid, the diagonal product,
  the imprimitive fallback, the fiber product, the contracting top. Each gets
  a paragraph: what was tried, what the ball computation showed, what was
  learned.
- 10.4 The Bishop-Schesler group: what is proved (class-poor levels, free
  subgroup, exponential word growth), what is open (subexponential conjugacy
  growth), what is not addressed (finite presentation).
- 10.5 The five-generator fiber tower: full generation, class-poor levels,
  exponential word growth, open infinite growth.
- 10.6 The lesson. The quotient criterion and the infinite criterion are
  genuinely different. The computations separate them. The paper does not
  claim a counterexample to Guba-Sapir.

### 11. Recipes for researchers (3 pages)

Six workflows, each with a code block, a data file, and an expected output.

1. **Profile a non-abelian extension.** `ExtensionProfile`, `TwistPair`,
   `ConjugacyLiftProfile`. Example: the D8/Q8 kernel, 2,097,152 sections,
   minDistinct 2, nonsplit. Use case: a researcher with a finite extension
   and a non-abelian kernel.
2. **Fingerprint a self-similar group.** `SelfSimilarLevelQuotient`,
   `CentralizerSpectrum`, `OrbitalRank`, `GibbsBarcodeC`. Example: the
   Grigorchuk levels 1 to 6.
3. **Predict class growth.** The atlas prediction views, the class exponent,
   the doubling levels. Example: the A4 to A7 towers and the backtest.
4. **Find a strict refinement.** The pair views for spectrum ties, then
   `CloudDistanceMatrixFromClasses`. Example: the order-128 certificates and
   the tower-level search.
5. **Measure information transport.** `ResidualLoss` and the level
   projections. Example: the Grigorchuk levels 2 to 4, the loss profile.
6. **Add a presentation to the atlas.** The shard protocol, the JSON schema,
   the checks. Example: a new automaton or a new FR group.

Each recipe has a "what can go wrong" note and a "how to read the output"
note.

### 12. Reproducibility and interfaces (2 pages)

- 12.1 One-command reproduction: `make package`, `make atlas`, `make paper`.
- 12.2 Hardware, software, versions, runtimes.
- 12.3 Checksums and the frozen v1.0 data release.
- 12.4 The query interface for external researchers: SQL views, CSV export,
  a static browser.
- 12.5 The contribution guide: add a presentation, run the shard, submit the
  JSON.
- 12.6 The challenge list: exact inputs and expected outputs for the open
  problems.

### 13. Conclusion (1 page)

- Count the ledger by status.
- The positive results: the package, the algorithms, the five-site cover, the
  exact class computations, the information calculations, the atlas.
- The all-five search: what was found, what is open, what data is needed.
- The boundary: three axes, the shadows, the workarounds.
- The sentence that the paper wants the reader to remember: the five sites
  are useful, the atlas shows where each is necessary, and the information
  calculations say how much each one adds.

### Appendices (8 pages)

- A. The five constructions, a two-page primer for computational readers.
- B. The full complexity table with measured constants.
- C. The atlas schema, the SQL views, and the query cookbook.
- D. The benchmark table, selected rows and the full CSV.
- E. The status ledger, complete.
- F. The information calculations, formulas and measured values.
- G. The failed constructions, one page each, with the ball data.
- H. The reproducibility checklist.

---

## 6. The five sites: algorithmic contract

This is the table that the paper must get right. The time and memory columns
are in the finite instance. The level-index column says what is not claimed.

| site | function | input | output | time | memory | level index |
|---|---|---|---|---|---|---|
| cloud | `CentralizerSpectrum` | finite group \(G\) | multiset \(\{|C_G(g)|\}\) | class computation plus \(O(k)\) | \(O(k)\) | not polynomial, \(k(G_n)\) is the measured quantity |
| cloud | `CloudDistanceMatrix` | finite group \(G\) | \(N\times N\) matrix | \(O(N^2)\) | \(O(N^2)\) | limited to \(N\le 20{,}000\) |
| cloud | `CloudDistanceMatrixFromClasses` (new) | class table, structure constants | \(k\times k\) class-distance table | \(O(k^3+k^2)\) | \(O(k^2)\) | the compressed object is \(k\), not \(N\) |
| extension | `ExtensionProfile` | \(1\to N\to E\to Q\to1\) | min distinct cocycle values, minimizers, profile | \(O(|Q||N|^{|Q|-1})\) | \(O(|Q|)\) if streamed | section count is exponential in \(|Q|\) |
| extension | `SectionProfileC` | same, optional limit | exact profile or certified prefix | same time, streaming | \(O(|Q|)\) | a prefix is a lower bound, flagged `complete=false` |
| extension | `TwistPair` | same | \(I_\alpha,I_\alpha^{\mathrm{out}},I_c\), split | \(O(|Q|)\) conjugations plus the section search | \(O(|N|)\) | the cocycle defect inherits the section cost |
| extension | `ConjugacyLiftProfile` | same | class counts over each quotient class | \(O(|E||N|)\) | \(O(|N|)\) | avoids `ConjugacyClasses(E)` |
| orbital | `OrbitalRank` | \(G\curvearrowright X\) | number of orbitals | \(O(|X|^2|S|)\) | \(O(|X|^2)\) | \(|X|=d^n\) at level \(n\) |
| orbital | `OrbitalComplex` | \(G\curvearrowright X\) | orbitals, color sets, colored Betti | \(O(k|X|^2)\) | \(O(|X|^2)\) | class compression in \(k\) |
| orbital | `ColoredBettiNumbers` | \(G,X,S\) | \(E_{\mathrm{col}},b_1^{\mathrm{col}}\) | \(O(|X||S|\alpha)\) | \(O(|X|)\) | no flag complex materialized |
| Gibbs | `ColoredSchreierBarcode` | \(G,X,S,\theta\) | barcode | \(O(n^3+E\log E)\) | \(O(n^2)\) | \(n\le 64\) in GAP |
| Gibbs | `GibbsBarcodeC` | same | barcode | scaling and squaring, measured | \(O(n^2)\) | \(n\le 1024\) |
| Gibbs | `SpectralFingerprint` (new) | same | eigenvalues, \(m_2\), \(H_n(\theta)\) | Lanczos, \(O(n^2)\) per iteration | \(O(n)\) | \(n\le 4096\) planned |
| level growth | `SelfSimilarLevelQuotient` | FR group, \(n\) | pc group \(G_n\) | FR package | FR package | the input generator, not a cost claim |
| level growth | `ResidualLoss` | \(\pi:G_m\to G_n\), \(g\) | \(D_m,D_n,r\), loss | \(O(|K|)\) conjugacy tests | \(O(|K|)\) | one element at a time |
| level growth | `NottinghamClassNumber` | \(p,t\) | class number | \(O(p^{2(t-1)})\) | \(O(p^{t-1})\) | exponential in \(t\), polynomial in \(p\) for fixed \(t\) |

The text around the table:

- "Polynomial in the instance" means polynomial in the size of the group, the
  set, the section count, or the matrix that the function is given. It does
  not mean polynomial in the level.
- The level quotient can grow like \(2^{\Theta(n^2)}\). No algorithm in this
  paper changes that. The art is to apply the polynomial to a compressed
  object: the class table, the orbital partition, the streamed section
  enumeration, the spectral measure.
- The `complete=false` flag is part of the contract. A prefix is a certified
  lower bound on the minimum and nothing more. The paper reports which rows
  are complete and which are prefixes.
- The `group` versus `presentation` tag is part of the contract. A barcode
  that depends on the generating tuple cannot certify a non-isomorphism. The
  atlas stores it as a presentation label.

---

## 7. Experiments

Each experiment has a hypothesis, a method, an output, a cost, a risk, and a
section. The all-five search and the information calculations are the two
flagship programmes.

### E1. Extension-site pass

**Hypothesis**: the level kernels of the atlas carry non-abelian cocycle data
that the cheap sites do not see, and the extension site is the highest-value
addition for other researchers.

**Method**: for every level kernel \(1\to N\to G_n\to G_{n-1}\to1\), compute
`TwistPair` and `ConjugacyLiftProfile`. For kernels with a small section
count, compute `ExtensionProfile`. For large kernels, run `SectionProfileC`
with a limit and record `complete=false`. The small validation cases are the
D8/Q8 kernel (2,097,152 sections, 2.38 s, minDistinct 2, nonsplit) and the
Grigorchuk level-3 kernel (2^28 sections, 79 s, 143 MB, minDistinct 1,
16 minimizers).

**Output**: `extension_site.jsonl` and the `extension_level` table. Fields:
presentation, level, kernel order, quotient order, \(I_\alpha\),
\(I_\alpha^{\mathrm{out}}\), \(I_c\), split, minDistinct, minimizers, profile,
complete, seconds.

**Cost**: small for abelian kernels. Large for non-abelian kernels at depth.
The pass is staged, small kernels first.

**Risk**: the section count explodes. Mitigation: certified prefixes, the
action defect, and exact small cases. The paper reports the boundary.

**Section**: 6, 11.

### E2. Class-compressed cloud matrix

**Hypothesis**: the cloud distance matrix can be computed from the class table
and the structure constants in time polynomial in the number of classes,
without enumerating the group.

**Method**: for classes \(C_i,C_j,C_k\), compute the number
\(a_{ijk}=|\{(g,h)\in C_i\times C_j:g^{-1}h\in C_k\}|\) from the class
multiplication coefficients. The distance between a pair in \(C_i\times C_j\)
is determined by the class of \(g^{-1}h\). Build the \(k\times k\) class
distance table, then the full matrix on demand. Validate against
`CloudDistanceMatrix` for every group of order at most 255 and for the level
quotients of order at most 20,000. Measure the speedup on the Grigorchuk level
5 (619 classes against 4,194,304 elements) and the A6 level 2 (2,744 classes
against \(7.8\times10^{17}\) elements, where the full matrix is impossible but
the class table is not).

**Output**: `cloud_class_matrix.g`, `cloud_class_matrix.json`, the new package
function `CloudDistanceMatrixFromClasses`, and the validation table.

**Cost**: \(O(k^3)\) field operations plus the class computation. For
\(k=619\), \(2.4\times10^8\) operations, feasible. For \(k=2{,}744\),
\(2\times10^{10}\), near the limit, staged by class pairs.

**Risk**: the structure constants are expensive to compute in GAP for large
classes. Mitigation: compute them from the class representatives and the
conjugacy test, cache the table, and stop at the stated cap.

**Section**: 3.2, 9.

### E3. The all-five search

**Hypothesis**: a larger atlas with deeper levels and longer words contains a
presentation where all five sites do independent work, or a tower where each
site has a witness at some level. The current 1,688 five-site pairs are the
baseline.

**Method**: five sub-searches.

- **E3a. Hub search.** Build the graph of pairwise unique witnesses. The
  vertices are presentations, the edges are labelled by the unique site. Find
  a vertex with edges of at least three labels (cloud, extension, Gibbs), or
  all five labels under the cover and budgeted notions. The current data has
  disjoint witness sets, so the hub search needs new data.
- **E3b. Tower-level witnesses.** For each presentation, for each site, find
  a partner and a level where the site uniquely separates the two towers.
  The partner and the level can depend on the site. A tower with witnesses
  for all five sites across levels is a five-site tower.
- **E3c. Product construction.** Take the three independent witness pairs
  (cloud, extension, Gibbs) and form direct products with a common factor.
  Test whether the unique separations survive. The cloud product lemma
  suggests they do for the cloud site. The extension and Gibbs sites need
  computation.
- **E3d. Budgeted necessity.** For each site, find a level or a group where it
  is the only computable site at a stated budget and it separates. Growth at
  order \(2^{42}\), cloud at order 4,194,304, extension at \(2^{28}\) sections,
  Gibbs at 1,024 vertices.
- **E3e. Enlarged cover.** Run longer words (length 6 to 8) and deeper levels
  (6 to 8) for the families where the current cover is four sites. The target
  is more five-site pairs and more four-site pairs with Gibbs instead of
  orbital.

**Output**: `all_five_search.json`, the hub table, the tower-level table, the
product table, the budget table, and the enlarged cover counts.

**Cost**: the hub and tower-level searches read the existing pair table. The
product and enlarged-cover searches need new level computations. The cost is
dominated by the deeper levels, which are the same order as the current shard
runs.

**Risk**: no hub is found. Mitigation: the tower-level and budgeted notions
are designed to succeed even when the strict single-level hub does not exist.
The paper reports which notion is satisfied.

**Section**: 6.

### E4. Information calculations

**Hypothesis**: the five sites carry different amounts of information, the
information gain of a site predicts whether it is necessary, and the residual
loss profile explains the level transport.

**Method**: six sub-computations.

- **E4a. Class entropy.** For every level group, compute the class
  distribution \(p_C=|C|/|G|\), the Shannon entropy
  \(H_{\mathrm{cl}}(G)\), and the expected defect
  \(\mathbb E[D(g)]\). Use the centralizer spectrum.
- **E4b. Residual loss profile.** For every level projection in the atlas,
  compute the distribution of \(r_{m,n}(g)\), the expected loss
  \(\mathbb E[\log_2 r]\), the maximum loss, and the fraction of zero-loss
  elements. Use the class table and the projection.
- **E4c. Site mutual information.** Over the atlas pairs, compute the mutual
  information between each pair of site fingerprints. Compute the conditional
  entropy of the pair-separation pattern given each site. Compute the
  information gain of adding a site to the cover.
- **E4d. Spectral entropy.** Compute \(H_n(\theta)\), the von Neumann
  entropy, the heat capacity, the Kubo-Mori curvature, and the Fisher
  information for the Grigorchuk and Basilica towers, levels 4 to 12.
- **E4e. Barcode entropy.** Compute the persistent entropy of the Gibbs
  filtration, the total persistence, and the birth entropy for the atlas
  presentations. Relate to the class exponent.
- **E4f. Growth information.** Compute \(\log_2 k(G_n)\), the exponent
  \(\alpha_n\), the information acceleration \(\alpha_n-\alpha_{n-1}\), and
  the doubling levels.

**Output**: `information.json`, `information_level` table, `site_information`
table, the dictionary table, the mutual information matrix, and the figures.

**Cost**: E4a, E4b, E4c and E4f read the existing data. E4d and E4e need the
spectral and barcode computations.

**Risk**: the mutual information is estimated from a finite sample and the
class labels are derived from the sites. Mitigation: report the estimator, the
bias correction, and the caveat. Use the symmetry classes as a second label.

**Section**: 7.

### E5. Spectral fingerprint

**Hypothesis**: the full spectrum of the symmetrized Laplacian stabilizes
fast enough that the Gibbs entropy converges, and the spectral measure
explains the Basilica level independence.

**Method**: for the Grigorchuk and Basilica towers, levels 4 to 12, compute
the eigenvalues of \(L_n(\theta)\) by sparse Lanczos for the uniform and the
paper's weights. Validate \(m_2\) against the exact formula at every level.
Compute \(H_n(\theta)\) from the spectral decomposition and compare with the
dense C kernel at levels up to 10. Compute the heat capacity and the
Kubo-Mori curvature from the spectral data.

**Output**: `spectral_fingerprint.json`, eigenvalue histograms, \(m_2(n)\),
\(H_n(\theta)\), the heat capacity, the curvature.

**Cost**: \(O(n^2)\) per Lanczos iteration, \(O(n)\) memory. Level 12 is 4,096
vertices, feasible. Level 14 is 16,384, possible with a sparse solver if the
graph is sparse.

**Risk**: the Lanczos convergence is slow near the bottom of the spectrum.
Mitigation: use a shift-invert or Chebyshev filter, and report the residual.

**Section**: 7.5.

### E6. Entropy and Kubo-Mori extension

**Hypothesis**: the entropy limits are stable under extrapolation and the
Kubo-Mori curvature separates the families at every computed level.

**Method**: extend the weight scan to levels 12 to 14. Fit the sequence with
a three-parameter model \(H_n=H^*+a/n+b/n^2\), report the limit and the
standard error. Repeat for the curvature. Compare the fits across weights.

**Output**: `entropy_limits.json`, the fit table, the error bars, the
convergence figure.

**Cost**: one spectral computation per level and weight.

**Risk**: the fit is not identifiable from four or five points. Mitigation:
report the raw sequence and the fit, not only the extrapolation. The paper's
claim is numerical convergence, not a proof.

**Section**: 7.5.

### E7. Prediction backtest

**Hypothesis**: the growth models in the atlas predict held-out levels better
than a constant-rate baseline, and the residuals identify the families where
the prediction fails.

**Method**: for every presentation with at least five OK levels, fit on levels
\(1,\dots,n-1\) and predict level \(n\). Compare `level_linear`,
`order_power`, and a new model that adds the extension and cloud features.
Report the log error, the calibration, and the failures. Do the same for the
A4 to A7 towers and the class-poor census.

**Output**: `backtest.json`, the error table, the calibration plot, the list
of failures.

**Cost**: cheap, it reads the existing level table.

**Risk**: the sample is small and correlated. Mitigation: leave-one-family-out
cross-validation and a clear statement that the backtest is descriptive.

**Section**: 9 and 11.

### E8. Automata statistics

**Hypothesis**: the class-poor automata have structural features that predict
the fingerprint class, and the exhaustive universes are sparse enough that the
screen is the right instrument.

**Method**: for the 5,832 binary 3-state automata, compute features: number of
states, activity, period, Mealy graph cycles, root permutations, the order
rate, the class exponent, the fingerprint class. Fit a decision tree and a
logistic model with cross-validation. For the 4,251,528 ternary screen, report
the aggregate yield and the enrichment pipeline.

**Output**: `automata_stats.json`, the feature table, the tree, the
correlation heatmap.

**Cost**: cheap for the 5,832 universe, already collected for the ternary
screen.

**Risk**: the features are correlated and the tree overfits. Mitigation:
report the cross-validated accuracy, not the training accuracy.

**Section**: 8.

### E9. Atlas v1 build

**Hypothesis**: the new site and information data can be added without
breaking the schema, the views, or the build time.

**Method**: add the `extension_level`, `cloud_level`, `spectral_level`,
`information_level`, `site_information`, `prediction_backtest` and `ledger`
tables. Rebuild from the JSON sources. Run the site pass on the new data.
Check the pair table and the views. Freeze v1.0 with a DOI.

**Output**: `atlas_v1.sqlite`, the CSV export, the static browser, the
checksums.

**Cost**: the current build is 2.3 seconds. The new tables add the E1 to E8
outputs.

**Risk**: the schema migration breaks a view. Mitigation: build a fresh
database, not an in-place migration, and run the query cookbook as a test.

**Section**: 5 and 12.

### E10. Reproducibility audit

**Hypothesis**: a fresh machine can reproduce every table and figure from the
released data and scripts.

**Method**: a clean container with GAP 4.12 and 4.13, FR, gcc, Python 3. The
`make all` target runs the package tests, rebuilds the atlas from the frozen
JSON, and regenerates the figures. Compare the checksums.

**Output**: `reproducibility.log`, the version table, the checksum table.

**Cost**: one long run, staged.

**Risk**: the GAP version changes the class ordering. Mitigation: compare
invariants, not row order, and store canonical sorted forms.

**Section**: 12.

---

## 8. Information calculations: the dictionary

This is the quantitative core of the paper. Each quantity is a number in bits,
computed from the atlas or from a level group.

| object | quantity | formula | site | status |
|---|---|---|---|---|
| class distribution | Shannon entropy | \(H_{\mathrm{cl}}(G)=-\sum_C \frac{|C|}{|G|}\log_2\frac{|C|}{|G|}\) | cloud | computed |
| class size | expected defect | \(\mathbb E[D(g)]=\frac1{|G|}\sum_g\log_2|[g]|\) | cloud | computed |
| level projection | expected residual loss | \(\mathbb E[\log_2 r_{m,n}(g)]\) | level growth | computed |
| level projection | max loss | \(\max_g\log_2 r_{m,n}(g)\) | level growth | computed |
| level projection | zero-loss fraction | \(\frac{|\{g:r_{m,n}(g)=1\}|}{|G_m|}\) | level growth | computed |
| pair of sites | mutual information | \(I(F_s;F_t)\) over the atlas | all | computed |
| pair-separation pattern | entropy | \(H(\text{pattern})\), pattern in \(\{0,2,4,5\}\) | all | computed |
| pair-separation pattern | conditional entropy | \(H(\text{pattern}\mid F_s)\) | all | computed |
| Gibbs state | relative entropy | \(H_n(\theta)=\frac1{\ln2}D_{\mathrm{rel}}(\rho_n(\theta)\|\rho_n(\theta_{\mathrm{unif}}))\) | Gibbs | computed |
| Gibbs state | von Neumann entropy | \(S(\rho)=-\tr\rho\log_2\rho\) | Gibbs | computed |
| spectral measure | second moment | \(m_2(\theta)=\frac1N\tr L_n(\theta)^2\) | Gibbs | proved |
| spectral measure | heat capacity | \(F_n''(0)\) | Gibbs | proved |
| spectral family | Kubo-Mori curvature | Hessian of the relative entropy | Gibbs | numerical |
| barcode | persistent entropy | \(-\sum_i \frac{\ell_i}{L}\log_2\frac{\ell_i}{L}\) | Gibbs | computed |
| barcode | total persistence | \(\sum_i\ell_i\) | Gibbs | computed |
| growth | class information | \(\log_2 k(G_n)\) | level growth | computed |
| growth | class exponent | \(\alpha_n=\log k(G_n)/\log|G_n|\) | level growth | computed |
| growth | information acceleration | \(\alpha_n-\alpha_{n-1}\) | level growth | computed |
| growth | doubling levels | \(\log 2/\text{rate}\) | level growth | computed |

The text explains each quantity in one paragraph, with the exact identity if
there is one, the estimator if there is not, and the caveat.

The mutual information matrix is the key new object. It is a \(5\times5\)
symmetric matrix over the atlas pairs. The diagonal is the entropy of each
site fingerprint. The off-diagonal is the shared information. The matrix is
the quantitative version of the three-axis finding. It shows which sites are
redundant and which are independent.

The information gain of a site is the increase in the mutual information with
the pair-separation pattern when the site is added to the cover. It is a
principled version of "necessity". The paper reports the gain for each site
and each family.

---

## 9. Atlas v1: schema additions

The current schema has `presentation`, `level`, `growth`, `prediction`,
`site_level`, `site_summary`, `pair`, `site_necessity`, `site_value`,
`presentation_class`, `relation`. The new tables:

```sql
CREATE TABLE extension_level (
  presentation TEXT,
  n INTEGER,
  kernel_order TEXT,
  quotient_order TEXT,
  I_alpha REAL,
  I_alpha_out REAL,
  I_c REAL,
  split INTEGER,
  min_distinct INTEGER,
  minimizers INTEGER,
  profile TEXT,
  complete INTEGER,
  seconds REAL,
  PRIMARY KEY (presentation, n)
);

CREATE TABLE cloud_level (
  presentation TEXT,
  n INTEGER,
  method TEXT,          -- enumerate, class, triangle
  classes INTEGER,
  distance_hash TEXT,
  triangle_hash TEXT,
  strict_gain_partner TEXT,
  seconds REAL,
  PRIMARY KEY (presentation, n)
);

CREATE TABLE spectral_level (
  presentation TEXT,
  n INTEGER,
  theta TEXT,
  m2 REAL,
  entropy REAL,
  heat_capacity REAL,
  eigenvalue_hash TEXT,
  seconds REAL,
  PRIMARY KEY (presentation, n, theta)
);

CREATE TABLE information_level (
  presentation TEXT,
  n INTEGER,
  class_entropy REAL,
  expected_defect REAL,
  residual_loss REAL,
  max_loss REAL,
  zero_loss_fraction REAL,
  barcode_entropy REAL,
  total_persistence REAL,
  class_information REAL,
  alpha REAL,
  acceleration REAL,
  PRIMARY KEY (presentation, n)
);

CREATE TABLE site_information (
  site_a TEXT,
  site_b TEXT,
  mutual_information REAL,
  conditional_entropy REAL,
  sample_size INTEGER,
  PRIMARY KEY (site_a, site_b)
);

CREATE TABLE prediction_backtest (
  presentation TEXT,
  train_levels INTEGER,
  target_level INTEGER,
  model TEXT,
  predicted REAL,
  observed REAL,
  log_error REAL,
  confidence REAL,
  PRIMARY KEY (presentation, train_levels, target_level, model)
);

CREATE TABLE ledger (
  id TEXT PRIMARY KEY,
  question TEXT,
  method TEXT,
  result TEXT,
  status TEXT,
  evidence TEXT,
  section TEXT,
  use TEXT
);
```

The new views:

- `v_ledger`: the ledger with the evidence path.
- `v_extension_witness`: pairs where the extension site is the unique
  separator.
- `v_cloud_strict_gain`: pairs where the cloud site separates and the
  spectrum does not.
- `v_entropy_convergence`: the entropy sequence per presentation and weight.
- `v_backtest_error`: the error summary per model and family.
- `v_site_status`: the coverage and completeness per site.
- `v_information_gain`: the information gain per site and family.
- `v_five_site_cover`: the pairs where all five sites separate.
- `v_tower_witness`: the tower-level witness table.

The schema rule: every new site row carries `complete` and `seconds`. A row
without a completeness flag is not allowed. This is how the atlas keeps the
prefix rows honest.

---

## 10. Figures and tables

### Figures

1. **The pipeline**. Presentation to level quotient to five site payloads to
   the atlas. A block diagram, not a decorative graphic.
2. **The complexity map**. Measured time against instance size for the five
   sites, with the compression arrows. Log-log axes, one panel per site.
3. **The atlas at a glance**. Presentations, levels, pairs, and site rows by
   source. A small multiple bar chart.
4. **The five-site cover**. The pair separation matrix and the cover counts.
   A \(5\times5\) heatmap plus a stacked bar of the 0, 2, 4 and 5 patterns.
5. **The witness graph**. Presentations as vertices, unique witnesses as
   labelled edges, the hub search highlighted. A force-directed graph or a
   bipartite layout.
6. **The fingerprint collapse**. 363 words to 13 classes, 5,832 automata to
   42 fingerprints, 4,251,528 ternary automata to 43 enriched fingerprints.
   A Sankey or a stacked bar.
7. **The class-poor frontier**. Class exponent against order rate, colored by
   family, with the A4 to A7 towers and the growing-rank curve.
8. **The A7 flattening**. Exponent against level for A4, A5, A6, A7, with the
   level-4 point and the shrinking drops annotated.
9. **The defect information**. \(D_n(a),D_n(b),D_n(c),D_n(d)\) against level
   for the Grigorchuk group, from Paper B, with the log order for scale.
10. **The exact spectral anchor**. \(m_2(n)\) for Grigorchuk and Basilica,
    exact curves, with the gap \(1/32\).
11. **The entropy scan**. \(H_n(\theta)\) against level for the weights, with
    the extrapolated limits and the error bars.
12. **The site mutual information**. A \(5\times5\) heatmap of the shared
    information, with the three-axis block structure annotated.
13. **The residual loss profile**. The distribution of \(\log_2 r\) for the
    Grigorchuk levels 2 to 4, and the expected loss against level.
14. **The class entropy**. \(H_{\mathrm{cl}}(G_n)\) against \(\log_2|G_n|\)
    for the atlas families, colored by class-poorness.
15. **The backtest**. Predicted against observed class number at the
    held-out level, by model, with the identity line.
16. **The ledger**. A stacked bar of the 35 rows by status and use.

### Tables

1. The status ledger, complete.
2. The complexity table.
3. The information dictionary.
4. The package API.
5. The atlas schema.
6. The atlas sources and scale.
7. The five-site cover counts.
8. The unique witnesses per site.
9. The all-five search results.
10. The exhaustive universes and yields.
11. The exact class numbers at scale.
12. The class-poor census record holders.
13. The extension profiles for representative kernels.
14. The entropy and curvature values.
15. The mutual information matrix.
16. The backtest errors.
17. The benchmark suite.
18. The comparison with `cohomolo`, HAP, FR, and `ConjugacyClasses`.
19. The reproducibility checklist.

Every figure and table has a script and a data file. The caption says which
ledger rows it supports.

---

## 11. Package engineering

### New functions

- `CloudDistanceMatrixFromClasses(G)`: the class-compressed cloud table.
- `SpectralFingerprint(G, X, gens, theta)`: eigenvalues, \(m_2\), entropy.
- `SiteAudit(G, X, gens, theta)`: the five site payloads in one record, with
  status flags.
- `InformationProfile(G)`: class entropy, expected defect, class information.
- `ResidualLossProfile(pi)`: the loss distribution for a surjection.
- `AtlasRecord(presentation, n)`: the JSON record for the atlas.
- `LedgerStatus(id)`: the ledger row for a computation.

### New kernel

- `spectral_lanczos.c`: a sparse Lanczos routine for the symmetrized
  Laplacian, with a Chebyshev or shift-invert option. It returns the
  eigenvalues, the \(m_2\), the entropy, and the residual. It is optional,
  like the existing three kernels.

### Tests

- Differential tests against `cohomolo` and HAP for the abelian-coefficient
  cases. The extension profile must agree with the classical \(H^2\) when the
  kernel is abelian and the action is trivial.
- Differential tests against `ConjugacyClasses` for `ConjugacyLiftProfile`
  and `NottinghamClassNumber` at small orders.
- Property tests for the residual loss formula on random surjections. The
  identity \(D_n=D_m-\log_2 r\) must hold to the bit.
- Oracle tests for the spectral code against the exact \(m_2\) formula.
- Brute-force tests for `CloudDistanceMatrixFromClasses` against
  `CloudDistanceMatrix` on all groups of order at most 255.
- Regression tests for the atlas schema and the query cookbook.
- Information tests: the class entropy computed from the spectrum must equal
  the class entropy computed from the class list.

### CI

- GitHub Actions matrix: GAP 4.12, 4.13, 4.14, with FR, gcc and clang.
- `make test` runs the GAP test suite and the C kernel tests.
- `make atlas-smoke` builds a two-presentation atlas and runs the views.
- The paper build is separate, with `latexmk`.

### Release

- Version 0.2.0 with the paper.
- GAP package submission.
- Zenodo DOI for the atlas v1.0.
- A `CITATION.cff` file.

---

## 12. Related work and community interface

### The comparison table

| capability | cohomolo | HAP | FR | GAP classes | this package |
|---|---|---|---|---|---|
| abelian-coefficient cohomology | yes | yes | no | no | yes, as a special case |
| non-abelian kernel extension profile | no | no | no | no | yes |
| centralizer spectrum from classes | no | partial | no | partial | yes |
| conjugation cloud metric | no | no | no | no | yes |
| Fisher-colored orbital complex | no | no | no | no | yes |
| Gibbs-filtered Schreier barcode | no | no | no | no | yes, GAP and C |
| self-similar level quotient pipeline | no | no | yes | no | yes, via FR |
| atlas and SQL query layer | no | no | no | no | yes |

The text says "to our knowledge" and invites correction. The table is a
capability map, not a claim of superiority.

### The communities

- **Computational group theory**: the package, the kernels, the benchmarks,
  the tests. The concrete ask: use the non-abelian extension profile on your
  own extensions, and send us the hard cases.
- **Self-similar groups**: the level-quotient pipeline, the class-poor
  census, the A4 to A7 towers, the Grigorchuk and Basilica spectra. The
  concrete ask: add your favourite presentation to the atlas, or give us the
  level quotients we cannot compute.
- **Cohomology of groups**: the non-abelian \(H^2\) section profile, the twist
  pair, the relation to the classical extension problem. The concrete ask:
  compare the profile with the classical invariants on your examples.
- **Information geometry**: the exact centralizer kernel, the residual loss,
  the Gibbs entropy of the Fisher-Laplacian, the Kubo-Mori curvature. The
  concrete ask: prove or refute the entropy limit.
- **Experimental mathematics**: the atlas as a reproducible data set. The
  concrete ask: reuse the schema and the query layer.

### The challenge list

Six open problems with exact inputs:

1. Find a tower-level pair separated by cloud but not by spectrum, or prove
   that none exists for the tested family.
2. Prove the Gibbs entropy limit for the Basilica tower, or prove that the
   level independence is exact.
3. Compute the Grigorchuk level-5 extension profile completely, or prove a
   certified lower bound better than the current prefix.
4. Extend the nucleus class generator to level 6 and compare with the 61,216
   classes of the direct computation.
5. Prove or refute the subexponential conjugacy growth of the Bishop-Schesler
   group over the Grigorchuk base.
6. Find a finitely generated self-similar group with class-poor level
   quotients and subexponential conjugacy growth, or prove that the two
   properties are incompatible for the family.

---

## 13. The information-theory case

The paper makes the case in five steps, each with a computation.

**Step 1. The information quantities are exact.** The centralizer kernel, the
residual loss, the second moment and the heat capacity are identities, not
analogies. The paper verifies them at scale and uses them as test oracles.

**Step 2. The quantities are computable.** The five sites run in polynomial
time in the finite instance. The atlas computes them for 604 presentations.
The class-compressed cloud matrix and the spectral fingerprint extend the
reach.

**Step 3. The quantities separate where the classical invariants do not.** The
finite cloud certificates (order 128), the orbital barcode `32#6` against
`32#7`, the extension witness `tw_8_2` against `tw_8_3`, the Gibbs witnesses.
The paper reports the strict-gain cases and the non-witnesses with equal
prominence.

**Step 4. The information architecture is measured.** The mutual information
matrix, the information gain per site, the five-site cover, and the three-axis
reading. This is the empirical finding, supported by 348,755 pair comparisons
and the new information calculations. It is the paper's main theoretical
contribution to the information theory.

**Step 5. The limits are open and precisely stated.** The entropy limit, the
Kubo-Mori limit, the tower-level strict gain, the infinite class-poor group.
The paper states them as conjectures or open problems, with the computed
evidence and the error bars. It does not claim a general theory.

The honest sentence for the conclusion:

> The five sites are useful instruments. The atlas shows where each one is
> necessary, the information calculations say how much each one adds, and the
> boundary tells us where the next atlas has to go.

---

## 14. Writing rules

- No semicolons. No em-dashes. Short sentences. The manuscript follows the
  project style memory.
- No AI-sounding phrasing. No "delve", "landscape", "testament", "crucial",
  "pivotal", "seamless", "leverage", "robust" unless it is a technical term.
- Every claim has a status. Use the ledger IDs in the prose: "the extension
  witness (L12) is `tw_8_2` against `tw_8_3`".
- The positive results lead. The boundary results are in Section 6.5 and
  Section 10, not in the abstract.
- Every number has a file. Every figure has a script. Every table has a
  checksum.
- The paper says "we do not know" when it does not know. The words "open",
  "bounded", "prefix" and "conjecture" are used precisely.
- The abstract leads with the package, the atlas, the five-site cover, and the
  information calculations. It mentions the boundary in one sentence.
- The introduction gives a researcher a reason to keep reading: a workflow
  they can copy in the first five pages.

---

## 15. Timeline

**Phase 0, week 1. Freeze the ledger and the repo.**

- Create `computational_paper/` with `paper/`, `experiments/`, `data/`,
  `figures/`, `scripts/`.
- Write `paper/ledger.md` with the 35 rows.
- Write the introduction, the five-construction primer, and the information
  dictionary.
- Set up the package CI and the atlas smoke test.

**Phase 1, weeks 2 and 3. The two core algorithms.**

- E2, the class-compressed cloud matrix.
- E1, the extension-site pass, small kernels first.
- Atlas v1 schema and the `ledger` table.

**Phase 2, weeks 3 and 4. The all-five search.**

- E3a and E3b, the hub and tower-level searches on the existing data.
- E3c, the product construction.
- E3d, the budgeted necessity table.
- E3e, the longer-word and deeper-level runs, staged.

**Phase 3, week 5. The information calculations.**

- E4a, E4b, E4c and E4f, from the existing data.
- E5 and E6, the spectral fingerprint and the entropy extension.
- The mutual information matrix and the information gain table.

**Phase 4, week 6. The statistics and the atlas build.**

- E7, the prediction backtest.
- E8, the automata statistics.
- E9, the atlas v1 build.
- All figures and tables generated from the frozen data.

**Phase 5, week 7. The draft.**

- Sections 4 to 13.
- The reproducibility audit, E10.
- The internal review pass.

**Phase 6, week 8. The submission.**

- Polish, bibliography, GAPDoc, Zenodo DOI.
- The cover letter states the five-site cover, the all-five search, and the
  information calculations.
- Submit to JSC.

The fallback is a shorter software and atlas paper for ACM CCA, with the full
JSC paper as the extended version. The fallback still contains the five-site
cover, the all-five search, and the information calculations.

---

## 16. Risks

| risk | likelihood | impact | mitigation |
|---|---|---|---|
| The extension site is infeasible at depth | high | medium | certified prefixes, action defect, exact small kernels, report the boundary |
| The strict hub is empty | high | medium | the tower-level and budgeted notions are designed to succeed, report which notion holds |
| The product construction destroys the unique separations | medium | medium | test the products on the small witness pairs first, report the failure as a boundary |
| The information estimates are biased | medium | medium | report the estimator and the bias correction, use the symmetry classes as a second label |
| The entropy fit is not identifiable | medium | medium | report the raw sequence and the exact anchor, claim numerical convergence only |
| The spectral kernel is too slow | medium | medium | dense up to 1024, Lanczos up to 4096, stop at the horizon |
| Overlap with Papers A and B | medium | high | cite as companion papers, focus on algorithms and data, check the journal policy |
| The atlas is a moving target | high | medium | freeze v1.0 with a DOI, later additions in a separate version |
| The paper is too long for JSC | medium | medium | move the raw tables to the appendix or the data note, keep the ledger in the main text |

---

## 17. Acceptance criteria

The paper is ready when:

1. Every table and figure reproduces from the released data and scripts.
2. Every claim has a ledger row with a status and an evidence file.
3. The package passes its tests on at least two GAP versions.
4. The complexity table is correct and does not claim polynomial time in the
   level index.
5. The five-site cover counts are reported, with the 1,688 five-site pairs and
   the 535 four-site pairs.
6. The all-five search reports the hub, tower-level, product and budgeted
   results, whichever succeed.
7. The information calculations report the class entropy, the residual loss
   profile, the mutual information matrix, the spectral entropy and the
   growth information.
8. The boundary results are in Section 6.5 and Section 10, with the theorem
   for level growth and the empirical status of orbital.
9. A reader from computational group theory, self-similar groups, or
   information geometry can find a workflow in Section 11 and run it.
10. The data release has a DOI, checksums, and a one-command reproduction.

---

## 18. Immediate next actions

1. Create the repo structure and `paper/ledger.md`.
2. Write the introduction with the five-site cover and the three workflows in
   the first five pages.
3. Write the information dictionary and the complexity table.
4. Implement E2, the class-compressed cloud matrix, and validate it against
   `CloudDistanceMatrix` on the small groups.
5. Run E1 on the D8/Q8 kernel and the Grigorchuk level-3 kernel to validate
   the extension pipeline.
6. Run E3a and E3b on the existing pair table to see whether a tower-level
   five-site witness already exists.
7. Add the `ledger`, `information_level` and `site_information` tables to the
   atlas schema.
8. Freeze the pair list for E3e before running the deeper levels.
9. Do not run the large experiments until the ledger and the schema are
   stable.

The order matters. The ledger and the information dictionary come first,
because they decide what the paper measures. The schema comes second, because
it decides what the experiments can store. The searches come third. The prose
comes last.

---

## Appendix: the one-paragraph version

The paper is a computational atlas for the five geometric-information sites of
self-similar groups. It gives polynomial-in-the-instance algorithms and a GAP
package for all five, a reproducible atlas of 604 presentations and 348,755
pair comparisons, a five-site cover with 1,688 pairs where all five sites
separate, a search for presentations where all five sites do independent work,
and a set of information calculations that quantify what each site adds. The
information calculations include class entropy, residual loss, site mutual
information, spectral entropy, barcode entropy and growth information. The
boundary results are reported as boundaries: level growth is a shadow of the
cloud spectrum, and the orbital site is empirically a shadow of extension or
Gibbs. The paper leads with what other researchers can do with the package and
the atlas, and it reports the boundary so that the next atlas knows where to
push.
