#!/usr/bin/env python3
"""Route B30: D_delta lower bound, relator-split K_j^alpha elements, witnesses."""
from __future__ import annotations
import json
import math
import re
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens, cycles_of_list


def ord_y_lower(d):
    """ord(Y_d) = lcm of orders of b_m for m=5..d+4."""
    L = 1
    for m in range(5, d + 5):
        o = m if m % 2 == 1 else m - 1
        L = math.lcm(L, o)
    return L


def eval_word(D, tokens):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    G = [np.array(gx, dtype=np.uint16), np.array(gy, dtype=np.uint16)]
    G += [np.argsort(g).astype(np.uint16) for g in list(G)]
    names = {"X": 0, "Y": 1, "Xi": 2, "Yi": 3}
    q = np.arange(N, dtype=np.uint16)
    for tok in tokens:
        q = q[G[names[tok]]]
    return q, G, ms[D]


def classify_alpha(D, q, m):
    N = len(q)
    nlow = N // m
    X, Y, Xi, Yi = (None, None, None, None)
    # rebuild X for commutation check via eval is unnecessary: caller supplies G
    return nlow


def main():
    t0 = time.time()

    # 1. D_delta lower bound and comparison with B13 exact rows
    b13 = json.loads((ROOT / "output" / "routeB13_free_deficit.json").read_text())
    defect_rows = []
    for row in b13["rows"]:
        R = row["R"]
        lb = 1 + int(math.floor(math.log(2 * R, 3))) if 2 * R >= 3 else 0
        obs = row["observed_stabilization_depth"]
        defect_rows.append(dict(R=R, D_delta_lower=lb,
                                observed_D_delta=obs,
                                consistent=(lb <= obs)))
    defect_table = [
        dict(R=R,
             D_delta_lower=(1 + int(math.floor(math.log(2 * R, 3)))
                            if 2 * R >= 3 else 0))
        for R in range(1, 51)
    ]

    # 2. Verify explicit K2/K3 witness words against B29 data
    witness_specs = [
        (2, "XXX", 3, "base X_2^3"),
        (2, "YiXiYiXiYXiYiXiYY", 10, "K2 fixed support R10"),
        (2, "XYYXYiYiXiYiYiXiYY", 12, "K2 fixed support R12"),
        (3, "XXXXXXXXX", 9, "base X_3^9"),
        (3, "YYXYiYiYiYiYiXiYYY", 12, "K3 fixed support R12"),
    ]
    witnesses = []
    for D, wordstr, expected_len, label in witness_specs:
        toks = re.findall(r"Yi|Xi|Y|X", wordstr)
        q, G, m = eval_word(D, toks)
        ms = {d: d + 4 for d in range(1, D + 1)}
        gx, gy = build_gens(D, ms)
        N = len(gx)
        nlow = N // m
        p0 = (np.arange(N, dtype=np.uint16).reshape(nlow, m)[:, 0] // m)
        p0 = p0.astype(np.uint16)
        X = G[0]
        ident = np.arange(N, dtype=np.uint16)
        proj = (q.reshape(nlow, m)[:, 0] // m).astype(np.uint16)
        # block permutations and support
        bps = [tuple(int(q[u * m + k] - u * m) for k in range(m))
               for u in range(nlow)]
        nz = [u for u, bp in enumerate(bps) if bp != tuple(range(m))]
        pX = np.array([gx[u * m] // m for u in range(nlow)], dtype=np.uint16)
        cycs = cycles_of_list(pX)
        cyc_len = {u: len(c) for c in cycs for u in c}
        witnesses.append(dict(
            D=D, word=wordstr, label=label,
            token_length=len(toks),
            expected_length=expected_len,
            proj_identity=bool(np.array_equal(proj, p0)),
            commutes_X=bool(np.array_equal(q[X], X[q])),
            nonidentity=bool(not np.array_equal(q, ident)),
            support_size=len(nz),
            support_cycle_lengths=[cyc_len[u] for u in nz],
        ))

    # 3. Relator-splitting words in W_3, W_4, W_5 for all a in [0,L)
    split_rows = []
    for j in (3, 4, 5):
        ms = {d: d + 4 for d in range(1, j + 1)}
        gx, gy = build_gens(j, ms)
        N = len(gx)
        m = ms[j]
        nlow = N // m
        X = np.array(gx, dtype=np.uint16)
        Y = np.array(gy, dtype=np.uint16)
        Xi = np.argsort(X).astype(np.uint16)
        Yi = np.argsort(Y).astype(np.uint16)
        ident = np.arange(N, dtype=np.uint16)
        proj0 = (ident.reshape(nlow, m)[:, 0] // m).astype(np.uint16)
        L = ord_y_lower(j - 1)
        nontriv = 0
        alpha_found = []
        for a in range(L):
            for e in (1, -1):
                q = ident.copy()
                for _ in range(a):
                    q = q[Y]
                q = q[X if e == 1 else Xi]
                for _ in range(L):
                    q = q[Yi]
                q = q[Xi if e == 1 else X]
                for _ in range(L - a):
                    q = q[Y]
                assert np.array_equal(
                    (q.reshape(nlow, m)[:, 0] // m).astype(np.uint16), proj0)
                if not np.array_equal(q, ident):
                    nontriv += 1
                    if np.array_equal(q[X], X[q]):
                        bps = [tuple(int(q[u * m + k] - u * m)
                                     for k in range(m))
                               for u in range(nlow)]
                        nz = [u for u, bp in enumerate(bps)
                              if bp != tuple(range(m))]
                        alpha_found.append(dict(
                            a=a, e=e, support_size=len(nz),
                            support_blocks=nz))
        split_rows.append(dict(
            j=j, ord_Y_lower=L, word_length=2 * L + 2,
            base_M=3 ** (j - 1), nontrivial_kernel_count=nontriv,
            alpha_fixed_count=len(alpha_found),
            all_alpha_support_one=(all(x["support_size"] == 1
                                       for x in alpha_found)
                                   if alpha_found else None),
            alpha_examples=alpha_found[:8],
        ))

    # arithmetic candidate table j=2..8
    arith = []
    for j in range(2, 9):
        L = ord_y_lower(j - 1)
        M = 3 ** (j - 1)
        plen = 2 * L + 2
        m = j + 4
        ob = m if m % 2 == 1 else m - 1
        arith.append(dict(
            j=j, m=m, ord_b_m=ob, ord_Y_lower=L,
            split_word_length=plen, base_M=M,
            shorter_than_M=(plen < M),
            local_b_power_trivial=(L % ob == 0),
        ))

    out = dict(
        source="routeB30_structural_checks",
        D_delta_lower_formula="1+floor(log_3(2R)) for 2R>=3",
        defect_rows_compared_B13=defect_rows,
        defect_lower_table_R1_50=defect_table,
        witnesses=witnesses,
        relator_split_rows=split_rows,
        arithmetic_table=arith,
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output" / "routeB30_structural_checks.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "defect_rows": defect_rows,
        "witnesses": witnesses,
        "relator_split": [
            {k: v for k, v in row.items() if k != "alpha_examples"}
            for row in split_rows
        ],
        "arithmetic": arith,
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
