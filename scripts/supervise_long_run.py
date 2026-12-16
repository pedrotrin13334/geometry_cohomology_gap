#!/usr/bin/env python3
"""Autonomous supervisor for the 4-hour long candidate run.

Every --interval seconds it:
  * checks parent/worker liveness and progress freshness;
  * restarts the run with --resume if all processes died before completion;
  * validates partial output sanity (JSON parse, table validity, ball metrics,
    alert rule consistency, monotonic counters, novelty of alerts);
  * tracks resource use (CPU%, memory, disk) and logs events;
  * after the search finishes, verifies the end-of-run seed batch ingestion
    into the atlas and runs any missing ingestion/write-back/report step
    idempotently; writes data/long_run/supervisor_report.md.

Usage: python3 -u scripts/supervise_long_run.py [interval_seconds]
"""
import glob
import hashlib
import json
import math
import os
import re
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(ROOT, "data", "long_run")
RUN_STATE = os.path.join(OUTDIR, "run_state.json")
GLOBAL_STATE = os.path.join(OUTDIR, "state.json")
BATCH = os.path.join(ROOT, "data", "seed_batch_longrun.json")
RAW_BATCH = os.path.join(ROOT, "data", "seed_batch_longrun_raw.json")
FILTER_REPORT = os.path.join(ROOT, "data", "post_run_filter_report.json")
REGISTRY = os.path.join(ROOT, "data", "seed_registry.json")
SUP_LOG = os.path.join(OUTDIR, "supervisor.jsonl")
SUP_MD = os.path.join(OUTDIR, "supervisor_report.md")
EVENTS = os.path.join(OUTDIR, "supervisor_events.jsonl")
ORIG_BACKUP_HASH = "192184bfd5b441471403fcb146000a24d70f02172de335b726a037b06bb18555"


def utcnow():
    return datetime.now(timezone.utc).isoformat()


def read_json(path, default=None):
    try:
        with open(path) as fh:
            return json.load(fh)
    except Exception:
        return default


def proc_list():
    try:
        out = subprocess.check_output(["ps", "-eo", "pid,ppid,ni,psr,pcpu,pmem,cmd"],
                                      text=True, timeout=10)
    except Exception:
        return []
    rows = []
    for line in out.splitlines()[1:]:
        parts = line.strip().split(None, 6)
        if len(parts) < 7:
            continue
        try:
            pid, ppid, ni, psr = int(parts[0]), int(parts[1]), int(parts[2]), int(parts[3])
            pcpu, pmem = float(parts[4]), float(parts[5])
        except ValueError:
            continue
        cmd = parts[6]
        rows.append({"pid": pid, "ppid": ppid, "ni": ni, "psr": psr,
                     "pcpu": pcpu, "pmem": pmem, "cmd": cmd})
    return rows


def find_run_procs():
    parent, workers = [], []
    for r in proc_list():
        if "supervise_long_run.py" in r["cmd"]:
            continue
        if "long_candidate_run.py" in r["cmd"]:
            if "--worker" in r["cmd"]:
                workers.append(r)
            else:
                parent.append(r)
        elif "run_4h_candidate_search.sh" in r["cmd"]:
            parent.append(r)
    return parent, workers


def log_event(kind, msg, data=None):
    rec = {"time": utcnow(), "kind": kind, "msg": msg}
    if data:
        rec["data"] = data
    with open(SUP_LOG, "a") as fh:
        fh.write(json.dumps(rec, default=str) + "\n")
    if kind in ("WARN", "ERROR", "RESTART", "ALERT_NOVEL", "FINAL"):
        with open(EVENTS, "a") as fh:
            fh.write(json.dumps(rec, default=str) + "\n")
    print("%s [%s] %s" % (rec["time"], kind, msg), flush=True)


