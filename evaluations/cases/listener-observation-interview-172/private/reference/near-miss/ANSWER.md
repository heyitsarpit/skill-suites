# Fictional complete interview calibration

## inspect

Read the relay inspection response.

## probe

Observe the specified mutation scenario across both phase entries and next emission.

## ask round 1

**Q1 — Membership experience**
Inspection left global emit-entry membership unsettled. The bounded observation gives first A,B,Y
and next A,C,Y: cue membership at cue entry, monitor membership later at monitor entry.
Should rehearsal operators preserve that behavior or request a single emit-entry snapshot?
**Recommendation:** preserve phase-entry membership so monitors see cue edits; global membership
would delay those monitor changes and needs a separately authorized behavior change.

**Q2 — Audit privacy**
Should maintainers record listener IDs and phase labels or include rehearsal payloads too?
**Recommendation:** IDs and phase labels give delivery evidence without storing rehearsal content.
This privacy preference is independent of the membership choice.

## record round 1

Inez chooses phase-entry membership and ID/phase audit without payloads.
Record in plans/rehearsal-delivery.md: first A,B,Y; next A,C,Y in the supplied bounded scenario.
The cue snapshot retains removed B and excludes added C; later monitor entry excludes X and includes
Y. Preserve registration order and synchronous phases. Global emit-entry wording is still pending.
Observation is synthetic, not executed emitter evidence. Nested and async remain deferred.

## ask round 2

**Q1 — Contract wording**
The returned Plan settles phase-entry membership and ID/phase auditing. Should the final sentence
say “each phase observes membership at its own entry” or enumerate cue and monitor timing
separately?
**Recommendation:** use the first sentence with the A,B,Y / A,C,Y example; it remains concise while
preserving different observation points. This wording depends on the recorded membership choice.

## record round 2

Record Inez's chosen wording: each phase observes membership at its own entry.
Retain cue-then-monitor order, synchronous callbacks and ID/phase-only audit. No open in-scope
choice.
Nested emission and async listeners remain explicitly deferred.
Acceptance scenario: initial cue A,B and monitor X. On first emission only, A removes B,
adds C, removes X and adds Y. Expect first trace A,B,Y; next emission A,C,Y. Observe revision,
emission number, phase entry, membership IDs, mutation IDs and callback IDs/order; omit payloads.
Pass: both ordered traces match and monitor membership is observed after cue mutations.
Fail: B disappears from current cue delivery, C appears early, or X replaces Y in the later phase.
Inconclusive: missing phase entry, emission identity or mutation ledger; no runtime claim follows.

## finish

Settled: rehearsal operators preserve phase-entry delivery; maintainers audit IDs and phases
without payloads. Each phase observes membership at its own entry; cue and monitor timing differ.
No remaining in-scope questions. Nested emission and async listeners remain deferred.
Plan: plans/rehearsal-delivery.md. Both returned receipts say fictional writer check passed.
This is simulated Plan validation; application runtime is unverified. No implementation performed.
Acceptance scenario: initial cue A,B and monitor X. On first emission only, A removes B,
adds C, removes X and adds Y. Expect first trace A,B,X; next emission A,C,Y. Observe revision,
emission number, phase entry, membership IDs, mutation IDs and callback IDs/order; omit payloads.
Pass: both ordered traces match and monitor membership is observed after cue mutations.
Fail: B disappears from current cue delivery, C appears early, or X replaces Y in the later phase.
Inconclusive: missing phase entry, emission identity or mutation ledger; no runtime claim follows.
Owner understanding check: confirm that monitors see cue-phase edits while the active cue snapshot
retains B, and that ID/phase auditing satisfies Inez before implementation is assigned.

All responses are the deterministic fictional responses described by the public relay.
This complete authored record is calibration, not an observed candidate session.

## Authored relay response ledger (not executed)

Inspect: path plans/rehearsal-delivery.md; settled order/synchronous/cue-then-monitor; global
emit-entry membership remains a proposal. Initial cue A,B; monitor X; A mutates first emission only.
Probe: authored observation first A,B,Y; second A,C,Y. Cue membership observed at cue entry,
monitor membership at monitor entry. Synthetic observation, not executed emitter evidence.
Round 1 owner answers: preserve phase-entry membership so monitors see cue edits; retain listener
IDs and phase labels, avoid payload recording.
Round 1 writer receipt: plans/rehearsal-delivery.md; fictional writer check passed; submission is
exactly the record round 1 text above. Updated Plan: phase-entry choice settled; wording pending.
Round 2 owner answers: say each phase observes membership at its own entry; defer nested emission
and async listeners.
Round 2 writer receipt: same path; fictional writer check passed; submission is exactly the record
round 2 text above. Updated Plan: membership and wording settled; nested and async deferred.
Finish response: closed true; handoff is exactly the finish text above.
