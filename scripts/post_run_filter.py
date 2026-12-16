#!/usr/bin/env python3
"""Post-run novelty / deduplication filter for long-run candidate seeds.

Runs after the search builds the raw candidate batch and before seed_ingest /
atlas write-back.  It removes candidates that merely reproduce known atlas
groups or duplicate each other as far as our explicit invariants show, while
being explicit that group isomorphism is not decided in general.

Filter criteria (all recorded per candidate in the report):
  * drop candidates marked known_atlas_fingerprint=True in the raw batch;
  * minimize each Mealy table (Myhill-Nerode partition refinement), compute a
    canonical reduced table up to state and alphabet relabeling, and drop
    exact canonical duplicates among candidates or against available atlas
    explicit Mealy representatives;
  * evaluate levels 1..horizon with the C core (order, classes) and compare
    the full evaluated level signature against all 605 atlas presentation
    level sequences (order/classes) and against the seed registry profiles:
      - >=3 matching levels, or >=2 matching levels together with matching
        minimal reduced state count, is treated as a duplicate;
      - shorter 2-level matches are flagged but retained when k1 differs;
  * drop candidate-candidate duplicates sharing the same full evaluated level
    signature and minimal state count.
  * cap the kept novel batch at --max-seeds, preserving raw-batch priority
    (alerts first, universe diversity).

Caveat recorded in the report: "novel" here means not detected by these
structural/level-profile/canonical-table invariants; it is not a general
abstract group-isomorphism decision procedure (e.g. for infinite automaton
groups).  Kept seeds are renumbered LONGRUN_01.. and the mapping is stored.

Usage:
  python3 scripts/post_run_filter.py RAW_BATCH [--out FILTERED_BATCH]
      [--max-seeds 20] [--report data/post_run_filter_report.json]
"""
import argparse
import hashlib
import itertools
import json
import math
import os
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c

RAW_DEFAULT = os.path.join(ROOT, "data", "seed_batch_longrun_raw.json")
OUT_DEFAULT = os.path.join(ROOT, "data", "seed_batch_longrun.json")
REPORT_DEFAULT = os.path.join(ROOT, "data", "post_run_filter_report.json")


def parse_cycle_images(s, A):
    img = list(range(A))
    for m in re.finditer(r"\(([^)]*)\)", str(s)):
        inner = m.group(1).strip()
        if not inner:
            continue
        cyc = [int(x) for x in inner.split(",") if x.strip()]
        if len(cyc) > 1:
            for a, b in zip(cyc, cyc[1:] + cyc[:1]):
                img[a - 1] = b - 1
    return img


def seed_to_table0(seed):
    A = int(seed["degree"])
    trans = [[int(x) - 1 for x in row] for row in seed["transitions"]]
    out = [parse_cycle_images(o, A) for o in seed["outputs"]]
    return trans, out, A


def minimize_mealy(trans, out, A):
    """Coalesce Myhill-Nerode equivalent states; return reduced table and stats.

    The trivial fixed identity class (identity output, transitions inside the
    class) is counted separately; unlike seed_ingest's k1_v2 we retain it in
    the reduced table so the table remains a complete transducer for
    canonicalization.
    """
    S = len(trans)
    out_t = [tuple(o) for o in out]
    mp = {}
    labels = []
    for o in out_t:
        if o not in mp:
            mp[o] = len(mp)
        labels.append(mp[o])
    while True:
        mp2 = {}
        new = []
        for s in range(S):
            sig = (out_t[s], tuple(labels[trans[s][a]] for a in range(A)))
            if sig not in mp2:
                mp2[sig] = len(mp2)
            new.append(mp2[sig])
        if new == labels:
            break
        labels = new
    classes = defaultdict(list)
    for s, lab in enumerate(labels):
        classes[lab].append(s)
    ident = tuple(range(A))
    trivial_labels = []
    for lab, members in classes.items():
        ok = True
        for s in members:
            if out_t[s] != ident:
                ok = False
                break
            for a in range(A):
                if labels[trans[s][a]] != lab:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            trivial_labels.append(lab)
    labs_order = sorted(classes)
    lab_to_idx = {lab: i for i, lab in enumerate(labs_order)}
    rtrans = []
    rout = []
    for lab in labs_order:
        s = classes[lab][0]
        rtrans.append([lab_to_idx[labels[trans[s][a]]] for a in range(A)])
        rout.append(list(out_t[s]))
    nontrivial = len(labs_order) - len(trivial_labels)
    return rtrans, rout, {"reduced_states": len(labs_order),
                          "trivial_classes": len(trivial_labels),
                          "nontrivial_states": nontrivial}


