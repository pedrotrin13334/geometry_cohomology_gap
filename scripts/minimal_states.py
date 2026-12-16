#!/usr/bin/env python3
"""Compute minimal reduced Mealy-automaton state counts (v2 k1).

Definition (v2):
  k1_v2(G) = number of states of the minimal Mealy automaton generating the
  datum, after (i) coalescing Mealy-equivalent states and (ii) removing the
  trivial identity state (fixed point with identity root output on every
  letter), which can be replaced by the identity word in F(S).  If every
  state is trivial, k1_v2 = 0 (trivial group, empty generating automaton).

For explicit sweep/champion transducers minimization is done in Python.
For generalized Grigorchuk words and named FR groups, FR's `Minimized`
operation is used in GAP and the trivial fixed state is removed.

Writes data/minimal_automata.json.
"""
import ast
import json
import os
import re
import subprocess
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATUM = os.path.join(ROOT, "data", "extracted_datum.json")
OUT = os.path.join(ROOT, "data", "minimal_automata.json")
GAP_SCRIPT = os.path.join(ROOT, "data", "generated_minimal_states.g")


def parse_cycle_perm(s, d):
    s = str(s).strip()
    if s in ("()", "", "1") or s == "()":
        return tuple(range(1, d + 1))
    # cycle notation concatenated, e.g. (1,2)(3,4)
    img = list(range(1, d + 1))
    for m in re.finditer(r"\(([^)]*)\)", s):
        inner = m.group(1).strip()
        if not inner:
            continue
        cyc = [int(x) for x in inner.split(",") if x.strip()]
        if len(cyc) <= 1:
            continue
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            img[a - 1] = b
    return tuple(img)


def minimize_table(trans, outs, d):
    """trans: list of list of 1-based state indices; outs: list of output strings/perms."""
    n = len(trans)
    outimgs = [parse_cycle_perm(o, d) for o in outs]
    # partition refinement
    mp = {}
    labels = []
    for oi in outimgs:
        if oi not in mp:
            mp[oi] = len(mp)
        labels.append(mp[oi])
    while True:
        sigs = []
        for i in range(n):
            sigs.append((outimgs[i], tuple(labels[trans[i][a] - 1] for a in range(d))))
        mp2 = {}
        newlabels = []
        for s in sigs:
            if s not in mp2:
                mp2[s] = len(mp2)
            newlabels.append(mp2[s])
        if newlabels == labels:
            break
        labels = newlabels
    classes = defaultdict(list)
    for i, lab in enumerate(labels):
        classes[lab].append(i)
    identity = tuple(range(1, d + 1))
    trivial_classes = []
    for lab, members in classes.items():
        is_triv = True
        for i in members:
            if outimgs[i] != identity:
                is_triv = False
                break
            for a in range(d):
                if labels[trans[i][a] - 1] != lab:
                    is_triv = False
                    break
            if not is_triv:
                break
        if is_triv:
            trivial_classes.append(lab)
    nclasses = len(classes)
    reduced = nclasses - len(trivial_classes)
    return {
        "raw_states": n,
        "minimized_classes": nclasses,
        "trivial_classes": len(trivial_classes),
        "nontrivial_states": reduced,
        "class_sizes": sorted(len(v) for v in classes.values()),
    }


def parse_champion(path):
    with open(path) as fh:
        d = json.load(fh)
    trans0 = d["trans"]
    d_alpha = len(trans0[0])
    trans = [[x + 1 for x in row] for row in trans0]
    outs = []
    for swap in d["out_swap"]:
        if swap:
            if d_alpha >= 2:
                outs.append("(1,2)")
            else:
                outs.append("()")
        else:
            outs.append("()")
    return trans, outs, d_alpha


