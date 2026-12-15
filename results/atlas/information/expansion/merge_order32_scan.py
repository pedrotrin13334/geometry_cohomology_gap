#!/usr/bin/env python3
"""Merge the order-32 extension profile scan and test profile-to-class
injectivity.

Rows are (E id, N type, Q type, split, Ic, full profile multiset,
Aut(E)-orbit of N).  The extension classes are the (E id, orbit) pairs.
The profile multiset is the paper's extension refinement.  A profile
bucket with more than one class is a counterexample to the kernel-read
determination of the class.  The centralizer spectrum of E is the coarse
cloud invariant.  For the spectrum 16:24,32:8 it fixes the cloud
distance matrix: the eight centralizer-32 elements are the center, the
four cosets have within-coset distance 0 and between-coset distance 1/2,
so all groups with this spectrum are cloud-isometric.
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = ("order32_scan_1.tsv", "order32_scan_2.tsv")
SPECTRA = HERE / "order32_spectra.tsv"
OUT_JSON = HERE / "order32_profile_scan.json"
OUT_MD = HERE / "order32_profile_scan.md"


def load():
    rows = []
    for f in FILES:
        p = HERE / f
        if not p.exists():
            continue
        for line in p.read_text().splitlines():
            if not line.startswith("O32\t"):
                continue
            p = line.split("\t")
            rows.append(
                {
                    "e": int(p[1]),
                    "n_order": int(p[2]),
                    "n_id": int(p[3]),
                    "q_order": int(p[4]),
                    "q_id": int(p[5]),
                    "split": p[6] == "true",
                    "ic": int(p[7]),
                    "profile": p[8],
                    "pairing": p[9],
                    "orbit": p[10],
                }
            )
    return rows


def load_spectra():
    out = {}
    if not SPECTRA.exists():
        return out
    for line in SPECTRA.read_text().splitlines():
        if not line.startswith("SPEC\t"):
            continue
        p = line.split("\t")
        out[int(p[1])] = p[2]
    return out


def main():
    rows = load()
    spectra = load_spectra()
    classes = {}
    for r in rows:
        key = (r["e"], r["orbit"])
        classes.setdefault(key, set()).add(r["profile"])
    inconsistent = {k: sorted(v) for k, v in classes.items() if len(v) > 1}
    class_profile = {k: sorted(v)[0] for k, v in classes.items()}
    buckets = {}
    for ckey, prof in class_profile.items():
        buckets.setdefault(prof, []).append(ckey)
    collisions = {p: c for p, c in buckets.items() if len(c) > 1}

    class_pairing = {(r["e"], r["orbit"]): r["pairing"] for r in rows}
    pairing_by_profile = {}
    for prof, ckeys in collisions.items():
        ps = {}
        for ckey in ckeys:
            pr = class_pairing.get(ckey, "?")
            ps[pr] = ps.get(pr, 0) + 1
        pairing_by_profile[prof] = dict(sorted(ps.items()))
    pairing_collisions = {
        p: d for p, d in pairing_by_profile.items() if len(d) > 1
    }

    same_spectrum = {}
    for prof, ckeys in collisions.items():
        by = {}
        for e, orb in ckeys:
            s = spectra.get(e, "?")
            by.setdefault(s, []).append(e)
        multi = {s: v for s, v in by.items() if len(v) > 1}
        if multi:
            same_spectrum[prof] = {
                "classes": len(ckeys),
                "spectra": len(by),
                "same": {s: len(v) for s, v in sorted(multi.items())},
            }

    val = [r for r in rows if r["e"] in (24, 9)]
    val_summary = {}
    for r in val:
        val_summary.setdefault((r["e"], r["profile"]), 0)
        val_summary[(r["e"], r["profile"])] += 1

    result = {
        "rows": len(rows),
        "classes": len(classes),
        "profiles": len(buckets),
        "inconsistent_orbits": len(inconsistent),
        "inconsistent_detail": {
            str(k): v for k, v in list(inconsistent.items())[:10]
        },
        "collision_count": len(collisions),
        "collisions": {
            p: sorted(c) for p, c in sorted(
                collisions.items(), key=lambda t: -len(t[1])
            )[:20]
        },
        "same_spectrum_collision_count": len(same_spectrum),
        "same_spectrum_collisions": same_spectrum,
        "pairing_collision_count": len(pairing_collisions),
        "pairing_by_profile": pairing_by_profile,
        "validation_32_24_32_9": {
            f"{e}|{p}": n for (e, p), n in sorted(val_summary.items())
        },
        "split_count": sum(1 for r in rows if r["split"]),
        "ic_min": min((r["ic"] for r in rows), default=None),
        "ic_max": max((r["ic"] for r in rows), default=None),
    }
    OUT_JSON.write_text(json.dumps(result, indent=1) + "\n")

    lines = [
        "# Order-32 extension profile scan",
        "",
        f"Rows: {result['rows']} extensions (abelian N of order 8, "
        f"quotient of order 4, all 51 groups of order 32).",
        f"Extension classes (Aut(E)-orbits): {result['classes']}.",
        f"Distinct full profile multisets: {result['profiles']}.",
        f"Split extensions: {result['split_count']}.",
        f"Orbits with inconsistent profiles: {result['inconsistent_orbits']}.",
        f"Profile buckets with more than one class: {result['collision_count']}.",
        f"Buckets with more than one class on the same E spectrum: "
        f"{result['same_spectrum_collision_count']}.",
        "",
        "## Validation against the paper certificates",
        "",
        "The 32#24 and 32#9 rows (E ids 24 and 9):",
        "",
    ]
    for (e, p), n in sorted(val_summary.items()):
        lines.append(f"- {e}: profile {p}, {n} kernel(s)")
    lines += [
        "",
        "Expected for 32#24: 32:16x256 | 16:6,32:10x256.",
        "Expected for 32#9: 16:4,32:12x512.",
        "",
        "## Collisions",
        "",
    ]
    if not collisions:
        lines.append(
            "No profile bucket contains two distinct extension classes. "
            "Within this scan the full profile multiset determines the "
            "extension class.  The central D8/Q8 case remains the negative "
            "witness for central defects."
        )
    else:
        for p, c in sorted(collisions.items(), key=lambda t: -len(t[1]))[:10]:
            lines.append(f"- profile {p}: {len(c)} classes")
            for e, orb in c[:6]:
                lines.append(f"    - E id {e}, orbit hash {hash(orb) & 0xffff:x}")
    lines += [
        "",
        "## Same-spectrum collisions",
        "",
        "The centralizer spectrum is the coarse cloud invariant.  For the "
        "spectrum 16:24,32:8 the cloud distance matrix is fixed: the eight "
        "centralizer-32 elements are the center, and the four cosets of the "
        "center have within-coset distance 0 and between-coset distance 1/2.  "
        "Groups with this spectrum are cloud-isometric.",
        "",
    ]
    if same_spectrum:
        for p, d in sorted(
            same_spectrum.items(), key=lambda t: -t[1]["classes"]
        ):
            lines.append(
                f"- profile {p}: {d['classes']} classes, "
                f"{d['spectra']} spectra, same-spectrum groups {d['same']}"
            )
    else:
        lines.append("No same-spectrum collision.")
    lines += [
        "",
        "## The commutator pairing",
        "",
        "The pairing is the transversal commutator pairing, one "
        "section-dependent representative of the class.  Distinct pairings "
        "in one profile bucket mean the profile does not determine this "
        "representative.",
        "",
    ]
    for p, d in sorted(
        pairing_by_profile.items(), key=lambda t: -len(t[1])
    )[:10]:
        lines.append(f"- profile {p}: {len(d)} distinct pairings")
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(
        f"rows {result['rows']} classes {result['classes']} "
        f"profiles {result['profiles']} collisions "
        f"{result['collision_count']} same_spectrum "
        f"{result['same_spectrum_collision_count']} pairing "
        f"{result['pairing_collision_count']} inconsistent "
        f"{result['inconsistent_orbits']}"
    )
    for (e, p), n in sorted(val_summary.items()):
        print(f"validation {e}: {p} x{n}")


if __name__ == "__main__":
    main()
