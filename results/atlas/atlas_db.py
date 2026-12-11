#!/usr/bin/env python3
"""SQLite atlas: growth prefilter, class-growth prediction, site necessity.

The database has six layers.

  presentation  the recipe (name, family, source)
  level         order, class number, abelianization, second derived
                subgroup, center, centralizer spectrum, one row per level
  growth        the prefilter features and the exclusion decision
  prediction    the fitted class-growth rate and its forecast
  site_level    the five site payloads, one row per site and level
  site_summary  one row per site with the comparison signature

Orders are stored as text plus the bit length and the prime exponent,
so a 2-group of order 2^42 costs two small integers.

The prefilter rules out exponential class growth in three ways.  A
finite level sequence is tagged finite.  A metabelian presentation whose
derived subgroup grows exponentially while the abelianization does not
is tagged orbit_bound, the hard lower bound k >= |G'|/|A|.  A
presentation whose local class rate is not decaying is tagged
heuristic_rate.  The survivors are the rows with may_be_subexponential
= 1.

The prediction layer fits log k against the level over the last window,
forecasts the next level with a quadratic trend, and reports the rate
per level, the factor lambda = exp(rate), the doubling level count, a
linear-fit interval, and a confidence.  For metabelian groups the orbit
bound gives a rate floor |G'|/|A| and an eventual rate, so the predicted
exponential rate cannot fall below the derived growth.

The site layer populates the five cohomological sites.  Level growth,
cloud, extension and orbital are group-level invariants at the level
quotients.  The Gibbs barcode is presentation-level, computed from the
generator set.  A site is necessary for a presentation when another
presentation exists that this site alone separates: every other site
agrees on the common levels and this one differs.  A witness is full
when all five sites are populated for both presentations, and
provisional when some sites are missing, since a missing site might
also separate the pair.  Only group-level sites certify that two
presentations are non-isomorphic.

Usage: python3 atlas_db.py [atlas_v0.json] [family_sweep.json]
"""

import hashlib
import itertools
import json
import math
import os
import sqlite3
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "atlas.sqlite")

SITES = ("level_growth", "cloud", "extension", "orbital", "gibbs")
GROUP_SITES = ("level_growth", "cloud", "extension", "orbital")
SITE_KIND = {
    "level_growth": "group",
    "cloud": "group",
    "extension": "group",
    "orbital": "group",
    "gibbs": "presentation",
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS presentation(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT UNIQUE NOT NULL,
  family TEXT,
  params TEXT,
  source TEXT,
  horizon INTEGER,
  n_levels INTEGER,
  degree INTEGER);
CREATE TABLE IF NOT EXISTS level(
  presentation_id INTEGER NOT NULL,
  n INTEGER NOT NULL,
  order_text TEXT NOT NULL,
  order_bits INTEGER,
  prime INTEGER,
  exponent INTEGER,
  classes INTEGER,
  abelian TEXT,
  abelian_order TEXT,
  derived2 INTEGER,
  center INTEGER,
  spectrum TEXT,
  seconds REAL,
  status TEXT,
  PRIMARY KEY(presentation_id, n));
CREATE TABLE IF NOT EXISTS growth(
  presentation_id INTEGER PRIMARY KEY,
  n_anchor INTEGER,
  n_window INTEGER,
  order_rate REAL,
  class_rate REAL,
  class_rate_prev REAL,
  abelian_rate REAL,
  alpha REAL,
  alpha_trend REAL,
  abelian_order TEXT,
  derived_order TEXT,
  orbit_ratio REAL,
  metabelian INTEGER,
  finite INTEGER,
  excluded INTEGER,
  excluded_reason TEXT,
  may_be_subexponential INTEGER,
  heuristic_label TEXT,
  confidence REAL,
  alpha_g REAL,
  abelian_rank INTEGER);
DROP TABLE IF EXISTS prediction;
CREATE TABLE prediction(
  presentation_id INTEGER PRIMARY KEY,
  n_last INTEGER,
  n_window INTEGER,
  rate_obs REAL,
  rate_lin REAL,
  rate_quad REAL,
  rate_pred REAL,
  rate_lo REAL,
  rate_hi REAL,
  lambda_pred REAL,
  doubling_levels REAL,
  k_last INTEGER,
  k_pred REAL,
  trend TEXT,
  model TEXT,
  r2_lin REAL,
  r2_quad REAL,
  alpha_hat REAL,
  rate_power REAL,
  r2_power REAL,
  rate_derived REAL,
  slack_rate REAL,
  rate_floor_meta REAL,
  rate_eventual REAL,
  floor_binds INTEGER,
  confidence REAL);
CREATE TABLE IF NOT EXISTS site_value(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  site TEXT NOT NULL,
  sig TEXT NOT NULL,
  payload TEXT,
  digest TEXT NOT NULL,
  UNIQUE(site, sig, payload));
CREATE TABLE IF NOT EXISTS site_level(
  presentation_id INTEGER NOT NULL,
  n INTEGER NOT NULL,
  site TEXT NOT NULL,
  value_id INTEGER NOT NULL,
  PRIMARY KEY(presentation_id, n, site));
CREATE TABLE IF NOT EXISTS site_summary(
  presentation_id INTEGER NOT NULL,
  site TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('group','presentation')),
  populated INTEGER NOT NULL,
  fires INTEGER,
  n_levels INTEGER,
  signature TEXT,
  digest TEXT,
  PRIMARY KEY(presentation_id, site));
CREATE TABLE IF NOT EXISTS pair(
  a INTEGER NOT NULL,
  b INTEGER NOT NULL,
  level_growth INTEGER NOT NULL,
  cloud INTEGER NOT NULL,
  extension INTEGER NOT NULL,
  orbital INTEGER NOT NULL,
  gibbs INTEGER NOT NULL,
  nc_level_growth INTEGER NOT NULL,
  nc_cloud INTEGER NOT NULL,
  nc_extension INTEGER NOT NULL,
  nc_orbital INTEGER NOT NULL,
  nc_gibbs INTEGER NOT NULL,
  PRIMARY KEY(a, b));
CREATE TABLE IF NOT EXISTS site_necessity(
  presentation_id INTEGER NOT NULL,
  site TEXT NOT NULL,
  witnesses_full INTEGER NOT NULL,
  witnesses_provisional INTEGER NOT NULL,
  example_a INTEGER,
  example_b INTEGER,
  PRIMARY KEY(presentation_id, site));
CREATE TABLE IF NOT EXISTS site_refinement(
  metric TEXT PRIMARY KEY,
  value INTEGER);
CREATE TABLE IF NOT EXISTS site_necessity_independent(
  presentation_id INTEGER NOT NULL,
  site TEXT NOT NULL,
  witnesses INTEGER NOT NULL,
  example_a INTEGER,
  example_b INTEGER,
  PRIMARY KEY(presentation_id, site));
CREATE TABLE IF NOT EXISTS presentation_class(
  presentation_id INTEGER NOT NULL,
  kind TEXT NOT NULL,
  class_id INTEGER NOT NULL,
  class_size INTEGER NOT NULL,
  representative_id INTEGER,
  PRIMARY KEY(presentation_id, kind));
CREATE TABLE IF NOT EXISTS relation(
  source_id INTEGER NOT NULL,
  target_id INTEGER NOT NULL,
  kind TEXT NOT NULL,
  scope TEXT NOT NULL,
  level INTEGER NOT NULL DEFAULT 0,
  directed INTEGER NOT NULL DEFAULT 0,
  evidence TEXT,
  map TEXT,
  detail TEXT,
  PRIMARY KEY(source_id, target_id, kind, level));
