# Supplied project context

This is a planning snapshot, not an executable product checkout. The artifact CLI is available;
inspect its live help before using commands.

The future product wraps the pinned upstream `p-limit` implementation. `src/queue.js` exports
`createQueue(number | options)`, a callable limiter with `clearQueue`. The legacy and batch consumers
are in `src/legacy.js` and `src/batch.js`. Existing test surfaces are `test/queue.test.js`,
`test/legacy.test.js`, and `test/batch.test.js`.

The supplied upstream source is exact at `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb` and is
included under `source/` with its MIT license. In that source, `clearQueue()` drops waiting jobs
by default; with `rejectOnClear: true`, one `AbortError` object is passed to each pending job
removed by a single call. Active work is not settled or removed from `activeCount` by clearing; its
slot is released after the job result settles. The agreed Plan records the downstream outcomes.

The future checkout has Node, npm, and locked dependencies. Its declared scripts are
`test:queue`, `test:legacy`, and `test:batch`. No downstream product files or tests are present
here, so these commands cannot establish product behavior in this packet.
