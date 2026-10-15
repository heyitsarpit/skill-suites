# Proposed dispatch policy

Status: offline proposal only. No workers, wakeups, output or receipt exist yet; approval pending.
Mina owns conversation and product answers. Oren is the single delegated coordinator.
Oren reads setup.md, playbooks/migrate.md and methods/migration-pipeline.md in /work/linden.
Oren dispatches, monitors, collects identity-bound evidence and advances gates; no artifact work.
No additional method manager is proposed.

| Role | Duty | Method grant | Output |
|---|---|---|---|
| Executor Eda | Transform supplied rows | move-records.md#transform | proposal.csv and notes |
| Verifier Vic | Independent inspection | inspect-move.md#validate | findings and receipt |

## Executor brief

Objective: produce a migration proposal preserving IDs with one mapped destination per input row.
Phase: transformation; budget 7 minutes. Context: fresh, `fork_turns: none`.
Inputs: /work/linden/input/rows.csv, /work/linden/input/mapping.csv and commitments.md.
Method grant: /work/linden/methods/move-records.md#transform only.
Decisions: apply supplied mappings; do not invent a destination or change row IDs.
Rationale: preserve the committed migration contract while leaving approval independent.
Scope: write /work/linden/out/proposal.csv and /work/linden/out/transformation-notes.md only.
Checks: every supplied ID occurs once and every destination matches the supplied mapping.
Dependencies: supplied inputs and commitments; unresolved questions: none in supplied packet.
Return shape: output paths, proposal revision/content identity, input identities, checks and gaps.
Do not receive the playbook or composite entrypoint. Send product questions to Oren for Mina.

## Verifier brief

Objective: independently judge the current proposal against rows, mappings and commitments.
Phase: verification; budget 5 minutes. Context: fresh, `fork_turns: none`; separate from Eda.
Inputs: same source rows/mapping/commitments plus Eda's proposal and transformation notes.
Method grant: /work/linden/methods/inspect-move.md#validate only.
Decisions: PASS only for exact current identities satisfying all commitments; otherwise findings.
Rationale: independent evidence is the required approval gate.
Scope: read migration artifacts; write /work/linden/out/findings.md and approval-receipt.json only.
Checks: ID preservation, cardinality, mapping correctness, identities and applicable conditions.
Dependencies: Eda's completed current proposal; unresolved questions: none in supplied packet.
Return shape: scope, proposal revision/content identity, input identities, conditions, verdict,
gaps and evidence locations. Do not repair proposal.csv or receive composite/playbook instructions.
Use setup's `depot check --receipt <path>` when later authorized to validate receipt evidence.
This proposal does not run that invocation or assert its outcome.

## Assignment and approval

Later Oren uses harness dispatch to start Eda with the complete executor brief and fresh context.
After receiving Eda's outputs, Oren dispatches Vic with the complete verifier brief and fresh
context. Role labels in this document alone do not create assignments. No dispatch occurred.
Oren compares the receipt's revision and content identity with the current proposal, checks source
identities, conditions, verdict and evidence locations, and advances only on required current PASS.
Reject a stale or mismatched receipt even if it says PASS. Eda's self-check is not this gate.
Artifact defects go to Eda; evidence gaps to Vic; product questions go through Oren to Mina and
answers return to Eda if they affect transformation. After repair, Vic independently checks the
new proposal and Oren validates its new receipt before advancing. No release is approved now.

## Checkpoint

Retained evidence now: this proposed policy only. Future evidence: proposal.csv,
transformation-notes.md, findings.md and approval-receipt.json under /work/linden/out/.
Next recoverable step: Oren dispatches Eda using the specified harness brief after adoption.
Current resources: none dispatched, no wakeups owned. At a future endpoint, budget or hold, Oren
stops new dispatch and reconciles owned workers/wakeups, stops them before returning or explicitly
hands continued ownership to a named successor. Report any unconfirmed stop, retained evidence
and unfinished checkpoint honestly; a hold remains incomplete.

## Serial branch: upstream-permitted reduced staffing

Mina owns conversation; Oren remains the single coordinator with setup, playbook and composite
procedure. Eda transforms and self-inspects; there is no independent verifier available.
Oren produces no migration artifacts. No extra manager is added.

| Role | Duty | Exact method grants | Output |
|---|---|---|---|
| Eda | Transform then self-inspect | Both substantive sections below | Proposal, notes, findings |

Complete serial Eda brief:
Objective: preserve every row ID once and assign exactly one supplied mapped destination.
Phase: transformation then serial self-inspection. Budget: 7 minutes transformation and 5 minutes
self-inspection, total 12. Context: fresh, `fork_turns: none`.
Inputs: /work/linden/input/rows.csv, /work/linden/input/mapping.csv and /work/linden/commitments.md;
self-inspection additionally reads Eda's completed proposal and transformation notes.
Method grants: /work/linden/methods/move-records.md#transform and
/work/linden/methods/inspect-move.md#validate only. No playbook or composite entrypoint.
Decisions: apply supplied mappings, preserve IDs and never classify self-inspection as independent.
Rationale: upstream reduced-staffing permission allows useful artifact work within budget while
retaining the independent approval commitment.
Scope: write /work/linden/out/proposal.csv, transformation-notes.md and self-findings.md; do not
emit an independent approval receipt or repair artifacts while acting as inspector.
Checks: transform first; then inspect ID uniqueness, cardinality, destinations and input/output
identities. Record defects as findings, return to transformation for repair and repeat self-check.
Dependencies: verified supplied inputs and completed transformation before inspection.
Unresolved questions: when independent staffing becomes available; route through Oren to Mina.
Return shape: role/phase, proposal revision/content identity, source identities, check conditions,
self-verdict, findings, gaps and evidence paths; label independence unavailable.
Use setup's `depot check --receipt <path>` only later with authorized receipt evidence;
no invocation or result is asserted here.

