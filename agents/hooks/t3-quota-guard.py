#!/usr/bin/python3
"""PreToolUse hook: block T3 delegation to exhausted (0% remaining) provider accounts
and advise when delegating to a low-quota account while a fuller sibling exists.

Shared by Antigravity, Claude Code (Claude 1 & 2), and Codex.
Usage:
    t3-quota-guard.py antigravity|claude|codex   (hook payload on stdin)

Set T3_QUOTA_GUARD=off to bypass for a session.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path.home() / ".agents" / "hooks"))
import t3_quota_lib as qlib  # noqa: E402


def allow_response(harness: str, context: str | None = None) -> dict[str, Any]:
    if harness == "antigravity":
        return {"decision": "allow"}
    if harness == "claude" and context:
        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "allow",
                "additionalContext": context,
            }
        }
    return {}


def deny_response(harness: str, reason: str) -> dict[str, Any]:
    if harness == "antigravity":
        return {"decision": "deny", "reason": reason}
    if harness == "claude":
        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        }
    # Codex supports Claude-compatible hookSpecificOutput and top-level decision/reason.
    return {
        "decision": "block",
        "reason": reason,
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        },
    }


def extract_tool_and_args(event: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    # Antigravity format: {"toolCall": {"name": ..., "args": {...}}}
    tc = event.get("toolCall")
    if isinstance(tc, dict):
        name = str(tc.get("name") or "")
        args = tc.get("args")
        if isinstance(args, dict):
            return name, args
        return name, {}
    # Claude Code / Codex format: {"tool_name": ..., "tool_input": {...}}
    name = str(event.get("tool_name") or event.get("toolName") or "")
    args = event.get("tool_input") or event.get("toolInput")
    if isinstance(args, dict):
        return name, args
    return name, {}


def extract_target(tool_name: str, args: dict[str, Any]) -> tuple[str | None, str | None]:
    """Return (providerInstanceId, model) if this call launches/delegates to an explicit provider."""
    lower = tool_name.lower()

    # Unwrap deferred tool_call({name, arguments})
    if lower.endswith("tool_call") and isinstance(args.get("name"), str):
        inner_name = args["name"].lower()
        inner_args = args.get("arguments")
        if not isinstance(inner_args, dict):
            return None, None
        lower = inner_name
        args = inner_args

    if "delegate_task" in lower:
        target = args.get("target")
        if isinstance(target, dict):
            pid = target.get("providerInstanceId")
            model = target.get("model")
            return (str(pid) if pid else None), (str(model) if model else None)
        return None, None

    if "t3_thread_launch" in lower or "create_threads" in lower:
        ms = args.get("modelSelection")
        if isinstance(ms, dict):
            pid = ms.get("instanceId")
            model = ms.get("model")
            return (str(pid) if pid else None), (str(model) if model else None)
        threads = args.get("threads")
        if isinstance(threads, list):
            for t in threads:
                if isinstance(t, dict) and isinstance(t.get("modelSelection"), dict):
                    ms = t["modelSelection"]
                    pid = ms.get("instanceId")
                    model = ms.get("model")
                    if pid:
                        return str(pid), (str(model) if model else None)
        return None, None

    return None, None


def main() -> None:
    harness = sys.argv[1] if len(sys.argv) > 1 else "claude"

    if os.environ.get("T3_QUOTA_GUARD", "").lower() in ("off", "0", "false"):
        print(json.dumps(allow_response(harness)))
        return

    try:
        event = json.load(sys.stdin)
    except ValueError:
        print(json.dumps(allow_response(harness)))
        return

    if not isinstance(event, dict):
        print(json.dumps(allow_response(harness)))
        return

    tool_name, args = extract_tool_and_args(event)
    provider_id, model = extract_target(tool_name, args)
    if not provider_id:
        print(json.dumps(allow_response(harness)))
        return

    data = qlib.fetch_limits(fresh=False, timeout=2.5)
    if data is None:
        # Fail open if T3 server is unreachable.
        print(json.dumps(allow_response(harness)))
        return

    evaluated = qlib.evaluate_all(data, model=model)
    target = qlib.find_account(evaluated, provider_id)
    if target is None:
        print(json.dumps(allow_response(harness)))
        return

    if target["status"] == "exhausted":
        siblings = qlib.find_best_siblings(evaluated, target["driver"], exclude_instance_id=provider_id)
        exhausted_desc = ", ".join(
            f"{w['label']} (100% usada, reseta {w['resetsLocal']})" for w in target["exhaustedWindows"]
        )
        parts = [
            f"BLOQUEADO pelo t3-quota-guard: {provider_id} ({target['displayName']}) está SEM LIMITE — {exhausted_desc}."
        ]
        if siblings:
            best = siblings[0]
            parts.append(
                f"Troque target.providerInstanceId para \"{best['instanceId']}\" ({best['displayName']}, {best['minRemaining']:.0f}% restante)."
            )
        else:
            parts.append(
                f"Nenhuma outra conta da família {target['driver']} tem cota livre. Escolha outro provider disponível ou avise o usuário."
            )
        parts.append("Status atual das contas:\n" + "\n".join(qlib.format_summary_lines(evaluated)))
        print(json.dumps(deny_response(harness, "\n".join(parts)), ensure_ascii=False))
        return

    if target["status"] == "low":
        siblings = qlib.find_best_siblings(
            evaluated,
            target["driver"],
            exclude_instance_id=provider_id,
            min_remaining_exclusive=float(target["minRemaining"] or 0.0),
        )
        if siblings:
            best = siblings[0]
            advisory = (
                f"[t3-quota-guard] Aviso: {provider_id} ({target['displayName']}) tem apenas "
                f"{target['minRemaining']:.0f}% restante; {best['instanceId']} ({best['displayName']}) "
                f"tem {best['minRemaining']:.0f}% livre. Para tarefas curtas tudo bem; para tarefas longas, prefira {best['instanceId']}."
            )
            print(json.dumps(allow_response(harness, context=advisory), ensure_ascii=False))
            return

    print(json.dumps(allow_response(harness)))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        h = sys.argv[1] if len(sys.argv) > 1 else "claude"
        print(json.dumps(allow_response(h)))
