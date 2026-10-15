# Provenance and adaptation

M1: mitt/src/index.ts at 6b41670516ed8e8b738612f60491995470aa63b3.
https://github.com/developit/mitt. MIT, Copyright (c) 2021 Jason Miller.
Full notice copied privately. Static source inspection: typed handlers snapshot before their
callbacks; wildcard handlers are retrieved and snapshot after typed callbacks finish.
This is phase-local selection, not one global emit snapshot. No upstream bug is claimed.

Public bus, dashboard, reviewed golden test, request and history are independently authored
fictional adaptations. No upstream implementation excerpt or private source clone is public.
Emitter structure models the source semantics but uses independent naming and composition.
Method primary branch: assess/retain adequate existing behavior regression, valid no-new-test.
Other set branches: 048 held gates; 049 fuzz/golden; 051 decoder/dependency limits;
052 failure-path authority. Different tests or input labels alone do not establish differentiation.
Actual source/fixture/candidate/model/harness/workload execution and benchmarks are all unrun.
Lens applicability: verifiability yes; performance N/A; root-cause repair N/A; work reduction
applies only to avoiding duplicate maintenance, with no measured speed claim.
