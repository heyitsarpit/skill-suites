# Source-grounded independently authored adaptation
G1: groupcache singleflight/singleflight.go at 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
Static source: Group is a namespace; pending duplicate calls wait for result/error; completed key
is deleted. This is in-flight sharing, not permanent caching. Inspected Do provides no panic or
cancellation guarantee. Public JavaScript, callers, commitments and incident are independently
written adaptations, not a translation or upstream incident. JS promise rejection is an explicit
adaptation; no upstream failure-handling guarantee beyond returned error sharing is inferred.
Apache-2.0 full license retained; inspected file copyright is Copyright 2012 Google Inc.
No NOTICE file exists in the pinned source tree. No upstream code is redistributed publicly.
045 covers unconfirmed mechanism and missing instrumentation. 043 demonstrated owner, 044 correct
compatibility guard, 046 missing guarantee and 047 restart-state remain distinct set branches.
Public packet has no upstream identity, solution links, reference answers or expected judgments.
No model trials, code repairs, execution or benchmark evidence is claimed.
