#!/usr/bin/env python3
"""Compute the (k1, k2^theta, k3) profiles and the wreath-recursion layer.

Uses data/extracted_datum.json and results/atlas/atlas.sqlite (read only).
Writes data/profiles_full.json, output/profiles_3axis.csv,
output/profiles_2axis.csv, output/non_automaton_records.csv.
"""
import csv
import json
import math
import os
import sqlite3
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
DATUM = os.path.join(ROOT, "data", "extracted_datum.json")
OUT_FULL = os.path.join(ROOT, "data", "profiles_full.json")
OUT3 = os.path.join(ROOT, "output", "profiles_3axis.csv")
OUT2 = os.path.join(ROOT, "output", "profiles_2axis.csv")
OUT_NONAUTO = os.path.join(ROOT, "output", "non_automaton_records.csv")
SCRIPT_VERSION = "complexity-profile-framework-1.0"

PROFILES_3AXIS_COLS = [
    "group_id", "name", "order_or_growth", "k1", "k1_norm",
    "k2_theta0", "k2_theta05", "k2_theta1", "k3_level", "k3",
    "branch_depth", "extension_index", "regular_branch", "contracting",
    "self_replicating", "structural_label", "level_n", "notes",
]
PROFILES_2AXIS_COLS = ["group_id", "k1", "k2_theta05", "structural_label"]

# Named-group structural evidence from the atlas notes.  Propagation is only
# along `presentation_class(kind='symmetry')`, whose relations are the atlas's
# explicit alias/letter-symmetry construction symmetries.
NAMED_EVIDENCE = {
    "grig012": {
        "label": "self-similar-branch",
        "regular_branch": True,
        "contracting": True,
        "source": "structural_ledger: grigorchuk branch=yes regular branch over K=<(ab)^2>^G; FINITE_PRESENTATION_PROBE/THEORY_NOTES: FR IsContracting true for Grigorchuk; propagated over explicit symmetry class",
    },
    "basilica": {
        "label": "self-similar-nonbranch",
        "regular_branch": False,
        "contracting": True,
        "source": "structural_ledger: basilica branch=no, weakly regular branch over B'; THEORY_NOTES: contracting actions include Basilica",
    },
    "hanoi3": {
        "label": "self-similar-branch",
        "regular_branch": True,
        "contracting": True,
        "source": "structural_ledger: hanoi3 regular branch; FINITE_PRESENTATION_PROBE/THEORY_NOTES: FR IsContracting true for Hanoi3",
    },
    "gs3": {
        "label": "self-similar-branch",
        "regular_branch": True,
        "contracting": None,
        "source": "structural_ledger: gs3 regular branch over G' (contracting not stated in atlas notes -> null)",
    },
    "fg": {
        "label": "self-similar-branch",
        "regular_branch": True,
        "contracting": None,
        "source": "structural_ledger: fg regular branch over [G,G]; meta fg_level7: branch non-solvable (contracting not stated -> null)",
    },
}


def factor_order(order_text, prime_col, exp_col):
    """Return dict {prime: exponent} for an integer order string."""
    n = int(order_text)
    if n == 1:
        return {}
    if prime_col is not None and exp_col is not None:
        # verify consistency
        if pow(int(prime_col), int(exp_col)) != n:
            raise ValueError("prime/exponent mismatch for %s" % order_text)
        return {int(prime_col): int(exp_col)}
    fac = {}
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            e = 0
            while x % d == 0:
                x //= d
                e += 1
            fac[d] = e
        d = 3 if d == 2 else d + 2
        # all automaton level orders factor over small primes; guard anyway
        if d > 100000 and x > 1:
            break
    if x > 1:
        fac[x] = fac.get(x, 0) + 1
    return fac


def log2_int(n):
    try:
        return math.log2(n)
    except OverflowError:
        return (n.bit_length() - 1) * math.log(2.0) + math.log2(n / float(1 << (n.bit_length() - 1)))


def fmt_val(v, nd=10):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        return ("%." + str(nd) + "f") % v
    return v