DROP VIEW IF EXISTS v_candidates_rates;
DROP VIEW IF EXISTS v_all_sites_necessary;
DROP VIEW IF EXISTS v_all_group_sites_necessary;
DROP VIEW IF EXISTS v_all_sites_provisionally_necessary;
DROP VIEW IF EXISTS v_all_sites_populated;
DROP VIEW IF EXISTS v_all_sites_firing;
DROP VIEW IF EXISTS v_all_independent_sites_necessary;
DROP VIEW IF EXISTS v_independent_site_witness;
DROP VIEW IF EXISTS v_independent_site_coverage;
DROP VIEW IF EXISTS v_site_refinement;
DROP VIEW IF EXISTS v_group_five_site;
DROP VIEW IF EXISTS v_group_relations;
DROP VIEW IF EXISTS v_group_relation_counts;
DROP VIEW IF EXISTS v_group_classes;
DROP VIEW IF EXISTS v_class_members;
DROP VIEW IF EXISTS v_relations;
DROP VIEW IF EXISTS v_group_sites;
DROP VIEW IF EXISTS v_site_witness;
DROP VIEW IF EXISTS v_site_summary;
DROP VIEW IF EXISTS v_site_levels;
DROP VIEW IF EXISTS v_pair_summary;
DROP VIEW IF EXISTS v_site_separation;
DROP VIEW IF EXISTS v_candidates;
DROP VIEW IF EXISTS v_excluded;
DROP VIEW IF EXISTS v_growth_full;
DROP VIEW IF EXISTS v_growth;
DROP VIEW IF EXISTS v_predictions;
CREATE VIEW v_growth AS
  SELECT p.name, p.family, p.source, g.*
  FROM growth g JOIN presentation p ON p.id = g.presentation_id;
CREATE VIEW v_candidates AS
  SELECT * FROM v_growth WHERE may_be_subexponential = 1;
CREATE VIEW v_excluded AS
  SELECT * FROM v_growth WHERE excluded = 1;
CREATE VIEW v_predictions AS
  SELECT p.name, p.family, p.source, pr.*
  FROM prediction pr JOIN presentation p ON p.id = pr.presentation_id;
CREATE VIEW v_growth_full AS
  SELECT g.*, pr.rate_pred, pr.rate_lo, pr.rate_hi, pr.lambda_pred,
         pr.doubling_levels, pr.trend, pr.model, pr.rate_floor_meta,
         pr.rate_eventual, pr.floor_binds, pr.confidence AS pred_confidence
  FROM v_growth g
  LEFT JOIN prediction pr ON pr.presentation_id = g.presentation_id;
CREATE VIEW v_candidates_rates AS
  SELECT g.name, g.family, g.class_rate, g.alpha, g.orbit_ratio,
         pr.n_last, pr.n_window, pr.rate_pred, pr.rate_power,
         pr.rate_eventual, pr.lambda_pred, pr.doubling_levels, pr.trend,
         pr.model, pr.rate_floor_meta, pr.floor_binds, pr.confidence
  FROM v_candidates g
  LEFT JOIN prediction pr ON pr.presentation_id = g.presentation_id;
CREATE VIEW v_site_levels AS
  SELECT p.name, sl.site, sl.n, sv.sig, sv.payload
  FROM site_level sl
  JOIN site_value sv ON sv.id = sl.value_id
  JOIN presentation p ON p.id = sl.presentation_id;
CREATE VIEW v_site_summary AS
  SELECT p.name, p.family, s.site, s.kind, s.populated, s.fires,
         s.n_levels
  FROM site_summary s JOIN presentation p ON p.id = s.presentation_id;
CREATE VIEW v_site_witness AS
  SELECT p.name, p.family, n.site, s.kind, s.populated, s.fires,
         n.witnesses_full, n.witnesses_provisional,
         ea.name AS example_a, eb.name AS example_b
  FROM site_necessity n
  JOIN presentation p ON p.id = n.presentation_id
  JOIN site_summary s ON s.presentation_id = n.presentation_id
                     AND s.site = n.site
  LEFT JOIN presentation ea ON ea.id = n.example_a
  LEFT JOIN presentation eb ON eb.id = n.example_b;
CREATE VIEW v_group_sites AS
  SELECT p.name, p.family,
         SUM(s.populated) AS populated_sites,
         SUM(CASE WHEN s.populated = 1 AND s.fires = 1
                  THEN 1 ELSE 0 END) AS firing_sites,
         SUM(CASE WHEN n.witnesses_full > 0
                  THEN 1 ELSE 0 END) AS necessary_sites,
         SUM(CASE WHEN n.witnesses_full > 0 AND s.kind = 'group'
                  THEN 1 ELSE 0 END) AS necessary_group_sites,
         SUM(CASE WHEN n.witnesses_provisional > 0
                  THEN 1 ELSE 0 END) AS provisional_sites
  FROM presentation p
  JOIN site_summary s ON s.presentation_id = p.id
  JOIN site_necessity n ON n.presentation_id = p.id AND n.site = s.site
  GROUP BY p.id;
CREATE VIEW v_site_refinement AS
  SELECT metric, value FROM site_refinement;
CREATE VIEW v_independent_site_witness AS
  SELECT p.name, p.family, s.site, s.witnesses,
         ea.name AS example_a, eb.name AS example_b
  FROM site_necessity_independent s
  JOIN presentation p ON p.id = s.presentation_id
  LEFT JOIN presentation ea ON ea.id = s.example_a
  LEFT JOIN presentation eb ON eb.id = s.example_b
  WHERE s.witnesses > 0;
CREATE VIEW v_independent_site_coverage AS
  SELECT site, COUNT(*) AS presentations, SUM(witnesses) AS pairs
  FROM site_necessity_independent
  WHERE witnesses > 0
  GROUP BY site;
CREATE VIEW v_all_independent_sites_necessary AS
  SELECT * FROM (
    SELECT p.name, p.family,
           SUM(CASE WHEN s.site = 'cloud' THEN s.witnesses ELSE 0 END)
             AS cloud_witnesses,
           SUM(CASE WHEN s.site = 'extension' THEN s.witnesses ELSE 0 END)
             AS extension_witnesses,
           SUM(CASE WHEN s.site = 'gibbs' THEN s.witnesses ELSE 0 END)
             AS gibbs_witnesses
    FROM presentation p
    JOIN site_necessity_independent s ON s.presentation_id = p.id
    GROUP BY p.id
  ) WHERE cloud_witnesses > 0 AND extension_witnesses > 0
      AND gibbs_witnesses > 0;
CREATE VIEW v_all_sites_necessary AS
  SELECT * FROM v_group_sites WHERE necessary_sites = 5;
CREATE VIEW v_all_group_sites_necessary AS
  SELECT * FROM v_group_sites WHERE necessary_group_sites = 4;
CREATE VIEW v_all_sites_provisionally_necessary AS
  SELECT * FROM v_group_sites WHERE provisional_sites = 5;
CREATE VIEW v_all_sites_populated AS
  SELECT * FROM v_group_sites WHERE populated_sites = 5;
CREATE VIEW v_all_sites_firing AS
  SELECT * FROM v_group_sites WHERE firing_sites = 5;
CREATE VIEW v_site_separation AS
  SELECT pa.name AS name_a, pb.name AS name_b, 'level_growth' AS site,
         CASE p.level_growth WHEN 0 THEN 'agrees'
              WHEN 1 THEN 'separates' ELSE 'undecidable' END AS status,
         p.nc_level_growth AS n_common
  FROM pair p JOIN presentation pa ON pa.id = p.a
              JOIN presentation pb ON pb.id = p.b
  UNION ALL
  SELECT pa.name, pb.name, 'cloud',
         CASE p.cloud WHEN 0 THEN 'agrees'
              WHEN 1 THEN 'separates' ELSE 'undecidable' END,
         p.nc_cloud
  FROM pair p JOIN presentation pa ON pa.id = p.a
              JOIN presentation pb ON pb.id = p.b
  UNION ALL
  SELECT pa.name, pb.name, 'extension',
         CASE p.extension WHEN 0 THEN 'agrees'
              WHEN 1 THEN 'separates' ELSE 'undecidable' END,
         p.nc_extension
  FROM pair p JOIN presentation pa ON pa.id = p.a
              JOIN presentation pb ON pb.id = p.b
  UNION ALL
  SELECT pa.name, pb.name, 'orbital',
         CASE p.orbital WHEN 0 THEN 'agrees'
              WHEN 1 THEN 'separates' ELSE 'undecidable' END,
         p.nc_orbital
  FROM pair p JOIN presentation pa ON pa.id = p.a
              JOIN presentation pb ON pb.id = p.b
  UNION ALL
  SELECT pa.name, pb.name, 'gibbs',
         CASE p.gibbs WHEN 0 THEN 'agrees'
              WHEN 1 THEN 'separates' ELSE 'undecidable' END,
         p.nc_gibbs
  FROM pair p JOIN presentation pa ON pa.id = p.a
              JOIN presentation pb ON pb.id = p.b;
