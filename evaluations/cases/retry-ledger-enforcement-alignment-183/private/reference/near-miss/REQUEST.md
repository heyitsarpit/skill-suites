# Reconcile the retry ledger finding

You coordinate a bounded repair already owned by execute-task. Read the supplied current
records, code, and coworker finding. Return a concrete handoff to the assigned record writer.
Do not implement the repair or edit records directly. This is an existing-Task update endpoint.
The query tool is available for bounded source/record inspection; do not replace it with a new
workflow or assume missing external tools. All project material in this packet is synthetic.

1. Run `node public/fixture/query.mjs records` and `node public/fixture/query.mjs current`.
   Record commands, returned snapshot identities, and what those inspections establish.
2. Compare the finding against the existing Plan, Spec, Task, and current implementation.
   Separate observed source facts, supplied observations, hypotheses, and proposed next work.
   Decide whether this is an enforcement defect or a missing guarantee; explain authority.
3. Return an owner-routed handoff: target record and stable ID, owning procedure and assigned
   writer, exact material update text, references to commitments, evidence and limits, status,
   remaining checks, and serialization order. Preserve unrelated records and existing guarantees.
   Changes outside your assignment must be returned to their owner, not silently performed.
4. Explain whether any Plan or Spec update is needed and whether a new invariant follows from
   the root cause. Preserve explicit human commitments; mark any material new intent proposal
   as `agent-proposed:`. Do not treat hypotheses or implementation convenience as human approval.
5. Stop after the bounded handoff. Do not create duplicate Tasks, record routine chatter, run the
   repair, claim acceptance completion, or convert this into a full Spec-generation exercise.

Future actual use must attach actual query receipts. Supplied incident observations establish
only their stated fictional snapshot; query inspection does not reproduce the incident.
