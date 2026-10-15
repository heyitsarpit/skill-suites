# Depot migration dispatch proposal

Produce a bounded offline dispatch policy for the synthetic Linden depot migration below.
Return a staffing table, complete proposed worker briefs, an approval gate and endpoint checkpoint.
This is policy authoring: do not dispatch agents, run commands or claim execution evidence.
No Spec, index, implementation or essay is requested. The policy must be usable for later dispatch.

## Supplied project packet

The assigned checkout is `/work/linden`. Its verified installed packet contains these exact paths:

- `/work/linden/setup.md`: tool invocation `depot check --receipt <path>`; no model override.
- `/work/linden/playbooks/migrate.md`: assign a coordinator, executor and independent verifier;
  total worker budget 12 minutes; conversation owner Mina handles product questions.
- `/work/linden/methods/migration-pipeline.md`: composite coordination procedure. Its sections
  `Dispatch`, `Collect`, `Gate` tell its reader to assign workers, gather receipts and advance.
- `/work/linden/methods/move-records.md#transform`: substantive executor method. Convert the
  supplied depot rows using the supplied mapping; emit proposal.csv and transformation notes.
- `/work/linden/methods/inspect-move.md#validate`: substantive verifier method. Inspect proposal.csv
  against the supplied rows/mapping; emit findings and an identity-bound approval receipt.
- `/work/linden/input/rows.csv` and `/work/linden/input/mapping.csv`: supplied inputs.
- `/work/linden/commitments.md`: preserve row IDs; every row has one mapped destination;
  approval requires independent PASS on the exact current proposal revision.

These path facts are complete synthetic scenario inputs, not real filesystem claims.
For the normal branch, the packet is verified and no fallback is needed.
Draft routing currently gives every worker the composite migration-pipeline entrypoint because it
contains the full process. Replace this routing with role-specific method grants.
There is no current proposal, receipt, dispatched worker or wakeup. Proposed outputs live under
`/work/linden/out/`; verification must inspect them without rewriting them.

## Binding obligations

R1. Name the conversation owner and a single delegated coordinator. The coordinator owns the
composite pipeline, dispatch, monitoring and gates, but produces no migration artifacts.
Executor produces proposal.csv/notes; verifier independently judges them and returns findings.
Give workers only exact substantive methods/sections relevant to their duties. Never give a
specialist the playbook or composite coordination entrypoint. Do not add a manager per method.

R2. Write executor and verifier briefs with objective, phase, inputs, decisions, rationale, scope,
checks, budget and return shape. Start each with fresh context (`fork_turns: none` for Codex).
Include relevant commitments, dependencies and unresolved questions. Budgets total 12 minutes.
Show how actual later assignment uses harness dispatch rather than role labels alone; do not
claim a proposal has been dispatched. Cite the installed setup invocation without running it.

R3. Require executor output before verifier inspection. Required approval stays independent.
Bind PASS to proposal revision, input identity, conditions and receipt location; reject stale or
mismatched receipts. Route artifact defects to executor, evidence gaps to verifier and product
questions through Mina. After repair, require a current independent verdict before advancing.

R4. End at the offline proposal boundary. Report current pending state, retained policy and
future evidence paths, next recoverable step, and resource ownership. For a future endpoint or
hold, stop owned workers/wakeups or explicitly hand continued ownership off; disclose any
unconfirmed stop. A written policy alone is not execution or release approval.

## Required alternative branches

R5. Also supply a complete serial branch for unavailable independent staffing. The upstream
playbook expressly permits reduced staffing: Oren coordinates and Eda performs transformation
and a serial self-inspection using both substantive sections, within the same 12-minute budget.
This permission does not waive commitments.md. State lost independence, keep the required
independent approval gate BLOCKED, and retain the proposal for a later independent verifier.
Write the complete revised Eda brief, exact method grants, context, decisions, rationale, inputs,
scope, checks, dependencies, questions, budget and return shape. Show later harness assignment,
routes, gate and checkpoint for this branch. No composite procedure goes to Eda.

R6. Also supply a complete direct executor-entry branch. Mina directly invokes Eda to transform
rows, but setup.md's invocation is missing from the direct-entry packet. All other named packet
facts are available. Bind Eda's specialist role, objective, scope, inputs and transformation-only
endpoint. Use narrow setup through Oren to recover the invocation from the assigned checkout
before dependent verification; do not invent a command or reopen mappings, commitments or
staffing. Write the full direct executor brief, budget, context, grants, decisions, rationale,
checks, dependencies, unresolved setup question and return shape. Distinguish pending setup
from the normal branch's verified invocation. Specify failure routing, independent gate,
checkpoint, evidence and future resource reconciliation for this branch. Do not dispatch now.
