# Source and adaptation record

Upstream source: https://github.com/golang/groupcache, local checkout
`evaluation-sources/groupcache`, pinned commit `2c02b8208cf8c02a3e358cb1d9b60950647543fc`.

Exact source mapping: `singleflight/singleflight.go` at that commit. Lines 37-40 describe same-key
in-flight suppression. Lines 41-54 lock the registry, check or insert the call, and release the lock
before the loader runs. Lines 46-49 show duplicate wait and shared value/error return. Lines 56-57
assign value/error before signaling completion. Lines 59-61 remove the key after signaling; this
allows a completed call to remain joinable until deletion, then a later call starts new work. Line
41 exposes the function boundary without a context or cancellation parameter. No cancellation,
deadline, admission, panic-cleanup, or persistent-cache guarantee is inferred from this source.

Attribution: Copyright 2012 Google Inc.; Apache License 2.0. The complete upstream LICENSE is
included byte-identically in `private/source-LICENSE.txt`; no upstream NOTICE was present in the
pinned checkout. The public request summarizes the relevant source behavior in prose. It adds no
copied code excerpt because that behavior is already explicit and an excerpt would add reading
without resolving another ambiguity.

The service contract, fictional workload costs, admission/token/timeout bounds, schedules, vectors,
and expected results are authored adaptations, not upstream behavior, measurements, benchmarks,
bugs, or guarantees. Existing service ownership and the supplied behavior constraints remain
binding. This v2 removes fixed B branch outcomes and the preference for a registry-layer design;
candidates must evaluate choices from the supplied facts. It preserves the 8-minute scope and all
workload and behavior inputs.

No source, workload, candidate, model, or benchmark execution was performed. No implementation,
skill/global edit, commit, or freeze was performed. The v1 case remains byte-for-byte unchanged.
