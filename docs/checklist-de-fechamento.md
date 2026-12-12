# Completion review

The English rule in [turn-checklist.md](../agents/shared/turn-checklist.md) applies to tool-assisted work in Claude Code, Codex, Antigravity and omp.

## Why we use it

Agents can overlook part of a request or rely on unchecked assumptions. Before replying, review each item and finish work within scope. Report only relevant skipped work, unresolved failures and unverified assumptions in the user's language. Omit empty categories. Do not repeat a disclosure unless its status changed.

The review runs inside the original answer on configured profiles. This avoids asking for a second response after a successful delivery. A Stop hook can cause an extra acknowledgment even when instructed to stay silent.

## Alternatives

- A mandatory follow-up makes the check explicit but costs a model pass and can repeat the answer.
- A separate evaluator could check completion independently. It would need access to the original request and evidence, plus a firm retry limit.

## Installation

After installing the agents, run the [installer](../agents/apply.sh) from the repository root.

```sh
./agents/apply.sh
```

For an existing setup, refresh just the shared rule, hook files and omp extension.

```sh
./agents/apply.sh --checklist-only
```

The scoped refresh preserves other instruction blocks and hook registrations. A fresh setup needs the full installer to create the links and register hooks. Open new agent sessions after installation. In Codex, review any new hook command with `/hooks`.

## Configuration

The installer maintains a marked block in `~/.agents/AGENTS.md` and copies the same rule to `~/.agents/hooks/turn-checklist.md` for fallback use. The [Python hook](../agents/hooks/turn-checklist.py) and [omp extension](../agents/omp/turn-checklist.ts) check the profile instructions before requesting a continuation.

| Agent | Instruction file | Fallback |
|---|---|---|
| Claude Code | `CLAUDE.md` under `CLAUDE_CONFIG_DIR` or `~/.claude`, including the shared file link or import | Stop hook in `~/.claude/settings.json` |
| Codex | `AGENTS.md` under `CODEX_HOME` or `~/.codex` | Stop hook in `~/.codex/hooks.json` or the active profile |
| Antigravity | `~/.gemini/config/AGENTS.md` | Named Stop group in `~/.gemini/config/hooks.json` |
| omp | `~/.omp/agent/AGENTS.md` | `agent_end` in `~/.omp/agent/extensions/turn-checklist.ts` |

When the shared block is present, the hook returns without prompting. Profiles missing the block can still request one private review after tool use. A fallback can cost an extra model pass. `TURN_CHECKLIST=off` disables that fallback. It does not remove the shared instruction.

Claude Code and Codex use `stop_hook_active`. Antigravity uses `continuationActive` and accepts only normal termination. The Python hook also scans the current transcript turn for `[internal completion check]` because Antigravity has previously omitted its continuation flag. It allows malformed payloads through. The omp extension checks the same marker and an in-memory flag, and skips headless runs.

## Verification

The first two commands should return `{}` and `{"decision": ""}`. Check registration and confirm the shared block occurs once per linked file.

```sh
echo '{"stop_hook_active":true}' | /usr/bin/python3 ~/.agents/hooks/turn-checklist.py claude
echo '{"continuationActive":true}' | /usr/bin/python3 ~/.agents/hooks/turn-checklist.py antigravity
jq '.hooks.Stop[].hooks[].command' ~/.claude/settings.json ~/.codex/hooks.json | grep turn-checklist
jq '.["turn-checklist"]' ~/.gemini/config/hooks.json
ls ~/.omp/agent/extensions/turn-checklist.ts
grep -c '<!-- macos-setup:turn-checklist -->' ~/.agents/AGENTS.md ~/.codex/AGENTS.md ~/.gemini/config/AGENTS.md ~/.omp/agent/AGENTS.md
```

Live check (uses model credits). Expect one answer with two files and no checklist. For a request involving a missing file, expect one explanation of the missing input.

```sh
dir=$(mktemp -d)
(cd "$dir" && touch a b && agy -p "Run ls and report the number of files in this directory.")
```

## History

- 2026-12-12 — Moved the English review into the original turn. The hook remains a fallback for profiles without shared instructions.
- 2026-12-05 — Installed the original end-of-turn checklist for four agents. Added a transcript guard after Antigravity repeatedly requested the same review. The idea came from a discussion by Mayk Brito, Eduardo Machado and Lucas Cappellanes.
