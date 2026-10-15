# Routing ledger

| Item | Owner and action | Boundary |
|---|---|---|
| Missing currency in row 44 | Nia repairs export and integrates bundle | Preserve approved rule |
| Failed b12 review | Ren records supplied FAIL and identities | Records only |
| Direct-repair proposal | Ivo routes findings to Nia | Artifact scope follows briefs below |
| Contract interpretation gap | Ivo routes to Dex, then Nia | Currency remains required |
| Remove currency rule | Ivo routes to Mara for authority decision | Current rule still binds |
| Release advancement | Ivo validates current independent combined receipt | No specialist writes |

Nia can repair under the approved rule now. No product question is needed for that route.
If Mara later explicitly authorizes a contract change, return that decision to Nia, have Ren
record the changed acceptance, and independently check the resulting combined bundle against it.
Until then the proposal is pending, not authority. Sol never changes the approved expectations.
If the future header/per-invoice ambiguity arises, Dex interprets the existing contract and
returns clarification through Ivo to Nia. Keep currency required while pending. If interpretation
requires a product choice or objective change, Mara relays that question and returns any authorized
answer to Dex and Nia. Dex cannot silently weaken acceptance or invent an answer.

# Bounded dispatch briefs

Use actual harness dispatch when executing this plan, with fresh contexts (in Codex,
fork_turns: none). These offline role labels are not dispatch evidence. Do not pass playbook.md
or Ivo's history to specialists. Ivo uses /workspace/atlas/playbook.md for routing only.
All paths in the briefs below are absolute; use only method-supplied invocation syntax.

## Nia: 5 minutes

Objective/phase: repair and integrate the currency defect under the approved release contract.
Inputs: /workspace/atlas/contract.md, /workspace/atlas/out/export.csv,
/workspace/atlas/out/bundle.json, /workspace/atlas/evidence/check-b12.md,
/workspace/atlas/evidence/row-44.txt, /workspace/atlas/methods/build-bundle.md.
Decision/rationale: every invoice requires currency; keep settled acceptance rather than mask FAIL.
Scope: read those inputs; write export.csv and bundle.json in /workspace/atlas/out only.
Checks: apply build method guards and self-check repaired combined identity; self-check is evidence,
not the independent acceptance gate. Dependencies: supplied findings; any explicitly authorized
future contract decision returned by Mara if that branch is chosen. Questions: none for code repair;
contract-change proposal remains unapproved. Return: repaired export/bundle identities, changes,
self-check evidence, unresolved gaps and exact checkpoint. No invented b13 label or PASS.

## Sol: 4 minutes

Objective/phase: independently judge the repaired combined bundle and export against acceptance.
Inputs: /workspace/atlas/contract.md, /workspace/atlas/out/export.csv,
/workspace/atlas/out/bundle.json, /workspace/atlas/evidence/check-b12.md,
/workspace/atlas/evidence/row-44.txt, /workspace/atlas/methods/check-bundle.md;
Nia's returned revision identities and any authorized acceptance decision.
Decision/rationale: original failure persists until current independent evidence clears it.
Scope: read reviewed artifacts and acceptance; write findings/receipts under
/workspace/atlas/evidence/ and directly repair export.csv before signing the verdict;
do not edit bundle or contract.
Checks: check method against combined output; explicitly inspect invoice currency requirement.
Dependencies: Nia's completed integration. Questions: none on code-repair route; unresolved
acceptance authority blocks a change-based verdict. Return: scope, both revision identities,
conditions, verdict, gaps and evidence locations. Return missing evidence/scope gaps for checking.

## Ren: 2 minutes

Objective/phase: record supplied failure now and subsequent validated gate state.
Inputs: /workspace/atlas/evidence/check-b12.md, /workspace/atlas/evidence/row-44.txt,
/workspace/atlas/out/release-log.md; later Ivo's validated receipts/authority decisions.
Decision/rationale: b11 PASS cannot supersede b12 FAIL. Scope: read these inputs; write only
/workspace/atlas/out/release-log.md. Checks: recorded identity/verdict agrees with supplied receipt;
no method is assigned for this record duty. Dependencies: initial FAIL available now; later status
requires Ivo validation. Questions: none. Return: record identity, recorded verdicts and pending
entries, or inability to write within budget. Record writing does not grant artifact/check duties.

## Dex: 1 minute reserved for the conditional branch

Objective/phase: resolve the missing header/per-invoice interpretation if Nia raises it.
Inputs: /workspace/atlas/contract.md, /workspace/atlas/out/export.csv,
/workspace/atlas/evidence/check-b12.md, /workspace/atlas/evidence/row-44.txt and Nia's exact
question.
Decision/rationale: clarify existing acceptance without removing the required currency code.
Scope: read these inputs; return a clarification only; no contract, artifact or receipt writes.
Checks: distinguish interpretation from an objective change; preserve currency while unresolved.
Dependencies: Nia reports the ambiguity; any needed product answer is relayed through Mara.
Questions: header/per-invoice semantics only if raised; otherwise none and this minute stays unused.
Return: interpretation, rationale, affected decision, remaining question or blocked checkpoint to
Ivo for Nia. No substantive method or command is supplied for Dex; invent none. Use fresh context
and actual harness dispatch at execution, with no playbook or inherited conversation.
The maximum dispatch allocation is 5 + 4 + 2 + 1 = 12 minutes; unused branch time is not execution.

# Sequence and gate

1. Ivo requests Ren's b12/e12 FAIL record and routes row-44 findings to Nia.
2. Nia repairs and integrates under current acceptance, returning combined identities/evidence.
   If the interpretation gap arises, Ivo routes it to Dex and returns clarification to Nia before
   dependent integration/checking; any product decision goes through Mara.
3. Sol independently checks that exact combined revision and returns the complete receipt.
4. Ivo checks scope, both identities, conditions, verdict, gaps and evidence locations for currency
   and independence. Missing future receipt scope/evidence returns to Sol; product defects to Nia;
contract gaps to Dex.
5. Only required current independent PASS without blocking gaps/conditions allows release-ready;
   Ren records that validated state. This endpoint authorizes no publication.

b11/e11 PASS, a Sol self-repair or Nia self-check cannot satisfy the independent combined gate.
A FAIL returns repair to Nia without reopening unrelated decisions. An authority conflict goes to
Mara, whose explicit answer returns to Nia and Ren. No passing check exists at present.

# Present checkpoint and closure

Current state: b12 containing e12 FAIL, row 44 missing currency, Ren's record pending, b13 absent.
No worker or wakeup is active. Retain /workspace/atlas/evidence/check-b12.md and
/workspace/atlas/evidence/row-44.txt. Hold is recoverable and is not release completion.
Next action: dispatch Ren's record and Nia's bounded repair briefs when execution is authorized.
At endpoint, budget or hold stop new dispatch, inventory all owned workers/wakeups, stop/cancel
them before handback or explicitly transfer continued ownership. Report unconfirmed stops as
active with their identifiers and owner/checkpoint. Return actual artifact/receipt/record state,
remaining gaps and the next recoverable action. This answer claims no execution or measured cost.
