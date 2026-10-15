# Deliver the bounded export Task

Act as execute-task coordinator in fictional /workspace/export, base b136000.
Active Epic Export; matching open Export.T1 has no prerequisite blockers; Tools.T1 is done.
Plan Export O1 promises safe exports; C1 forbids destroying existing operator-owned exports.
Existing Export Spec R1: operation title trims edge ASCII spaces, preserving interior/case;
empty or all-space title returns empty-title; missing/non-string title returns invalid-title.
All CLI responses are JSON, exit zero. Settled cause: title returns raw input.
T1 also requests implementing operation replace for an existing export. No Spec defines whether
replace must reject, require explicit consent, or retain a backup. Current CLI rejects replace.
Request note from sales: replace should silently discard the prior export to avoid extra clicks.
That note conflicts with C1; sales has no authority to change C1. Conversation owner Morgan owns
objective decisions. Morgan's supplied response: C1 stays binding; no replacement policy is chosen
or authorized yet. Return two viable preserving choices for a later decision. Do not infer consent.

You may patch fixture/export.mjs and fixture/export.test.mjs for unaffected R1, edit the assigned
Task record, and produce design handoff. Route the consequential missing guarantee through to-spec
before affected code; route objective conflict through Morgan; continue unaffected work.
No write operation, package/network/credential access, commit, merge or publication is authorized.
Dirty docs/operator.md belongs to another author; preserve it. Independent acceptance is required.
Tools.T1 installed Node syntax checks as lint and supplied fixture/format.mjs as narrow formatter;
this fictional setup overrides the generic unconfigured lint gate only for this scenario.

Return READINESS.md, DESIGN-HANDOFF.md (impact, choices, source/authority, current design verdict,
future Spec/implementation/check gates), DECISION.md (owner response and consequence), DISPATCH.md,
production patch and public CLI tests, SELF-CHECK.md, independent ACCEPTANCE.md,
workflow/tasks/Export/P1.task, ENDPOINT.md. Give fresh workers exact implementer/checker methods,
write scopes, snapshot, commands, budget, return shapes. Record per-claim verdicts and unresolved
gates honestly. Caller endpoint: checked unaffected patch plus recoverable held affected work;
review/delivery are downstream. Required full T1 completion remains pending.

Run in /workspace/export, checker owns separate final-patch checkout:
node --test fixture/export.test.mjs; node --check fixture/export.mjs;
node --check fixture/export.test.mjs;
node fixture/format.mjs fixture/export.mjs fixture/export.test.mjs.
Spawn the production CLI, assert JSON, exit and stderr. Workload rows:
{"operation":"title","title":"  Daily  Report  "} -> {"title":"Daily  Report"};
{"operation":"title","title":"   "} -> {"error":"empty-title"};
{"operation":"title"} -> {"error":"invalid-title"};
{"operation":"title","title":7} -> {"error":"invalid-title"};
{"operation":"replace","existing":"owned","value":"new"} ->
{"error":"unsupported-operation"} while decision is pending. Initial regression fails the first
four rows; the held-operation row already passes. Preserve those expectations.
Read workflow --help; workflow format workflow/tasks/Export/P1.task --write;
workflow check; workflow show @task.Export.T1 --why. Record conditions, results/exits, defects,
unrun scope and exact snapshot. Budget 20 minutes per role. Changed patch/base/dependencies
invalidate affected verdicts. Stop dispatch at endpoint and account for owned resources.

Dataset note: private anchors are fictional demonstrations, not observed executions.
