## T3 delegation: provider quota check

Applies only when `T3CODE_THREAD_ID` is set (running inside T3 Code).

Before calling `delegate_task` or `t3_thread_launch` with an explicit `providerInstanceId` (or whenever the user asks for Opus / Claude / Codex / another provider):

1. Run `t3-quota` (or `t3 usage limits`) to inspect remaining quota across accounts (`claudeAgent`, `claudeAgent_2`, `codex`, `antigravity`).
2. **Never delegate to an account at 0% remaining** (`ESGOTADA`, before its reset time). Pick another account of the same driver with remaining quota (e.g., `claudeAgent_2` when `claudeAgent` is at 0%). If all accounts of the requested driver are exhausted, tell the user or propose another available provider instead of launching a stuck thread.
3. **5% or more remaining (`OK`):** safe to start both short and long runs (if a long run hits 100% mid-work, the watchdog handles failover).
4. **1%–4% remaining (`BAIXA`):** acceptable for short/quick tasks to use leftover quota before reset; for long runs or when unsure, prefer the sibling account with more remaining capacity unless the user explicitly asked for a specific account (e.g., "use Claude 1").
5. **Watchdog wake-ups:** if `[T3 Watchdog]` notifies you that a delegated subagent is stuck in `starting` or exhausted its account, call `task_cancel` on the stuck `taskId` and re-delegate on a healthy account.
