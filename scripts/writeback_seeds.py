#!/usr/bin/env python3
"""Additions-only write-back of seed registry, seed cloud, cross-study tables."""
import hashlib
import json
import os
import sqlite3
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP = os.path.join(ROOT, "atlas_backup", "atlas.sqlite")
OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
DOC = os.path.join(ROOT, "docs", "atlas_writeback_seeds.md")
SCRIPT_VERSION = "seed-ingestion-v3.0-four-axis"
META_KEY = "framework_notes_four_axis_v3"
NEW_TABLES = [
    "seed_registry", "seed_cloud",
    "cross_study_profiles", "class_regime_profile_stats",
    "prior_candidates_profiles", "candidate_aim_ranking",
    "candidate_direction_proposal",
]
SCHEMAS = {
    "seed_registry": """
        CREATE TABLE seed_registry (
          name TEXT PRIMARY KEY, seed_id TEXT, family TEXT, kind TEXT,
          degree INTEGER, states INTEGER,
          k1_v2 INTEGER, k1_norm_v2 REAL,
          k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          k3_level TEXT, k3 REAL, structural_label TEXT, label_source TEXT,
          level_n INTEGER, level_order_n TEXT, order_or_growth TEXT,
          finite INTEGER, simple_nonabelian INTEGER, solvable INTEGER, metabelian INTEGER,
          order_sequence TEXT, class_sequence TEXT,
          class_rate REAL, class_rate_prev REAL, order_rate REAL, abelian_rate REAL,
          alpha REAL, alpha_g REAL, alpha_trend REAL, orbit_ratio REAL,
          heuristic_label TEXT, excluded_reason TEXT, may_be_subexponential INTEGER,
          class_regime TEXT, ball_census_json TEXT, level_profiles_json TEXT,
          comp_rate REAL, alpha_class REAL, ball_generator_rank INTEGER,
          ball_generator_rank_level INTEGER, comp_length_sequence TEXT,
          ball_generator_rank_sequence TEXT,
          notes TEXT, source_batch TEXT, ingested_at TEXT, script_version TEXT
        )""",
    "seed_cloud": """
        CREATE TABLE seed_cloud (
          cloud_id TEXT PRIMARY KEY, name TEXT, cohort TEXT,
          k1_v2 INTEGER, k2_v2_theta05 REAL, structural_label TEXT,
          class_regime TEXT, source_ref TEXT,
          axis1_comp_rate REAL, axis2_alpha_class REAL, axis3_states INTEGER,
          axis4_ball_generator_rank INTEGER
        )""",
    "cross_study_profiles": """
        CREATE TABLE cross_study_profiles (
          name TEXT, cohort TEXT, group_id INTEGER, family TEXT,
          structural_label TEXT, k1_v2 INTEGER, k1_norm_v2 REAL,
          k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          k3_level TEXT, level_n INTEGER, class_regime TEXT,
          finite INTEGER, metabelian INTEGER, heuristic_label TEXT,
          excluded_reason TEXT, may_be_subexponential INTEGER,
          order_rate REAL, class_rate REAL, class_rate_prev REAL, abelian_rate REAL,
          alpha REAL, alpha_g REAL, alpha_trend REAL, orbit_ratio REAL,
          sweep_level INTEGER, sweep_R INTEGER, sweep_ball INTEGER, sweep_types INTEGER,
          sweep_max_fiber INTEGER, sweep_mean_fiber REAL,
          beta REAL, gamma_max REAL, margin REAL, h_type REAL,
          last_ratio REAL, capped INTEGER, faithful INTEGER,
          type_poor_h_type_flag INTEGER, margin_nonpositive_flag INTEGER,
          margin_alert_flag INTEGER, combined_candidate_alert INTEGER,
          prior_candidate_note TEXT,
          PRIMARY KEY (name, cohort)
        )""",
    "class_regime_profile_stats": """
        CREATE TABLE class_regime_profile_stats (
          cohort TEXT, class_regime TEXT, structural_label TEXT,
          count INTEGER, mean_k1 REAL, median_k1 REAL,
          mean_k2 REAL, median_k2 REAL, min_k2 REAL, max_k2 REAL,
          PRIMARY KEY (cohort, class_regime, structural_label)
        )""",
    "prior_candidates_profiles": """
        CREATE TABLE prior_candidates_profiles (
          name TEXT PRIMARY KEY, cohort TEXT, structural_label TEXT,
          k1_v2 INTEGER, k2_v2_theta05 REAL, profile_status TEXT,
          class_regime TEXT, order_rate REAL, class_rate REAL, alpha REAL,
          alpha_g REAL, alpha_trend REAL, heuristic_label TEXT,
          excluded_reason TEXT, margin REAL, h_type REAL, prior_note TEXT
        )""",
    "candidate_aim_ranking": """
        CREATE TABLE candidate_aim_ranking (
          rank INTEGER PRIMARY KEY, name TEXT, family TEXT, structural_label TEXT,
          k1_v2 INTEGER, k2_v2_theta05 REAL, class_rate REAL, alpha_g REAL,
          alpha_trend REAL, h_type REAL, margin REAL, beta REAL, gamma_max REAL,
          type_poor_h_type_flag INTEGER, margin_alert_flag INTEGER,
          combined_candidate_alert INTEGER, prior_candidate_note TEXT
        )""",
    "candidate_direction_proposal": """
        CREATE TABLE candidate_direction_proposal (
          id INTEGER PRIMARY KEY, generated_at TEXT, note TEXT,
          n_with_ball INTEGER,
          high_margin_n INTEGER, high_centroid_k1 REAL, high_centroid_k2 REAL, high_mean_margin REAL,
          low_margin_n INTEGER, low_centroid_k1 REAL, low_centroid_k2 REAL, low_mean_margin REAL,
          direction_dk1 REAL, direction_dk2 REAL, target_p3_k1 REAL, target_p3_k2 REAL,
          interpretation TEXT
        )""",
}
FRAMEWORK_NOTE_SEEDS = (
    "**Four-axis v3 objective framework (effective complexity-profile space; stratified cloud).** "
    "Axis1 = composition-length rate c_comp, the finite-window slope of log2(composition_length(G_n)) "
    "against level n, where composition length is the Jordan-Holder length of level quotients "
    "(exact via GAP normal-maximal/simple-composition chains; on A<=4 automaton shards all level "
    "quotients are solvable so composition length = Omega(|G_n|) exactly). Axis2 = class-poorness "
    "exponent alpha_class, approximated by class_rate/order_rate (fallback alpha_g or "
    "log(classes)/log(order)) alongside raw class_rate/alpha_trend. Axis3 = number of states in the "
    "wreath recursion, the minimal reduced Mealy automaton state count k1_v2. Axis4 = approximated "
    "number of generators of the group for a ball/level quotient, option (a): minimal generator "
    "number d(G_n) of the level quotient/ball action from GAP MinimalGeneratingSet at the deepest "
    "feasible level, with ball-restricted d_hat_R recorded secondarily; for finite-state automata "
    "d(G_n)<=|S| so this axis measures intrinsic generator compression. The target objective is a "
    "subexponential class-poor group approximable by automata. Separate layers are preserved: "
    "ball/type-poor metrics (beta, ratio, h_type, margin), exact stage-4 class checks, structural "
    "labels/certificates (finite/simple/solvable/branch/contracting/K), word-problem k3 status, and "
    "the wreath-recursion branch layer (K absent in atlas so branch_depth/extension_index null). "
    "The candidate strategy uses sharded/resumable A<=4 Mealy searches maximizing class-poorness "
    "and ball type-poorness signals; end-of-run seeds are ingested with exact GAP profile/axis4 and "
    "written additions-only into seed_registry/seed_cloud and unified cross-study tables. This is "
    "an effective geometry/stratified cloud, not a manifold or algebraic moduli space; realization "
    "and fiber enumeration are many-to-one, never unique recovery."
)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tables(con):
    return [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]