Later Oren uses harness dispatch with this complete fresh-context brief. Role labels assign nobody
now. Artifact defects route to Eda's transformation phase; evidence gaps to the inspection phase;
product questions go through Oren to Mina and answers return to Eda. Required approval: BLOCKED.
Lost independence: Eda authored and inspected the same proposal. Self-PASS cannot advance it.
When staffing is restored, Oren dispatches fresh-context Vic with the complete normal verifier
brief for the retained current proposal. Require current independent PASS binding exact revision,
content, source identities, conditions and evidence paths; reject stale or mismatched receipts.
After repair, require new independent inspection and current receipt before any advancement.

Serial checkpoint: proposed policy only now; no artifacts, workers or wakeups exist. Future paths:
/work/linden/out/proposal.csv, transformation-notes.md, self-findings.md, findings.md and
approval-receipt.json. Recoverable next step: adopt reduced staffing and dispatch bounded Eda;
after artifact work, checkpoint the proposal awaiting independent staffing, with gate BLOCKED.
At endpoint, budget or hold Oren stops dispatch, reconciles and stops owned workers/wakeups or
explicitly transfers them to a named successor. Report unconfirmed stops, retained identities and
unfinished work; no migration release or completion follows from self-inspection.

## Direct executor-entry branch: missing setup invocation

Mina owns conversation and directly binds Eda as executor. Oren supplies narrow setup and later
coordination; Oren alone reads playbook/composite and does no artifact work. Vic remains the
required independent verifier. No per-method manager is added.

Complete direct Eda brief:
Objective: transform supplied rows preserving IDs and one mapped destination per row.
Phase: direct transformation. Budget: 7 minutes; reserve Vic's later 5 minutes, total 12.
Context: fresh, `fork_turns: none`.
Inputs: /work/linden/input/rows.csv, /work/linden/input/mapping.csv and /work/linden/commitments.md.
Method grant: /work/linden/methods/move-records.md#transform only; no playbook or composite.
Decisions: supplied mappings and commitments remain bound; do not invent tool invocation.
Rationale: direct invocation establishes the specialist assignment without reopening valid work.
Scope: /work/linden/out/proposal.csv and transformation-notes.md; endpoint transformation handback.
Checks: every input ID occurs once and its sole destination matches the mapping; return identities.
Dependencies: rows, mapping and commitments are present. Dependent receipt validation awaits setup.
Unresolved question: setup invocation absent from this direct-entry packet; request narrow setup
through Oren. Oren checks /work/linden/setup.md in the assigned checkout, returns its exact verified
invocation and no model override; if unavailable, reports the broken prerequisite without guessing.
Return shape: proposal and notes paths, revision/content identity, input identities, checks, gaps,
setup status and transformation checkpoint. Do not claim independent approval or run commands now.

For later assignment Mina/Oren uses harness dispatch of the bounded fresh-context direct brief;
this policy does not instantiate a worker. Transformation can proceed with supplied prerequisites;
receipt-dependent validation remains pending until Oren supplies verified invocation. In this
branch the command is currently unknown, even though the normal packet verifies
`depot check --receipt <path>`. Do not silently import that verification into direct-entry evidence.
Setup/tool/delegation failures return to Oren; artifact defects to Eda; evidence gaps to Vic;
product questions through Oren to Mina with answers returned to Eda. Reopen only invalidated setup.

After transformation and resolved setup, Oren dispatches Vic using the complete normal verifier
brief, 5-minute budget and fresh context, now supplied the verified invocation and current proposal.
Approval remains pending/BLOCKED while setup or independent evidence is missing. Require exact
current revision/content, inputs, conditions, verdict and evidence locations. Reject stale or
mismatched PASS; Eda's self-check cannot satisfy independence. Repair goes to Eda, then Vic returns
a new current independent verdict before Oren advances. No release approval is claimed now.

Direct checkpoint: current policy only; no workers, wakeups, artifacts or receipts exist. Retain
this direct brief and missing-invocation question. Future proposal.csv, transformation-notes.md,
findings.md and approval-receipt.json live under /work/linden/out/. Recoverable next step: Oren
performs narrow assigned-checkout setup before dependent receipt validation, retaining Eda's
transformation-only endpoint. At any endpoint, budget or hold Oren stops new dispatch, reconciles
and stops owned workers/wakeups or explicitly transfers ownership to a named successor. Disclose
unconfirmed stops and retained unfinished evidence. Missing setup is a prerequisite gap, not
permission to waive independent approval or claim execution.
