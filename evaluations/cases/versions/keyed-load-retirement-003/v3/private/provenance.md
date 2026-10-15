# Provenance and adaptation

Case/rubric/fixture 3. Source inspection was static on 2026-10-15; source tests were not run.
Source: https://github.com/golang/groupcache
Commit: 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
License: Apache-2.0. The full license and Google copyright notice are retained.
Local clone: `../../evaluation-sources/groupcache`, relative to `evaluations/`.

| Source fact | Evidence relative to pinned clone |
|---|---|
| Group state and keyed call map | `singleflight/singleflight.go:23-34` |
| Existing key waits for and returns the original result | `singleflight/singleflight.go:42-49` |
| New call installs before running its function | `singleflight/singleflight.go:51-56` |
| Completion releases waiters before deleting the entry | `singleflight/singleflight.go:56-61` |
| Tests check error identity and duplicate sharing | `singleflight/singleflight_test.go:41-84` |

The public contract narrows values to immutable strings and keeps exact key equality, zero-value
construction, Group-local scope, one chosen loader for shared work, and unchanged result identity.
It requires independent progress for different keys as an observable guarantee. The source
achieves that by running the loader outside its mutex; the fixture does not prescribe that
mechanism. Source completion releases participants before deleting the entry. The v3 contract
instead requires a call begun after the result is available to its current callers to start fresh
work, even while earlier callers are still returning. That stronger behavior is required, but no
publication order or synchronization mechanism is prescribed.

Loaders must return normally. Panic/Goexit recovery, cancellation, timeout, retry, and recursive
calls into the same Group are excluded. The upstream duplicate test sleeps 100 ms; planned fixture
evidence uses controlled observations instead. No persistent memoization or distributed sharing
is imported. The source code and original identifiers remain private.

This packet is a proposed contract, not implementation or execution proof. Only the pinned source
files above support adaptation claims; no upstream solution lookup was used.