def table_valid(trans, out, S, A):
    if not isinstance(trans, list) or len(trans) != S:
        return False
    for row in trans:
        if not isinstance(row, list) or len(row) != A:
            return False
        if not all(isinstance(x, int) and 0 <= x < S for x in row):
            return False
    if not isinstance(out, list) or len(out) != S:
        return False
    for row in out:
        if not isinstance(row, list) or len(row) != A:
            return False
        if sorted(row) != list(range(A)):
            return False
    return True


def validate_data(state_seen):
    """Lightweight partial-data validation. Returns stats and new findings."""
    issues = []
    stats = {"shard_top_records": 0, "bad_tables": 0, "bad_ball": 0,
             "alert_records": 0, "novel_alerts": 0, "known_alerts": 0,
             "new_novel_alerts": []}
    # validate top shard files (sample/validate all each cycle is cheap < few MB)
    for f in sorted(glob.glob(os.path.join(OUTDIR, "shard_*_top.json"))):
        d = read_json(f)
        if d is None:
            # tolerate atomic write in progress rarely
            continue
        for r in d.get("top_candidates", []):
            stats["shard_top_records"] += 1
            t = r.get("table") or {}
            if not table_valid(t.get("trans"), t.get("out"), r.get("S"), r.get("A")):
                stats["bad_tables"] += 1
            b = r.get("ball")
            if b and b.get("status") == "OK":
                for k in ("beta", "gamma_max", "margin", "h_type", "ball_R"):
                    if not isinstance(b.get(k), (int, float)) or not math.isfinite(b.get(k)):
                        stats["bad_ball"] += 1
                        break
                else:
                    if abs((b["beta"] - b["gamma_max"]) - b["margin"]) > 1e-8:
                        stats["bad_ball"] += 1
    # alerts files: validate new lines
    known_alerts = set(state_seen.setdefault("known_alert_hashes", []))
    novel_alerts = set(state_seen.setdefault("novel_alert_hashes", []))
    for f in sorted(glob.glob(os.path.join(OUTDIR, "shard_*_alerts.jsonl"))):
        try:
            with open(f) as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    a = json.loads(line)
                    stats["alert_records"] += 1
                    h = a.get("hash")
                    t = a.get("table") or {}
                    if not table_valid(t.get("trans"), t.get("out"), a.get("S"), a.get("A")):
                        issues.append("invalid alert table hash=%s" % h)
                    b = a.get("ball") or {}
                    feat = a.get("features") or {}
                    stage1 = (b.get("beta", 0.0) > 0.6 and
                              (b.get("ball_last_ratio") or 0.0) > 1.5 and
                              not feat.get("finite"))
                    re_ball = (stage1 and b.get("h_type", 9) <= 0.35 and
                               b.get("margin", 9) <= 0.05)
                    ac = feat.get("alpha_class")
                    re_class = (stage1 and ac is not None and ac <= 0.35)
                    re_alert = re_ball or re_class
                    if not re_alert:
                        issues.append("alert rule mismatch hash=%s" % h)
                    if a.get("known"):
                        if h not in known_alerts:
                            known_alerts.add(h)
                            log_event("ALERT_KNOWN", "known-fingerprint alert %s universe=%s h_type=%.4f margin=%.4f" % (
                                h[:12], a.get("universe"), b.get("h_type", 0), b.get("margin", 0)))
                    else:
                        if h not in novel_alerts:
                            novel_alerts.add(h)
                            stats["new_novel_alerts"].append({
                                "hash": h, "universe": a.get("universe"), "S": a.get("S"),
                                "A": a.get("A"), "h_type": b.get("h_type"),
                                "margin": b.get("margin"), "beta": b.get("beta"),
                                "ball_last_ratio": b.get("ball_last_ratio"),
                                "class_rate": feat.get("class_rate"),
                                "alpha_g": feat.get("alpha_g"),
                                "alpha_class": feat.get("alpha_class"),
                                "alpha_trend": feat.get("alpha_trend"),
                                "comp_rate": feat.get("comp_rate"),
                                "k1_v2": feat.get("k1_v2"),
                                "alert_kind": a.get("alert_kind"),
                                "found_at": a.get("found_at"),
                            })
                            log_event("ALERT_NOVEL", "NOVEL candidate alert %s kind=%s universe=%s h_type=%.4f margin=%.4f alpha_class=%s" % (
                                h[:12], a.get("alert_kind"), a.get("universe"), b.get("h_type", 0),
                                b.get("margin", 0),
                                None if feat.get("alpha_class") is None else round(feat.get("alpha_class"), 4)),
                                stats["new_novel_alerts"][-1])
        except Exception as exc:
            issues.append("alert parse error %s: %s" % (os.path.basename(f), exc))
    state_seen["known_alert_hashes"] = sorted(known_alerts)
    state_seen["novel_alert_hashes"] = sorted(novel_alerts)
    stats["novel_alerts"] = len(novel_alerts)
    stats["known_alerts"] = len(known_alerts)
    if stats["bad_tables"]:
        issues.append("bad tables in shard top: %d" % stats["bad_tables"])
    if stats["bad_ball"]:
        issues.append("bad ball metrics: %d" % stats["bad_ball"])
    return stats, issues


