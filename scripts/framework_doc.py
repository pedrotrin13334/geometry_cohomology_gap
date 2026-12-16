#!/usr/bin/env python3
"""Write docs/framework.md with the verbatim framework summary and atlas adaptation notes."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from framework_text import FRAMEWORK_NOTE
from framework_text_v2 import FRAMEWORK_NOTE_V2
from writeback_seeds import FRAMEWORK_NOTE_SEEDS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "framework.md")

EXTRA = """

---

## v1 framework summary text (also written to `framework_notes` and `meta`)

""" + FRAMEWORK_NOTE + """

---

## v2 framework summary text (versioned revision; also written to `framework_notes` and `meta`)

""" + FRAMEWORK_NOTE_V2 + """

---

## Seed-ingestion / cross-study framework summary text (also written to `framework_notes` and `meta`)

""" + FRAMEWORK_NOTE_SEEDS + """

---

## Adaptation to this atlas (documented, not silent)

- **Atlas chosen**: `results/atlas/atlas.sqlite` (605 presentation rows).
  All 605 rows are represented in `complexity_profiles`; 518 have a
  finite-state automaton-group datum reconstructed from the atlas's
  `family`/`params` plus its stored JSON representatives and FR
  constructors, and 87 are presentation-only tower records flagged in
  `output/non_automaton_records.csv` and excluded from the 2-axis cloud.
- **Datum encoding**: the atlas stores recipes rather than an explicit
  `(S, Phi)` column.  Extraction details are in
  `docs/atlas_notes_summary.md` and `docs/schema_mapping.md`.  The
  generalized Grigorchuk and named FR groups use the FR generator/state
  recursion; sweep automata use the explicit `trans`/`outs` JSON; champions
  use their full 8/16-state transducer JSON.  The raw FR MixerMachine
  auxiliary state count is recorded but not used as k1.  No finite
  presentability is claimed from state complexity.
- **Branch subgroup K**: not supplied by the atlas database.  Consequently
  `branch_depth` and `extension_index` are `null` for every record and the
  branch booleans are filled only where atlas notes explicitly state them
  (named groups); no values are guessed.  The wreath-recursion layer remains
  separate from the axes.
- **Structural labels under evidence-only policy**: `finite-other`
  (`growth.finite=1`), documented named groups (`structural_ledger`/notes,
  propagated only over explicit `symmetry` classes), `solvable`
  (`growth.metabelian=1` level-wise flag plus meta lamplighter/metabelian
  identifications), and `other` for unlabelled infinite automaton groups.
  `simple` has zero atlas cloud records; this is reported, not filled.
- **Axis 2 audit**: numeric k2 uses normal maximal subgroup chains because
  an arbitrary maximal subgroup need not be normal and then
  `M_i/M_{i+1}` is not a group.  All automaton level quotients in this
  atlas are finite solvable (degree-2 binary tree 2-groups; degree-3 tree
  {2,3}-groups), so normal maximal chains have cyclic prime factors and
  `k1(Q_i) = min generator number = 1` (per user decision), making
  `k2^theta = Omega(|G_n|)/log2|G_n|` independent of theta on this atlas.
  This degeneracy is reported explicitly as an atlas/definition finding,
  not hidden; GAP `MaximalSubgroups` verification and alternative
  non-normal chains are recorded in `data/gap_maximal_chains.json`.
- **Axis 3**: 518 finite-state automaton records have `l=0`, `k3=0` by GNS;
  87 flagged presentation-only records have `k3_level=unknown` and are
  excluded from the collapse claim (no atlas metadata gives a Turing level).
- **Non-claims**: the geometry is effective geometry only; no manifold,
  Riemannian, symplectic, algebraic moduli space, deformation functor,
  canonical metric or immersion is claimed.  Realization/fiber enumeration,
  never unique recovery.  Only the generative-parameter seed table is
  produced; the operator R(p,d) is left for a later task.
"""


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        fh.write(EXTRA.lstrip("\n"))
    print("framework_doc: wrote", OUT)


if __name__ == "__main__":
    main()
