# Source and adaptation

Source G1: https://github.com/golang/groupcache
Pin: 2c02b8208cf8c02a3e358cb1d9b60950647543fc. License: Apache-2.0.
Copyright 2012 Google Inc.; retain complete LICENSE and source-NOTICE.txt in this packet.
Static inspected paths: singleflight/singleflight.go:23-61; singleflight/singleflight_test.go:41-84.
Source installs a keyed flight, joins duplicates, shares original error, releases waiters and then
removes the entry. Release-before-delete permits brief joins to completed records. No tests ran.

This case independently authors a reduced metadata problem and two synthetic design proposals.
Atomic result publication plus retirement is a deliberate stricter adaptation of G1; it is not
claimed as the upstream algorithm. Diagnostics, eight summaries, checked numeric limits, role
method output and all vectors are authored adaptations. Public inputs contain no upstream code,
implementation URL, solution family pointer or private path. No source execution or model trial.

Distinct from keyed-load-retirement-003: that case creates a contract; this case compares complete
competing proposals and integrates diagnostic protocol with lifetime authority. No Spec required.
Correctness and verifiability apply. Work reduction concerns duplicate overlapping loads only.
Performance is N/A without measured targets. Root cause is N/A without a reproduced incident.
