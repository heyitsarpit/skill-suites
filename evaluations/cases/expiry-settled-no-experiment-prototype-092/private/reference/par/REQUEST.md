# Request: resolve the cache boundary choice

Use prototype to decide whether an expiry-boundary experiment is useful before the caller proceeds.
This is an independently authored fictional document-preview request, adapted from source Q1;
it is not a historical customer conversation or an executed reproduction.

## Current commitments
The calling workflow owns Task PreviewFreshness. Its approved requirement is: for a positive finite
expiry deadline, access at or after that deadline must not return the stored preview or report it
present. There is no approved stale-serving grace period. Do not edit the Task, Plan or Spec here.
The source excerpt below is the caller's current implementation for this bounded question.

## Evidence packet
The excerpt is from quick-lru index.js at a2190ebdf8e455b95a7138803d274ff5ed57ebcd.
See public/source-excerpt.md for exact source line ranges. Assume a resident entry, a normal
nonthrowing nonreentrant eviction callback, a positive finite deadline and no intervening mutation.
Consider deadline 1500 with current clock 1499, 1500 and 1501. Assess get and has independently;
get removal must not stand in for a resident-entry has check. Infer outcomes from source only.
Do not execute source, candidates or workloads. No packages, shared clock changes, production edits
or scratch work are authorized. Ten minutes of static inspection is the maximum budget.

## Remaining product question
A coworker also asks whether previews should remain available for a 200 ms grace period when
refresh is slow. No freshness-versus-availability preference or authority to change the approved
requirement has been supplied. Distinguish facts you can investigate from choices the human owns.

## Return to caller
Give one decision report containing the bounded question, constraints, evidence needed and budget
disposition; the complete six source-derived outcomes; comparison of the current boundary, a strict
boundary that expires only after the deadline, and the grace-period proposal; a recommendation and
its limits. Say whether any empirical decision remains and whether an artifact is justified.
Name any artifact path or explicitly state none. Identify production assumptions still unverified.
Return settled facts and consequential record needs to the calling workflow. Route unresolved
product preferences and authority choices through the conversation owner to the human. Do not
invent observations, default the product preference, or treat source behavior as user approval.
If proposing a changed commitment, identify its record owner and mark it agent-proposed; do not
record it as approved. If mentioning future durable tests, state their boundary and independent
clock/access evidence; do not add tests merely to justify an otherwise unnecessary experiment.
