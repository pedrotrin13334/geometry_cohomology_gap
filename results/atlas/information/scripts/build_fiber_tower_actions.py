#!/usr/bin/env python3
"""Export the fiber-tower level-3 generators as ACT lines.

The generators are read from the existing GAP check
`results/atlas/grigorchuk_kernel_level3.g`.  A, B, C, D generate the
four-generator diagonal subgroup of order 28,800.  Adding W0 generates the
full level-3 group of order 103,680,000.  Both act on 400 points.
"""

from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ATLAS = HERE.parent.parent
DATA = HERE.parent / "data"
SRC = ATLAS / "grigorchuk_kernel_level3.g"
OUT = DATA / "fiber_tower_actions.txt"

NAMES = ["A", "B", "C", "D", "W0"]


def main():
    text = SRC.read_text()
    perms = {}
    for name, body in re.findall(r"^(\w+) := PermList\(\[([0-9,]+)\]\);", text, re.M):
        if name in NAMES:
            perms[name] = body
    missing = [n for n in NAMES if n not in perms]
    if missing:
        raise SystemExit(f"missing generators: {missing}")
    lines = []
    for label, gens in [
        ("fiber_tower_4gen", ["A", "B", "C", "D"]),
        ("fiber_tower_5gen", ["A", "B", "C", "D", "W0"]),
    ]:
        for i, name in enumerate(gens, start=1):
            lines.append(f"ACT\t{label}\t400\t3\t{i}\t{perms[name]}\n")
    OUT.write_text("".join(lines))
    print(f"wrote {OUT} with {len(lines)} generator lines")


if __name__ == "__main__":
    main()
