#!/usr/bin/env python3
"""Analyze the wreath class profiles: option 1 exact class numbers.

Reads the RESULT and VALID lines written by wreath_profiles.g, recovers
the exact class numbers of the class-poor wreath families, cross-checks
the growing-rank rows against the coloured-partition formula, and
writes wreath_class.json.

The lines may be wrapped by GAP's Print at the terminal width with a
backslash continuation, so the reader joins them before splitting on
tabs.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "wreath_profiles.tsv")
RANK = os.path.join(HERE, "wreath_rank.json")
OUT = os.path.join(HERE, "wreath_class.json")

# B name to the number of points for the symmetric-group tops.
SN = {"S3": 3, "S4": 4, "S5": 5, "S6": 6, "S7": 7, "S8": 8}


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def read_tsv(path):
    rows = []
    buf = ""
    for raw in open(path):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        rows.append(buf + line)
        buf = ""
    if buf:
        rows.append(buf)
    return [r for r in rows if r]


def colored_partitions(c, nmax):
    sig = [0] * (nmax + 1)
    for d in range(1, nmax + 1):
        for m in range(d, nmax + 1, d):
            sig[m] += d
    p = [0] * (nmax + 1)
    p[0] = 1
    for n in range(1, nmax + 1):
        p[n] = c * sum(sig[k] * p[n - k]
                       for k in range(1, n + 1)) // n
    return p


def main():
    results = []
    validations = []
    profile_done = {}
    for line in read_tsv(TSV):
        parts = line.split("\t")
        if parts[0] == "PROFDONE":
            profile_done[parts[1]] = dict(classes=int(parts[2]),
                                          seconds=int(parts[3]) / 1000.0)
        elif parts[0] == "RESULT":
            aname, bname, cA, order, k, note = parts[1:7]
            order = int(order)
            k = int(k)
            results.append(dict(
                family="wc_%s_%s" % (aname.lower(), bname.lower()),
                A=aname, B=bname, colors=int(cA), note=note,
                order=str(order), classes=str(k),
                alpha=log_int(k) / log_int(order),
                log10_order=round(log_int(order) / math.log(10), 2),
                log10_classes=round(log_int(k) / math.log(10), 2)))
        elif parts[0] == "VALID":
            pair, formula, actual, ms = parts[1:5]
            validations.append(dict(pair=pair, formula=int(formula),
                                    gap_classes=int(actual),
                                    agree=int(formula) == int(actual),
                                    seconds=int(ms) / 1000.0))

    crosschecks = {}
    for r in results:
        b = r["B"]
        if b in SN and r["note"].endswith("rank"):
            n = SN[b]
            p = colored_partitions(r["colors"], n)
            crosschecks[r["family"]] = dict(
                n=n, closed_form=str(p[n]), profile=r["classes"],
                agree=str(p[n]) == r["classes"])
    # External validations run separately in GAP: C2 wr S_n and the
    # A4 tower level 3.
    p2 = colored_partitions(2, 6)
    crosschecks["C2_wr_S2..S6"] = dict(
        n=[2, 3, 4, 5, 6],
        closed_form=[str(p2[n]) for n in range(2, 7)],
        gap_classes=["5", "10", "20", "36", "65"],
        agree=[str(p2[n]) for n in range(2, 7)]
        == ["5", "10", "20", "36", "65"])
    tower = [r for r in results if r["note"] == "level3_validate"]
    crosschecks["A4_tower_k3"] = dict(
        value=tower[0]["classes"] if tower else None,
        expected="3105414",
        agree=bool(tower and tower[0]["classes"] == "3105414"))

    # Group the option 1 series.
    series = {
        "simple_level2": [r for r in results
                          if r["note"] == "level2"],
        "mixed_level2": [r for r in results
                         if r["note"] == "level2_mixed"],
        "rank_level2": [r for r in results
                        if r["note"] == "level2_rank"],
        "deep_level3": [r for r in results
                        if r["note"] in ("level3", "level3_validate")],
    }

    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="wreath_class",
        engine="Burnside centralizer cycle profile of the top group",
        profile_times=profile_done,
        validations=validations,
        crosschecks=crosschecks,
        series={k: sorted(v, key=lambda r: r["alpha"])
                for k, v in series.items()},
        results=sorted(results, key=lambda r: (r["note"], r["alpha"])))
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)

    print("wrote %s: %d results, %d validations"
          % (OUT, len(results), len(validations)))
    for r in payload["results"]:
        print("  %-12s %-6s %-6s c=%d order 1e%-6.1f k 1e%-5.1f"
              " alpha=%.4f %s"
              % (r["family"], r["A"], r["B"], r["colors"],
                 r["log10_order"], r["log10_classes"], r["alpha"],
                 r["note"]))
    print("validations:", all(v["agree"] for v in validations))
    print("crosschecks:", all(x["agree"] for x in crosschecks.values()))


if __name__ == "__main__":
    main()
