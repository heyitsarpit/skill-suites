# Source facts and authored adaptation

G2: https://github.com/golang/groupcache at
2c02b8208cf8c02a3e358cb1d9b60950647543fc, local HEAD verified statically.
Inspected consistenthash/consistenthash.go: Add visits supplied keys/replicas, assigns collisions
through hashMap overwrite and sorts after each Add invocation; Get finds first >= coordinate and
wraps beyond the last. These facts motivate comparing immutable generation owners.
Source license is Apache-2.0; original consistenthash copyright is 2013 Google Inc.
Retained LICENSE is exact upstream bytes; source-NOTICE is authored attribution, not upstream text.
Exact source-path hashes live in the external snapshot. No source test or workload was executed.

Adaptations: immutable bulk builder, colon-separated tokens, validated uint32 coordinates,
last-write deduplication, null empty result and fresh deep-frozen snapshots. These are fixture
contracts, not assertions of upstream compatibility. Public prompt exposes no source name,
implementation, upstream links or private calibration. Source data and code are not redistributed
publicly. All supplied public code and private solutions are independently authored synthetic data.

The entire retained A/B/C run, models, IDs, root, seed label, timings and runtime receipts are
fictional calibration. They do not establish dispatch, runtime acceptance or model performance.
Static syntax/interface inspection and packet guards are separate authoring evidence.
Exact live/retained method bytes are pinned in method-pins.json. Conditional to-spec escalation
is pinned at entrypoint only; no contract gap occurs in par, so its downstream expansion is not
claimed. Setup lint is adapted explicitly to supplied scoped checks; repository lint is N/A.
Central source registration groupcache-2c02b82 already exists; new case registration belongs to
central coordinator after independent PASS. This author does not modify the global source lock.

Distinct from queue125: synchronous generation construction, hash collision arbitration, numeric
successor selection and immutable authority replace asynchronous slot/adoption/clear lifetimes.
Work review requires one bulk numeric sort; linear or binary lookups are both valid alternatives.
No benchmark, real model trial, workload execution or production repair is claimed.
