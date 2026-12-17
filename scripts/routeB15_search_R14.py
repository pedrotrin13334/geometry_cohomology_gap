#!/usr/bin/env python3
"""Route B15 memory-light reduced-word DFS at length 14 in W2.

Records unique commuter permutations/words among all reduced length-14 words.
Does not store the full visited ball.  Writes output/routeB15_search_R14.json.
"""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

INV = (2, 3, 0, 1)


def main():
    D = 2
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    gens = [np.array(gx, dtype=np.uint16), np.array(gy, dtype=np.uint16)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)
    X = gens[0]
    target_len = 14
    comm_words = 0
    found = {}
    t0 = time.time()

    def dfs(depth, last, p, word):
        nonlocal comm_words
        if depth == target_len:
            if np.array_equal(p[X], X[p]):
                comm_words += 1
                kb = p.tobytes()
                if kb not in found:
                    found[kb] = tuple(word)
            return
        for li in range(4):
            if depth > 0 and li == INV[last]:
                continue
            word.append(li)
            dfs(depth + 1, li, p[gens[li]], word)
            word.pop()

    dfs(0, -1, ident, [])
    out = dict(
        source="routeB15_search_R14",
        D=2, length=target_len,
        total_reduced_words=4 * (3 ** (target_len - 1)),
        commuter_words_found=comm_words,
        unique_commuter_perms_found=len(found),
        commuter_words=[list(w) for w in found.values()],
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB15_search_R14.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "commuter_words"},
                     indent=1))


if __name__ == "__main__":
    main()