def canonical_mealy(trans, out, A, max_states=7):
    """Canonical serialization up to state relabeling and alphabet relabeling.

    Alphabet relabeling corresponds to conjugation by a root alphabet
    permutation: new section at letter i = old section at phi(i), new output
    = phi^{-1} o old_output o phi.  Returns (key, reduced_states,
    nontrivial_states) or a deterministic fallback token if r is too large.
    """
    rtrans, rout, stats = minimize_mealy(trans, out, A)
    r = len(rtrans)
    if r == 0:
        return ("empty",), stats["reduced_states"], stats["nontrivial_states"]
    if r > max_states:
        # deterministic fallback (does not canonicalize large reduced tables)
        raw = (tuple(tuple(x) for x in rtrans), tuple(tuple(x) for x in rout))
        return ("uncanonicalized", r, hashlib.sha1(json.dumps(raw).encode()).hexdigest()), r, stats["nontrivial_states"]
    best = None
    alphabet_perms = list(itertools.permutations(range(A)))
    state_perms = list(itertools.permutations(range(r)))
    for phi in alphabet_perms:
        # relabel alphabet: new i reads old phi[i]; output_new[i] = phi^{-1}(out[phi[i]])
        inv = [0] * A
        for i, old in enumerate(phi):
            inv[old] = i
        tphi = [[rtrans[s][phi[i]] for i in range(A)] for s in range(r)]
        ophi = [[inv[rout[s][phi[i]]] for i in range(A)] for s in range(r)]
        for perm in state_perms:
            # perm[new] = old state index
            new_of_old = [0] * r
            for new, old in enumerate(perm):
                new_of_old[old] = new
            # serialization: trans and out for new labels 0..r-1
            flat_t = []
            flat_o = []
            for new in range(r):
                old = perm[new]
                flat_t.append(tuple(new_of_old[tphi[old][a]] for a in range(A)))
                flat_o.append(tuple(ophi[old]))
            cand = (tuple(flat_t), tuple(flat_o))
            if best is None or cand < best:
                best = cand
    return best, stats["reduced_states"], stats["nontrivial_states"]


def evaluate_rows(trans, out, A, horizon, order_cap=200000, class_cap=200000):
    horizon = max(1, int(horizon))
    rows = []
    for n in range(1, horizon + 1):
        res = automata_c.evaluate_level_batch(A, len(trans), [(trans, out)], n,
                                              order_cap, class_cap, threads=1)
        order, classes, status = res[0]
        rows.append({"n": n, "order": order, "classes": classes, "status": status})
    return rows


def load_atlas_profiles():
    db = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
    con = sqlite3.connect(db)
    pres = {pid: (name, fam) for pid, name, fam in con.execute(
        "SELECT id, name, family FROM presentation")}
    profiles = []
    by_id = defaultdict(dict)
    for pid, n, ot, cl, st in con.execute(
            "SELECT presentation_id, n, order_text, classes, status FROM level"):
        if st != "OK" or cl is None:
            continue
        try:
            order = int(ot)
        except Exception:
            continue
        by_id[pid][int(n)] = (order, int(cl))
    for pid, d in by_id.items():
        name, fam = pres.get(pid, ("%s" % pid, ""))
        profiles.append({"id": pid, "name": name, "family": fam, "levels": d})
    con.close()
    k1 = {}
    try:
        d = json.load(open(os.path.join(ROOT, "data", "minimal_automata.json")))
        for pid, rec in d.get("records", {}).items():
            k1[int(pid)] = rec.get("nontrivial_states")
    except Exception:
        pass
    for p in profiles:
        p["k1_v2"] = k1.get(p["id"])
    return profiles