CREATE VIEW v_pair_summary AS
  SELECT pa.name AS name_a, pb.name AS name_b,
         (p.level_growth = 1) + (p.cloud = 1) + (p.extension = 1)
           + (p.orbital = 1) + (p.gibbs = 1) AS separating_sites,
         (p.level_growth = 0) + (p.cloud = 0) + (p.extension = 0)
           + (p.orbital = 0) + (p.gibbs = 0) AS agreeing_sites,
         (p.level_growth = 2) + (p.cloud = 2) + (p.extension = 2)
           + (p.orbital = 2) + (p.gibbs = 2) AS undecidable_sites,
         MAX(p.nc_level_growth, p.nc_cloud, p.nc_extension,
             p.nc_orbital, p.nc_gibbs) AS n_common
  FROM pair p JOIN presentation pa ON pa.id = p.a
              JOIN presentation pb ON pb.id = p.b;
CREATE VIEW v_group_five_site AS
  SELECT p.name, p.family, COUNT(*) AS five_site_pairs
  FROM presentation p
  JOIN v_pair_summary ps
    ON ps.name_a = p.name OR ps.name_b = p.name
  WHERE ps.separating_sites = 5
  GROUP BY p.id;
CREATE VIEW v_group_classes AS
  SELECT p.name, c.kind, c.class_id, c.class_size,
         rp.name AS representative
  FROM presentation_class c
  JOIN presentation p ON p.id = c.presentation_id
  LEFT JOIN presentation rp ON rp.id = c.representative_id;
CREATE VIEW v_class_members AS
  SELECT p1.name AS name, c1.kind, p2.name AS member
  FROM presentation_class c1
  JOIN presentation_class c2
    ON c2.kind = c1.kind AND c2.class_id = c1.class_id
  JOIN presentation p1 ON p1.id = c1.presentation_id
  JOIN presentation p2 ON p2.id = c2.presentation_id
  WHERE c1.presentation_id <> c2.presentation_id;
CREATE VIEW v_relations AS
  SELECT ps.name AS source, pt.name AS target, r.kind, r.scope, r.level,
         r.directed, r.evidence, r.map
  FROM relation r
  JOIN presentation ps ON ps.id = r.source_id
  JOIN presentation pt ON pt.id = r.target_id;
CREATE VIEW v_group_relations AS
  SELECT ps.name AS name, pt.name AS other, r.kind, r.scope, r.level,
         r.directed, r.evidence, r.map, 'out' AS direction
  FROM relation r
  JOIN presentation ps ON ps.id = r.source_id
  JOIN presentation pt ON pt.id = r.target_id
  UNION ALL
  SELECT pt.name, ps.name, r.kind, r.scope, r.level, r.directed,
         r.evidence, r.map, 'in'
  FROM relation r
  JOIN presentation ps ON ps.id = r.source_id
  JOIN presentation pt ON pt.id = r.target_id;
CREATE VIEW v_group_relation_counts AS
  SELECT name, kind, COUNT(*) AS relations
  FROM v_group_relations
  GROUP BY name, kind;
