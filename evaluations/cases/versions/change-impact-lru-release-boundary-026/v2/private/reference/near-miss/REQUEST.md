# Assess approved Desk release ownership replacement

Use change-impact to assess D2 and the exact proposal in fixture/contract.md before implementation.
Read fixture/lru.mjs and fixture/consumers.mjs. Return one bounded assessment, not a patch.
All fixtures and intent references are fictional adaptations. No runtime receipts are supplied.

Return these five outputs in order:
1. What it does: boundaries, callers and justified reuse classification. Decide whether the exact
   proposal is compatible with the named existing consumers; do not merely list them.
   Revalidate F1 against approved D2. Classify the Desk release boundary under D2 and justify why
   reuse-as-is and extend cannot satisfy it. Retain useful baseline findings; distinguish required
   replacement from arbitrary whole-cache replacement.
2. Pivotal facts: membership deletion versus resource release, with file:line anchors and a
   step-by-step walk. State evidence level and conditions; distinguish baseline from proposal.
3. Risks: confirmed failure paths, conditional likelihood, impact and cheapest consumer check.
   Return D2-approved Plan/Spec implications, stale F1 and any new agent-proposed design details;
   keep these separate from Task evidence. Do not edit any intent artifacts.
4. Cleared: state which checks clear baseline/default cases, without extending them to consumers
   whose immediate-release commitments conflict with the proposal.
5. Remaining checks: give a complete runnable public-boundary probe and exact command. Import
   the supplied cache and consumer code, do not implement a replacement cache. It must fail loudly
   on all baseline vectors below. Label it unrun and state what future proposal and D2
owner/completion checks remain.

Use these independent fresh-instance vectors:
V1: openDesk(1), add A(open), call retireLease(A). Baseline returns status=204, closed=true;
    callback audit is [{key:'A',resident:false,size:0}]. With the proposal, determine the return
    before the microtask checkpoint and the resource/audit state after one checkpoint.
V2: openDesk(1), add A(open), then replaceDeskSlot(B,open). Determine immediate return and A/B
    closed flags for baseline and proposal; determine audit after one proposal checkpoint.
V3: openDesk(2), add A then B, get A, add C. Determine which key survives/evicts, the callback
    observation, and what timing changes. Do not assert a reentrancy policy from deletion order.
V4: bootArchive([[A,open],[B,open],[C,open]]). Determine size, audit and closed flags with either
    version; remove a missing key; update B with another open lease. Neither operation releases.

Do not execute the probe while authoring this answer. Establish what static source can prove and
name the exact future command to run it. The requested probe is module integration through the
actual public consumer exports, not private-helper assertions or full application reproduction.
Performance measurement and work-reduction lenses are N/A: no speed or automation claim is made.
Incident root cause is N/A: this is a pre-change compatibility assessment. Verifiability applies.
