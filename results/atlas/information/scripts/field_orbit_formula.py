#!/usr/bin/env python3
"""Count field-automorphism orbits on the classes of PSL(2, 2^f).

For q = 2^f, SL(2, q) = PSL(2, q) has q + 1 conjugacy classes:

* identity,
* one class of involutions (unipotent),
* (q - 2)/2 split semisimple classes, indexed by unordered pairs
  {lambda, lambda^-1} with lambda in F_q^* and lambda != 1,
* q/2 non-split semisimple classes, indexed by unordered pairs
  {lambda, lambda^-1} with lambda^(q+1) = 1, lambda not in F_q^*.

The field automorphism sigma: lambda -> lambda^2 fixes the identity and
the involution class.  On a pair {lambda, lambda^-1} of order n it acts
with orbit size

    h(n) = min { k >= 1 : 2^k = +-1 (mod n) }.

All classes with parameter order n form free h(n)-orbits, and there are
phi(n)/2 of them for each divisor n > 1 of q - 1 (split case) or q + 1
(non-split case).  Hence the number of orbits is

    o(q) = 2 + sum_{n | q-1, n>1} phi(n)/(2 h(n))
             + sum_{n | q+1, n>1} phi(n)/(2 h(n)).

The derivation assumes q even.  The script checks the formula against
the GAP enumeration for f = 2..6 and then extends the table.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from sympy import divisors, factorint, totient

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"

# Values obtained by direct GAP enumeration in field_orbit_scaling.g.
GAP_CHECK = {2: 4, 3: 5, 4: 7, 5: 9, 6: 15}


def h(n: int) -> int:
    """Smallest k >= 1 with 2^k = +-1 mod n."""
    if n == 1:
        return 1
    value = 2 % n
    k = 1
    while value not in (1, n - 1):
        value = (value * 2) % n
        k += 1
        if k > n + 1:
            raise RuntimeError(f"order of 2 mod {n} did not terminate")
    return k


def orbit_count(f: int) -> dict:
    q = 2**f
    split = 0
    split_terms = []
    for n in sorted(divisors(q - 1)):
        n = int(n)
        if n == 1:
            continue
        term = int(totient(n)) // (2 * h(n))
        split += term
        split_terms.append((n, int(totient(n)), h(n), term))
    non_split = 0
    non_split_terms = []
    for n in sorted(divisors(q + 1)):
        n = int(n)
        if n == 1:
            continue
        term = int(totient(n)) // (2 * h(n))
        non_split += term
        non_split_terms.append((n, int(totient(n)), h(n), term))
    orbits = 2 + split + non_split
    classes = q + 1
    return {
        "f": f,
        "q": q,
        "classes": classes,
        "orbits": orbits,
        "ratio": classes / orbits,
        "split_orbits": split,
        "non_split_orbits": non_split,
        "split_terms": split_terms,
        "non_split_terms": non_split_terms,
    }


def main() -> int:
    records = []
    for f in range(2, 33):
        rec = orbit_count(f)
        if f in GAP_CHECK:
            ok = rec["orbits"] == GAP_CHECK[f]
            print(
                f"check f={f}: formula {rec['orbits']} vs GAP "
                f"{GAP_CHECK[f]} -> {'ok' if ok else 'MISMATCH'}"
            )
            if not ok:
                return 1
        records.append(rec)
        print(
            f"f={f:2d} q={rec['q']:>12d} classes={rec['classes']:>12d} "
            f"orbits={rec['orbits']:>10d} c/o={rec['ratio']:.3f}"
        )

    out = DATA / "FIELD_ORBIT_SCALING.json"
    out.write_text(json.dumps(records, indent=2) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
