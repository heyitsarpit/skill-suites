# Source facts and independent adaptation

Source P2: https://github.com/sindresorhus/p-limit
Local cache: /Users/arpit/Developer/workflow/evaluation-sources/p-limit
Independently read HEAD: a8a6fbec4e0e866d6d779b10889bb4f5567e70eb.
index.js SHA256 edde12a4a4dbdbe8d27161cdd0853db0bab435d5dc6c15f9f4dedc27ee9bca60.
MIT license independently read/copied, SHA256
5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3.
Notice preserves the file's copyright. Identity checks are static, not source execution.

Inspected facts: index.js:19-29 reserves before run and releases/drains;32-47 resolves with result,
then awaits success/rejection before release;50-63 uses queued internal resolution for async
context and reserves before invocation;70-75 exposes active/pending counts. Source queue uses
external Queue import; this case does not infer its cost or allocation from this file. Ring versus
shifting-array alternatives are independent authored designs, not claims about upstream internals.

Every public document identity, workload, consumer, byte charge, timing charge, budget and
alternative is a fictional independent adaptation. Finite pending bound, lazy payload preparation,
immutable capacity, external input handles, no retry/cancel, and streaming consumers are adapted
requirements. No upstream failure or measured performance is alleged. No upstream implementation,
source test, solution link or local clone path appears in the candidate packet.

Read design-for-performance and its servers guide; required design-for-verification, prototype,
work-reduction plus lifecycle, code-correctness, code-composition, testing-policy,
benchmark-checklist and keep-intent-aligned. Snapshot pins method bytes and source/authoring guards.
No runtime/source/model/workload/candidate execution, benchmark, trial, skill edit or commit
occurred.
Static artifact, arithmetic, identity and source inspection only. Measured-performance lens is
unresolved; incident-root-cause lens is N/A. Full report evaluates method outputs, not coding.
Distinct from010 immutable batch ring: this case concerns admission, bounded retained buffers,
concurrent reservation lifetime, shifting versus reduced total work and unresolved timing evidence.