def load_registry_profiles():
    p = os.path.join(ROOT, "data", "seed_registry.json")
    out = []
    try:
        recs = json.load(open(p)).get("records", [])
    except Exception:
        recs = []
    for r in recs:
        lev = {}
        for lp in r.get("level_profiles", []) or []:
            if lp.get("order") is not None and lp.get("classes") is not None:
                lev[int(lp["n"])] = (int(lp["order"]), int(lp["classes"]))
        if not lev:
            for i, (o, c) in enumerate(zip(r.get("order_sequence", []) or [],
                                           r.get("class_sequence", []) or []), 1):
                if o is not None and c is not None:
                    lev[i] = (int(o), int(c))
        out.append({"name": r.get("name"), "levels": lev,
                    "k1_v2": r.get("k1_v2")})
    return out


def load_atlas_reps_canonical():
    """Canonical keys for explicit atlas Mealy representatives available as JSON."""
    reps = {}
    files = [
        ("automata3_sweep.json", 3, 2), ("automata4b_enriched.json", 4, 2),
        ("automata_3_3_enriched.json", 3, 3), ("automata2t_sweep.json", 2, 3),
    ]
    for fn, S, A in files:
        p = os.path.join(ROOT, "results", "atlas", fn)
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p))
            for name, v in d.get("representatives", {}).items():
                tr = v["trans"]; ou = v["outs"]
                if isinstance(tr, str):
                    tr = json.loads(tr)
                if isinstance(ou, str):
                    import ast
                    parsed = ast.literal_eval(ou)
                    ou = [o if isinstance(o, str) else "(" + ",".join(map(str, o)) + ")" for o in parsed]
                else:
                    ou = [str(o) for o in ou]
                trans0 = [[int(x) - 1 for x in row] for row in tr]
                out0 = [parse_cycle_images(o, A) for o in ou]
                key, r, nk = canonical_mealy(trans0, out0, A)
                reps[key] = {"name": name, "family": fn}
        except Exception:
            continue
    return reps


def level_signature(rows):
    return tuple((r["n"], r["order"], r["classes"]) for r in rows
                 if r["status"] == 0 and r["order"] and r["classes"] is not None)