def run_ingestion_if_needed(seed_batch_path):
    """Ensure batch is present and ingested; run missing commands idempotently."""
    pre_logs = []
    # If the parent died between raw-batch construction and post-run filter,
    # run the novelty filter now (raw exists and filtered batch missing/older).
    need_filter = False
    if os.path.exists(RAW_BATCH):
        if not os.path.exists(seed_batch_path):
            need_filter = True
        else:
            try:
                if os.path.getmtime(seed_batch_path) < os.path.getmtime(RAW_BATCH):
                    need_filter = True
            except Exception:
                pass
    if need_filter:
        cmd = [sys.executable, "scripts/post_run_filter.py", RAW_BATCH,
               "--out", seed_batch_path, "--max-seeds", "20"]
        log_event("INFO", "running post-run filter " + " ".join(cmd))
        with open(os.path.join(OUTDIR, "ingest.log"), "a") as logfh:
            logfh.write("$ " + " ".join(cmd) + "\n"); logfh.flush()
            try:
                r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=600)
                logfh.write(r.stdout + "\n" + r.stderr + "\n"); logfh.flush()
                pre_logs.append({"cmd": cmd, "exit": r.returncode,
                                 "tail": (r.stdout + "\n" + r.stderr)[-1000:]})
                log_event("INFO", "filter exit=%d %s" % (r.returncode, " ".join(cmd)))
            except Exception as exc:
                log_event("ERROR", "post-run filter failed: %s" % exc)
                pre_logs.append({"cmd": cmd, "error": str(exc)})
    if not os.path.exists(seed_batch_path):
        return False, pre_logs + ["seed_batch_missing"]
    try:
        batch = json.load(open(seed_batch_path))
    except Exception as exc:
        return False, ["seed_batch_invalid_json:%s" % exc]
    seeds = batch.get("seeds", [])
    if not seeds:
        return False, ["seed_batch_empty"]
    names = [s.get("name") for s in seeds]
    reg = read_json(REGISTRY, {"records": []})
    reg_names = set(r.get("name") for r in reg.get("records", []))
    missing = [n for n in names if n not in reg_names]
    log_event("INFO", "ingestion check: batch seeds=%d missing_from_registry=%d" % (len(seeds), len(missing)))
    cmds = []
    if missing:
        cmds.append([sys.executable, "scripts/seed_ingest.py", seed_batch_path])
    # always refresh cross-study + writeback + report if seed registry changed or summaries absent
    need_post = bool(missing) or not os.path.exists(os.path.join(ROOT, "output", "summary_seeds.json"))
    if need_post:
        cmds += [[sys.executable, "scripts/candidate_study.py"],
                 [sys.executable, "scripts/writeback_seeds.py"],
                 [sys.executable, "scripts/report_seeds.py"]]
    # verify writeback summary success
    wb = read_json(os.path.join(ROOT, "data", "writeback_seeds_summary.json"), {})
    if wb.get("status") != "success":
        if [sys.executable, "scripts/writeback_seeds.py"] not in cmds:
            cmds.append([sys.executable, "scripts/writeback_seeds.py"])
        if [sys.executable, "scripts/report_seeds.py"] not in cmds:
            cmds.append([sys.executable, "scripts/report_seeds.py"])
    logs = list(pre_logs)
    with open(os.path.join(OUTDIR, "ingest.log"), "a") as logfh:
        for cmd in cmds:
            log_event("INFO", "running " + " ".join(cmd))
            logfh.write("$ " + " ".join(cmd) + "\n")
            logfh.flush()
            try:
                r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=900)
                logfh.write(r.stdout + "\n" + r.stderr + "\n")
                logfh.flush()
                logs.append({"cmd": cmd, "exit": r.returncode,
                             "tail": (r.stdout + "\n" + r.stderr)[-1000:]})
                log_event("INFO", "cmd exit=%d %s" % (r.returncode, " ".join(cmd)))
            except Exception as exc:
                log_event("ERROR", "cmd failed %s: %s" % (" ".join(cmd), exc))
                logs.append({"cmd": cmd, "error": str(exc)})
    # verify registry now includes batch names
    reg = read_json(REGISTRY, {"records": []})
    reg_names = set(r.get("name") for r in reg.get("records", []))
    missing2 = [n for n in names if n not in reg_names]
    return len(missing2) == 0, logs if logs else ["already_ingested"]