def main():
    with open(DATUM) as fh:
        datum = json.load(fh)
    datum_by_id = {r["presentation_id"]: r for r in datum["records"]}

    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row

    pres = {r["id"]: dict(r) for r in con.execute("SELECT * FROM presentation ORDER BY id")}
    growth = {r["presentation_id"]: dict(r) for r in con.execute("SELECT * FROM growth")}
    levels = defaultdict(list)
    for r in con.execute("SELECT * FROM level ORDER BY presentation_id, n"):
        levels[r["presentation_id"]].append(dict(r))

    # symmetry classes for propagating explicitly documented named-group labels
    sym_class = {}
    sym_members = defaultdict(list)
    for r in con.execute("SELECT presentation_id, class_id FROM presentation_class WHERE kind='symmetry'"):
        sym_class[r["presentation_id"]] = r["class_id"]
        sym_members[r["class_id"]].append(r["presentation_id"])
    name_to_id = {r["name"]: r["id"] for r in con.execute("SELECT id, name FROM presentation")}
    named_by_pid = {}
    for nm, ev in NAMED_EVIDENCE.items():
        if nm not in name_to_id:
            raise ValueError("named evidence record missing: %s" % nm)
        pid0 = name_to_id[nm]
        cid = sym_class.get(pid0)
        members = sym_members.get(cid, [pid0]) if cid is not None else [pid0]
        for pid in members:
            if pid in named_by_pid:
                # do not overwrite conflicting documented evidence; keep first
                continue
            named_by_pid[pid] = dict(ev, source=ev["source"] + " (symmetry_class=%s, propagated from %s)" % (cid, nm))

    meta = {r["key"]: r["value"] for r in con.execute("SELECT key, value FROM meta")}
    special_meta = {}
    if "a3_cf9be944d3_identification" in meta and "a3_cf9be944d3" in name_to_id:
        special_meta[name_to_id["a3_cf9be944d3"]] = meta["a3_cf9be944d3_identification"]
    if "a2t_lamplighter_profile" in meta and "a2t_ef03468c01" in name_to_id:
        special_meta[name_to_id["a2t_ef03468c01"]] = meta["a2t_lamplighter_profile"]

    full_records = []
    nonauto_rows = []
    row3 = []
    row2 = []

    for pid in sorted(pres):
        p = pres[pid]
        d = datum_by_id[pid]
        is_auto = d["datum_kind"] == "finite_state_automaton"
        lv = sorted(levels[pid], key=lambda r: r["n"])
        g = growth.get(pid)

        # ---- structural label (evidence-only policy) ----
        label_provenance = []
        if not is_auto:
            slabel = "other"
            label_provenance.append("presentation-only non-automaton record; no structural label supplied (flagged separately)")
        elif pid in named_by_pid:
            slabel = named_by_pid[pid]["label"]
            label_provenance.append(named_by_pid[pid]["source"])
        elif g is not None and g.get("finite") == 1:
            slabel = "finite-other"
            label_provenance.append("atlas growth.finite=1 (finite level / order stabilised in last two levels)")
        elif g is not None and g.get("metabelian") == 1:
            slabel = "solvable"
            label_provenance.append("atlas growth.metabelian=1 (all computed OK level quotients have |G''|=1; level-wise metabelian evidence, not a proof for the infinite group unless residual finiteness is used)")
        else:
            slabel = "other"
            label_provenance.append("other: no structural label supplied in atlas metadata (evidence-only policy; infinite finite-state automaton group)")
        if pid in special_meta:
            label_provenance.append("meta: " + special_meta[pid][:240])

        # ---- wreath-recursion layer (only explicit atlas evidence) ----
        branch_depth = None
        extension_index = None
        regular_branch = None
        contracting = None
        self_replicating = None
        wreath_note = "branch_depth/extension_index null: branch subgroup K not supplied by atlas database"
        if pid in named_by_pid:
            regular_branch = named_by_pid[pid].get("regular_branch")
            contracting = named_by_pid[pid].get("contracting")
        self_replicating = None

        # ---- order_or_growth ----
        if g is None:
            order_or_growth = "unknown (no growth row in atlas)"
        elif g.get("finite") == 1:
            last_order = max((int(x["order_text"]) for x in lv), default=None)
            order_or_growth = "finite (atlas finite=1; |G|=%s)" % last_order
        else:
            hl = g.get("heuristic_label") or "unknown"
            order_or_growth = "%s (atlas heuristic_label; finite=%s)" % (hl, g.get("finite"))

        notes_parts = []
        # ---- Axis 1, Axis 2, Axis 3 ----
        if is_auto:
            k1 = int(d["k1"])
            # compute k2 sequence over ALL atlas levels with known order
            seq = []
            numeric_levels = []
            all_prime_power = True
            for x in lv:
                n = int(x["order_text"])
                fac = factor_order(x["order_text"], x["prime"], x["exponent"])
                omega = sum(fac.values())
                if n == 1:
                    seq.append({
                        "n": x["n"], "order": x["order_text"], "order_bits": x["order_bits"],
                        "status": x["status"], "factors": {}, "omega": 0,
                        "k2_theta0": None, "k2_theta05": None, "k2_theta1": None,
                        "note": "AMBIGUOUS: trivial quotient order 1, log2|G_n|=0 normalization undefined",
                    })
                    continue
                if len(fac) > 1:
                    all_prime_power = False
                lg = log2_int(n)
                k2 = omega / lg
                # For a finite solvable group, a normal maximal subgroup chain has
                # prime cyclic factors C_p; with k1(C_p)=min generators=1 the
                # theta weight is (1-theta)+theta*1 = 1.
                rec_n = {
                    "n": x["n"], "order": x["order_text"], "order_bits": x["order_bits"],
                    "status": x["status"], "factors": fac, "omega": omega,
                    "log2_order": lg,
                    "k2_theta0": k2, "k2_theta05": k2, "k2_theta1": k2,
                    "chain_method": ("p-group theorem: every maximal subgroup normal of index p"
                                     if len(fac) == 1 else
                                     "solvable {2,3}-group (Burnside p^a q^b): normal maximal chain, factors cyclic prime; GAP MaximalSubgroups verification in data/gap_maximal_chains.json"),
                }
                seq.append(rec_n)
                numeric_levels.append((x["n"], n, k2, x["status"], fac))
            chosen = numeric_levels[-1] if numeric_levels else None
            if chosen is not None:
                level_n, order_n, k2_val, chosen_status, chosen_fac = chosen
                k2_theta0 = k2_val
                k2_theta05 = k2_val
                k2_theta1 = k2_val
                k1_norm = k1 / log2_int(order_n)
                if all_prime_power:
                    k2_method = "p-group level quotients: normal maximal chain length Omega(|G_n|), factors C_p, k1(C_p)=1 -> k2^theta=Omega/log2|G_n| independent of theta"
                else:
                    k2_method = "level quotients are {2,3}-groups hence solvable (Burnside): normal maximal chain factors cyclic prime (validated by GAP MaximalSubgroups), k1(C_p)=1 -> k2^theta=Omega/log2|G_n| independent of theta"
                notes_parts.append("k1=%d [%s]" % (k1, d.get("k1_method", "")))
                notes_parts.append("level_n=%d status=%s |G_n|bits=%s; %s" % (
                    level_n, chosen_status, next((x["order_bits"] for x in lv if x["n"] == level_n), "?"), k2_method))
                notes_parts.append("k2_seq=%s" % ";".join(
                    "n%d:%s" % (s["n"], ("%.6f" % s["k2_theta05"]) if s["k2_theta05"] is not None else "AMBIGUOUS") for s in seq))
            else:
                level_n = max((x["n"] for x in lv), default=None)
                k2_theta0 = k2_theta05 = k2_theta1 = None
                k1_norm = None
                notes_parts.append("AMBIGUOUS: trivial quotient order 1 at all atlas levels; k2 normalization 0/0 undefined; k1_norm undefined")
                notes_parts.append("k2_seq=%s" % ";".join("n%d:AMBIGUOUS" % s["n"] for s in seq))
            k3_level = 0
            k3 = 0.0
            notes_parts.append("k3_level=0 by GNS theorem for finite-state automaton groups (atlas metadata contains no contrary entry)")
            # non-automaton fields null etc.
        else:
            k1 = None
            k1_norm = None
            k2_theta0 = k2_theta05 = k2_theta1 = None
            level_n = None
            seq = []
            k3_level = "unknown"
            k3 = None
            all_prime_power = None
            k2_method = None
            notes_parts.append("non-automaton presentation-only tower: flagged in output/non_automaton_records.csv; excluded from 2-axis cloud; k1/k2 not computed (no finite-state datum)")
            notes_parts.append("k3_level=unknown: no word-problem Turing-level metadata supplied for this presentation")

        if not is_auto:
            nonauto_rows.append({
                "group_id": pid,
                "reason": "%s: %s" % (p["name"], d.get("non_automaton_reason", "not a finite-state automaton datum")),
                "handling": d.get("handling", "flagged non-automaton; excluded from 2-axis cloud"),
            })

        notes_parts.append("structural_label_provenance: " + " | ".join(label_provenance))
        if pid in named_by_pid or regular_branch is not None or contracting is not None:
            notes_parts.append("wreath_layer: regular_branch=%s contracting=%s self_replicating=null; %s" % (
                regular_branch, contracting, wreath_note))
        else:
            notes_parts.append("wreath_layer: all null; " + wreath_note + "; no regular_branch/contracting/self_replicating statement in atlas notes")
        if g is not None and g.get("metabelian") == 1 and slabel == "solvable":
            notes_parts.append("metabelian flag: atlas growth.metabelian=1")
        if g is not None and g.get("finite") == 1:
            notes_parts.append("finite flag: atlas growth.finite=1")

        rec = {
            "group_id": pid,
            "name": p["name"],
            "family": p["family"],
            "params": p["params"],
            "source": p["source"],
            "degree": p["degree"],
            "datum_kind": d["datum_kind"],
            "order_or_growth": order_or_growth,
            "k1": k1,
            "k1_norm": k1_norm,
            "k2_theta0": k2_theta0,
            "k2_theta05": k2_theta05,
            "k2_theta1": k2_theta1,
            "k3_level": k3_level,
            "k3": k3,
            "branch_depth": branch_depth,
            "extension_index": extension_index,
            "regular_branch": regular_branch,
            "contracting": contracting,
            "self_replicating": self_replicating,
            "structural_label": slabel,
            "level_n": level_n,
            "notes": "; ".join(notes_parts),
            "k2_sequence": seq,
            "k2_method": k2_method,
            "k2_chain_all_steps_normal": True if is_auto else None,
            "label_provenance": label_provenance,
            "non_automaton_reason": d.get("non_automaton_reason"),
            "datum_detail": d,
        }
        full_records.append(rec)

        row3.append({
            "group_id": pid,
            "name": p["name"],
            "order_or_growth": order_or_growth,
            "k1": fmt_val(k1),
            "k1_norm": fmt_val(k1_norm),
            "k2_theta0": fmt_val(k2_theta0),
            "k2_theta05": fmt_val(k2_theta05),
            "k2_theta1": fmt_val(k2_theta1),
            "k3_level": fmt_val(k3_level),
            "k3": fmt_val(k3),
            "branch_depth": fmt_val(branch_depth),
            "extension_index": fmt_val(extension_index),
            "regular_branch": fmt_val(regular_branch),
            "contracting": fmt_val(contracting),
            "self_replicating": fmt_val(self_replicating),
            "structural_label": slabel,
            "level_n": fmt_val(level_n),
            "notes": "; ".join(notes_parts),
        })
        # 2-axis working cloud: automaton records with numeric k2
        if is_auto and k2_theta05 is not None and k1 is not None:
            row2.append({
                "group_id": pid,
                "k1": k1,
                "k2_theta05": fmt_val(k2_theta05),
                "structural_label": slabel,
            })

    os.makedirs(os.path.dirname(OUT3), exist_ok=True)
    with open(OUT3, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=PROFILES_3AXIS_COLS, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(row3)
    with open(OUT2, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=PROFILES_2AXIS_COLS, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(row2)
    with open(OUT_NONAUTO, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["group_id", "reason", "handling"], quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(nonauto_rows)
    # JSON companions (requested richer structure)
    with open(os.path.join(ROOT, "output", "profiles_3axis.json"), "w") as fh:
        json.dump({
            "schema": PROFILES_3AXIS_COLS,
            "records": [{k: r[k] for k in PROFILES_3AXIS_COLS} for r in row3],
        }, fh, indent=1)
    with open(os.path.join(ROOT, "output", "profiles_2axis.json"), "w") as fh:
        json.dump({
            "schema": PROFILES_2AXIS_COLS,
            "records": row2,
        }, fh, indent=1)
    with open(os.path.join(ROOT, "output", "non_automaton_records.json"), "w") as fh:
        json.dump({"schema": ["group_id", "reason", "handling"], "records": nonauto_rows}, fh, indent=1)
    with open(OUT_FULL, "w") as fh:
        json.dump({
            "script_version": SCRIPT_VERSION,
            "records": full_records,
            "counts": {
                "total": len(full_records),
                "automaton": sum(1 for r in full_records if r["datum_kind"] == "finite_state_automaton"),
                "non_automaton": sum(1 for r in full_records if r["datum_kind"] != "finite_state_automaton"),
                "cloud_2axis_rows": len(row2),
            },
        }, fh, indent=1)
    print("compute_profiles: %d total; %d automaton; %d non-automaton; %d cloud rows" % (
        len(full_records), sum(1 for r in full_records if r["datum_kind"] == "finite_state_automaton"),
        sum(1 for r in full_records if r["datum_kind"] != "finite_state_automaton"), len(row2)))


if __name__ == "__main__":
    main()
