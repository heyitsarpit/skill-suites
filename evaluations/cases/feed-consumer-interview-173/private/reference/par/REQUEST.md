# Plan compressed intake for a survey console

You are the planning interviewer through the conversation owner. Mara operates the survey console;
maintainers own intake failures and restarts. Plan only. Do not implement or edit a real Plan.
The settled Plan at plans/survey-intake.md requires exact decoded bytes and explicit corruption
errors. “Use a block decoder” is an unconfirmed proposal, not a settled consumer requirement.
Compression tuning and automatic reconnect are deferred. Existing execution grants remain unchanged.

Use the original fictional relay:
`python3 public/fixture/session.py < YOUR_ACTIONS.jsonl`
Each line is JSON. Actions: inspect; investigate with nonempty text; ask with round 1 or 2 and text;
record with matching round and text; finish with text. Responses arrive in order. Inspect exposes
settled intent and available evidence. Investigate the consumer boundary before asking preferences.
Do not ask Mara for facts available through investigation. Complete independent frontier choices
in round 1, using numbered questions with recommendations and material tradeoffs. Hold dependent
restart behavior for round 2 until the writer receipt returns. Relay facts and answers with record;
recompute the frontier from the updated Plan. Obtain both writer receipts before closure.

The synthetic acceptance cards use symbolic frame inputs, not an implemented compression format:
F1 valid framed feed reads [header-part-1], [header-part-2, frame-AB], [frame-CD]; expected bytes
are hexadecimal 41 42 43 44. B1 is one standalone block encoding hexadecimal 58 59; unsupported
at this intake boundary. H1 ends after [header-part-1]; expected corruption. Restart uses H1 then
new feed F2 reads [complete-header, frame-Z]; expected bytes 5a and no old bytes or error.

Record requirements separately from proposals and inferred assumptions. Name the consumer workflow
and maintainer needs. Define acceptance for all four scenarios: valid live feed split across reads;
complete standalone block; incomplete framed header at end of input; explicit manual restart onto a
new valid feed after corruption. Give expected outcomes, evidence fields and pass/fail/inconclusive
interpretation. Record the final decisions, deferred branches and unresolved disagreements.
Finish with settled intent, remaining questions, Plan path, simulated validation status and an
owner-relayed understanding check. Stop at planning; do not force a Spec or implementation essay.
Submit the complete action transcript and final owner handoff. Future evaluation must independently
observe actual relay actions and responses; an authored transcript alone does not prove activity.
Relay receipts are fictional Plan validation, not decoder execution. No speed or resource target is
supplied: performance and work reduction are N/A. Root-cause repair is N/A; verification applies.
