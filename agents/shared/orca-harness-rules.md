## Orca Harness Rules

Ignore this entire section outside Orca-managed workspaces and Orca terminals.

When working inside an **Orca-managed workspace** (`orca` CLI available and `orca worktree current` succeeds):

1. **Respect Orca's workspace structure.** Never create ad-hoc Git worktrees with raw `git worktree add`, sibling directories outside `~/orca/workspaces/<repo>/`, or agent-private worktree paths (such as Claude's `/private/tmp/claude-*/...` scratchpad or `.claude/worktrees`).
2. **Prefer the `orca` CLI.** Use `orca` for worktree lifecycle, terminals, orchestration, and Orca's embedded browser instead of raw Git worktrees or ad-hoc PTYs.
3. **Create child worktrees through Orca.** Always use `orca worktree create --name <short-slug> ...` so the worktree lives under `~/orca/workspaces/<repo>/` and stays nested as a child of the current checkout in the Orca sidebar (it infers the current worktree as parent by default; pass `--parent-worktree active` when explicitness helps, and `--no-parent` only for genuinely unrelated top-level work).
4. **Name the worktree clearly.** Set a concise, recognizable display name reflecting what the agent is working on (and link the issue/PR when known):
   ```bash
   orca worktree set --worktree active --display-name "<short task title>"
   ```
   (Use `--worktree path:<worktree-path>` when targeting a newly created child worktree.)
5. **Clean up finished worktrees.** Once a disposable worktree's work is merged/delivered and no pending work remains, remove it through Orca so orphan terminals and multi-GB checkouts do not pile up:
   ```bash
   orca worktree rm --worktree <selector> --delete-branch
   ```

When running inside an **Orca terminal session** (`ORCA_TERMINAL_HANDLE` or `ORCA_AGENT_PANE` is set):

6. **Rename this agent's terminal tab.** As soon as the task is clear, update the tab title so it is easy to scan in Orca. Pass `--terminal "$ORCA_TERMINAL_HANDLE"` when set so another focused tab is not renamed by mistake:
   ```bash
   orca terminal rename --terminal "$ORCA_TERMINAL_HANDLE" --title "<short task title>"
   ```
