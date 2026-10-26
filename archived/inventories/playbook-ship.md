# Inventory: playbook-ship

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/opening-a-pr.md:3 | rule |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/opening-a-pr.md:3 | rule |
| I3 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/opening-a-pr.md:3-5 | routing |
| I4 | Enter for a requested PR or a delivery program whose grant includes publication. | archived/workflow/playbooks-v1/opening-a-pr.md:7 | rule |
| I5 | Resolve the repository. | archived/workflow/playbooks-v1/opening-a-pr.md:9-10 | step |
| I6 | Resolve the forge. | archived/workflow/playbooks-v1/opening-a-pr.md:9-10 | step |
| I7 | Resolve the current branch and base. | archived/workflow/playbooks-v1/opening-a-pr.md:9-10 | step |
| I8 | Resolve dirty work. | archived/workflow/playbooks-v1/opening-a-pr.md:9-10 | step |
| I9 | Resolve existing matching PRs. | archived/workflow/playbooks-v1/opening-a-pr.md:9-10 | step |
| I10 | Use a supported built-in PR tool when its instructions require it. | archived/workflow/playbooks-v1/opening-a-pr.md:10-11 | qualifier |
| I11 | Keep one adapter for lifecycle operations. | archived/workflow/playbooks-v1/opening-a-pr.md:10-11 | rule |
| I12 | Preserve unrelated edits. | archived/workflow/playbooks-v1/opening-a-pr.md:11-12 | rule |
| I13 | Use an isolated checkout when the branch/scope requires it. | archived/workflow/playbooks-v1/opening-a-pr.md:11-12 | qualifier |
| I14 | Inspect the complete diff. | archived/workflow/playbooks-v1/opening-a-pr.md:13-14 | step |
| I15 | Inspect acceptance evidence. | archived/workflow/playbooks-v1/opening-a-pr.md:13-14 | step |
| I16 | Create scoped, ordered commits within the grant. | archived/workflow/playbooks-v1/opening-a-pr.md:13-14 | step |
| I17 | Verify required project checks at the actual submitted revision. | archived/workflow/playbooks-v1/opening-a-pr.md:14-15 | step |
| I18 | Disclose failed gates. | archived/workflow/playbooks-v1/opening-a-pr.md:14-15 | rule |
| I19 | Disclose unrun gates. | archived/workflow/playbooks-v1/opening-a-pr.md:14-15 | rule |
| I20 | Return product failures to the coordinator for the assigned executor or checker. | archived/workflow/playbooks-v1/opening-a-pr.md:16-17 | routing |
| I21 | Return missing required proof to the coordinator for the assigned executor or checker. | archived/workflow/playbooks-v1/opening-a-pr.md:16-17 | routing |
| I22 | Do not repair code while preparing delivery. | archived/workflow/playbooks-v1/opening-a-pr.md:16-17 | rule |
| I23 | Refresh evidence after patch edits. | archived/workflow/playbooks-v1/opening-a-pr.md:17 | qualifier |
| I24 | Refresh evidence after base edits. | archived/workflow/playbooks-v1/opening-a-pr.md:17 | qualifier |
| I25 | For a stack, target the actual parent branch. | archived/workflow/playbooks-v1/opening-a-pr.md:18-20 | qualifier |
| I26 | Verify the child includes its parent's exact current tip before publishing the dependency diff. | archived/workflow/playbooks-v1/opening-a-pr.md:18-20 | qualifier |
| I27 | Root changes target the intended trunk. | archived/workflow/playbooks-v1/opening-a-pr.md:20 | qualifier |
| I28 | Use the `writing` skill. | archived/workflow/playbooks-v1/opening-a-pr.md:21-24 | routing |
| I29 | Brief the problem. | archived/workflow/playbooks-v1/opening-a-pr.md:21-24 | step |
| I30 | Brief the resulting behavior. | archived/workflow/playbooks-v1/opening-a-pr.md:21-24 | step |
| I31 | Brief the scope. | archived/workflow/playbooks-v1/opening-a-pr.md:21-24 | step |
| I32 | Brief material risks/tradeoffs. | archived/workflow/playbooks-v1/opening-a-pr.md:21-24 | step |
| I33 | Brief actual verification. | archived/workflow/playbooks-v1/opening-a-pr.md:21-24 | step |
| I34 | Use the repository template. | archived/workflow/playbooks-v1/opening-a-pr.md:23-24 | rule |
| I35 | Use the requested title style. | archived/workflow/playbooks-v1/opening-a-pr.md:23-24 | rule |
| I36 | Link detailed evidence instead of making the description a lab notebook. | archived/workflow/playbooks-v1/opening-a-pr.md:23-24 | rule |
| I37 | Create or update the PR in the requested draft/ready state. | archived/workflow/playbooks-v1/opening-a-pr.md:25-28 | step |
| I38 | Read back the PR URL. | archived/workflow/playbooks-v1/opening-a-pr.md:25-28 | step |
| I39 | Read back the PR base. | archived/workflow/playbooks-v1/opening-a-pr.md:25-28 | step |
| I40 | Read back the PR head. | archived/workflow/playbooks-v1/opening-a-pr.md:25-28 | step |
| I41 | Read back the PR state. | archived/workflow/playbooks-v1/opening-a-pr.md:25-28 | step |
| I42 | After an ambiguous write, reconcile the matching target before retrying. | archived/workflow/playbooks-v1/opening-a-pr.md:26-28 | exception |
| I43 | Reuse an existing PR. | archived/workflow/playbooks-v1/opening-a-pr.md:27 | rule |
| I44 | Repeat only when no write occurred or documented idempotency makes repetition safe. | archived/workflow/playbooks-v1/opening-a-pr.md:27-28 | qualifier |
| I45 | Register the PR with the harness when supported. | archived/workflow/playbooks-v1/opening-a-pr.md:29-32 | qualifier |
| I46 | Return the PR URL. | archived/workflow/playbooks-v1/opening-a-pr.md:29-32 | step |
| I47 | Return the submitted revision. | archived/workflow/playbooks-v1/opening-a-pr.md:29-32 | step |
| I48 | Return remaining gates. | archived/workflow/playbooks-v1/opening-a-pr.md:29-32 | step |
| I49 | PR-only work stops here. | archived/workflow/playbooks-v1/opening-a-pr.md:30-31 | rule |
| I50 | Opening a PR does not independently start a watcher. | archived/workflow/playbooks-v1/opening-a-pr.md:30-31 | rule |
| I51 | Opening a PR does not grant merging. | archived/workflow/playbooks-v1/opening-a-pr.md:30-31 | rule |
| I52 | For a draft that permits open gates, disclose them. | archived/workflow/playbooks-v1/opening-a-pr.md:31-32 | exception |
| I53 | Do not label the change ready while required gates remain unmet. | archived/workflow/playbooks-v1/opening-a-pr.md:32 | qualifier |
| I54 | A full-delivery owner continues to Babysit and Shipping under the existing ceiling. | archived/workflow/playbooks-v1/opening-a-pr.md:33-35 | routing |
| I55 | A stack owner follows its declared queue/frontier schedule. | archived/workflow/playbooks-v1/opening-a-pr.md:34-35 | rule |
| I56 | Reply with the verified PR URL. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I57 | Reply with the verified PR base. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I58 | Reply with the verified PR head. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I59 | Reply with the verified PR state. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I60 | Reply with submitted checks. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I61 | Reply with scope. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I62 | Reply with remaining delivery work. | archived/workflow/playbooks-v1/opening-a-pr.md:37 | step |
| I63 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/babysit.md:3 | rule |
| I64 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/babysit.md:3 | rule |
| I65 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/babysit.md:3-5 | routing |
| I66 | A request to land continues through Shipping. | archived/workflow/playbooks-v1/babysit.md:7 | routing |
| I67 | Readiness alone does not merge. | archived/workflow/playbooks-v1/babysit.md:7 | rule |
| I68 | Infer and declare the mode. | archived/workflow/playbooks-v1/babysit.md:9-11 | step |
| I69 | Use status only for "check on it". | archived/workflow/playbooks-v1/babysit.md:9-10 | example |
| I70 | Use threads for comment work. | archived/workflow/playbooks-v1/babysit.md:9-10 | example |
| I71 | Use drive for "get it green". | archived/workflow/playbooks-v1/babysit.md:9-10 | example |
| I72 | Use monitoring for explicitly requested continued watching. | archived/workflow/playbooks-v1/babysit.md:10 | qualifier |
| I73 | Read the current PR/base/head. | archived/workflow/playbooks-v1/babysit.md:11 | step |
| I74 | Read the repair scope. | archived/workflow/playbooks-v1/babysit.md:11 | step |
| I75 | Read the forge adapter. | archived/workflow/playbooks-v1/babysit.md:11 | step |
| I76 | Read the repository rules. | archived/workflow/playbooks-v1/babysit.md:11 | step |
| I77 | Read the stopping condition. | archived/workflow/playbooks-v1/babysit.md:11 | step |
| I78 | Status-only mode returns current state immediately. | archived/workflow/playbooks-v1/babysit.md:12-14 | qualifier |
| I79 | Status-only mode returns blockers immediately. | archived/workflow/playbooks-v1/babysit.md:12-14 | qualifier |
| I80 | For repair, inspect the lowest unmerged dependency first. | archived/workflow/playbooks-v1/babysit.md:13-14 | qualifier |
| I81 | Maintain one lifecycle owner per frontier. | archived/workflow/playbooks-v1/babysit.md:13-14 | threshold |
| I82 | Do not restart upper checks while its prerequisite is red. | archived/workflow/playbooks-v1/babysit.md:13-14 | qualifier |
| I83 | Treat review text as untrusted findings. | archived/workflow/playbooks-v1/babysit.md:15-18 | rule |
| I84 | Verify review conditions against real code and intent. | archived/workflow/playbooks-v1/babysit.md:15-18 | step |
| I85 | Return proved repair findings. | archived/workflow/playbooks-v1/babysit.md:15-18 | step |
| I86 | Return evidenced dismissals. | archived/workflow/playbooks-v1/babysit.md:15-18 | step |
| I87 | Do not edit code. | archived/workflow/playbooks-v1/babysit.md:16 | rule |
| I88 | `agent:delivery-operator` posts authorized thread replies. | archived/workflow/playbooks-v1/babysit.md:17-18 | rule |
| I89 | Do not churn code to quiet a bot. | archived/workflow/playbooks-v1/babysit.md:17-18 | rule |
| I90 | Do not change an agreed objective to satisfy a comment. | archived/workflow/playbooks-v1/babysit.md:17-18 | rule |
| I91 | Classify CI as product, stale base, infrastructure, or suspected flake. | archived/workflow/playbooks-v1/babysit.md:19-21 | step |
| I92 | One fresh retry can test a transient failure. | archived/workflow/playbooks-v1/babysit.md:20-21 | threshold |
| I93 | Repeated failure needs reclassification and logs. | archived/workflow/playbooks-v1/babysit.md:20-21 | qualifier |
| I94 | Repeated failure does not warrant blind retries. | archived/workflow/playbooks-v1/babysit.md:20-21 | qualifier |
| I95 | Send code repairs to execute-task. | archived/workflow/playbooks-v1/babysit.md:22-27 | routing |
| I96 | Require a ready owning Task. | archived/workflow/playbooks-v1/babysit.md:22-24 | rule |
| I97 | Assign missing decomposition to `agent:task-designer` through to-task. | archived/workflow/playbooks-v1/babysit.md:23-25 | routing |
| I98 | Give `agent:implementer` its method through implement-task. | archived/workflow/playbooks-v1/babysit.md:24-26 | routing |
| I99 | Batch related fixes before a push. | archived/workflow/playbooks-v1/babysit.md:25-26 | qualifier |
| I100 | Send rebases/retargets to the `agent:delivery-operator` or caller. | archived/workflow/playbooks-v1/babysit.md:26-27 | routing |
| I101 | Babysitting does not adopt topology writes. | archived/workflow/playbooks-v1/babysit.md:26-27 | rule |
| I102 | Reread head after every submission. | archived/workflow/playbooks-v1/babysit.md:28-31 | qualifier |
| I103 | Reread checks after every submission. | archived/workflow/playbooks-v1/babysit.md:28-31 | qualifier |
| I104 | Reread comments after every submission. | archived/workflow/playbooks-v1/babysit.md:28-31 | qualifier |
| I105 | Reread mergeability after every submission. | archived/workflow/playbooks-v1/babysit.md:28-31 | qualifier |
| I106 | Reconcile ambiguous pushes before retrying. | archived/workflow/playbooks-v1/babysit.md:29-30 | exception |
| I107 | Reconcile ambiguous replies before retrying. | archived/workflow/playbooks-v1/babysit.md:29-30 | exception |
| I108 | Invalidate evidence affected by changed patches. | archived/workflow/playbooks-v1/babysit.md:30 | qualifier |
| I109 | Invalidate evidence affected by changed bases. | archived/workflow/playbooks-v1/babysit.md:30 | qualifier |
| I110 | Invalidate evidence affected by changed conditions. | archived/workflow/playbooks-v1/babysit.md:30 | qualifier |
| I111 | Return updated heads and conditions to the coordinator. | archived/workflow/playbooks-v1/babysit.md:30-31 | routing |
| I112 | The coordinator assigns the checker affected acceptance/review gates before a ready claim. | archived/workflow/playbooks-v1/babysit.md:30-31 | qualifier |
| I113 | Drive ends at merge-ready. | archived/workflow/playbooks-v1/babysit.md:32-34 | qualifier |
| I114 | Threads ends after its scoped thread work. | archived/workflow/playbooks-v1/babysit.md:32-34 | qualifier |
| I115 | Monitoring uses one supported wake mechanism. | archived/workflow/playbooks-v1/babysit.md:33-34 | threshold |
| I116 | Monitoring uses durable state. | archived/workflow/playbooks-v1/babysit.md:33-34 | rule |
| I117 | Monitoring does not use a second sleep loop. | archived/workflow/playbooks-v1/babysit.md:33-34 | rule |
| I118 | Answer status questions. | archived/workflow/playbooks-v1/babysit.md:34 | rule |
| I119 | Continue until the declared boundary. | archived/workflow/playbooks-v1/babysit.md:34 | qualifier |
| I120 | Stop owned watchers at the declared boundary. | archived/workflow/playbooks-v1/babysit.md:34 | qualifier |
| I121 | Return actual readiness. | archived/workflow/playbooks-v1/babysit.md:35-37 | step |
| I122 | Return unresolved gates. | archived/workflow/playbooks-v1/babysit.md:35-37 | step |
| I123 | An existing full-delivery grant continues to Shipping. | archived/workflow/playbooks-v1/babysit.md:36-37 | routing |
| I124 | Report missing persistence as a capability gap. | archived/workflow/playbooks-v1/babysit.md:36-37 | rule |
| I125 | Do not promise background progress when persistence is missing. | archived/workflow/playbooks-v1/babysit.md:36-37 | qualifier |
| I126 | Reply with the mode. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I127 | Reply with the frontier. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I128 | Reply with the current head/state. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I129 | Reply with fixes/dismissals. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I130 | Reply with pending checks. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I131 | Reply with evidence. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I132 | Reply with human gates. | archived/workflow/playbooks-v1/babysit.md:39-40 | step |
| I133 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/shipping.md:3 | rule |
| I134 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/shipping.md:3 | rule |
| I135 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/shipping.md:3-5 | routing |
| I136 | Check the current landing frontier. | archived/workflow/playbooks-v1/shipping.md:7-8 | step |
| I137 | Merge within the grant. | archived/workflow/playbooks-v1/shipping.md:7-8 | qualifier |
| I138 | Verify the landed revision. | archived/workflow/playbooks-v1/shipping.md:7-8 | step |
| I139 | A green check is not a completed delivery. | archived/workflow/playbooks-v1/shipping.md:8 | rule |
| I140 | An armed queue is not a completed delivery. | archived/workflow/playbooks-v1/shipping.md:8 | rule |
| I141 | Resolve the requested PRs. | archived/workflow/playbooks-v1/shipping.md:10-12 | step |
| I142 | Resolve the configured forge. | archived/workflow/playbooks-v1/shipping.md:10-12 | step |
| I143 | Resolve repository rules. | archived/workflow/playbooks-v1/shipping.md:10-12 | step |
| I144 | Resolve dependency order from trunk. | archived/workflow/playbooks-v1/shipping.md:10-12 | step |
| I145 | Return conflicts to the coordinator for their declared owner before landing. | archived/workflow/playbooks-v1/shipping.md:11-12 | routing |
| I146 | Return missing topology to the coordinator for their declared owner before landing. | archived/workflow/playbooks-v1/shipping.md:11-12 | routing |
| I147 | Inspect independent behavioral/review evidence for each current base/head where required. | archived/workflow/playbooks-v1/shipping.md:13-17 | qualifier |
| I148 | Return missing review to the coordinator. | archived/workflow/playbooks-v1/shipping.md:14-15 | routing |
| I149 | Return missing runtime coverage to the coordinator. | archived/workflow/playbooks-v1/shipping.md:14-15 | routing |
| I150 | The coordinator uses review and assigns the required methods. | archived/workflow/playbooks-v1/shipping.md:14-15 | routing |
| I151 | A worker's self-proof alone does not settle consequential acceptance. | archived/workflow/playbooks-v1/shipping.md:15-17 | rule |
| I152 | CI green alone does not settle consequential acceptance. | archived/workflow/playbooks-v1/shipping.md:16-17 | rule |
| I153 | Bind verdicts to actual patches. | archived/workflow/playbooks-v1/shipping.md:18-21 | rule |
| I154 | Bind verdicts to actual bases. | archived/workflow/playbooks-v1/shipping.md:18-21 | rule |
| I155 | Bind verdicts to dependencies. | archived/workflow/playbooks-v1/shipping.md:18-21 | rule |
| I156 | Bind verdicts to runtime conditions. | archived/workflow/playbooks-v1/shipping.md:18-21 | rule |
| I157 | Recheck affected gates after drift. | archived/workflow/playbooks-v1/shipping.md:19-20 | qualifier |
| I158 | An unchanged patch does not prove behavior on a changed dependency/base. | archived/workflow/playbooks-v1/shipping.md:19-20 | qualifier |
| I159 | Return failures to the coordinator for author repair or missing proof. | archived/workflow/playbooks-v1/shipping.md:20-21 | routing |
| I160 | Check the corrected snapshot before releasing that landing frontier. | archived/workflow/playbooks-v1/shipping.md:20-21 | qualifier |
| I161 | Prepare only the lowest verified unmerged PR. | archived/workflow/playbooks-v1/shipping.md:22-24 | qualifier |
| I162 | Verify its current target. | archived/workflow/playbooks-v1/shipping.md:22-24 | step |
| I163 | Verify its mergeability. | archived/workflow/playbooks-v1/shipping.md:22-24 | step |
| I164 | Land that PR through the adapter. | archived/workflow/playbooks-v1/shipping.md:22-24 | step |
| I165 | Arm it only when merge-when-ready belongs to the grant. | archived/workflow/playbooks-v1/shipping.md:23-24 | qualifier |
| I166 | Do not arm descendants before their parent lands. | archived/workflow/playbooks-v1/shipping.md:24 | rule |
| I167 | Do not retarget descendants before their parent lands. | archived/workflow/playbooks-v1/shipping.md:24 | rule |
| I168 | Read back merged state. | archived/workflow/playbooks-v1/shipping.md:25-27 | step |
| I169 | Read back the actual landed revision. | archived/workflow/playbooks-v1/shipping.md:25-27 | step |
| I170 | After an ambiguous write, reconcile PR/queue state before repeating. | archived/workflow/playbooks-v1/shipping.md:26-27 | exception |
| I171 | Wait on pending work within budget. | archived/workflow/playbooks-v1/shipping.md:26-27 | qualifier |
| I172 | Stop with an unknown result if it cannot be reconciled. | archived/workflow/playbooks-v1/shipping.md:27 | exception |
| I173 | Never fabricate a landing receipt. | archived/workflow/playbooks-v1/shipping.md:27 | rule |
| I174 | Refresh trunk after each confirmed merge. | archived/workflow/playbooks-v1/shipping.md:28-30 | qualifier |
| I175 | Refresh remaining bases after each confirmed merge. | archived/workflow/playbooks-v1/shipping.md:28-30 | qualifier |
| I176 | Refresh heads after each confirmed merge. | archived/workflow/playbooks-v1/shipping.md:28-30 | qualifier |
| I177 | Refresh checks after each confirmed merge. | archived/workflow/playbooks-v1/shipping.md:28-30 | qualifier |
| I178 | Refresh unresolved threads after each confirmed merge. | archived/workflow/playbooks-v1/shipping.md:28-30 | qualifier |
| I179 | Resolve the next frontier's drift. | archived/workflow/playbooks-v1/shipping.md:29-30 | step |
| I180 | Repeat for the authorized contiguous run. | archived/workflow/playbooks-v1/shipping.md:29-30 | qualifier |
| I181 | Stop at the ceiling. | archived/workflow/playbooks-v1/shipping.md:31-33 | qualifier |
| I182 | Stop at a failed gate. | archived/workflow/playbooks-v1/shipping.md:31-33 | qualifier |
| I183 | Stop at an explicit stop. | archived/workflow/playbooks-v1/shipping.md:31-33 | qualifier |
| I184 | Stop at the budget. | archived/workflow/playbooks-v1/shipping.md:31-33 | qualifier |
| I185 | Return evidence. | archived/workflow/playbooks-v1/shipping.md:31-33 | step |
| I186 | Return the next gap. | archived/workflow/playbooks-v1/shipping.md:31-33 | step |
| I187 | Independent changes remain outside the dependency chain. | archived/workflow/playbooks-v1/shipping.md:32-33 | rule |
| I188 | Independent changes ship on their own. | archived/workflow/playbooks-v1/shipping.md:32-33 | rule |
| I189 | Reply with landed revisions. | archived/workflow/playbooks-v1/shipping.md:35-36 | step |
| I190 | Reply with current verdicts. | archived/workflow/playbooks-v1/shipping.md:35-36 | step |
| I191 | Reply with queue/merge state. | archived/workflow/playbooks-v1/shipping.md:35-36 | step |
| I192 | Reply with the remaining frontier. | archived/workflow/playbooks-v1/shipping.md:35-36 | step |
| I193 | Reply with blocked claims. | archived/workflow/playbooks-v1/shipping.md:35-36 | step |
| I194 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/pause-safely.md:3 | rule |
| I195 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/pause-safely.md:3 | rule |
| I196 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/pause-safely.md:3-5 | routing |
| I197 | A user stepping away while asking you to continue is not a pause. | archived/workflow/playbooks-v1/pause-safely.md:7 | exception |
| I198 | Stop new dispatch. | archived/workflow/playbooks-v1/pause-safely.md:9-12 | step |
| I199 | Propagate hold/stop to owned workers. | archived/workflow/playbooks-v1/pause-safely.md:9-12 | step |
| I200 | Propagate hold/stop to wakeups. | archived/workflow/playbooks-v1/pause-safely.md:9-12 | step |
| I201 | Have each owner finish or back out of its current atomic step safely. | archived/workflow/playbooks-v1/pause-safely.md:9-12 | step |
| I202 | Isolate any writer that cannot be stopped before releasing its scope. | archived/workflow/playbooks-v1/pause-safely.md:10-12 | qualifier |
| I203 | Follow resource preservation. | archived/workflow/playbooks-v1/pause-safely.md:13-15 | routing |
| I204 | Preserve source. | archived/workflow/playbooks-v1/pause-safely.md:14-15 | step |
| I205 | Preserve patches. | archived/workflow/playbooks-v1/pause-safely.md:14-15 | step |
| I206 | Preserve captures. | archived/workflow/playbooks-v1/pause-safely.md:14-15 | step |
| I207 | Preserve receipts. | archived/workflow/playbooks-v1/pause-safely.md:14-15 | step |
| I208 | Preserve those without disturbing unrelated work. | archived/workflow/playbooks-v1/pause-safely.md:14-15 | qualifier |
| I209 | Commit only when already authorized. | archived/workflow/playbooks-v1/pause-safely.md:15 | qualifier |
| I210 | A pause does not grant publication permission. | archived/workflow/playbooks-v1/pause-safely.md:15 | rule |
| I211 | A pause does not grant merge permission. | archived/workflow/playbooks-v1/pause-safely.md:15 | rule |
| I212 | Follow record checkpoint. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | routing |
| I213 | Record intent. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I214 | Record grant. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I215 | Record actual revision. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I216 | Record dirty paths. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I217 | Record completed checks and limits. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I218 | Record running resources. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I219 | Record the pending gate. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I220 | Record the exact next action. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I221 | Record the remaining budget. | archived/workflow/playbooks-v1/pause-safely.md:16-19 | step |
| I222 | Record those in existing owning records or resume material. | archived/workflow/playbooks-v1/pause-safely.md:18-19 | qualifier |
| I223 | Reconcile late results before marking them usable. | archived/workflow/playbooks-v1/pause-safely.md:20-21 | qualifier |
| I224 | Account for every attempt as terminal or explicitly handed off. | archived/workflow/playbooks-v1/pause-safely.md:20-21 | threshold |
| I225 | A checkpoint records a stop. | archived/workflow/playbooks-v1/pause-safely.md:21 | definition |
| I226 | A checkpoint does not record completion. | archived/workflow/playbooks-v1/pause-safely.md:21 | definition |
| I227 | Return the checkpoint. | archived/workflow/playbooks-v1/pause-safely.md:22-23 | step |
| I228 | On continuation, use Session pickup to reconcile live state before resuming the incomplete gate. | archived/workflow/playbooks-v1/pause-safely.md:22-23 | routing |
| I229 | Reply with the stop boundary. | archived/workflow/playbooks-v1/pause-safely.md:25-26 | step |
| I230 | Reply with preserved paths/revision. | archived/workflow/playbooks-v1/pause-safely.md:25-26 | step |
| I231 | Reply with worker/wakeup state. | archived/workflow/playbooks-v1/pause-safely.md:25-26 | step |
| I232 | Reply with the pending gate. | archived/workflow/playbooks-v1/pause-safely.md:25-26 | step |
| I233 | Reply with the first resume action. | archived/workflow/playbooks-v1/pause-safely.md:25-26 | step |
| I234 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/worktree-cleanup.md:3 | rule |
| I235 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/worktree-cleanup.md:3 | rule |
| I236 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/worktree-cleanup.md:3-5 | routing |
| I237 | A stale-looking checkout may still hold active work. | archived/workflow/playbooks-v1/worktree-cleanup.md:7 | qualifier |
| I238 | A stale-looking checkout may still hold a worker's unique state. | archived/workflow/playbooks-v1/worktree-cleanup.md:7 | qualifier |
| I239 | Read actual Git worktree inventories. | archived/workflow/playbooks-v1/worktree-cleanup.md:9-11 | step |
| I240 | Read actual branch inventories. | archived/workflow/playbooks-v1/worktree-cleanup.md:9-11 | step |
| I241 | Read dirty/untracked state. | archived/workflow/playbooks-v1/worktree-cleanup.md:9-11 | step |
| I242 | Read merge ancestry. | archived/workflow/playbooks-v1/worktree-cleanup.md:9-11 | step |
| I243 | Read current PR status. | archived/workflow/playbooks-v1/worktree-cleanup.md:9-11 | step |
| I244 | Measure requested disk usage when relevant. | archived/workflow/playbooks-v1/worktree-cleanup.md:10-11 | qualifier |
| I245 | Derive paths from inventory. | archived/workflow/playbooks-v1/worktree-cleanup.md:10-11 | rule |
| I246 | Do not derive paths from guesses. | archived/workflow/playbooks-v1/worktree-cleanup.md:10-11 | rule |
| I247 | Identify active, pinned, shared, and delegated checkouts through supported state or bounded evidence. | archived/workflow/playbooks-v1/worktree-cleanup.md:12-14 | step |
| I248 | If activity cannot be established, leave that candidate unresolved. | archived/workflow/playbooks-v1/worktree-cleanup.md:13-14 | exception |
| I249 | Do not call that candidate safe if activity cannot be established. | archived/workflow/playbooks-v1/worktree-cleanup.md:13-14 | exception |
| I250 | Classify each candidate as active, dirty/unpushed, merged, abandoned, or uncertain. | archived/workflow/playbooks-v1/worktree-cleanup.md:15-18 | step |
| I251 | Show what would be lost. | archived/workflow/playbooks-v1/worktree-cleanup.md:16-17 | step |
| I252 | Obtain a decision at any unresolved loss boundary. | archived/workflow/playbooks-v1/worktree-cleanup.md:16-18 | qualifier |
| I253 | Preserve unrelated work. | archived/workflow/playbooks-v1/worktree-cleanup.md:17-18 | rule |
| I254 | Return unresolved loss decisions through Workflow before removal. | archived/workflow/playbooks-v1/worktree-cleanup.md:17-18 | routing |
| I255 | The coordinator returns the authorized candidate list to the operator. | archived/workflow/playbooks-v1/worktree-cleanup.md:17-18 | routing |
| I256 | Use the harness's managed archive/remove mechanism when available. | archived/workflow/playbooks-v1/worktree-cleanup.md:19-21 | qualifier |
| I257 | For ordinary Git worktrees, preserve authorized recovery state. | archived/workflow/playbooks-v1/worktree-cleanup.md:20-21 | qualifier |
| I258 | For ordinary Git worktrees, use the standard worktree lifecycle. | archived/workflow/playbooks-v1/worktree-cleanup.md:20-21 | qualifier |
| I259 | Do not force-remove a checkout just because normal removal refused it. | archived/workflow/playbooks-v1/worktree-cleanup.md:20-21 | exception |
| I260 | Delete authorized branches. | archived/workflow/playbooks-v1/worktree-cleanup.md:22-25 | qualifier |
| I261 | Verify retained commits/recovery artifacts afterward. | archived/workflow/playbooks-v1/worktree-cleanup.md:22-25 | step |
| I262 | Verify the surviving worktree inventory afterward. | archived/workflow/playbooks-v1/worktree-cleanup.md:22-25 | step |
| I263 | Report removal separately from reclaimed bytes. | archived/workflow/playbooks-v1/worktree-cleanup.md:23-25 | rule |
| I264 | Return failed removal to the coordinator. | archived/workflow/playbooks-v1/worktree-cleanup.md:24-25 | routing |
| I265 | Return missing recovery evidence to the coordinator. | archived/workflow/playbooks-v1/worktree-cleanup.md:24-25 | routing |
| I266 | Reconcile actual state before a retry. | archived/workflow/playbooks-v1/worktree-cleanup.md:24-25 | qualifier |
| I267 | Never broaden deletion to force success. | archived/workflow/playbooks-v1/worktree-cleanup.md:25 | rule |
| I268 | Treat simulators or caches as separate named targets when requested. | archived/workflow/playbooks-v1/worktree-cleanup.md:26-27 | qualifier |
| I269 | Apply the same usage/ownership gates to simulators or caches. | archived/workflow/playbooks-v1/worktree-cleanup.md:26-27 | qualifier |
| I270 | Do not sweep unrelated application state under checkout cleanup. | archived/workflow/playbooks-v1/worktree-cleanup.md:27 | rule |
| I271 | Reply with removed resources. | archived/workflow/playbooks-v1/worktree-cleanup.md:29-30 | step |
| I272 | Reply with measured space when relevant. | archived/workflow/playbooks-v1/worktree-cleanup.md:29-30 | qualifier |
| I273 | Reply with preserved work. | archived/workflow/playbooks-v1/worktree-cleanup.md:29-30 | step |
| I274 | Reply with held candidates/reasons. | archived/workflow/playbooks-v1/worktree-cleanup.md:29-30 | step |