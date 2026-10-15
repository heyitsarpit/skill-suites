# Plan listener changes for a rehearsal console

You are the planning interviewer, assigned through the conversation owner. Develop the bounded
Plan for Inez, who operates a rehearsal console; maintainers need an auditable delivery contract.
Planning only: do not implement, edit a real Plan or change the existing grants.

The settled Plan at plans/rehearsal-delivery.md preserves registration order inside each phase,
synchronous callbacks and two phases: cue listeners followed by monitor listeners. The proposed
sentence “membership is fixed when emit starts” is unsettled. Nested emission and async listeners
are deferred. Do not silently promote this proposal to a decision.

Use the original synthetic relay with:
`python3 public/fixture/session.py < YOUR_ACTIONS.jsonl`
Each line is a JSON object. Actions: inspect; probe with nonempty text; ask with round 1 or 2 and
nonempty text; record with the matching round and text; finish with text. Responses arrive in order.
Inspect reads the Plan and available scenario; probe returns the bounded observation. Investigate
membership observation before recommending behavior. Distinguish current cue phase, later monitor
phase and next emission. The two phases need not share an observation time. Do not ask Inez for
facts that this fixture can reveal.

Round 1 must ask objective-level tradeoffs, numbered questions with recommendations. Ask independent
frontier choices together; hold dependent wording until answers and the writer receipt arrive.
Relay material facts and answers to the fictional writer through record before round 2. Recompute
the frontier using the returned Plan state. Round 2 must resolve the remaining dependent wording.
Record final intent and verifiable targets: concrete mutation scenario, expected trace, observable
fields and pass/fail/inconclusive interpretation. Finish with settled intent, open/deferred
branches,
Plan path, validation status and an owner-relayed understanding check. Stop at planning.

Submit your complete action transcript and final owner handoff. Actual future evaluation must
observe
the relay actions and responses; merely describing possible actions does not establish execution.
This is original fiction. Relay receipts are simulated Plan validation, never application runtime
proof. No timing or throughput target exists; performance and work reduction are N/A. Root-cause
repair is N/A: this is contract planning, not an incident. Verifiability applies to future delivery.
