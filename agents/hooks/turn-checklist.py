#!/usr/bin/python3
"""Stop hook: check completion privately and report only material exceptions.

Shared by Claude Code, Codex and Antigravity (agy). Usage:
    turn-checklist.py claude|codex|antigravity   (hook payload on stdin)

Fires at most once per turn (stop_hook_active / continuationActive guard), and
only on turns that used tools: plain Q&A turns are left alone.
Only profiles without the shared instructions need a follow-up.
Set TURN_CHECKLIST=off to disable this fallback for a session.
"""
import json
import os
import sys
from pathlib import Path

MARKER = "[internal completion check]"
BLOCK = "<!-- macos-setup:turn-checklist -->"


def has_review(harness):
    home = Path.home()
    if harness == "claude":
        path = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude") / "CLAUDE.md"
    elif harness == "codex":
        path = Path(os.environ.get("CODEX_HOME") or home / ".codex") / "AGENTS.md"
    else:
        path = home / ".gemini/config/AGENTS.md"
    try:
        text = path.read_text(encoding="utf-8")
        if harness == "claude" and "@~/.agents/AGENTS.md" in text.splitlines():
            text = (home / ".agents/AGENTS.md").read_text(encoding="utf-8")
        return BLOCK in text
    except OSError:
        return False


def fallback_prompt():
    rule = (Path.home() / ".agents/hooks/turn-checklist.md").read_text(encoding="utf-8")
    return f"{MARKER} {rule.strip()}\nThe answer has already been sent. If nothing new needs reporting, end silently."


TAIL_BYTES = 4 * 1024 * 1024


def tail_entries(path):
    """Transcript entries, newest first, as (raw_line, parsed_json)."""
    with open(path, "rb") as f:
        f.seek(0, os.SEEK_END)
        size = f.tell()
        f.seek(max(0, size - TAIL_BYTES))
        data = f.read().decode("utf-8", "replace")
    lines = data.splitlines()
    if size > TAIL_BYTES:
        lines = lines[1:]  # first line is probably cut
    for line in reversed(lines):
        try:
            yield line, json.loads(line)
        except ValueError:
            continue


def claude_step(d):
    msg = d.get("message") or {}
    content = msg.get("content")
    if d.get("type") == "assistant" and isinstance(content, list):
        if any(isinstance(c, dict) and c.get("type") in ("tool_use", "server_tool_use") for c in content):
            return "tool"
    elif d.get("type") == "user" and not d.get("isMeta"):
        if isinstance(content, str) or (
            isinstance(content, list)
            and not any(isinstance(c, dict) and c.get("type") == "tool_result" for c in content)
        ):
            return "turn_start"
    return None


CODEX_TOOL_ITEMS = {"function_call", "custom_tool_call", "local_shell_call", "web_search_call", "tool_search_call"}


def codex_step(d):
    p = d.get("payload") or {}
    if d.get("type") == "response_item" and p.get("type") in CODEX_TOOL_ITEMS:
        return "tool"
    if d.get("type") == "event_msg" and p.get("type") in ("user_message", "task_started"):
        return "turn_start"
    return None


def antigravity_step(d):
    if d.get("type") == "USER_INPUT" or str(d.get("source", "")).startswith("USER"):
        return "turn_start"
    if d.get("type") == "PLANNER_RESPONSE" and d.get("tool_calls"):
        return "tool"
    return None


def scan_turn(step, path):
    """Walk the current turn backwards. Returns "asked" if the checklist was
    already requested in it, "tool" if it used tools, else None."""
    used_tools = False
    for line, d in tail_entries(path):
        if MARKER in line:
            return "asked"
        kind = step(d)
        if kind == "tool":
            used_tools = True
        elif kind == "turn_start":
            break
    return "tool" if used_tools else None


def turn_state(step, path):
    if not path:
        return "tool"  # can't tell: ask once, the payload guard still applies
    try:
        return scan_turn(step, os.path.expanduser(path))
    except OSError:
        return "tool"


def main():
    harness = sys.argv[1] if len(sys.argv) > 1 else "claude"
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = None
    if not isinstance(event, dict) or not event:
        # No payload means no loop guard: never block blind.
        print(json.dumps({"decision": ""} if harness == "antigravity" else {}))
        return

    if harness == "antigravity":
        allow, decision = {"decision": ""}, "continue"
        already_continued = event.get("continuationActive")
        normal_end = event.get("terminationReason", "NO_TOOL_CALL") == "NO_TOOL_CALL"
        step, path = antigravity_step, event.get("transcriptPath")
    else:
        allow, decision = {}, "block"
        already_continued = event.get("stop_hook_active")
        normal_end = True
        step = codex_step if harness == "codex" else claude_step
        path = event.get("transcript_path")

    skip = (
        os.environ.get("TURN_CHECKLIST", "").lower() in ("off", "0", "false")
        or already_continued
        or not normal_end
        or has_review(harness)
        or turn_state(step, path) != "tool"
    )
    result = allow if skip else {"decision": decision, "reason": fallback_prompt()}
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Never break the agent because of this hook.
        print(json.dumps({"decision": ""} if sys.argv[1:2] == ["antigravity"] else {}))