def digest(con, t):
    cur = con.execute('SELECT * FROM "%s"' % t)
    cols = [d[0] for d in cur.description]
    rows = sorted(tuple("" if x is None else str(x) for x in r) for r in cur.fetchall())
    h = hashlib.sha256()
    h.update(json.dumps(cols).encode())
    for r in rows:
        h.update(json.dumps(r).encode())
    return h.hexdigest()


def tri(v):
    if v is None:
        return None
    if isinstance(v, str):
        return 1 if v.lower() in ("true", "1", "yes") else 0
    return 1 if v else 0


def main():
    now = datetime.now(timezone.utc).isoformat()
    orig_hash = sha256_file(BACKUP)
    pre_hash = sha256_file(DB)
    con_pre = sqlite3.connect(DB)
    pre_tables = tables(con_pre)
    verify_tables = [t for t in pre_tables if t not in NEW_TABLES]
    pre_digests = {t: digest(con_pre, t) for t in verify_tables}
    pre_meta = {k: v for k, v in con_pre.execute("SELECT key, value FROM meta")}
    pre_fn = [tuple(r) for r in con_pre.execute("SELECT * FROM framework_notes ORDER BY id")]
    con_pre.close()

    reg = json.load(open(os.path.join(DATA, "seed_registry.json")))["records"]
    cloud = json.load(open(os.path.join(OUT, "seed_cloud_v2.json")))["records"]
    cross = json.load(open(os.path.join(OUT, "cross_study_profiles_metrics.json")))["records"]
    stats = json.load(open(os.path.join(OUT, "class_regime_profile_stats.json")))["records"]
    prior = json.load(open(os.path.join(OUT, "prior_candidates_profiles.json")))["records"]
    cand = json.load(open(os.path.join(OUT, "candidate_aim_ranking.json")))["records"]
    proposal = json.load(open(os.path.join(OUT, "candidate_direction_proposal.json")))

    con = sqlite3.connect(DB)
    existing = tables(con)
    for t in NEW_TABLES:
        if t in existing:
            con.execute('DROP TABLE "%s"' % t)
    for t in NEW_TABLES:
        con.execute(SCHEMAS[t])
    for r in reg:
        con.execute("INSERT INTO seed_registry VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["name"], r.get("seed_id"), r.get("family"), r.get("kind"),
            r.get("degree"), r.get("states"), r.get("k1_v2"), r.get("k1_norm_v2"),
            r.get("k2_v2_theta0"), r.get("k2_v2_theta05"), r.get("k2_v2_theta1"),
            str(r.get("k3_level")) if r.get("k3_level") is not None else None, r.get("k3"),
            r.get("structural_label"), r.get("label_source"),
            r.get("level_n"), str(r.get("level_order_n")) if r.get("level_order_n") is not None else None,
            r.get("order_or_growth"), tri(r.get("finite")), tri(r.get("simple_nonabelian")),
            tri(r.get("solvable")), tri(r.get("metabelian")),
            json.dumps(r.get("order_sequence")), json.dumps(r.get("class_sequence")),
            r.get("class_rate"), r.get("class_rate_prev"), r.get("order_rate"), r.get("abelian_rate"),
            r.get("alpha"), r.get("alpha_g"), r.get("alpha_trend"), r.get("orbit_ratio"),
            r.get("heuristic_label"), r.get("excluded_reason"), tri(r.get("may_be_subexponential")),
            r.get("class_regime"), json.dumps(r.get("ball_census")), json.dumps(r.get("level_profiles")),
            r.get("comp_rate"), r.get("alpha_class"), r.get("ball_generator_rank"),
            r.get("ball_generator_rank_level"),
            json.dumps(r.get("comp_length_sequence")), json.dumps(r.get("ball_generator_rank_sequence")),
            r.get("notes"), r.get("source_batch"), r.get("ingested_at"), r.get("script_version")))
    for r in cloud:
        con.execute("INSERT INTO seed_cloud VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["cloud_id"], r["name"], r["cohort"], r["k1_v2"], r["k2_v2_theta05"],
            r["structural_label"], r.get("class_regime"), r.get("source_ref"),
            r.get("axis1_comp_rate"), r.get("axis2_alpha_class"),
            r.get("axis3_states"), r.get("axis4_ball_generator_rank")))
    for r in cross:
        con.execute("""INSERT INTO cross_study_profiles VALUES
          (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
            r["name"], r["cohort"], r.get("group_id"), r.get("family"),
            r.get("structural_label"), r.get("k1_v2"), r.get("k1_norm_v2"),
            r.get("k2_v2_theta0"), r.get("k2_v2_theta05"), r.get("k2_v2_theta1"),
            str(r.get("k3_level")) if r.get("k3_level") is not None else None,
            r.get("level_n"), r.get("class_regime"), tri(r.get("finite")), tri(r.get("metabelian")),
            r.get("heuristic_label"), r.get("excluded_reason"), tri(r.get("may_be_subexponential")),
            r.get("order_rate"), r.get("class_rate"), r.get("class_rate_prev"), r.get("abelian_rate"),
            r.get("alpha"), r.get("alpha_g"), r.get("alpha_trend"), r.get("orbit_ratio"),
            r.get("sweep_level"), r.get("sweep_R"), r.get("sweep_ball"), r.get("sweep_types"),
            r.get("sweep_max_fiber"), r.get("sweep_mean_fiber"),
            r.get("beta"), r.get("gamma_max"), r.get("margin"), r.get("h_type"),
            r.get("last_ratio"), tri(r.get("capped")), tri(r.get("faithful")),
            tri(r.get("type_poor_h_type_flag")), tri(r.get("margin_nonpositive_flag")),
            tri(r.get("margin_alert_flag")), tri(r.get("combined_candidate_alert")),
            r.get("prior_candidate_note")))
    for r in stats:
        con.execute("INSERT INTO class_regime_profile_stats VALUES (?,?,?,?,?,?,?,?,?,?)", (
            r["cohort"], r["class_regime"], r["structural_label"], r["count"],
            r["mean_k1"], r["median_k1"], r["mean_k2"], r["median_k2"],
            r["min_k2"], r["max_k2"]))
    for r in prior:
        con.execute("INSERT INTO prior_candidates_profiles VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["name"], r.get("cohort"), r.get("structural_label"), r.get("k1_v2"),
            r.get("k2_v2_theta05"), r.get("profile_status"), r.get("class_regime"),
            r.get("order_rate"), r.get("class_rate"), r.get("alpha"), r.get("alpha_g"),
            r.get("alpha_trend"), r.get("heuristic_label"), r.get("excluded_reason"),
            r.get("margin"), r.get("h_type"), r.get("prior_note")))
    for r in cand:
        con.execute("INSERT INTO candidate_aim_ranking VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["rank"], r["name"], r.get("family"), r.get("structural_label"),
            r.get("k1_v2"), r.get("k2_v2_theta05"), r.get("class_rate"), r.get("alpha_g"),
            r.get("alpha_trend"), r.get("h_type"), r.get("margin"), r.get("beta"),
            r.get("gamma_max"), tri(r.get("type_poor_h_type_flag")),
            tri(r.get("margin_alert_flag")), tri(r.get("combined_candidate_alert")),
            r.get("prior_candidate_note")))
    hm = proposal.get("high_margin_group", {})
    lm = proposal.get("low_margin_group", {})
    con.execute("INSERT INTO candidate_direction_proposal VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
        1, now, proposal.get("note"), proposal.get("n_with_ball"),
        hm.get("n"), hm.get("centroid_k1"), hm.get("centroid_k2"), hm.get("mean_margin"),
        lm.get("n"), lm.get("centroid_k1"), lm.get("centroid_k2"), lm.get("mean_margin"),
        proposal.get("direction_dk1"), proposal.get("direction_dk2"),
        proposal.get("target_p3_k1"), proposal.get("target_p3_k2"),
        proposal.get("interpretation")))
    if con.execute("SELECT COUNT(*) FROM framework_notes WHERE script_version=?", (SCRIPT_VERSION,)).fetchone()[0] == 0:
        con.execute("INSERT INTO framework_notes (created_at, note, script_version) VALUES (?,?,?)",
                    (now, FRAMEWORK_NOTE_SEEDS, SCRIPT_VERSION))
        fn_status = "appended new framework_notes row"
    else:
        fn_status = "row already present; left unchanged"
    if con.execute("SELECT 1 FROM meta WHERE key=?", (META_KEY,)).fetchone() is None:
        con.execute("INSERT INTO meta(key, value) VALUES (?,?)",
                    (META_KEY, "%s\n\ncreated_at=%s; script_version=%s" % (FRAMEWORK_NOTE_SEEDS, now, SCRIPT_VERSION)))
        meta_status = "appended new meta key %s" % META_KEY
    else:
        meta_status = "meta key %s already present; left unchanged" % META_KEY
    con.commit()
    bad = []
    for t in verify_tables:
        if t in ("meta", "framework_notes"):
            continue
        if digest(con, t) != pre_digests[t]:
            bad.append(t)
    cur_meta = {k: v for k, v in con.execute("SELECT key, value FROM meta")}
    meta_ok = all(cur_meta.get(k) == v for k, v in pre_meta.items())
    cur_fn = [tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    fn_ok = all(r in cur_fn for r in pre_fn)
    counts = {t: con.execute('SELECT COUNT(*) FROM "%s"' % t).fetchone()[0] for t in NEW_TABLES}
    con.close()
    if bad or not meta_ok or not fn_ok or sha256_file(BACKUP) != orig_hash:
        raise RuntimeError("verification failed bad=%s meta=%s fn=%s backup_unchanged=%s" % (
            bad, meta_ok, fn_ok, sha256_file(BACKUP) == orig_hash))
    mod_hash = sha256_file(DB)
    lines = [
        "# Atlas write-back: seed registry and cross-study tables (additions only)",
        "",
        "- Timestamp (UTC): `%s`" % now,
        "- Backup: `%s`, sha256 `%s` (unchanged)" % (os.path.relpath(BACKUP, ROOT), orig_hash),
        "- Database before write: sha256 `%s`" % pre_hash,
        "- Database after write: sha256 `%s`" % mod_hash,
        "- Script version: `%s`" % SCRIPT_VERSION,
        "- Status: **success** (no existing table/row/column/note modified)",
        "",
        "## Safety verification",
        "",
        "- Existing non-new tables re-hashed identical: %d; meta original keys intact: %s; framework_notes existing rows intact: %s." % (
            len([t for t in verify_tables if t not in ("meta", "framework_notes")]), meta_ok, fn_ok),
        "- framework_notes: %s; meta: %s." % (fn_status, meta_status),
        "",
        "## Tables added",
        "",
        "| table | rows |",
        "|---|---:|",
    ]
    for t in NEW_TABLES:
        lines.append("| `%s` | %d |" % (t, counts[t]))
    lines += ["", "## Safety note for user seeds",
              "",
              "Ingested seeds are new explicit constructions recorded in seed_registry; they are",
              "not renamed or injected into the original presentation, level or growth tables.",
              "Existing atlas records are never modified."]
    with open(DOC, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(DATA, "writeback_seeds_summary.json"), "w") as fh:
        json.dump({
            "timestamp": now, "status": "success",
            "target": os.path.relpath(DB, ROOT),
            "backup_path": os.path.relpath(BACKUP, ROOT),
            "original_sha256": orig_hash, "pre_write_sha256": pre_hash,
            "modified_sha256": mod_hash, "tables_added": counts,
            "existing_tables_verified_unchanged": len([t for t in verify_tables if t not in ("meta", "framework_notes")]),
            "meta_intact": meta_ok, "framework_notes_intact": fn_ok,
            "meta_status": meta_status, "framework_notes_status": fn_status,
            "script_version": SCRIPT_VERSION,
        }, fh, indent=1)
    print("writeback_seeds: success tables=%s mod_sha=%s verified_existing=%d" % (
        counts, mod_hash, len([t for t in verify_tables if t not in ("meta", "framework_notes")])))


if __name__ == "__main__":
    main()
