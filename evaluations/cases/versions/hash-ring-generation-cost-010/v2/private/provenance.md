# Source provenance and adaptation boundaries

Source: https://github.com/golang/groupcache at
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`; local checkout
`evaluation-sources/groupcache`. The public excerpt is copied exactly from
`consistenthash/consistenthash.go` lines 1-15 and 28-80. The file SHA-256 is
`f63b94797aaccdcda10464ab4d839e44cbaa766b8056ca6457dbe6a55c400137`; the upstream
Apache-2.0 license is copied to public/source/LICENSE.txt and hashes to
`73ba74dfaa520b49a401b5d21459a8523a146f3b7518a833eea5efa85130bf68`.
Attribution in the code header is Copyright 2013 Google Inc.

The excerpt shows a sorted `[]int`, a position-owner map, replica registration, map
overwrite order, sorting after each Add call, first-greater-or-equal lookup, wrap, and the
empty sentinel. `Add` accepts multiple keys. It does not provide immutable publication,
failed-build retention, reader retirement, bounded coalescing, unsigned portability, or
the fictional workload and cost model. The task adapts positions to unsigned 32-bit values
and supplies those generation/lifecycle contracts independently.

The synthetic caller's repeated single-node calls are a workload pattern, not an upstream
API defect. Workload, fixtures, budgets, and every cost are authored assumptions, not
measurements. Static source/hash and packet checks only; no source test, product benchmark,
candidate trial, implementation, Spec, skill edit, or commit was performed.

The case assesses bounded performance design and work accounting. Root-cause diagnosis is
not applicable because no reproduced incident is supplied. A source fact must not be
inferred from fictional lifecycle rules, and model bytes must not be called measured Go
allocation sizes.