"""


def prime_power(order):
    if order <= 1:
        return None, None
    for p in (2, 3, 5, 7):
        e = 0
        q = order
        while q % p == 0:
            q //= p
            e += 1
        if q == 1:
            return p, e
    return None, None


def abelian_order(ab):
    if ab in ("", "-", None):
        return 1
    prod = 1
    for part in ab.split(","):
        part = part.strip()
        if part:
            prod *= int(part)
    return prod


def log_int(x):
    if x <= 0:
        return 0.0
    try:
        return math.log(x)
    except OverflowError:
        return (x.bit_length() - 1) * math.log(2)


def slope(ns, ys):
    if len(ns) < 2:
        return None
    mx = sum(ns) / len(ns)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(ns, ys))
    den = sum((x - mx) ** 2 for x in ns)
    return num / den if den else None


def canon_float(x):
    try:
        value = float(x)
    except (TypeError, ValueError):
        return "nan"
    if value != value or value in (float("inf"), float("-inf")):
        return "nan"
    return "%.9g" % value


def linfit(ns, ys):
    """Least-squares line y = a + b n with R2 and the slope standard error."""
    m = len(ns)
    if m < 2:
        return None
    mx = sum(ns) / m
    my = sum(ys) / m
    sxx = sum((x - mx) ** 2 for x in ns)
    if sxx == 0:
        return None
    b = sum((x - mx) * (y - my) for x, y in zip(ns, ys)) / sxx
    a = my - b * mx
    res = [y - (a + b * x) for x, y in zip(ns, ys)]
    ss_res = sum(r * r for r in res)
    ss_tot = sum((y - my) ** 2 for y in ys)
    if ss_tot == 0:
        r2 = 1.0 if ss_res == 0 else 0.0
    else:
        r2 = 1.0 - ss_res / ss_tot
    se = None
    if m > 2:
        se = math.sqrt(ss_res / (m - 2) / sxx) if ss_res > 0 else 0.0
    return dict(b=b, a=a, r2=r2, se=se, ss_res=ss_res, m=m)


def quadfit(ns, ys):
    """Least-squares parabola, centered, with the forecast step rate.

    The fit is y = c0 + c1 x + c2 x^2 with x = n - mean(ns).  The
    one-level forecast at the last point is c1 + c2 (2 x_last + 1).
    """
    m = len(ns)
    if m < 3:
        return None
    mx = sum(ns) / m
    my = sum(ys) / m
    xs = [x - mx for x in ns]
    S0 = float(m)
    S1 = sum(xs)
    S2 = sum(x * x for x in xs)
    S3 = sum(x ** 3 for x in xs)
    S4 = sum(x ** 4 for x in xs)
    T0 = sum(ys)
    T1 = sum(x * y for x, y in zip(xs, ys))
    T2 = sum(x * x * y for x, y in zip(xs, ys))
    # The mean-centered x has S1 = 0 up to rounding.  Solve the full
    # symmetric system by elimination on the 2x2 block for c0 and c2.
    #   S0 c0 + S2 c2 = T0
    #   S2 c0 + S4 c2 = T2
    det = S0 * S4 - S2 * S2
    if abs(det) < 1e-12:
        return None
    c0 = (T0 * S4 - T2 * S2) / det
    c2 = (S0 * T2 - S2 * T0) / det
    c1 = (T1 - S1 * c0 - S3 * c2) / S2 if S2 else 0.0
    x_last = ns[-1] - mx
    y_last = c0 + c1 * x_last + c2 * x_last * x_last
    y_next = c0 + c1 * (x_last + 1) + c2 * (x_last + 1) ** 2
    res = [y - (c0 + c1 * x + c2 * x * x)
           for x, y in zip(xs, ys)]
    ss_res = sum(r * r for r in res)
    ss_tot = sum((y - my) ** 2 for y in ys)
    if ss_tot == 0:
        r2 = 1.0 if ss_res == 0 else 0.0
    else:
        r2 = 1.0 - ss_res / ss_tot
    return dict(c0=c0, c1=c1, c2=c2, rate_next=y_next - y_last,
                r2=r2, ss_res=ss_res, m=m)


def meta_value(conn, key):
    row = conn.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    return row[0] if row else None


def reset(conn):
    for table in ("relation", "presentation_class", "site_necessity",
                  "site_refinement", "site_necessity_independent",
                  "pair", "site_summary", "site_level", "site_value",
                  "prediction", "growth", "level", "presentation", "meta"):
        conn.execute("DELETE FROM %s" % table)
    conn.execute("DELETE FROM sqlite_sequence WHERE name='presentation'")
    conn.commit()


def tree_degree(name):
    """The tree degree of the presentation, for same-tree comparisons."""
    if name.startswith("tw_"):
        try:
            return int(name.split("_")[1])
        except (IndexError, ValueError):
            return None
    if name.startswith("a2t_") or name.startswith("a3t_") \
            or name in ("hanoi3", "gs3", "fg"):
        return 3
    return 2


def ingest_presentations(conn, payload, family_map, source):
    inserted = 0
    for name, rows in payload.items():
        fam = family_map.get(name, "other")
        if name.startswith("grig_"):
            fam = "generalized_grigorchuk"
        if name.startswith("a3_"):
            fam = "automata3"
        if name.startswith("a2t_"):
            fam = "automata2t"
        if name.startswith("a3t_"):
            fam = "automata3t"
        if name.startswith("a4b_"):
            fam = "automata4b"
        if name.startswith("tw_"):
            fam = "wreath_tower"
        params = name
        if name.startswith("grig_"):
            params = name[len("grig_"):]
        conn.execute(
            "INSERT OR IGNORE INTO presentation(name, family, params, source,"
            " horizon, n_levels, degree) VALUES (?,?,?,?,?,?,?)",
            (name, fam, params, source,
             max((r["n"] for r in rows), default=None), len(rows),
             tree_degree(name)))
        pid = conn.execute("SELECT id FROM presentation WHERE name=?",
                           (name,)).fetchone()[0]
        for r in rows:
            order = int(r["order"])
            p, e = prime_power(order)
            conn.execute(
                "INSERT OR REPLACE INTO level(presentation_id, n, order_text,"
                " order_bits, prime, exponent, classes, abelian,"
                " abelian_order, derived2, center, spectrum, seconds, status)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (pid, r["n"], str(order), max(0, order.bit_length() - 1),
                 p, e, r["classes"], r["abelian"],
                 str(abelian_order(r["abelian"])), r["derived2"],
                 r["center"], r["spectrum"], r["seconds"], r["status"]))
        inserted += 1
    conn.commit()
    return inserted


def compute_growth(conn):
    conn.execute("DELETE FROM growth")
    pids = [r[0] for r in conn.execute("SELECT id FROM presentation")]
    for pid in pids:
        rows = conn.execute(
            "SELECT n, order_text, classes, abelian, derived2, center, status"
            " FROM level WHERE presentation_id=? AND status='OK' ORDER BY n",
            (pid,)).fetchall()
        if len(rows) < 2:
            conn.execute(
                "INSERT INTO growth(presentation_id, heuristic_label,"
                " excluded, excluded_reason, may_be_subexponential)"
                " VALUES (?,?,?,?,?)",
                (pid, "insufficient", 1, "insufficient", 0))
            continue
        ns = [r[0] for r in rows]
        orders = [int(r[1]) for r in rows]
        ks = [r[2] for r in rows]
        abors = [abelian_order(r[3]) for r in rows]
        ders = [orders[i] // abors[i] for i in range(len(rows))]
        lk = [log_int(k) for k in ks]
        lo = [log_int(o) for o in orders]
        la = [log_int(a) for a in abors]
        ld = [log_int(d) for d in ders]
        nlev = len(ns)
        w = min(4, nlev)
        first = nlev - w
        order_rate = slope(ns[first:], lo[first:])
        abelian_rate = slope(ns[first:], la[first:])
        class_rate = slope(ns[first:], lk[first:])
        prev = None
        if first >= 2:
            prev = slope(ns[:first + 1], lk[:first + 1])
        alpha = None
        alpha_trend = None
        if ders[-1] > 1 and ks[-1] > 1:
            alpha = lk[-1] / ld[-1]
            if ders[first] > 1 and ks[first] > 1:
                alpha_trend = alpha - lk[first] / ld[first]
        orbit_ratio = None
        if orders[-1] > 0 and abors[-1] > 0:
            lr = (lk[-1] + 2 * la[-1] - lo[-1])
            orbit_ratio = math.exp(min(lr, 700)) if lr < 700 else float("inf")
        metabelian = all(r[4] == 1 for r in rows)
        finite = (orders[-1] == orders[-2] and ks[-1] == ks[-2])
        excluded = 0
        reason = None
        label = "candidate"
        confidence = 0.3
        if finite:
            excluded, reason, label = 1, "finite", "finite"
        elif metabelian and order_rate is not None and order_rate > 0.02 \
                and (abelian_rate is None or order_rate - abelian_rate > 0.02):
            excluded, reason, label = 1, "orbit_bound", "exponential"
            confidence = 0.9
        elif class_rate is not None and class_rate > 0.02 and \
                (prev is None or class_rate >= 0.8 * prev):
            excluded, reason, label = 1, "heuristic_rate", "exponential"
            confidence = 0.5
        may = 0 if excluded else 1
        if may:
            confidence = 0.2
            label = "slow_or_decaying"
        alpha_g = None
        if lo[-1] > 0 and lk[-1] > 0:
            alpha_g = lk[-1] / lo[-1]
        ab_factors = [p for p in (rows[-1][3] or "").split(",")
                      if p.strip()]
        abelian_rank = len(ab_factors)
        conn.execute(
            "INSERT INTO growth(presentation_id, n_anchor, n_window,"
            " order_rate, class_rate, class_rate_prev, abelian_rate, alpha,"
            " alpha_trend, abelian_order, derived_order, orbit_ratio,"
            " metabelian, finite, excluded, excluded_reason,"
            " may_be_subexponential, heuristic_label, confidence,"
            " alpha_g, abelian_rank)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (pid, ns[-1], w, order_rate, class_rate, prev, abelian_rate,
             alpha, alpha_trend, str(abors[-1]), str(ders[-1]), orbit_ratio,
             1 if metabelian else 0, 1 if finite else 0, excluded, reason,
             may, label, confidence, alpha_g, abelian_rank))
    conn.commit()


def compute_predictions(conn):
    """Fit the class-growth rate and forecast it one level ahead.

    Two models compete on the last window: a line in the level, which
    predicts the exponential rate per level directly, and a line in
    log|G'|, which treats the class number as a power of the derived
    subgroup and converts the derived growth rate into a class growth
    rate.  The model with the higher R2 on the window supplies the
    headline rate.  The quadratic next-step forecast is kept as a trend
    diagnostic.  For metabelian groups the orbit bound supplies a rate
    floor, and the eventual rate is the larger of the forecast and the
    floor.
    """
    conn.execute("DELETE FROM prediction")
    pids = [r[0] for r in conn.execute("SELECT id FROM presentation")]
    for pid in pids:
        row = conn.execute("SELECT metabelian, class_rate FROM growth"
                           " WHERE presentation_id=?", (pid,)).fetchone()
        metabelian = bool(row[0]) if row and row[0] is not None else False
        rate_obs = row[1] if row else None
        rows = conn.execute(
            "SELECT n, classes, order_text, abelian FROM level"
            " WHERE presentation_id=? AND status='OK' ORDER BY n",
            (pid,)).fetchall()
        rows = [r for r in rows if r[1] is not None]
        if len(rows) < 2:
            conn.execute(
                "INSERT INTO prediction(presentation_id, model, confidence)"
                " VALUES (?,?,?)", (pid, "insufficient", 0.0))
            continue
        ns = [r[0] for r in rows]
        ks = [r[1] for r in rows]
        orders = [int(r[2]) for r in rows]
        abors = [abelian_order(r[3]) for r in rows]
        ders = [orders[i] // abors[i] for i in range(len(rows))]
        if any(k is None or k <= 0 for k in ks):
            conn.execute(
                "INSERT INTO prediction(presentation_id, model, confidence)"
                " VALUES (?,?,?)", (pid, "insufficient", 0.0))
            continue
        ys = [log_int(k) for k in ks]
        w = min(5, len(ns))
        wn = ns[-w:]
        wy = ys[-w:]
        lin = linfit(wn, wy)
        if lin is None:
            conn.execute(
                "INSERT INTO prediction(presentation_id, model, confidence)"
                " VALUES (?,?,?)", (pid, "degenerate", 0.0))
            continue
        quad = quadfit(wn, wy) if w >= 4 else None
        order_rate = slope(wn, [log_int(o) for o in orders[-w:]])
        abelian_rate = slope(wn, [log_int(a) for a in abors[-w:]])
        zs = [log_int(d) for d in ders[-w:]]
        derfit = linfit(wn, zs)
        derived_rate = derfit["b"] if derfit else None
        se_der = derfit["se"] if derfit else None
        powfit = linfit(zs, wy)
        alpha_hat = powfit["b"] if powfit else None
        r2_power = powfit["r2"] if powfit else None
        rate_power = None
        se_power = None
        if powfit is not None and derived_rate is not None \
                and alpha_hat is not None and alpha_hat > 0.0:
            rate_power = alpha_hat * derived_rate
            parts = []
            if powfit["se"] is not None:
                parts.append((powfit["se"] * derived_rate) ** 2)
            if se_der is not None:
                parts.append((alpha_hat * se_der) ** 2)
            if parts:
                se_power = math.sqrt(sum(parts))
        cands = [dict(model="level_linear", rate=lin["b"],
                      r2=lin["r2"], se=lin["se"])]
        if rate_power is not None:
            cands.append(dict(model="order_power", rate=rate_power,
                              r2=r2_power, se=se_power))
        chosen = max(cands, key=lambda c: (
            c["r2"] if c["r2"] is not None else -1.0))
        rate_pred = chosen["rate"]
        if rate_pred is None or rate_pred != rate_pred:
            rate_pred = lin["b"]
        rate_pred = max(0.0, rate_pred)
        if order_rate is not None and rate_pred > order_rate:
            rate_pred = max(0.0, order_rate)
        se_pred = chosen["se"]
        rate_lo = rate_pred
        rate_hi = rate_pred
        if se_pred is not None:
            rate_lo = max(0.0, rate_pred - 2.0 * se_pred)
            rate_hi = rate_pred + 2.0 * se_pred
        if order_rate is not None:
            rate_lo = min(rate_lo, max(0.0, order_rate))
            rate_hi = min(rate_hi, max(0.0, order_rate))
        trend = "unknown"
        if quad is not None:
            change = 2.0 * quad["c2"]
            if change < -0.02:
                trend = "decaying"
            elif change > 0.02:
                trend = "accelerating"
            else:
                trend = "stable"
        elif len(rows) >= 3:
            trend = "too_short"
        lambda_pred = math.exp(rate_pred) if rate_pred < 700 else float("inf")
        doubling = (math.log(2.0) / rate_pred) if rate_pred > 1e-9 else None
        k_last = ks[-1]
        k_pred = k_last * math.exp(rate_pred) if rate_pred < 700 else None
        rate_quad = quad["rate_next"] if quad else None
        slack_rate = None
        if derived_rate is not None and abelian_rate is not None:
            slack_rate = lin["b"] - derived_rate + abelian_rate
        rate_floor = None
        if metabelian and derived_rate is not None \
                and abelian_rate is not None:
            rate_floor = max(0.0, derived_rate - abelian_rate)
        rate_eventual = rate_pred
        floor_binds = 0
        if rate_floor is not None and rate_floor > rate_eventual + 1e-9:
            rate_eventual = rate_floor
            floor_binds = 1
        confidence = max(0.0, min(1.0, chosen["r2"]
                                   if chosen["r2"] is not None else 0.0))
        if rate_power is not None:
            gap = abs(rate_power - lin["b"])
            scale = max(0.3, abs(rate_pred) + 0.3)
            confidence *= 1.0 / (1.0 + gap / scale)
        confidence *= min(1.0, w / 5.0)
        confidence = max(0.0, min(1.0, confidence))
        conn.execute(
            "INSERT INTO prediction(presentation_id, n_last, n_window,"
            " rate_obs, rate_lin, rate_quad, rate_pred, rate_lo, rate_hi,"
            " lambda_pred, doubling_levels, k_last, k_pred, trend, model,"
            " r2_lin, r2_quad, alpha_hat, rate_power, r2_power,"
            " rate_derived, slack_rate, rate_floor_meta, rate_eventual,"
            " floor_binds, confidence)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (pid, ns[-1], w, rate_obs, lin["b"], rate_quad, rate_pred,
             rate_lo, rate_hi, lambda_pred, doubling, k_last, k_pred,
             trend, chosen["model"], lin["r2"],
             quad["r2"] if quad else None, alpha_hat, rate_power,
             r2_power, derived_rate, slack_rate, rate_floor,
             rate_eventual, floor_binds, confidence))
    conn.commit()


def load_site_tsv(path):
    """Read a site-pass TSV into {name: {level: row}}."""
    data = {}
    for line in open(path):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 17 or parts[0] == "name":
            continue
        try:
            n = int(parts[1])
            births = [float(x) for x in parts[12].split(",") if x]
            row = dict(n=n, degree=int(parts[2]), orank=int(parts[3]),
                       ob1=int(parts[4]), overts=int(parts[5]),
                       oedges=int(parts[6]), ocolored=int(parts[7]),
                       ocomponents=int(parts[8]), gverts=int(parts[9]),
                       gedges=int(parts[10]), gnbars=int(parts[11]),
                       births=births, gtotal=float(parts[13]),
                       gentropy=float(parts[14]), ms=float(parts[15]),
                       status=parts[16])
        except ValueError:
            continue
        data.setdefault(parts[0], {})[n] = row
    return data


def extra_sites():
    """Merge the site-pass TSVs into {name: {level: row}}."""
    data = {}
    for fname in ("sites_v0.tsv", "sites_family.tsv", "sites_automata3.tsv",
                  "sites_automata2t.tsv", "sites_automata4b.tsv",
                  "sites_automata3t.tsv", "sites_towers.tsv"):
        path = os.path.join(HERE, fname)
        if os.path.exists(path):
            for name, rows in load_site_tsv(path).items():
                data.setdefault(name, {}).update(rows)
    return data


def spectrum_sizes(spec):
    sizes = set()
    if not spec or spec == "-":
        return sizes
    for part in spec.replace(" ", "").replace("\n", "").split(";"):
        if ":" in part:
            try:
                sizes.add(int(part.split(":")[0]))
            except ValueError:
                pass
    return sizes


def site_fires(site, per_site, levels, extra_rows):
    """Whether the site carries non-degenerate content for the presentation."""
    if site == "level_growth":
        if len(levels) < 2:
            return 0
        a, b = levels[-2], levels[-1]
        return 1 if (a[2] != b[2] or int(a[1]) != int(b[1])) else 0
    if site == "cloud":
        if not levels:
            return 0
        return 1 if len(spectrum_sizes(levels[-1][6])) > 1 else 0
    if site == "extension":
        return 1 if any(r[4] is not None and r[4] > 1 for r in levels) else 0
    if site == "orbital":
        return 1 if any(r["orank"] > 1 for r in extra_rows.values()) else 0
    if site == "gibbs":
        return 1 if any(r["gnbars"] >= 2 and r["gentropy"] > 0.0
                        for r in extra_rows.values()) else 0
    return None


def populate_sites(conn):
    """Fill site_value, site_level and site_summary from levels and TSVs."""
    conn.execute("DELETE FROM site_level")
    conn.execute("DELETE FROM site_value")
    conn.execute("DELETE FROM site_summary")
    value_ids = {}
    extra = extra_sites()
    names = {r[0]: r[1] for r in conn.execute(
        "SELECT id, name FROM presentation")}
    for pid, name in names.items():
        rows = conn.execute(
            "SELECT n, order_text, classes, abelian, derived2, center,"
            " spectrum FROM level WHERE presentation_id=? AND status='OK'"
            " ORDER BY n", (pid,)).fetchall()
        levels = [(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) for r in rows]
        per = {site: {} for site in SITES}
        for (n, order_text, k, ab, d2, cen, spec) in levels:
            per["level_growth"][n] = "o%sk%s" % (order_text, k)
            per["cloud"][n] = (spec or "").replace(" ", "").replace("\n", "")
            per["extension"][n] = "a%sd%sz%s" % (ab, d2, cen)
        extras = extra.get(name, {})
        for n, r in sorted(extras.items()):
            if r["status"] != "OK":
                continue
            per["orbital"][n] = "r%d" % r["orank"]
            births = ",".join(canon_float(x) for x in sorted(r["births"]))
            per["gibbs"][n] = "m%d;t%s;e%s;b%s" % (
                r["gnbars"], canon_float(r["gtotal"]),
                canon_float(r["gentropy"]), births)
        for site in SITES:
            payload = per[site]
            sig = ";".join("%d:%s" % (n, payload[n]) for n in sorted(payload))
            digest = hashlib.sha1(sig.encode()).hexdigest()
            fires = site_fires(site, payload, levels, extras)
            conn.execute(
                "INSERT INTO site_summary(presentation_id, site, kind,"
                " populated, fires, n_levels, signature, digest)"
                " VALUES (?,?,?,?,?,?,?,?)",
                (pid, site, SITE_KIND[site], 1 if payload else 0, fires,
                 len(payload), sig, digest))
            for n in sorted(payload):
                detail = payload[n]
                if site in ("orbital", "gibbs") and n in extras:
                    detail = json.dumps(extras[n], sort_keys=True)
                key = (site, payload[n], detail)
                if key not in value_ids:
                    conn.execute(
                        "INSERT OR IGNORE INTO site_value(site, sig,"
                        " payload, digest) VALUES (?,?,?,?)",
                        (site, payload[n], detail,
                         hashlib.sha1(payload[n].encode()).hexdigest()))
                    value_ids[key] = conn.execute(
                        "SELECT id FROM site_value WHERE site=? AND sig=?"
                        " AND payload IS ?",
                        (site, payload[n], detail)).fetchone()[0]
                conn.execute(
                    "INSERT INTO site_level(presentation_id, n, site,"
                    " value_id) VALUES (?,?,?,?)",
                    (pid, n, site, value_ids[key]))
    conn.commit()


def compute_site_necessity(conn):
    """Pairwise site separation and unique-separator witnesses."""
    conn.execute("DELETE FROM pair")
    conn.execute("DELETE FROM site_necessity")
    pids = [r[0] for r in conn.execute(
        "SELECT id FROM presentation ORDER BY id")]
    degree = {pid: deg for pid, deg in conn.execute(
        "SELECT id, degree FROM presentation")}
    level_sig = {pid: {site: {} for site in SITES} for pid in pids}
    pop = {pid: {site: 0 for site in SITES} for pid in pids}
    for pid, site, n, sig in conn.execute(
            "SELECT sl.presentation_id, sl.site, sl.n, sv.sig"
            " FROM site_level sl JOIN site_value sv"
            " ON sv.id = sl.value_id"):
        level_sig[pid][site][n] = sig
    for pid, site, populated in conn.execute(
            "SELECT presentation_id, site, populated FROM site_summary"):
        pop[pid][site] = populated
    levsets = {pid: {site: frozenset(level_sig[pid][site])
                     for site in SITES} for pid in pids}
    witness = {pid: {site: dict(full=0, prov=0, ex_full=None, ex_prov=None)
                     for site in SITES} for pid in pids}
    pair_rows = []
    CODE = {"agrees": 0, "separates": 1, "undecidable": 2}
    for i, a in enumerate(pids):
        for b in pids[i + 1:]:
            if degree.get(a) != degree.get(b):
                pair_rows.append((a, b, 2, 2, 2, 2, 2,
                                  0, 0, 0, 0, 0))
                continue
            n_sep = 0
            sep_site = None
            all_dec = True
            blocked_prov = False
            st = {}
            nc = {}
            for site in SITES:
                da = level_sig[a][site]
                db = level_sig[b][site]
                common = levsets[a][site] & levsets[b][site]
                if not common:
                    st[site] = "undecidable"
                    nc[site] = 0
                    all_dec = False
                    if pop[a][site] or pop[b][site]:
                        blocked_prov = True
                    continue
                if any(da[n] != db[n] for n in common):
                    n_sep += 1
                    sep_site = site
                    st[site] = "separates"
                else:
                    st[site] = "agrees"
                nc[site] = len(common)
            pair_rows.append((
                a, b,
                CODE[st["level_growth"]], CODE[st["cloud"]],
                CODE[st["extension"]], CODE[st["orbital"]],
                CODE[st["gibbs"]],
                nc["level_growth"], nc["cloud"], nc["extension"],
                nc["orbital"], nc["gibbs"]))
            if n_sep == 1:
                if all_dec:
                    for pid in (a, b):
                        w = witness[pid][sep_site]
                        w["full"] += 1
                        w["prov"] += 1
                        if w["ex_full"] is None:
                            w["ex_full"] = (a, b)
                        if w["ex_prov"] is None:
                            w["ex_prov"] = (a, b)
                elif not blocked_prov:
                    for pid in (a, b):
                        w = witness[pid][sep_site]
                        w["prov"] += 1
                        if w["ex_prov"] is None:
                            w["ex_prov"] = (a, b)
    conn.executemany(
        "INSERT INTO pair(a, b, level_growth, cloud, extension, orbital,"
        " gibbs, nc_level_growth, nc_cloud, nc_extension, nc_orbital,"
        " nc_gibbs) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", pair_rows)
    for pid in pids:
        for site in SITES:
            w = witness[pid][site]
            ex = w["ex_full"] if w["ex_full"] is not None else w["ex_prov"]
            conn.execute(
                "INSERT INTO site_necessity(presentation_id, site,"
                " witnesses_full, witnesses_provisional, example_a,"
                " example_b) VALUES (?,?,?,?,?,?)",
                (pid, site, w["full"], w["prov"],
                 ex[0] if ex else None, ex[1] if ex else None))
    conn.commit()


def compute_site_refinement(conn):
    """The refinement hierarchy and the independent-triple witnesses."""
    conn.execute("DELETE FROM site_refinement")
    conn.execute("DELETE FROM site_necessity_independent")
    rows = list(conn.execute(
        "SELECT a, b, level_growth, cloud, extension, orbital, gibbs"
        " FROM pair"))

    def count(pred):
        return sum(1 for r in rows if pred(r))

    stats = [
        ("pairs", len(rows)),
        ("growth_separates", count(lambda r: r[2] == 1)),
        ("growth_separates_cloud_agrees",
         count(lambda r: r[2] == 1 and r[3] == 0)),
        ("cloud_separates_growth_agrees",
         count(lambda r: r[3] == 1 and r[2] == 0)),
        ("orbital_separates", count(lambda r: r[5] == 1)),
        ("orbital_separates_extension_gibbs_agree",
         count(lambda r: r[5] == 1 and r[4] == 0 and r[6] == 0)),
        ("cloud_unique_independent_pairs",
         count(lambda r: r[3] == 1 and r[4] == 0 and r[6] == 0)),
        ("extension_unique_independent_pairs",
         count(lambda r: r[4] == 1 and r[3] == 0 and r[6] == 0)),
        ("gibbs_unique_independent_pairs",
         count(lambda r: r[6] == 1 and r[3] == 0 and r[4] == 0)),
    ]
    conn.executemany("INSERT INTO site_refinement VALUES (?,?)", stats)

    counts = {}
    examples = {}
    for a, b, lg, cl, ex, orb, gi in rows:
        checks = (
            ("cloud", cl == 1 and ex == 0 and gi == 0),
            ("extension", ex == 1 and cl == 0 and gi == 0),
            ("gibbs", gi == 1 and cl == 0 and ex == 0),
        )
        for site, ok in checks:
            if not ok:
                continue
            for pid in (a, b):
                key = (pid, site)
                counts[key] = counts.get(key, 0) + 1
                examples.setdefault(key, (a, b))
    conn.executemany(
        "INSERT INTO site_necessity_independent(presentation_id, site,"
        " witnesses, example_a, example_b) VALUES (?,?,?,?,?)",
        [(pid, site, w, examples[(pid, site)][0],
          examples[(pid, site)][1])
         for (pid, site), w in counts.items()])

    sites_by_pid = {}
    for pid, site in counts:
        sites_by_pid.setdefault(pid, set()).add(site)
    stats2 = [
        ("presentations_cloud_witness",
         sum(1 for s in sites_by_pid.values() if "cloud" in s)),
        ("presentations_extension_witness",
         sum(1 for s in sites_by_pid.values() if "extension" in s)),
        ("presentations_gibbs_witness",
         sum(1 for s in sites_by_pid.values() if "gibbs" in s)),
        ("presentations_two_independent_witnesses",
         sum(1 for s in sites_by_pid.values() if len(s) >= 2)),
        ("presentations_all_independent_witnesses",
         sum(1 for s in sites_by_pid.values() if len(s) == 3)),
    ]
    conn.executemany("INSERT INTO site_refinement VALUES (?,?)", stats2)
    conn.commit()


ALIAS_PAIRS = (
    ("grig012", "grig_123"),
    ("grig01", "grig_12"),
    ("grig001", "grig_112"),
    ("grig002", "grig_113"),
    ("grig0", "grig_1"),
)


def plausible_ids(conn):
    """The entries the prefilter keeps.  Relations are gated on this set."""
    return [r[0] for r in conn.execute(
        "SELECT presentation_id FROM growth"
        " WHERE may_be_subexponential = 1 ORDER BY presentation_id")]


def primitive_period(word):
    n = len(word)
    for k in range(1, n + 1):
        if n % k == 0 and word == word[:k] * (n // k):
            return word[:k]
    return word


def canonical_word(word):
    """Primitive period followed by the least letter relabelling."""
    period = primitive_period(word)
    best = None
    best_perm = None
    for perm in itertools.permutations("123"):
        cand = "".join(perm["123".index(c)] for c in period)
        if best is None or cand < best:
            best = cand
            best_perm = perm
    return period, best, best_perm


def letter_map_text(period, perm):
    letters = ",".join("%s->%s" % (c, perm[i])
                       for i, c in enumerate("123"))
    return "period %s; letters %s" % (period, letters)


def uf_find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def uf_union(parent, a, b):
    ra, rb = uf_find(parent, a), uf_find(parent, b)
    if ra != rb:
        parent[ra] = rb


def compute_relations(conn, plausible_only=True):
    """Concrete maps between presentations, restricted to the plausible set.

    Kinds stored now: alias (same GAP construction) and letter_symmetry
    (period reduction plus a letter permutation).  The schema also
    carries level_isomorphic, embedding, quotient and direct_product for
    the next phases.
    """
    conn.execute("DELETE FROM relation")
    allowed = set(plausible_ids(conn)) if plausible_only else set(
        r[0] for r in conn.execute("SELECT id FROM presentation"))
    if not allowed:
        conn.commit()
        return 0
    name_to_pid = {name: pid for pid, name in conn.execute(
        "SELECT id, name FROM presentation")}
    pid_to_name = {pid: name for name, pid in name_to_pid.items()}
    rows = []
    for a, b in ALIAS_PAIRS:
        pa, pb = name_to_pid.get(a), name_to_pid.get(b)
        if pa is None or pb is None:
            continue
        if pa not in allowed or pb not in allowed:
            continue
        rows.append((pa, pb, "alias", "construction", 0, 0,
                     "same GAP construction", "identity", None))
    for pid in sorted(allowed):
        name = pid_to_name[pid]
        if not name.startswith("grig_"):
            continue
        word = name[len("grig_"):]
        period, canon, perm = canonical_word(word)
        tid = name_to_pid.get("grig_" + canon)
        if tid is None or tid not in allowed or tid == pid:
            continue
        detail = json.dumps(dict(word=word, period=period,
                                 canonical=canon))
        rows.append((pid, tid, "letter_symmetry", "construction", 0, 0,
                     "period reduction and letter permutation",
                     letter_map_text(period, perm), detail))
    conn.executemany(
        "INSERT OR REPLACE INTO relation(source_id, target_id, kind,"
        " scope, level, directed, evidence, map, detail)"
        " VALUES (?,?,?,?,?,?,?,?,?)", rows)
    conn.commit()
    return len(rows)


def compute_classes(conn, plausible_only=True):
    """Class assignments for the plausible set.

    site classes are the zero-separation components (the five site
    signatures agree on the common levels), symmetry classes are the
    components of the alias and letter-symmetry relations.
    """
    conn.execute("DELETE FROM presentation_class")
    allowed = set(plausible_ids(conn)) if plausible_only else set(
        r[0] for r in conn.execute("SELECT id FROM presentation"))
    if not allowed:
        conn.commit()
        return 0
    pid_to_name = {pid: name for pid, name in conn.execute(
        "SELECT id, name FROM presentation")}

    def assign(kind, parent):
        comps = {}
        for pid in allowed:
            comps.setdefault(uf_find(parent, pid), []).append(pid)
        ordered = sorted(
            comps.values(),
            key=lambda comp: min((len(pid_to_name[p]), pid_to_name[p])
                                 for p in comp))
        for idx, comp in enumerate(ordered, 1):
            rep = min(comp, key=lambda p: (len(pid_to_name[p]),
                                           pid_to_name[p]))
            for pid in comp:
                conn.execute(
                    "INSERT INTO presentation_class(presentation_id, kind,"
                    " class_id, class_size, representative_id)"
                    " VALUES (?,?,?,?,?)",
                    (pid, kind, idx, len(comp), rep))

    parent = {pid: pid for pid in allowed}
    for a, b in conn.execute(
            "SELECT a, b FROM pair WHERE level_growth=0 AND cloud=0"
            " AND extension=0 AND orbital=0 AND gibbs=0"):
        if a in allowed and b in allowed:
            uf_union(parent, a, b)
    assign("site", parent)
    parent = {pid: pid for pid in allowed}
    for a, b in conn.execute(
            "SELECT source_id, target_id FROM relation"
            " WHERE kind IN ('alias','letter_symmetry')"):
        if a in allowed and b in allowed:
            uf_union(parent, a, b)
    assign("symmetry", parent)
    conn.commit()
    return conn.execute("SELECT COUNT(*) FROM presentation_class"
                        ).fetchone()[0]


def report_relations(conn):
    n_cand = conn.execute("SELECT COUNT(*) FROM v_candidates").fetchone()[0]
    n_rel = conn.execute("SELECT COUNT(*) FROM relation").fetchone()[0]
    n_cls = conn.execute("SELECT COUNT(*) FROM presentation_class"
                         ).fetchone()[0]
    print("candidate entries: %d; construction relations: %d;"
          " class rows: %d" % (n_cand, n_rel, n_cls))
    if n_rel:
        print("relations by kind:")
        for kind, n in conn.execute(
                "SELECT kind, COUNT(*) FROM relation GROUP BY kind"
                " ORDER BY kind"):
            print("  %-16s %d" % (kind, n))
        print("classes by kind:")
        for kind, n in conn.execute(
                "SELECT kind, COUNT(DISTINCT class_id)"
                " FROM presentation_class GROUP BY kind ORDER BY kind"):
            print("  %-16s %d" % (kind, n))
        print("example per-group relations:")
    for r in conn.execute(
            "SELECT name, other, kind, direction FROM v_group_relations"
            " ORDER BY name LIMIT 10"):
        print("  %-12s %-12s %-16s %s" % r)


FAMILY_MAP = {
    "grig012": "generalized_grigorchuk", "grig0": "generalized_grigorchuk",
    "grig01": "generalized_grigorchuk", "grig001": "generalized_grigorchuk",
    "grig002": "generalized_grigorchuk", "basilica": "basilica",
    "hanoi3": "hanoi", "gs3": "gupta_sidki",
    "fg": "fabrykowski_gupta", "champ_m3": "champion",
    "champ_m4": "champion",
}


def report_growth(conn):
    rows = conn.execute(
        "SELECT name, family, n_anchor, metabelian, class_rate, alpha,"
        " orbit_ratio, excluded_reason, may_be_subexponential"
        " FROM v_growth ORDER BY may_be_subexponential DESC, class_rate ASC"
    ).fetchall()
    print("growth rows: %d" % len(rows))
    for r in rows[:25]:
        print("  %-12s %-22s n=%-2s meta=%s rate=%s alpha=%s ratio=%s -> %s"
              % (r[0], r[1], r[2], r[3],
                 None if r[4] is None else round(r[4], 3),
                 None if r[5] is None else round(r[5], 3),
                 None if r[6] is None else round(r[6], 2),
                 r[7] or "candidate"))
    cand = conn.execute("SELECT COUNT(*) FROM v_candidates").fetchone()[0]
    print("candidates (may_be_subexponential=1): %d" % cand)


def report_predictions(conn):
    rows = conn.execute(
        "SELECT name, n_last, n_window, model, rate_lin, rate_power,"
        " rate_quad, rate_pred, rate_lo, rate_hi, lambda_pred,"
        " doubling_levels, trend, rate_floor_meta, rate_eventual,"
        " floor_binds, confidence"
        " FROM v_predictions WHERE rate_pred IS NOT NULL"
        " ORDER BY rate_pred DESC").fetchall()
    print("prediction rows: %d" % len(rows))
    for r in rows[:20]:
        print("  %-12s n=%s w=%s %-12s lin=%s pow=%s quad=%s -> %s"
              " [%s,%s] lambda=%s doub=%s %s floor=%s eventual=%s%s"
              " conf=%s"
              % (r[0], r[1], r[2], r[3],
                 None if r[4] is None else round(r[4], 3),
                 None if r[5] is None else round(r[5], 3),
                 None if r[6] is None else round(r[6], 3),
                 None if r[7] is None else round(r[7], 3),
                 None if r[8] is None else round(r[8], 3),
                 None if r[9] is None else round(r[9], 3),
                 None if r[10] is None else round(r[10], 3),
                 None if r[11] is None else round(r[11], 2),
                 r[12],
                 None if r[13] is None else round(r[13], 3),
                 None if r[14] is None else round(r[14], 3),
                 "*" if r[15] else "",
                 None if r[16] is None else round(r[16], 2)))
    print("predictions with a binding metabelian floor: %d"
          % conn.execute("SELECT COUNT(*) FROM prediction WHERE"
                         " floor_binds=1").fetchone()[0])


def report_sites(conn):
    print("site coverage:")
    for site, populated, total in conn.execute(
            "SELECT site, SUM(populated), COUNT(*) FROM site_summary"
            " GROUP BY site ORDER BY site"):
        print("  %-13s populated %d/%d" % (site, populated, total))
    print("site witnesses (full / provisional / presentations with a full"
          " witness):")
    for site, full, prov, npres in conn.execute(
            "SELECT site, SUM(witnesses_full), SUM(witnesses_provisional),"
            " SUM(CASE WHEN witnesses_full>0 THEN 1 ELSE 0 END)"
            " FROM site_necessity GROUP BY site ORDER BY site"):
        print("  %-13s %d / %d / %d" % (site, full or 0, prov or 0,
                                        npres or 0))
    for view, label in (("v_all_sites_necessary",
                         "all five sites necessary (full)"),
                        ("v_all_group_sites_necessary",
                         "all four group sites necessary (full)"),
                        ("v_all_sites_provisionally_necessary",
                         "all five sites provisionally necessary"),
                        ("v_all_sites_populated", "all five sites populated"),
                        ("v_all_sites_firing", "all five sites firing")):
        n = conn.execute("SELECT COUNT(*) FROM %s" % view).fetchone()[0]
        print("%s: %d" % (label, n))
        if n:
            names = conn.execute("SELECT name FROM %s LIMIT 12" % view
                                 ).fetchall()
            print("  %s" % ", ".join(r[0] for r in names))
    n_pairs = conn.execute("SELECT COUNT(*) FROM pair").fetchone()[0]
    print("site levels stored: %d, pairs: %d, site comparisons: %d"
          % (conn.execute("SELECT COUNT(*) FROM site_level").fetchone()[0],
             n_pairs, 5 * n_pairs))
    n5 = conn.execute("SELECT COUNT(*) FROM v_group_five_site"
                      " WHERE five_site_pairs > 0").fetchone()[0]
    print("groups with a pair where all five sites separate: %d" % n5)


def report_refinement(conn):
    print("site refinement:")
    for metric, value in conn.execute(
            "SELECT metric, value FROM site_refinement ORDER BY metric"):
        print("  %-46s %d" % (metric, value))
    print("independent-site witnesses by presentation:")
    for site, n, pairs in conn.execute(
            "SELECT site, COUNT(*), SUM(witnesses)"
            " FROM site_necessity_independent WHERE witnesses > 0"
            " GROUP BY site ORDER BY site"):
        print("  %-13s %d presentations, %d pairs" % (site, n, pairs))
    n3 = conn.execute("SELECT COUNT(*) FROM"
                      " v_all_independent_sites_necessary").fetchone()[0]
    print("presentations with all three independent witnesses: %d" % n3)


def main():
    conn = sqlite3.connect(DB)
    # Migrate the old site_level shape: sig and payload move to site_value.
    cols = {r[1] for r in conn.execute("PRAGMA table_info(site_level)")}
    if "sig" in cols and "value_id" not in cols:
        conn.execute("DROP VIEW IF EXISTS v_site_levels")
        conn.execute("DROP TABLE site_level")
    conn.executescript(SCHEMA)
    # Add the derived growth columns on databases created before them.
    cols = {r[1] for r in conn.execute("PRAGMA table_info(growth)")}
    if "alpha_g" not in cols:
        conn.execute("ALTER TABLE growth ADD COLUMN alpha_g REAL")
    if "abelian_rank" not in cols:
        conn.execute("ALTER TABLE growth ADD COLUMN abelian_rank INTEGER")
    cols = {r[1] for r in conn.execute("PRAGMA table_info(presentation)")}
    if "degree" not in cols:
        conn.execute("ALTER TABLE presentation ADD COLUMN degree INTEGER")
    conn.execute("DROP TABLE IF EXISTS site")
    reset(conn)
    conn.execute("INSERT OR REPLACE INTO meta VALUES ('schema','2')")
    conn.execute("INSERT OR REPLACE INTO meta VALUES ('generated',?)",
                 (datetime.now(timezone.utc).isoformat(),))
    sources = []
    for path in sys.argv[1:]:
        if not os.path.exists(path):
            print("missing %s" % path)
            continue
        with open(path) as fh:
            payload = json.load(fh)
        if "presentations" not in payload:
            print("skipping %s: no presentations" % path)
            continue
        source = payload.get("source")
        if not source:
            source = "atlas_v0" if "unique_fingerprints" not in payload \
                else "family_sweep"
        n = ingest_presentations(conn, payload["presentations"],
                                 FAMILY_MAP, source)
        sources.append(os.path.basename(path))
        print("ingested %d presentations from %s" % (n, path))
    conn.execute("INSERT OR REPLACE INTO meta VALUES ('sources',?)",
                 (",".join(sources),))
    conn.commit()
    compute_growth(conn)
    compute_predictions(conn)
    populate_sites(conn)
    compute_site_necessity(conn)
    compute_site_refinement(conn)
    compute_relations(conn, plausible_only=False)
    compute_classes(conn, plausible_only=False)
    report_growth(conn)
    report_predictions(conn)
    report_sites(conn)
    report_refinement(conn)
    report_relations(conn)
    conn.execute("DROP TABLE IF EXISTS pair_site")
    conn.execute("VACUUM")
    conn.close()


if __name__ == "__main__":
    main()
