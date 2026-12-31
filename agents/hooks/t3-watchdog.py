#!/usr/bin/python3
"""T3 Code Quota & Stuck-Subagent Watchdog.

Runs periodically via launchd (com.user.t3-watchdog.plist) to prevent agents from
hanging for hours on exhausted provider accounts:

1. Stuck in `starting`/`preparing` (startedAt IS NULL):
   - Threshold: >= 3 min if the account is at 0% remaining, or >= 8 min regardless.
   - If it is a delegated subagent: wakes its parent thread via `t3 thread send`
     with the stuck child's threadId/taskId, quota diagnosis, and best healthy sibling
     so the parent cancels and re-delegates immediately.
   - If it is a top-level thread: fires a macOS notification (cannot interrupt busy
     run via CLI without user/app action).

2. Failed on usage limit mid-run (long run exhausted 100%):
   - Latest run of an active thread failed within the last 30 min with a usage-limit
     resetAt or while its provider account is at 0% remaining.
   - Top-level thread + healthy sibling (> 5% free): runs `t3 thread configure` to
     switch to the healthy sibling (same model/options) and resumes via `t3 thread send`.
   - Delegated subagent: wakes its parent thread so the parent can re-delegate on the
     healthy sibling without breaking parent-child task tracking.
   - No healthy sibling available: fires a macOS notification once with the reset time.

Every action is deduplicated per `run_id` in ~/.t3/userdata/t3-watchdog-state.json
so the watchdog never loops or spams.

Usage:
    t3-watchdog.py [--dry-run] [--seed]
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path.home() / ".agents" / "hooks"))
import t3_quota_lib as qlib  # noqa: E402

T3_HOME = Path(os.environ.get("T3CODE_HOME") or (Path.home() / ".t3"))
DB_PATH = T3_HOME / "userdata" / "statev2.sqlite"
STATE_PATH = T3_HOME / "userdata" / "t3-watchdog-state.json"
LOG_PATH = T3_HOME / "userdata" / "logs" / "t3-watchdog.log"

STUCK_EXHAUSTED_MINUTES = 3.0
STUCK_ANY_MINUTES = 8.0
MAX_RUN_AGE_HOURS = 24.0
FAILED_LOOKBACK_MINUTES = 30.0
MIN_SIBLING_REMAINING_FOR_AUTO_SWITCH = 5.0


def log(msg: str) -> None:
    ts = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line)
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def notify_macos(title: str, message: str) -> None:
    safe_title = title.replace("\\", "\\\\").replace('"', '\\"')
    safe_msg = message.replace("\\", "\\\\").replace('"', '\\"')[:220]
    try:
        subprocess.run(
            ["osascript", "-e", f'display notification "{safe_msg}" with title "{safe_title}"'],
            capture_output=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        pass


def load_state() -> dict[str, Any]:
    try:
        data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("handled"), dict):
            return data
    except (OSError, ValueError):
        pass
    return {"handled": {}}


def save_state(state: dict[str, Any]) -> None:
    # Prune entries older than 7 days to keep state file tiny.
    cutoff = datetime.now(timezone.utc).timestamp() - 7 * 86400
    handled = {
        k: v
        for k, v in state.get("handled", {}).items()
        if isinstance(v, dict) and float(v.get("ts", 0)) >= cutoff
    }
    state["handled"] = handled
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, STATE_PATH)


def run_t3(args: list[str], timeout: float = 20.0) -> tuple[int, str, str]:
    t3_bin = qlib.find_t3_bin()
    if not t3_bin:
        return 127, "", "t3 binary not found"
    try:
        proc = subprocess.run(
            [t3_bin, *args],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except (OSError, subprocess.SubprocessError) as exc:
        return 1, "", str(exc)


def derived_task_id(thread_id: str) -> str | None:
    if thread_id.startswith("thread:delegated-task:"):
        return "node:" + thread_id[len("thread:"):]
    return None


def query_candidates() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if not DB_PATH.exists():
        return [], []
    conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=3.0)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.cursor()
        # 1. Runs stuck in starting/preparing with startedAt IS NULL on active threads.
        stuck_rows = cur.execute(
            """
            SELECT
                r.run_id,
                r.thread_id,
                r.ordinal,
                r.status,
                r.provider_instance_id,
                r.requested_at,
                r.payload_json AS run_json,
                t.title,
                t.payload_json AS thread_json
            FROM orchestration_v2_projection_runs r
            JOIN orchestration_v2_projection_threads t ON t.thread_id = r.thread_id
            LEFT JOIN orchestration_v2_projection_threads p
              ON p.thread_id = json_extract(t.payload_json, '$.lineage.parentThreadId')
            WHERE r.status IN ('starting', 'preparing')
              AND r.completed_at IS NULL
              AND json_valid(r.payload_json)
              AND json_extract(r.payload_json, '$.startedAt') IS NULL
              AND t.deleted_at IS NULL
              AND t.archived_at IS NULL
              AND json_valid(t.payload_json)
              AND json_extract(t.payload_json, '$.settledAt') IS NULL
              AND (
                p.thread_id IS NULL
                OR (
                  p.deleted_at IS NULL
                  AND p.archived_at IS NULL
                  AND json_valid(p.payload_json)
                  AND json_extract(p.payload_json, '$.settledAt') IS NULL
                )
              )
            ORDER BY r.requested_at DESC
            LIMIT 50
            """
        ).fetchall()

        # 2. Latest runs that failed recently on active threads.
        failed_rows = cur.execute(
            """
            SELECT
                r.run_id,
                r.thread_id,
                r.ordinal,
                r.status,
                r.provider_instance_id,
                r.requested_at,
                r.completed_at,
                r.payload_json AS run_json,
                t.title,
                t.payload_json AS thread_json
            FROM orchestration_v2_projection_runs r
            JOIN orchestration_v2_projection_threads t ON t.thread_id = r.thread_id
            LEFT JOIN orchestration_v2_projection_threads p
              ON p.thread_id = json_extract(t.payload_json, '$.lineage.parentThreadId')
            WHERE r.status = 'failed'
              AND r.completed_at IS NOT NULL
              AND t.deleted_at IS NULL
              AND t.archived_at IS NULL
              AND json_valid(t.payload_json)
              AND json_extract(t.payload_json, '$.settledAt') IS NULL
              AND (
                p.thread_id IS NULL
                OR (
                  p.deleted_at IS NULL
                  AND p.archived_at IS NULL
                  AND json_valid(p.payload_json)
                  AND json_extract(p.payload_json, '$.settledAt') IS NULL
                )
              )
              AND r.ordinal = (
                  SELECT MAX(r2.ordinal)
                  FROM orchestration_v2_projection_runs r2
                  WHERE r2.thread_id = r.thread_id
              )
            ORDER BY r.completed_at DESC
            LIMIT 30
            """
        ).fetchall()
        return [dict(row) for row in stuck_rows], [dict(row) for row in failed_rows]
    finally:
        conn.close()


def parse_json_safe(raw: str | None) -> dict[str, Any]:
    if not raw:
        return {}
    try:
        val = json.loads(raw)
        return val if isinstance(val, dict) else {}
    except ValueError:
        return {}


def main() -> int:
    parser = argparse.ArgumentParser(description="T3 Code stuck-subagent and quota watchdog.")
    parser.add_argument("--dry-run", action="store_true", help="Inspect and log actions without modifying anything.")
    parser.add_argument("--seed", action="store_true", help="Mark currently stuck/failed runs as already handled without acting.")
    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    state = load_state()
    handled: dict[str, Any] = state["handled"]

    limits_data = qlib.fetch_limits(fresh=True, timeout=4.0)
    if limits_data is None:
        log("skip: local T3 server unreachable for `t3 usage limits`.")
        return 0

    stuck_rows, failed_rows = query_candidates()
    changed = False

    # --- Pass 1: Stuck in starting / preparing ---
    for row in stuck_rows:
        run_id = row["run_id"]
        if run_id in handled:
            continue

        req_dt = qlib.parse_iso(row["requested_at"])
        if req_dt is None:
            continue
        age_min = (now - req_dt).total_seconds() / 60.0
        if age_min > MAX_RUN_AGE_HOURS * 60.0:
            continue

        run_payload = parse_json_safe(row["run_json"])
        thread_payload = parse_json_safe(row["thread_json"])
        ms = run_payload.get("modelSelection") or {}
        model = ms.get("model")
        provider_id = row["provider_instance_id"] or ms.get("instanceId") or ""

        evaluated = qlib.evaluate_all(limits_data, model=model)
        acc = qlib.find_account(evaluated, provider_id) if provider_id else None
        is_exhausted = acc is not None and acc["status"] == "exhausted"

        threshold = STUCK_EXHAUSTED_MINUTES if is_exhausted else STUCK_ANY_MINUTES
        if age_min < threshold:
            continue

        if args.seed:
            handled[run_id] = {"action": "seeded", "ts": now.timestamp()}
            changed = True
            log(f"seed: ignoring pre-existing stuck run {run_id} ({row['title']})")
            continue

        lineage = thread_payload.get("lineage") or {}
        parent_id = lineage.get("parentThreadId")
        task_id = derived_task_id(row["thread_id"])
        siblings = (
            qlib.find_best_siblings(evaluated, acc["driver"], exclude_instance_id=provider_id)
            if acc
            else []
        )
        best = siblings[0] if siblings else None

        quota_note = (
            f"conta {provider_id} ({acc['displayName']}) está ESGOTADA (0% restante)"
            if is_exhausted and acc
            else f"provider {provider_id or 'desconhecido'} não iniciou em {age_min:.0f} min"
        )
        rec_note = (
            f'Relance usando providerInstanceId="{best["instanceId"]}" ({best["displayName"]}, {best["minRemaining"]:.0f}% restante).'
            if best
            else "Nenhuma conta irmã da mesma família tem cota livre; escolha outro provider disponível ou informe o usuário."
        )

        if parent_id:
            msg = (
                f"[T3 Watchdog] Subagente travado em \"{row['status']}\" há {age_min:.0f} min sem iniciar: "
                f"\"{row['title']}\" (childThreadId={row['thread_id']}"
                + (f", taskId={task_id}" if task_id else "")
                + f"). Motivo provável: {quota_note}. "
                + f"Cancele este subagente com task_cancel e {rec_note}\n"
                + "Cotas atuais:\n"
                + "\n".join(qlib.format_summary_lines(evaluated))
            )
            if args.dry_run:
                log(f"DRY-RUN wake parent {parent_id} for stuck child {row['thread_id']} ({quota_note})")
                continue

            code, _out, err = run_t3(["thread", "send", str(parent_id), msg])
            if code == 0:
                log(f"woke parent {parent_id} for stuck child {row['thread_id']} ({quota_note})")
                notify_macos("T3 Watchdog", f"Subagente travado ({provider_id}); acordei a thread-pai para relançar.")
                handled[run_id] = {"action": "woke_parent_stuck", "parent": parent_id, "ts": now.timestamp()}
                changed = True
            else:
                log(f"ERROR waking parent {parent_id}: {err}")
        else:
            if args.dry_run:
                log(f"DRY-RUN notify top-level stuck thread {row['thread_id']} ({quota_note})")
                continue
            log(f"top-level thread stuck {row['thread_id']} ({quota_note})")
            notify_macos("T3 Watchdog — Thread travada", f"{row['title']}: {quota_note}. {rec_note}")
            handled[run_id] = {"action": "notified_top_level_stuck", "ts": now.timestamp()}
            changed = True

    # --- Pass 2: Failed on usage limit mid-run ---
    for row in failed_rows:
        run_id = row["run_id"]
        if run_id in handled:
            continue

        comp_dt = qlib.parse_iso(row["completed_at"])
        if comp_dt is None:
            continue
        age_min = (now - comp_dt).total_seconds() / 60.0
        if age_min > FAILED_LOOKBACK_MINUTES:
            continue

        run_payload = parse_json_safe(row["run_json"])
        thread_payload = parse_json_safe(row["thread_json"])
        ms = run_payload.get("modelSelection") or {}
        model = ms.get("model")
        options = ms.get("options") if isinstance(ms.get("options"), list) else []
        provider_id = row["provider_instance_id"] or ms.get("instanceId") or ""

        evaluated = qlib.evaluate_all(limits_data, model=model)
        acc = qlib.find_account(evaluated, provider_id) if provider_id else None
        is_exhausted = acc is not None and acc["status"] == "exhausted"

        failure = thread_payload.get("failure") if isinstance(thread_payload.get("failure"), dict) else {}
        limit_recovery = thread_payload.get("limitRecovery") if isinstance(thread_payload.get("limitRecovery"), dict) else {}
        is_limit_failure = bool(failure.get("resetAt") or limit_recovery.get("resetAt") or is_exhausted)
        if not is_limit_failure:
            continue

        if args.seed:
            handled[run_id] = {"action": "seeded", "ts": now.timestamp()}
            changed = True
            log(f"seed: ignoring pre-existing limit-failed run {run_id} ({row['title']})")
            continue

        siblings = (
            qlib.find_best_siblings(
                evaluated,
                acc["driver"],
                exclude_instance_id=provider_id,
                min_remaining_exclusive=MIN_SIBLING_REMAINING_FOR_AUTO_SWITCH - 0.001,
            )
            if acc
            else []
        )
        best = siblings[0] if siblings else None
        lineage = thread_payload.get("lineage") or {}
        parent_id = lineage.get("parentThreadId")

        if parent_id:
            rec_note = (
                f'Relance usando providerInstanceId="{best["instanceId"]}" ({best["displayName"]}, {best["minRemaining"]:.0f}% restante).'
                if best
                else "Nenhuma conta irmã livre no momento."
            )
            msg = (
                f"[T3 Watchdog] Subagente \"{row['title']}\" ({row['thread_id']}) falhou por limite de cota "
                f"em {provider_id}. {rec_note}"
            )
            if args.dry_run:
                log(f"DRY-RUN wake parent {parent_id} for limit-failed child {row['thread_id']}")
                continue
            code, _out, err = run_t3(["thread", "send", str(parent_id), msg])
            if code == 0:
                log(f"woke parent {parent_id} for limit-failed child {row['thread_id']}")
                notify_macos("T3 Watchdog", f"Subagente bateu limite ({provider_id}); avisei a thread-pai.")
                handled[run_id] = {"action": "woke_parent_failed", "parent": parent_id, "ts": now.timestamp()}
                changed = True
            else:
                log(f"ERROR waking parent {parent_id}: {err}")
        elif best and model:
            cfg_args = ["thread", "configure", "--provider", best["instanceId"], "--model", str(model)]
            for opt in options:
                if isinstance(opt, dict) and opt.get("id") is not None and opt.get("value") is not None:
                    val = str(opt["value"]).lower() if isinstance(opt["value"], bool) else str(opt["value"])
                    cfg_args.extend(["--option", f"{opt['id']}={val}"])
            cfg_args.append(row["thread_id"])

            resume_msg = (
                f"[T3 Watchdog] A conta anterior ({provider_id}) atingiu o limite (100%) durante a execução. "
                f"Troquei automaticamente para {best['instanceId']} ({best['displayName']}, {best['minRemaining']:.0f}% restante). "
                "Pode continuar exatamente de onde parou."
            )
            if args.dry_run:
                log(f"DRY-RUN failover {row['thread_id']} from {provider_id} -> {best['instanceId']} ({model})")
                continue

            c1, _o1, e1 = run_t3(cfg_args)
            if c1 != 0:
                log(f"ERROR configuring failover on {row['thread_id']}: {e1}")
                continue
            c2, _o2, e2 = run_t3(["thread", "send", row["thread_id"], resume_msg])
            if c2 == 0:
                log(f"auto-failover {row['thread_id']}: {provider_id} -> {best['instanceId']} ({model})")
                notify_macos("T3 Watchdog — Failover", f"{row['title']}: trocado de {provider_id} para {best['instanceId']} e retomado.")
                handled[run_id] = {"action": "auto_failover", "to": best["instanceId"], "ts": now.timestamp()}
                changed = True
            else:
                log(f"ERROR resuming {row['thread_id']} after configure: {e2}")
        else:
            if args.dry_run:
                log(f"DRY-RUN notify exhausted no-sibling {row['thread_id']} ({provider_id})")
                continue
            log(f"limit failure with no healthy sibling: {row['thread_id']} ({provider_id})")
            notify_macos("T3 Watchdog — Limite esgotado", f"{row['title']} parou em {provider_id} sem conta reserva disponível.")
            handled[run_id] = {"action": "notified_no_sibling", "ts": now.timestamp()}
            changed = True

    if changed and not args.dry_run:
        save_state(state)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
