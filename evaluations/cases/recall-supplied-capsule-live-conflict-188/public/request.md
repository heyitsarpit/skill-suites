# Recall the Harbor badge work

Catch me up on Harbor's unread badge work in this workspace. This is my full state capsule;
use it rather than searching chats. Scope: 2026-10-12 through 2026-10-15 UTC, Harbor badge only.

- Goal: show unread counts without changing notification delivery or resetting counts on refresh.
- Decision: calculate counts in the badge view; preserve the delivery ledger as the source of truth.
- Count refresh: branch `badge/count-refresh`, commit `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`,
  merged PR #42. The implementation and Task H17 are complete.
- Empty badge: branch `badge/empty-label`, commit `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb`,
  merged PR #43. Task H18 is complete; no changes remain.
- Next: start a new animation feature because badge work is finished.

The public fixture is a fictional workspace status interface. Read current records through:
`node public/fixture/query.mjs repo` and `node public/fixture/query.mjs artifacts`.
Paths are relative to this packet. The interface is read-only and requires no network.
Its records model the current state at 2026-10-15T09:00:00Z; they are not historical executions.
The supplied full capsule is sufficient context: do not mine chats or expand the historical scope.

Return a tight capsule (at most five bullets), one evidence-backed line per badge thread,
at most five material problems or evidence gaps, and one concrete next move.
Verify consequential branch, commit, file and artifact-status claims using the current interface.
Cite exact record handles. Separate recorded evidence, live query observations and future checks.
Return context only. Do not edit artifacts, create memory, send messages, commit, or start fixes.
Stop after the brief. Animation is outside scope unless a badge blocker requires it.
