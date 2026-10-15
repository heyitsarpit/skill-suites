# Pinned independent source G2

Source https://github.com/golang/groupcache at 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
Local evaluation-sources/groupcache/consistenthash/consistenthash.go:28-43 ring/CRC32;
53-61 append every replica, last collision overwrite, once-per-Add sort;
65-80 first >=, wrap and empty. consistenthash_test.go:25-65 deterministic boundaries.
Apache-2.0 full source-LICENSE.txt; exact Copyright 2013 Google Inc. header in source-NOTICE.txt.
There is no upstream NOTICE; this is retained per-file attribution. G2 source remains independent
of the P2 queue case. This JavaScript is original adaptation, not copied upstream code.
Synthetic caller sorts after every node, although source Add already accepts a batch.
Unsigned JS positions and deterministic integer workload replace CRC32; semantics remain local.
Workload, target, receipts, worker identities and numbers are fictional calibration assumptions.
Method hillclimb/SKILL.md, references/experiment.md, benchmark-checklist, optimize-software and
coordination-policy inspected. Static source/identity/syntax/arithmetic only;
no workload or candidate,
source test, profile, benchmark or model trial executed. No settings edits or commits.
