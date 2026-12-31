#!/usr/bin/python3
"""Shared T3 Code provider quota helpers for t3-quota CLI, PreToolUse guard, and watchdog."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CACHE_PATH = Path(f"/tmp/t3-quota-cache-{os.getuid()}.json")
CACHE_TTL_SECONDS = 20


def find_t3_bin() -> str | None:
    candidates = [
        os.environ.get("T3CODE_CLI_PATH"),
        str(Path.home() / ".local" / "bin" / "t3"),
        str(Path.home() / ".t3" / "bin" / "t3"),
        shutil.which("t3"),
    ]
    for c in candidates:
        if c and os.path.isfile(c) and os.access(c, os.X_OK):
            return c
    return None


def parse_iso(ts: str | None) -> datetime | None:
    if not ts or not isinstance(ts, str):
        return None
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None


def format_local_reset(ts: str | None) -> str:
    dt = parse_iso(ts)
    if dt is None:
        return "desconhecido"
    local_dt = dt.astimezone()
    now_local = datetime.now().astimezone()
    if local_dt.date() == now_local.date():
        return f"hoje {local_dt.strftime('%H:%M')}"
    return local_dt.strftime("%d/%m %H:%M")


def fetch_limits(fresh: bool = False, timeout: float = 4.0) -> dict[str, Any] | None:
    if not fresh:
        try:
            st = CACHE_PATH.stat()
            if time.time() - st.st_mtime <= CACHE_TTL_SECONDS:
                data = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
                if isinstance(data, dict) and isinstance(data.get("accounts"), list):
                    return data
        except OSError:
            pass
        except ValueError:
            pass

    t3_bin = find_t3_bin()
    if not t3_bin:
        return None

    try:
        proc = subprocess.run(
            [t3_bin, "usage", "limits"],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        if proc.returncode != 0 or not proc.stdout.strip():
            return None
        data = json.loads(proc.stdout)
        if not isinstance(data, dict) or not isinstance(data.get("accounts"), list):
            return None
        try:
            tmp = CACHE_PATH.with_suffix(".tmp")
            tmp.write_text(json.dumps(data), encoding="utf-8")
            os.replace(tmp, CACHE_PATH)
        except OSError:
            pass
        return data
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def instance_id_of(account: dict[str, Any]) -> str:
    raw = str(account.get("id") or "")
    return raw.split(":", 1)[1] if ":" in raw else raw


def applicable_windows(account: dict[str, Any], model: str | None = None) -> list[dict[str, Any]]:
    limits = account.get("limits")
    if not isinstance(limits, dict):
        return []
    windows = limits.get("windows")
    if not isinstance(windows, list):
        return []

    driver = str(account.get("driver") or "")
    model_l = (model or "").lower()
    result: list[dict[str, Any]] = []

    for w in windows:
        if not isinstance(w, dict):
            continue
        wid = str(w.get("id") or "").lower()
        label = str(w.get("label") or "").lower()

        if driver == "claudeAgent":
            # Fable has its own separate weekly sub-bucket; only check it for Fable models.
            if "fable" in wid or "fable" in label:
                if "fable" not in model_l:
                    continue
        elif driver == "antigravity":
            if model_l:
                is_3p = any(tok in model_l for tok in ("claude", "gpt", "opus", "sonnet", "haiku"))
                if is_3p and wid.startswith("gemini-"):
                    continue
                if not is_3p and wid.startswith("3p-"):
                    continue
            else:
                # Default to Gemini windows when model is unspecified on antigravity.
                if wid.startswith("3p-"):
                    continue

        result.append(w)

    return result


def evaluate_account(account: dict[str, Any], model: str | None = None, now: datetime | None = None) -> dict[str, Any]:
    now = now or datetime.now(timezone.utc)
    windows = applicable_windows(account, model=model)
    active_windows: list[dict[str, Any]] = []
    exhausted_windows: list[dict[str, Any]] = []
    min_remaining: float | None = None

    for w in windows:
        resets_at = w.get("resetsAt")
        reset_dt = parse_iso(resets_at)
        expired = reset_dt is not None and now >= reset_dt

        rem = w.get("remainingPercent")
        used = w.get("usedPercent")
        if rem is None and isinstance(used, (int, float)):
            rem = max(0.0, 100.0 - float(used))
        elif isinstance(rem, (int, float)):
            rem = float(rem)
        else:
            continue

        if expired:
            # Cached 100% window already passed its reset time; treat as refreshed.
            rem = 100.0

        entry = {
            "id": w.get("id"),
            "label": w.get("label") or w.get("id") or "window",
            "usedPercent": float(used) if isinstance(used, (int, float)) else (100.0 - rem),
            "remainingPercent": rem,
            "resetsAt": resets_at,
            "resetsLocal": format_local_reset(resets_at),
            "expired": expired,
        }
        active_windows.append(entry)
        if min_remaining is None or rem < min_remaining:
            min_remaining = rem
        if rem <= 0.0:
            exhausted_windows.append(entry)

    status = "unknown"
    if min_remaining is not None:
        if min_remaining <= 0.0:
            status = "exhausted"
        elif min_remaining < 5.0:
            status = "low"
        else:
            status = "ok"

    return {
        "instanceId": instance_id_of(account),
        "driver": str(account.get("driver") or ""),
        "displayName": str(account.get("displayName") or instance_id_of(account)),
        "email": account.get("email"),
        "status": status,
        "minRemaining": min_remaining,
        "windows": active_windows,
        "exhaustedWindows": exhausted_windows,
    }


def evaluate_all(data: dict[str, Any], model: str | None = None) -> list[dict[str, Any]]:
    now = datetime.now(timezone.utc)
    accounts = data.get("accounts") or []
    return [evaluate_account(acc, model=model, now=now) for acc in accounts if isinstance(acc, dict)]


def find_account(evaluated: list[dict[str, Any]], provider_instance_id: str) -> dict[str, Any] | None:
    for item in evaluated:
        if item["instanceId"] == provider_instance_id:
            return item
    return None


def find_best_siblings(
    evaluated: list[dict[str, Any]],
    driver: str,
    exclude_instance_id: str | None = None,
    min_remaining_exclusive: float = 0.0,
) -> list[dict[str, Any]]:
    siblings = [
        item
        for item in evaluated
        if item["driver"] == driver
        and item["instanceId"] != exclude_instance_id
        and item["minRemaining"] is not None
        and item["minRemaining"] > min_remaining_exclusive
    ]
    siblings.sort(key=lambda x: x["minRemaining"], reverse=True)
    return siblings


def format_summary_lines(evaluated: list[dict[str, Any]]) -> list[str]:
    lines: list[str] = []
    ordered = sorted(
        evaluated,
        key=lambda x: (-1.0 if x["minRemaining"] is None else x["minRemaining"]),
        reverse=True,
    )
    for item in ordered:
        wins = ", ".join(
            f"{w['label']} {w['remainingPercent']:.0f}% livre"
            + (f" (reseta {w['resetsLocal']})" if w["resetsAt"] and w["remainingPercent"] < 100 else "")
            for w in item["windows"]
        )
        tag = {
            "exhausted": "ESGOTADA",
            "low": "BAIXA",
            "ok": "OK",
            "unknown": "?",
        }[item["status"]]
        lines.append(f"- {item['instanceId']} ({item['displayName']}) [{tag}]: {wins or 'sem dados'}")
    return lines
