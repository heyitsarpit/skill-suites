# Provenance and adaptation

Case/rubric/fixture 1. Inspected statically on 2026-10-14; no source test execution.
Source: https://github.com/golang/groupcache
Commit: 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
License: Apache-2.0. Full LICENSE and original Google copyright/license notice retained.
Local clone: ../../evaluation-sources/groupcache, relative to evaluations/.

| Source fact | Evidence relative to pinned clone |
|---|---|
| Group owns keyed call records and synchronization | singleflight/singleflight.go:23-34 |
| Existing-key callers wait and receive original result | singleflight/singleflight.go:42-49 |
| Leader installs before loading outside lock | singleflight/singleflight.go:51-56 |
| Source wakes participants before deleting the entry | singleflight/singleflight.go:56-61 |
| Error identity and nil value assertions | singleflight/singleflight_test.go:41-52 |
| Ten duplicate callers share one blocked load | singleflight/singleflight_test.go:55-84 |

The fixture is independently authored. It narrows values from interface{} to immutable strings.
Exact keys, zero-value construction, same-key leader selection, and independent Group ownership
retain inspected behavior. Different-key progress is inferred from execution outside the lock.
Normal loader return is required; panic/Goexit recovery and recursive calls are outside scope.
The source duplicate test sleeps 100 ms; the fixture instead requires controlled admission barriers.
Atomic publish-and-retire before releasing participants is an explicit stronger adaptation.
Upstream releases waiters before deleting, so arrivals in that interval may share a completed call.
That weaker interval is intentionally excluded by the public desired boundary, not misrepresented.
The value/error pair, including a nonempty value with error, is a public adaptation of unmodified
result propagation. No persistent memoization or distributed coordination is imported.
No source implementation is supplied publicly. Original source identifiers stay private.

Authoring method: to-spec author/checker, code-correctness, code-composition, work-reduction,
design-for-verification, and writing. The result remains a proposed contract, not execution proof.