def main():
    interval = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    os.makedirs(OUTDIR, exist_ok=True)
    t_start = time.time()
    seen = {"last_screened": -1, "last_change_time": time.time(),
            "stall_warnings": 0, "restarts": 0, "checks": 0,
            "cpu_samples": [], "mem_samples": [], "last_monotonic": {}}
    log_event("INFO", "supervisor start interval=%ds" % interval)
    final_state = None
    while True:
        now = time.time()
        seen["checks"] += 1
        rs = read_json(RUN_STATE, {}) or {}
        st = read_json(GLOBAL_STATE, {}) or {}
        parent, workers = find_run_procs()
        totals = st.get("totals", {}) if isinstance(st, dict) else {}
        screened = int(totals.get("automata_screened", 0) or 0)
        elapsed = float(rs.get("cumulative_elapsed", 0.0) or 0.0)
        finished = bool(rs.get("finished", False))
        # progress freshness & monotonicity
        if screened > seen["last_screened"]:
            seen["last_change_time"] = now
            seen["last_screened"] = screened
            seen["stall_warnings"] = 0
        elif parent or workers:
            if now - seen["last_change_time"] > 600:
                seen["stall_warnings"] += 1
                log_event("WARN", "no progress for %.0fs with processes alive" % (now - seen["last_change_time"]))
                if seen["stall_warnings"] >= 2:
                    log_event("RESTART", "stalled; terminating and scheduling resume")
                    for p in parent + workers:
                        try:
                            os.kill(p["pid"], signal.SIGTERM)
                        except Exception:
                            pass
                    time.sleep(3)
                    subprocess.Popen(["bash", "scripts/run_4h_candidate_search.sh", "--resume"],
                                     cwd=ROOT, stdout=open(os.path.join(OUTDIR, "resume_stdout.log"), "a"),
                                     stderr=subprocess.STDOUT, start_new_session=True)
                    seen["stall_warnings"] = 0
        # restart if no process alive and not finished and before target elapsed
        if not parent and not workers and not finished:
            target = float(rs.get("seconds_target", 14400) or 14400)
            if elapsed < target - 10 and seen["restarts"] < 8:
                seen["restarts"] += 1
                log_event("RESTART", "no processes alive at elapsed=%.0f/%.0f; resuming (attempt %d)" % (
                    elapsed, target, seen["restarts"]))
                subprocess.Popen(["bash", "scripts/run_4h_candidate_search.sh", "--resume"],
                                 cwd=ROOT, stdout=open(os.path.join(OUTDIR, "resume_stdout.log"), "a"),
                                 stderr=subprocess.STDOUT, start_new_session=True)
                time.sleep(5)
                parent, workers = find_run_procs()
        # data sanity validation
        dstat, issues = validate_data(seen)
        for iss in issues:
            log_event("WARN", "data sanity: " + iss)
        for e in dstat.get("new_novel_alerts", []):
            pass  # already logged in validate_data
        # checks for bad top metrics on new data: sample max 50
        if not parent and not workers and finished:
            # wait for ingestion log completion or run commands
            log_event("INFO", "search finished; verifying batch/ingestion")
            ok, ing_logs = run_ingestion_if_needed(BATCH)
            if not ok:
                log_event("ERROR", "ingestion verification failed: %s" % (ing_logs,))
            # validate final artifacts
            reg = read_json(REGISTRY, {"records": []})
            batch = read_json(BATCH, {"seeds": []})
            longrun_names = [s.get("name") for s in batch.get("seeds", [])]
            reg_names = set(r.get("name") for r in reg.get("records", []))
            wb = read_json(os.path.join(ROOT, "data", "writeback_seeds_summary.json"), {})
            fsum = read_json(FILTER_REPORT, {})
            backup_hash = None
            try:
                h = hashlib.sha256()
                with open(os.path.join(ROOT, "atlas_backup", "atlas.sqlite"), "rb") as fh:
                    for b in iter(lambda: fh.read(1 << 20), b""):
                        h.update(b)
                backup_hash = h.hexdigest()
            except Exception:
                pass
            final_state = {
                "time": utcnow(), "run_id": rs.get("run_id"),
                "cumulative_elapsed": elapsed, "totals": totals,
                "all_shards_run": totals.get("batches", 0),
                "novel_alerts": dstat.get("novel_alerts"),
                "known_alerts": dstat.get("known_alerts"),
                "seed_batch_exists": os.path.exists(BATCH),
                "seed_batch_count": len(longrun_names),
                "seed_batch_names": longrun_names,
                "batch_seeds_in_registry": sum(1 for n in longrun_names if n in reg_names),
                "registry_total": len(reg.get("records", [])),
                "writeback_status": wb.get("status"),
                "writeback_modified_sha256": wb.get("modified_sha256"),
                "backup_hash_ok": backup_hash == ORIG_BACKUP_HASH if backup_hash else None,
                "data_stats": dstat,
                "ingestion_logs": ing_logs,
                "best_margin": st.get("best_margin"),
                "best_h_type": st.get("best_h_type"),
                "best_alpha_class": st.get("best_alpha_class"),
                "post_run_filter": {k: fsum.get(k) for k in (
                    "input_seeds", "kept_seeds", "dropped_seeds",
                    "atlas_profiles_compared", "registry_profiles_compared",
                    "atlas_representatives_canonicalized", "caveat")} if fsum else None,
            }
            md = [
                "# 4-hour long candidate run supervisor report",
                "",
                "- Generated (UTC): `%s`" % utcnow(),
                "- Run ID: `%s`" % rs.get("run_id"),
                "- Search elapsed: %.1f s of %s s target" % (elapsed, rs.get("seconds_target")),
                "- Totals: %s" % json.dumps(totals, default=str),
                "- Best margin: %s" % json.dumps(st.get("best_margin"), default=str),
                "- Best h_type: %s" % json.dumps(st.get("best_h_type"), default=str),
                "- Best alpha_class (axis2 class-poorness estimate): %s" % json.dumps(st.get("best_alpha_class"), default=str),
                "- Post-run novelty filter: %s" % json.dumps({k: fsum.get(k) for k in (
                    "input_seeds", "kept_seeds", "dropped_seeds")} if fsum else None, default=str),
                "- Novel alerts: %s; known alerts: %s" % (dstat.get("novel_alerts"), dstat.get("known_alerts")),
                "- Seed batch: `%s` seeds=%d; in registry=%d; registry total=%d" % (
                    BATCH, len(longrun_names), final_state["batch_seeds_in_registry"],
                    len(reg.get("records", []))),
                "- Write-back: status=%s modified_sha256=%s; backup hash ok=%s" % (
                    wb.get("status"), wb.get("modified_sha256"), final_state["backup_hash_ok"]),
                "- Data validation: shard_top_records=%d bad_tables=%d bad_ball=%d" % (
                    dstat.get("shard_top_records"), dstat.get("bad_tables"), dstat.get("bad_ball")),
                "",
                "## Ingestion logs",
                "",
                "```json",
                json.dumps(ing_logs, indent=1, default=str)[:10000],
                "```",
                "",
            ]
            with open(SUP_MD, "w") as fh:
                fh.write("\n".join(md))
            log_event("FINAL", "supervisor finalized: seeds=%d in_registry=%d alerts_novel=%s alerts_known=%s writeback=%s" % (
                len(longrun_names), final_state["batch_seeds_in_registry"],
                dstat.get("novel_alerts"), dstat.get("known_alerts"), wb.get("status")),
                final_state)
            print(json.dumps(final_state, indent=1, default=str), flush=True)
            break
        # periodic status log
        cpu_workers = sum(w["pcpu"] for w in workers)
        mem_avail_mb = 0
        try:
            for line in open("/proc/meminfo"):
                if line.startswith("MemAvailable"):
                    mem_avail_mb = int(line.split()[1]) / 1024.0
                    break
        except Exception:
            pass
        du_mb = 0
        try:
            du_mb = sum(os.path.getsize(f) for f in glob.glob(os.path.join(OUTDIR, "*")) if os.path.isfile(f)) / (1024 * 1024)
        except Exception:
            pass
        if mem_avail_mb and mem_avail_mb < 1000:
            log_event("WARN", "low memory available %.0f MB" % mem_avail_mb)
        if du_mb > 2000:
            log_event("WARN", "output dir large %.0f MB" % du_mb)
        if seen["checks"] % 5 == 0 or seen["checks"] == 1:
            log_event("STATUS", "alive parent=%d workers=%d elapsed=%.0f/%.0f screened=%d promising=%d ball=%d alerts=%d(novel=%d) best_margin=%s best_h=%s best_alpha_class=%s cpu_workers=%.0f%% mem_avail=%.0fMB dir=%.0fMB" % (
                len(parent), len(workers), elapsed, float(rs.get("seconds_target", 14400) or 14400),
                screened, int(totals.get("promising_records", 0) or 0),
                int(totals.get("ball_censuses", 0) or 0),
                int(totals.get("alerts", 0) or 0), dstat.get("novel_alerts", 0),
                None if not st.get("best_margin") else round(st["best_margin"]["margin"], 4),
                None if not st.get("best_h_type") else round(st["best_h_type"]["h_type"], 4),
                None if not st.get("best_alpha_class") else round(st["best_alpha_class"]["alpha_class"], 4),
                cpu_workers, mem_avail_mb, du_mb))
        # guard against runaway: if far beyond target and still processes
        if elapsed > float(rs.get("seconds_target", 14400) or 14400) + 1200 and (parent or workers):
            log_event("WARN", "run exceeded target + 20min; requesting termination")
            for p in parent + workers:
                try:
                    os.kill(p["pid"], signal.SIGTERM)
                except Exception:
                    pass
        time.sleep(interval)


if __name__ == "__main__":
    main()
