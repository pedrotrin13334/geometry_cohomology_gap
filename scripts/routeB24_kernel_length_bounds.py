#!/usr/bin/env python3
"""Route B24 first nontrivial centralizing-kernel word lengths."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    # h_j = minimal ambient word length of nonidentity in K_j^alpha.
    # Lower bounds: exact computed h2,h3; observed g_j>20 for j>=4 gives >20.
    # Upper bounds: X_j^{ord(X_{j-1})}=X_j^{3^{j-1}} lies in K_j^alpha.
    rows = [
        dict(j=2, lower=3, upper=3, exact=3, witness="X_2^3"),
        dict(j=3, lower=9, upper=9, exact=9, witness="X_3^9"),
        dict(j=4, lower=21, upper=27, exact=None, witness="X_4^27"),
        dict(j=5, lower=21, upper=81, exact=None, witness="X_5^81"),
        dict(j=6, lower=21, upper=243, exact=None, witness="X_6^243"),
    ]
    out = dict(
        source="routeB24_kernel_length_bounds",
        definition="h_j = min word length of nonidentity in K_j^alpha",
        rows=rows,
    )
    p = ROOT / "output/routeB24_kernel_length_bounds.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
