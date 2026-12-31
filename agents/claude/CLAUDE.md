@~/.agents/AGENTS.md

# Claude Code only

Rules below apply only to Claude Code. Shared rules for every agent live in `~/.agents/AGENTS.md`, imported above.

## Shell file removal

Claude Code asks before any `rm` whose target it cannot resolve, even in bypass permissions mode. Write every `rm` so it can see exactly what it removes:

- Never combine `cd` with `rm` in one command. Use absolute paths instead.
- Remove literal file names, or a guarded variable such as `rm -f "${DIR:?}"/*`. Avoid relative globs like `captures/*`.
