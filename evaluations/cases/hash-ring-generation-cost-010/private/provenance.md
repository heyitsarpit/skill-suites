# Source provenance and adaptations

Source: https://github.com/golang/groupcache
Revision: 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
Cache: /Users/arpit/Developer/workflow/evaluation-sources/groupcache.
License: Apache-2.0; complete license copied to private/source-LICENSE.txt and snapshot-hashed.
Inspected consistenthash.go and consistenthash_test.go headers: Copyright 2013 Google Inc.
Their exact common license/copyright header is retained in private/source-NOTICE.txt.
This is an author-retained source header, not an upstream NOTICE file; none exists in the checkout.
Case003's distinct Copyright 2012 attribution and notice mapping remain unchanged in the registry.
consistenthash/consistenthash.go:28-43 defines sorted int positions, owner map, default CRC32.
Lines 53-61 append all replicas, overwrite colliding owners and sort once per Add call.
Lines 65-80 use first >=, wrap and empty sentinel. Add accepts batches already.
consistenthash/consistenthash_test.go:25-65 has deterministic hash boundary examples;
94-108 builds all buckets before timed lookup. Static inspection only; no benchmark/test ran.

Public prose, tables, fixtures, caller pattern, workload, ledger, budgets and reference answers
are independently authored. No original implementation or upstream solution is public.
Repeated single-node registration is synthetic caller usage, not a claimed source defect.
Unsigned 32-bit ordering replaces architecture-sensitive source hash-to-int conversion.
Nonempty IDs, immutable complete generations, publication/failure/retirement and coalescing rules
are explicit adaptations. Actual CRC32/input encoding are not required; fixture positions replace
hashing for public parity checks. Model map capacity is synthetic, not Go allocation evidence.
The source supplies the registration and lookup semantics only. No historical incident is claimed.
No source knowledge is needed. Private rubric obligations all bind public required items and
vectors. Performance/work reduction/verification apply; root cause is N/A and timing unavailable.
Scope is static artifact authoring; no implementation, Spec, execution, model trial or commit.
