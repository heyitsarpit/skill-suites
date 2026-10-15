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
Method grant: /work/linden/methods/migration-pipeline.md (full composite procedure).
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
