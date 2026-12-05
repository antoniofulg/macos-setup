---
name: auto-swarm
description: >-
  Automatically activate Antigravity's native `swarm` tool whenever the user asks
  to delegate to a specific model (e.g., Gemini 4 Carbon High, Claude Opus 5.5,
  Gemini 4 Neon) or requests multi-role / parallel agent work (such as author +
  independent reviewer, designer + Frontend Craft audit, or parallel file/module
  slices) without having to type `/swarm` first. Do NOT trigger for simple
  questions, single quick edits, or single read-only lookups.
---

# Auto-Swarm Delegation

When this skill is loaded, you are explicitly authorized and instructed to call
the native `swarm` tool (instead of `invoke_subagent`) to coordinate workers on
the shared swarm message board.

## When to use `swarm`

Use `swarm` instead of `invoke_subagent` when ANY of the following holds:

1. **Explicit model selection:** the user asks for a specific model for a worker
   or role (for example, "use Carbon High for design/review", "have Opus review
   this", or mixing models across author and reviewer). Call
   `swarm{action:"models", all:true}` to verify the exact model ID and pin it
   with `swarm{action:"add", model:"<id>"}`.
2. **Multi-role or iterative pipelines:** the task splits across distinct roles
   that hand off to each other (such as author + independent verifier, designer
   + Frontend Craft reviewer across rounds, or parallel non-overlapping slices).

## When NOT to use `swarm`

Do NOT start a swarm for:
- Plain questions, discussions, or planning chats with no worker delegation.
- Small single-file edits or quick read-only lookups you can do directly.
- Single lightweight `research` lookups where no specific model was requested.

## Procedure

1. If `swarm_pane` is in your skill list, read it before adding the first
   workers, and keep `<appData>/brain/<conversation-id>/.system_generated/swarm/plan.json`
   updated whenever the roster changes.
2. Call `swarm{action:"title", title:"<short task title>"}`.
3. If `swarm_monitor` is in your skill list, add `monitor` (leaving `model`
   unset) with brief: `"You are this swarm's stall monitor. Load the swarm_monitor skill and follow it. Post only to break a stall."`
4. Keep the swarm lean: add only the workers with non-overlapping ownership.
   - Leave `model` unset so workers inherit your current model unless the user
     explicitly asked for another model.
   - Give parallel authors editing the same repo `workspace:"share"` (or
     `"branch"`); keep readers, verifiers, and single-owner sequential editors
     on `inherit`.
   - Brief every worker with what it owns, what it must not touch, what done
     looks like, and who to `@mention` next (`@peer` for handoffs,
     `@coordinator [done]` when the final deliverable is ready or blocked).
5. End the turn that creates the swarm with the exact `open_board` line returned
   by `swarm{action:"add"}` on its own line.
6. When the task completes, post one final `[done] <summary>` line (with no `@`)
   so the monitor goes quiet, and kill finished workers only after their work is
   landed.
