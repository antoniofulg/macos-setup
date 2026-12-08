## Delegated reads: which model

Read 1-3 known files yourself. When you delegate a read to a subagent, classify it first:

- **Locate** (where something is defined or used, which files match a name or pattern, the call sites of a symbol): cheap, fast model.
- **Investigate** (understand a flow end to end, trace a bug, compare implementations, assess the impact of a change): mid-tier model.

How to do it in each harness:

- **Claude Code:** `Explore` to locate, `investigator` to investigate. The model is set in the agent; don't pass `model`.
- **Codex:** `spawn_agent` with `fork_turns: "none"`, plus `model: "gpt-6-luna"` and `reasoning_effort: "medium"` to locate, or `model: "gpt-6.2-sol"` and `reasoning_effort: "medium"` to investigate.
- **Antigravity:** `invoke_subagent` with `TypeName` `explorer` to locate or `investigator` to investigate, keeping `Model` as `inherit` (the model comes from the agent).
- **omp:** `scout` to locate, `investigator` to investigate.
