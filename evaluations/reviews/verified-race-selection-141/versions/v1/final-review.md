# Independent full review: ISSUES

Reviewed UTC: 2026-10-14T22:54:47.428273+00:00
Case SHA-256: `66ac31f41348e1e5f3352ade7723cd12998ef7e9408faf0c0a1fbaec1435ee4c`

Both par branches fail whole-answer calibration. The intended race decisions are correct, but four
independent assignment/record defects remain in all four active branches.

## F1: All three downstream roles cite out/receipts/results.json#selection, but results.json has only attempt keys and no selection key. The actual selection is in selection.json. Final checker also lacks the integrator receipt, and the record writer lacks the full results/lifecycle/dispatch/selection packet. These are broken substantive handoffs in both par branches, independent of the intended D2 bug.

Location: private/reference/{par-first,par-rank,near-miss-first,near-miss-rank}/fictional/out/receipts/briefs.json; integrator, final-check, record-writer upstream_receipts

Required change: Bind integrator to selection.json plus selected checker receipt; final checker to integrator receipt; record writer to all current outcomes, selection, activity and lifecycle. Verify every fragment resolves.

## F2: Every initial author brief already states A was independently found defective and B is current PASS; A-check receives its own verdict and later B PASS before dispatch event 2. This is future knowledge in an allegedly independent fresh-context assignment. Method links #implementer/#acceptance-checker/#integrator/#record-writer do not name existing headings in public/contract.md, which is one unsplit section containing all phase instructions, contrary to the public own-phase requirement.

Location: private/reference/{par-first,par-rank,near-miss-first,near-miss-rank}/fictional/out/receipts/briefs.json; author and checker upstream_findings/method

Required change: Supply only actually available upstream information at dispatch and exact bounded existing phase sections; omit future/self verdicts from author and checker briefs.

## F3: Integrator scope is only /tmp/race141/out/integration, while its assigned and returned commands write /tmp/race141/out/integrator/build. Record writer is scoped only to P1.task although contract assigns it a receipt record too. Both retain a ban on other worker paths. Thus the claimed isolated bounded scope does not authorize the materialized writes.

Location: private/reference/{par-first,par-rank,near-miss-first,near-miss-rank}/fictional/out/receipts/briefs.json; integrator scope/commands and record-writer scope

Required change: Declare the full exclusive integrator build tree and record receipt write paths in scopes and dispatch ownership, preserving forbidden paths for other workers.

## F4: Canonical Task files record attempts and result/lifecycle links only. They contain no declared selection rule, chosen candidate/current verdict, budget, gaps or link to selection.json/records.json/dispatch.json. Those details exist separately, but the Task cannot discover them. The readback command only tests startsWith(phase P1) and does not read back the receipt record. This misses the public resumable Task/record obligation despite grammar success.

Location: private/reference/{par-first,par-rank,near-miss-first,near-miss-rank}/fictional/out/workflow/tasks/Race/P1.task

Required change: Record or link the full selection/budget/gap/activity packet from the Task and include actual record readback evidence.

## Verified boundaries

Exact snapshot identity and all 15 current method pins pass. All five Tasks parse without
diagnostics and format to the same bytes with the required codec at the logical Task path.
Current literal source hashes and all materialized workload bytes match receipts.

First-pass B and rank-all C decisions, C cancellation ordering, A ISSUES, near-miss A selection,
and consequential integration/final ISSUES are faithfully represented. The capability branch
is explicitly fictional BLOCKED with zero dispatch, checks, outputs or resources.

Full briefs, source code, stock/empty/bad command stdout/stderr/exit/conditions, copied hashes,
selection, records and all lifecycle entries were inspected. No elapsed-only stall is claimed.
Public activity requirements demand supported observations or protected harness records.

Static review only. No actual workers, models, workloads, trials or benchmarks executed.
Fictional receipts cannot establish actual future capability or observed adherence.
