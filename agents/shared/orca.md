# Orca rules

Read only inside Orca. `~/.agents/AGENTS.md` says when. The commands come from the `orca-cli` skill (`orca skills get orca-cli`), which says how; this file says when.

## Name the work

Do this once the task is clear, usually right after you plan it. Do it again if the task changes.

1. **Rename your tab.** Use a short task title, 3 to 6 words, in the user's language:
   ```bash
   orca terminal rename --terminal "$ORCA_TERMINAL_HANDLE" --title "<short task title>"
   ```
   Always pass `--terminal "$ORCA_TERMINAL_HANDLE"`, so another focused tab is not renamed. In a chat tab there is no handle: run `orca chat rename --name "<short task title>"`.
2. **Name the worktree.** Run `orca worktree current --json` first. If `isMainWorktree` is `true`, skip this step: never rename the main checkout. Otherwise:
   ```bash
   orca worktree set --worktree active --display-name "<short task title>"
   ```
   Add `--issue <number>` or `--pr <number>` when you know them.
3. **Replace automatic titles.** Orca titles new tabs from the first prompt and new worktrees from the branch. Overwrite them. Keep a title the user set by hand, unless the user asks you to change it.

## Worktrees

4. **Use Orca's workspace structure.** Never run `git worktree add`. Never create sibling folders outside `~/orca/workspaces/<repo>/` or agent-private worktree paths (such as `/private/tmp/claude-*/...` or `.claude/worktrees`).
5. **Prefer the `orca` CLI.** Use it for worktrees, terminals, orchestration and Orca's embedded browser, instead of raw Git worktrees or ad-hoc PTYs.
6. **Create child worktrees through Orca.** Use `orca worktree create --name <short-slug>`. It nests the new worktree under the current one. Pass `--no-parent` only for unrelated top-level work. Then name it as in rule 2, with `--worktree path:<worktree-path>`.
7. **Clean up finished worktrees.** When the work is merged or delivered and nothing is pending, remove the worktree:
   ```bash
   orca worktree rm --worktree <selector> --delete-branch
   ```
