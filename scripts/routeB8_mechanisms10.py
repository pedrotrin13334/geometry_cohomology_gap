#!/usr/bin/env python3
"""Extend B7 shell mechanism decomposition to W2/W3 through radius 10.

Needed because the W4 R8->10 M2 quotient-class-enlargement classes project
into W3 shells at the same radius; the W3 R8->10 mechanism data were not in
the B7 target table (B7 stopped W3 at radius 8).

Writes output/routeB8_shell_mechanisms_ext.json.
"""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB7_shell_mechanisms import run_depth


def main():
    out = {"source": "routeB8_shell_mechanisms_ext", "depths": {}}
    for D in (2, 3):
        out["depths"][str(D)] = run_depth(D, 10)
    p = ROOT / "output/routeB8_shell_mechanisms_ext.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    for D in (2, 3):
        rec = out["depths"][str(D)]
        # print shells with R0 >= 6
        for sh in rec["shells"]:
            if sh["R0"] >= 6:
                print("D", D, sh)


if __name__ == "__main__":
    main()