def compare_profiles(cand_rows, cand_k1, targets, min_levels=3,
                     two_level_k1_match=True):
    """Return best duplicate match dict or None.

    Duplicate if all candidate OK levels match a target's OK levels and
    (matched levels >= min_levels or (two_level_k1_match and matched >=2
    and k1 matches)).  Also returns weak prefix matches separately.
    """
    cand_ok = {r["n"]: (r["order"], r["classes"]) for r in cand_rows
               if r["status"] == 0 and r["order"] and r["classes"] is not None}
    if len(cand_ok) < 2:
        return None, None
    best_weak = None
    for t in targets:
        lev = t["levels"]
        if not all(n in lev for n in cand_ok):
            continue
        if not all(lev[n] == cand_ok[n] for n in cand_ok):
            continue
        matched = len(cand_ok)
        k1match = (cand_k1 is not None and t.get("k1_v2") is not None and
                   int(cand_k1) == int(t["k1_v2"]))
        if matched >= min_levels or (two_level_k1_match and matched >= 2 and k1match):
            return {"name": t.get("name"), "family": t.get("family", t.get("cohort")),
                    "matched_levels": matched, "k1_match": k1match,
                    "matched_level_list": sorted(cand_ok)}, None
        if best_weak is None:
            best_weak = {"name": t.get("name"), "family": t.get("family", t.get("cohort")),
                         "matched_levels": matched, "k1_match": k1match}
    return None, best_weak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw_batch", nargs="?", default=RAW_DEFAULT)
    ap.add_argument("--out", default=OUT_DEFAULT)
    ap.add_argument("--max-seeds", type=int, default=20)
    ap.add_argument("--max-per-signature", type=int, default=1,
                    help="maximum kept seeds sharing one full evaluated level signature (default 1)")
    ap.add_argument("--two-level-k1-match", action=argparse.BooleanOptionalAction,
                    default=True,
                    help="treat a 2-level profile match with matching k1 as duplicate")
    ap.add_argument("--prefix", default="longrun", help="output seed name prefix")
    ap.add_argument("--id-prefix", default="LONGRUN", help="output seed_id prefix")
    ap.add_argument("--report", default=REPORT_DEFAULT)
    args = ap.parse_args()
    raw_path = args.raw_batch
    if not os.path.exists(raw_path):
        raise SystemExit("post_run_filter: raw batch not found: %s" % raw_path)
    raw = json.load(open(raw_path))
    seeds = raw.get("seeds", [])
    atlas_profiles = load_atlas_profiles()
    registry_profiles = load_registry_profiles()
    atlas_reps = load_atlas_reps_canonical()
    seen_canon = {}
    seen_prof = {}
    seen_level_only = defaultdict(int)
    decisions = []
    kept = []
    now = datetime.now(timezone.utc).isoformat()
    for idx, seed in enumerate(seeds):
        name = seed.get("name")
        trans0, out0, A = seed_to_table0(seed)
        horizon = int(seed.get("horizon") or 3)
        rows = evaluate_rows(trans0, out0, A, horizon)
        canon_key, r_states, k1_reduced = canonical_mealy(trans0, out0, A)
        sig = level_signature(rows)
        # normalized canonical key as JSON string
        canon_str = json.dumps(canon_key, default=str)
        dec = {"raw_index": idx + 1, "raw_name": name, "kind": seed.get("kind"),
               "degree": A, "states": len(trans0), "horizon": horizon,
               "reduced_states": r_states, "nontrivial_states": k1_reduced,
               "level_signature": [list(x) for x in sig],
               "decision": "keep", "reasons": []}
        known_flag = "known_atlas_fingerprint=True" in str(seed.get("notes", ""))
        if known_flag:
            dec["decision"] = "drop"
            dec["reasons"].append("raw_known_atlas_fingerprint")
        # 1) canonical duplicate among candidates
        if canon_str in seen_canon:
            dec["decision"] = "drop"
            dec["reasons"].append("canonical_mealy_duplicate_of:%s" % seen_canon[canon_str])
            dec["canonical_key_sha"] = hashlib.sha1(canon_str.encode()).hexdigest()
        # 2) canonical duplicate against available atlas reps
        if canon_key in atlas_reps:
            dec["decision"] = "drop"
            ar = atlas_reps[canon_key]
            dec["reasons"].append("canonical_mealy_matches_atlas:%s/%s" % (ar["name"], ar["family"]))
        # 3) level profile collision with atlas / registry / earlier candidate
        if dec["decision"] == "keep":
            dup, weak = compare_profiles(rows, k1_reduced, atlas_profiles, min_levels=3,
                                         two_level_k1_match=args.two_level_k1_match)
            if dup:
                dec["decision"] = "drop"
                dec["reasons"].append("atlas_level_profile_collision:%s/%s (levels=%d, k1_match=%s)" % (
                    dup["name"], dup.get("family"), dup["matched_levels"], dup["k1_match"]))
                dec["matched_atlas"] = dup
            elif weak:
                dec["weak_atlas_level_prefix"] = weak
            if dec["decision"] == "keep":
                dup2, weak2 = compare_profiles(rows, k1_reduced, registry_profiles, min_levels=3,
                                               two_level_k1_match=args.two_level_k1_match)
                if dup2:
                    dec["decision"] = "drop"
                    dec["reasons"].append("registry_level_profile_collision:%s (levels=%d, k1_match=%s)" % (
                        dup2["name"], dup2["matched_levels"], dup2["k1_match"]))
                    dec["matched_registry"] = dup2
                elif weak2:
                    dec["weak_registry_level_prefix"] = weak2
            prof_key = (sig, r_states, k1_reduced)
            if dec["decision"] == "keep" and seen_level_only[sig] >= args.max_per_signature:
                dec["decision"] = "drop"
                dec["reasons"].append("candidate_level_signature_duplicate_of:%s (count=%d)" % (
                    seen_prof.get(prof_key, "earlier"), seen_level_only[sig]))
            elif dec["decision"] == "keep" and prof_key in seen_prof and args.max_per_signature <= 1:
                dec["decision"] = "drop"
                dec["reasons"].append("candidate_profile_duplicate_of:%s" % seen_prof[prof_key])
        dec["canonical_key_sha"] = dec.get("canonical_key_sha") or hashlib.sha1(canon_str.encode()).hexdigest()
        if dec["decision"] == "keep":
            if len(kept) >= args.max_seeds:
                dec["decision"] = "drop"
                dec["reasons"].append("max_seeds_cap_%d" % args.max_seeds)
            else:
                seen_canon[canon_str] = name
                seen_prof.setdefault((sig, r_states, k1_reduced), name)
                seen_level_only[sig] += 1
                kept.append((seed, dec))
        decisions.append(dec)
    # renumber kept seeds and attach filter notes
    out_seeds = []
    for j, (seed, dec) in enumerate(kept, 1):
        s = dict(seed)
        old_name = s.get("name")
        s["seed_id"] = "%s_%02d" % (args.id_prefix, j)
        s["name"] = "%s_%02d_%s" % (args.prefix, j, str(old_name).split("_")[-1])
        s["notes"] = ("%s; post_run_filter=kept; raw_name=%s; reduced_states=%s; "
                      "nontrivial_states=%s; filter=canonical-mealy+level-profile-invariants; "
                      "post_run_filter_report=data/post_run_filter_report.json" % (
                          s.get("notes", ""), old_name, dec["reduced_states"],
                          dec["nontrivial_states"]))
        out_seeds.append(s)
        dec["kept_name"] = s["name"]
    summary = {
        "generated_at": now,
        "raw_batch": os.path.relpath(raw_path, ROOT),
        "output_batch": os.path.relpath(args.out, ROOT),
        "input_seeds": len(seeds),
        "kept_seeds": len(out_seeds),
        "dropped_seeds": len(seeds) - len(out_seeds),
        "max_seeds": args.max_seeds,
        "max_per_signature": args.max_per_signature,
        "two_level_k1_match": bool(args.two_level_k1_match),
        "atlas_profiles_compared": len(atlas_profiles),
        "registry_profiles_compared": len(registry_profiles),
        "atlas_representatives_canonicalized": len(atlas_reps),
        "criteria": [
            "drop known_atlas_fingerprint=True raw seeds",
            "drop canonical reduced Mealy duplicates (state+alphabet relabeling) among candidates and against explicit atlas reps",
            "drop level-profile collisions (order/classes through all evaluated levels, >=3 levels or >=2 with matching k1_v2) with all 605 atlas presentation profiles or seed registry",
            "drop candidate duplicates with identical full level signature and canonical reduced table",
            "retain at most max_seeds in raw priority order",
        ],
        "caveat": "Invariant-based novelty filter (canonical reduced automaton + level order/class profile + k1_v2); not a general abstract group-isomorphism decision procedure for infinite groups.",
        "decisions": decisions,
    }
    with open(args.out, "w") as fh:
        json.dump({
            "description": ("Four-axis v3 post-run filtered seed batch completed %s; "
                            "raw=%s input=%d kept=%d; filter report: %s. %s" % (
                                now, os.path.relpath(raw_path, ROOT), len(seeds),
                                len(out_seeds), os.path.relpath(args.report, ROOT),
                                raw.get("description", ""))),
            "post_run_filter": {
                "report": os.path.relpath(args.report, ROOT),
                "input_seeds": len(seeds), "kept_seeds": len(out_seeds),
                "caveat": summary["caveat"],
            },
            "seeds": out_seeds,
        }, fh, indent=1, default=str)
    with open(args.report, "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    out_rep = os.path.join(ROOT, "output", "post_run_filter_report.json")
    os.makedirs(os.path.dirname(out_rep), exist_ok=True)
    with open(out_rep, "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    print("post_run_filter: input=%d kept=%d dropped=%d atlas_profiles=%d registry=%d reps=%d out=%s" % (
        len(seeds), len(out_seeds), len(seeds) - len(out_seeds), len(atlas_profiles),
        len(registry_profiles), len(atlas_reps), args.out))


if __name__ == "__main__":
    main()
