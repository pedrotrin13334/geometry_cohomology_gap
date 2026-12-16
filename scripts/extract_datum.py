#!/usr/bin/env python3
"""Extract the atlas datum for every presentation record (Step 0 / Step 2).

Reads results/atlas/atlas.sqlite and the stored JSON / FR constructors that
underlie the atlas's `family` and `params` fields.  Produces
data/extracted_datum.json.  Additions only; the atlas is not modified here.
"""
import ast
import hashlib
import json
import os
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "data", "extracted_datum.json")

AUTO_JSON = {
    "automata3": os.path.join(ROOT, "results", "atlas", "automata3_sweep.json"),
    "automata4b": os.path.join(ROOT, "results", "atlas", "automata4b_enriched.json"),
    "automata3t": os.path.join(ROOT, "results", "atlas", "automata_3_3_enriched.json"),
    "automata2t": os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json"),
}
NAMED_FR = {
    "basilica": ("BasilicaGroup", 2, "FR constructor BasilicaGroup (2 generators / states a,b; underlying FR Mealy machine stores 3 states including the trivial state)"),
    "hanoi3": ("HanoiGroup(3)", 3, "FR constructor HanoiGroup(3) (3 generators / states a,b,c; underlying FR Mealy machine stores 4 states including the identity)"),
    "gs3": ("GuptaSidkiGroups(3)", 2, "FR constructor GuptaSidkiGroups(3) (2 generators a,t; underlying FR Mealy machine stores 4 states including identity and inverse state)"),
    "fg": ("FabrykowskiGuptaGroups(3)", 2, "FR constructor FabrykowskiGuptaGroups(3) (2 generators a,r; underlying FR Mealy machine stores 3 states including the identity)"),
}
GRIG_V0_WORDS = {
    "grig012": [1, 2, 3],
    "grig0": [1],
    "grig01": [1, 2],
    "grig001": [1, 1, 2],
    "grig002": [1, 1, 3],
}
CHAMPIONS = {
    "champ_m3": os.path.join(ROOT, "results", "searches", "cloud_selection", "champion_m3.json"),
    "champ_m4": os.path.join(ROOT, "results", "searches", "cloud_selection", "champion_m4.json"),
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_auto_rep(v):
    tr = v["trans"]
    ou = v["outs"]
    if isinstance(tr, str):
        tr = json.loads(tr)
    if isinstance(ou, str):
        # outs string such as "[(1,2,3),(2,3),()]"
        parsed = ast.literal_eval(ou)
        ou = [o if isinstance(o, str) else "(" + ",".join(map(str, o)) + ")" for o in parsed]
    else:
        # list of cycle strings in the sweep JSON
        ou = [str(o) for o in ou]
    return tr, ou


def parse_grig_word(name, params):
    if name in GRIG_V0_WORDS:
        return GRIG_V0_WORDS[name], "atlas_run.py FR_SETUPS"
    if name.startswith("grig_") and name[5:].isdigit():
        return [int(c) for c in name[5:]], "family_sweep.py name_of(word): digits of word over {1,2,3}"
    # Fallback: params may already be the word string
    p = params or ""
    if p.isdigit():
        return [int(c) for c in p], "params digits"
    raise ValueError("cannot parse generalized Grigorchuk word for %s (%r)" % (name, params))


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    # Load JSON representatives once
    reps_by_family = {}
    for fam, path in AUTO_JSON.items():
        with open(path) as fh:
            d = json.load(fh)
        reps = d["representatives"]
        reps_by_family[fam] = reps

    records = []
    summary = {
        "total_records": 0,
        "finite_state_automaton_records": 0,
        "presentation_only_records": 0,
        "by_family": {},
        "by_datum_kind": {},
        "unmatched_auto_reps": [],
        "duplicate_states": 0,
    }

    rows = list(con.execute(
        "SELECT id, name, family, params, source, horizon, n_levels, degree "
        "FROM presentation ORDER BY id"))
    for r in rows:
        rec = {
            "presentation_id": r["id"],
            "name": r["name"],
            "family": r["family"],
            "params": r["params"],
            "source": r["source"],
            "degree": r["degree"],
            "horizon": r["horizon"],
            "n_levels": r["n_levels"],
        }
        fam = r["family"]
        summary["by_family"][fam] = summary["by_family"].get(fam, 0) + 1
        if fam in AUTO_JSON:
            reps = reps_by_family[fam]
            if r["name"] not in reps:
                summary["unmatched_auto_reps"].append(r["name"])
                rec.update({
                    "datum_kind": "presentation_only_tower",
                    "non_automaton_reason": "automata sweep record missing from JSON representatives",
                    "handling": "flagged; excluded from 2-axis cloud",
                })
            else:
                tr, ou = parse_auto_rep(reps[r["name"]])
                state_count = len(tr)
                rec.update({
                    "datum_kind": "finite_state_automaton",
                    "datum_encoding": "Mealy automaton JSON representative (results/atlas/*.json -> representatives)",
                    "state_count": state_count,
                    "k1": state_count,
                    "k1_method": "|S| = number of states of the swept n-state Mealy automaton (all states generate the group in automata_scan.py / automata3_sweep.py)",
                    "transitions": tr,
                    "outputs": ou,
                    "alphabet_size": len(tr[0]) if tr else None,
                    "json_source": os.path.relpath(AUTO_JSON[fam], ROOT),
                    "extra": {"autoid": reps[r["name"]].get("autoid")},
                })
        elif fam == "generalized_grigorchuk":
            word, how = parse_grig_word(r["name"], r["params"])
            rec.update({
                "datum_kind": "finite_state_automaton",
                "datum_encoding": "FR.GrigorchukGroups(word) construction from group word over {1,2,3}",
                "word": word,
                "word_source": how,
                "state_count": 4,
                "k1": 4,
                "k1_method": "FR.GrigorchukGroups returns a 4-generator self-similar group (states a,b,c,d); GF construction uses 4 states",
                "generators": ["a", "b", "c", "d"],
                "raw_fr_machine_states": 2 + 3 * len(word),
                "raw_fr_machine_note": "FR.GrigorchukMachines(word) is a MixerMachine with 2+3*len(word) raw states including auxiliary/trivial states; the group datum is the 4-state generating recursion (isomorphic redundant raw states are not counted in k1)",
            })
        elif fam in ("champion",):
            path = CHAMPIONS[r["name"]]
            with open(path) as fh:
                d = json.load(fh)
            tr = d["trans"]
            state_count = len(tr)
            rec.update({
                "datum_kind": "finite_state_automaton",
                "datum_encoding": "explicit Mealy automaton transducer in results/searches/cloud_selection/%s" % os.path.basename(path),
                "state_count": state_count,
                "k1": state_count,
                "k1_method": "|S| = number of states of the finite transducer (README: 8 states / 16 states); atlas_run.py generates the group from the 2 generator states 0,1, whose sections reference the full 8/16-state set",
                "generators": d.get("generator_states"),
                "alphabet_size": len(tr[0]) if tr else None,
                "transitions_0based": tr,
                "output_swap": d.get("out_swap"),
                "json_source": os.path.relpath(path, ROOT),
            })
        elif r["name"] in NAMED_FR:
            ctor, k1, method = NAMED_FR[r["name"]]
            rec.update({
                "datum_kind": "finite_state_automaton",
                "datum_encoding": "FR named self-similar group constructor %s" % ctor,
                "state_count": k1,
                "k1": k1,
                "k1_method": method,
                "constructor": ctor,
            })
        elif fam == "wreath_tower":
            # tw_<degree>_<index>
            parts = r["name"].split("_")
            d = int(parts[1]) if len(parts) >= 3 else r["degree"]
            idx = int(parts[2]) if len(parts) >= 3 else None
            rec.update({
                "datum_kind": "presentation_only_tower",
                "non_automaton_reason": "iterated wreath-product tower recipe G_1=TransitiveGroup(%d,%s), G_n=A wr G_{n-1} from classpoor_towers.py; no finite-state wreath recursion (S,Phi) is stored or implied as an automaton-group datum" % (d, idx),
                "tower_base_degree": d,
                "tower_base_transitive_index": idx,
                "handling": "flagged non-automaton; excluded from 2-axis cloud; retained in profiles_3axis with null k1/k2 and k3_level=unknown",
            })
        elif fam == "alternating_tower":
            rec.update({
                "datum_kind": "presentation_only_tower",
                "non_automaton_reason": "presentation-only alternating wreath-tower record (params A7wrA6wrA5; level 3 BALLONLY order only); no finite-state wreath recursion (S,Phi) stored in the atlas",
                "handling": "flagged non-automaton; excluded from 2-axis cloud; retained in profiles_3axis with null k1/k2 and k3_level=unknown",
            })
        else:
            rec.update({
                "datum_kind": "presentation_only_tower",
                "non_automaton_reason": "unknown family %s without finite-state recursion" % fam,
                "handling": "flagged non-automaton; excluded from 2-axis cloud",
            })

        summary["total_records"] += 1
        if rec["datum_kind"] == "finite_state_automaton":
            summary["finite_state_automaton_records"] += 1
            summary["by_datum_kind"]["finite_state_automaton"] = summary["by_datum_kind"].get("finite_state_automaton", 0) + 1
        else:
            summary["presentation_only_records"] += 1
            summary["by_datum_kind"]["presentation_only_tower"] = summary["by_datum_kind"].get("presentation_only_tower", 0) + 1
        records.append(rec)

    out = {
        "generated_at": "2026-12-15T00:00:00Z",
        "source_db": os.path.relpath(DB, ROOT),
        "source_db_sha256": sha256_file(DB),
        "records": records,
        "summary": summary,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print("extract_datum: wrote %s (%d records; %d automaton, %d presentation-only)" % (
        OUT, summary["total_records"], summary["finite_state_automaton_records"],
        summary["presentation_only_records"]))
    if summary["unmatched_auto_reps"]:
        print("WARNING unmatched automata representatives:", summary["unmatched_auto_reps"])


if __name__ == "__main__":
    main()