def main():
    with open(DATUM) as fh:
        datum = json.load(fh)
    records = datum["records"]

    result = {}
    # 1. explicit sweep/champion automata in Python
    for r in records:
        if r["datum_kind"] != "finite_state_automaton":
            continue
        pid = r["presentation_id"]
        fam = r["family"]
        if r["datum_encoding"].startswith("Mealy automaton JSON representative"):
            tr = r["transitions"]
            ou = r["outputs"]
            d = r["alphabet_size"]
            res = minimize_table(tr, ou, d)
            res.update({"method": "Python partition refinement (output permutation + transition block signature); trivial identity fixed-state class removed", "source": r.get("json_source")})
            result[pid] = res
        elif fam == "champion":
            tr, ou, d = parse_champion(os.path.join(ROOT, r["json_source"]))
            res = minimize_table(tr, ou, d)
            res.update({"method": "Python partition refinement on champion transducer (0-based trans -> 1-based; out_swap -> (1,2)/()); trivial identity class removed", "source": r.get("json_source")})
            # sanity: full transducer states 8/16
            res["raw_states_full_transducer"] = len(tr)
            result[pid] = res

    # 2. generalized Grigorchuk words and named FR groups via GAP FR.Minimized
    unique_words = sorted(set(tuple(r["word"]) for r in records if r["family"] == "generalized_grigorchuk"))
    named = {"basilica": "BasilicaGroup", "hanoi3": "HanoiGroup(3)", "gs3": "GuptaSidkiGroups(3)", "fg": "FabrykowskiGuptaGroups(3)"}
    lines = [
        'LoadPackage("fr");;',
        'out := OutputTextFile("%s", false);;' % os.path.join(ROOT, "data", "minimal_states_raw.tsv"),
        'CountNon := function(mm, m) local n, d, i, a, triv, cnt, outlist, ident;',
        '  n := Length(StateSet(mm)); d := Length(AlphabetOfFRObject(mm));',
        '  ident := [1..d]; triv := 0;',
        '  for i in [1..n] do',
        '    if mm!.output[i] = ident and ForAll([1..d], a -> mm!.transitions[i][a] = i) then',
        '      triv := triv + 1;',
        '    fi;',
        '  od;',
        '  return [n, triv];',
        'end;;',
        'DoMin := function(tag, m)',
        '  local mm, res;',
        '  mm := Minimized(m);',
        '  res := CountNon(mm, m);',
        '  WriteAll(out, Concatenation(tag, "\\t", String(Length(StateSet(m))), "\\t", String(res[1]), "\\t", String(res[2]), "\\n"));',
        'end;;',
    ]
    for w in unique_words:
        tag = "word:" + "-".join(str(x) for x in w)
        lines.append('DoMin("%s", GrigorchukMachines([%s]));;' % (tag, ",".join(str(x) for x in w)))
    for nm, ctor in named.items():
        lines.append('DoMin("named:%s", UnderlyingFRMachine(%s));;' % (nm, ctor))
    # Check GAP attribute access: G!.UnderlyingFRMachine may be bound instead
    # of UnderlyingFRMachine(G); test both via helper? Use `UnderlyingFRMachine`
    # only if defined; earlier G!.UnderlyingFRMachine was bound.  We inspect
    # the FR API: UnderlyingFRMachine is a component for FR groups.  Fallback
    # handled by using `G!.UnderlyingFRMachine`.
    for i, l in enumerate(lines):
        for ctor in named.values():
            if "UnderlyingFRMachine(%s)" % ctor in l:
                lines[i] = l.replace("UnderlyingFRMachine(%s)" % ctor, "%s!.UnderlyingFRMachine" % ctor)
    lines.append('CloseStream(out);')
    lines.append('QUIT;')
    os.makedirs(os.path.dirname(GAP_SCRIPT), exist_ok=True)
    with open(GAP_SCRIPT, "w") as fh:
        fh.write("\n".join(lines))
    proc = subprocess.run(["gap", "-q", "-b", GAP_SCRIPT], capture_output=True, text=True, timeout=300)
    raw = {}
    with open(os.path.join(ROOT, "data", "minimal_states_raw.tsv")) as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) == 4:
                raw[parts[0]] = (int(parts[1]), int(parts[2]), int(parts[3]))
    for r in records:
        if r["datum_kind"] != "finite_state_automaton":
            continue
        pid = r["presentation_id"]
        if pid in result:
            continue
        if r["family"] == "generalized_grigorchuk":
            tag = "word:" + "-".join(str(x) for x in r["word"])
        elif r["name"] in named:
            tag = "named:" + r["name"]
        else:
            continue
        raw_n, min_n, triv_n = raw[tag]
        result[pid] = {
            "raw_states": raw_n,
            "minimized_classes": min_n,
            "trivial_classes": triv_n,
            "nontrivial_states": min_n - triv_n,
            "method": "GAP FR.Minimized on %s; trivial fixed identity state removed" % tag,
            "source": tag,
        }

    # verify symmetry-class consistency of v2 k1 for generalized Grigorchuk
    import sqlite3
    con = sqlite3.connect(os.path.join(ROOT, "results", "atlas", "atlas.sqlite"))
    cls = {}
    for pid, cid in con.execute("SELECT presentation_id, class_id FROM presentation_class WHERE kind='symmetry'"):
        if pid in result:
            cls.setdefault(cid, set()).add(result[pid]["nontrivial_states"])
    inconsistent = {cid: sorted(v) for cid, v in cls.items() if len(v) > 1}
    con.close()

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump({
            "definition": "k1_v2 = nontrivial states of minimal reduced Mealy automaton (trivial identity state removed)",
            "records": {str(k): v for k, v in sorted(result.items())},
            "symmetry_class_k1_consistency": {"classes_checked": len(cls), "inconsistent": inconsistent},
            "gap_exit": proc.returncode,
        }, fh, indent=1)
    from collections import Counter
    dist = Counter(v["nontrivial_states"] for v in result.values())
    print("minimal_states: %d automaton records; k1_v2 distribution=%s; symmetry inconsistent=%d; GAP exit=%s" % (
        len(result), dict(sorted(dist.items())), len(inconsistent), proc.returncode))


if __name__ == "__main__":
    main()
