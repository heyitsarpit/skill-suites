# Independently verified source and method

G1 https://github.com/golang/groupcache, local evaluation-sources/groupcache.
Static Git HEAD independently verified2c02b8208cf8c02a3e358cb1d9b60950647543fc.
singleflight/singleflight.go: Do protects registry with mutex, duplicates wait on shared call,
loader runs outside lock, assigns val/err before Done, deletes key after Done; after removal no
persistent result reuse. Completed-before-delete joining is possible. No source cancellation,
deadline/admission/panic cleanup guarantee inferred. Full Apache-2.0 LICENSE copied byte-
identically;
Copyright2012 Google Inc. retained; no upstream NOTICE found. Snapshot pins source/license
bytes.
Registration groupcache-2c02b82 already exists; no central/global edits.

Adaptation: independently authored fictional service contracts, costs, immutable results,
admission/token/timeout bounds, schedules and expected vectors. These are not upstream
workloads,
observations, benchmarks, bugs or guarantees. Distinct fifth full-design case after010ring,
079queue,080Finder,081storage: shared-key concurrent work plus existing/no-overlap/insignificant
NO CHANGE and missing overlap evidence branches. Complete upfront workload/resource/lifetime
method, not a supplied optimization audit. Only static arithmetic/artifact checks performed.

Read design-for-performance and servers guide, design-for-verification, work-
reduction/lifecycle,
code-correctness, code-composition, prototype, testing-policy, benchmark-checklist and
keep-intent-aligned. Public report compiles their conditional duties; prototypes and
measurements
are future plans only. fix-root-causes N/A: no reproduced defect. Snapshot pins exact method
bytes.
No source/workload/candidate/model execution, trials, benchmarks, global/skill edits, commits,
memory writes or external messages. Own only this case and external review snapshot. Fresh
independent review required before freeze; current status ready, not reviewed or frozen.
