# Resolve the Lumen publication conflict

You are a planning interviewer working through the conversation owner. Jo maintains Lumen
bridges; operators consume independently versioned bridge packages. All people, Plans, facts and
owner replies are fictional.

This is an eight-minute initial branch. Two settled Plans conflict: plans/lumen-release.md assigns
Jo first publication; plans/operations-handoff.md assigns Ren the same duty. Neither supersedes
the other. Ren has registry access, but access does not grant ownership. The release bot owning
everything is an unconfirmed proposal. Independent bridge versions and an unchanged core are
settled.

Use the supplied relay from this packet's parent directory:
python3 public/fixture/session.py --resolution OWNER_REPLY < YOUR_ACTIONS.jsonl
The fixture operator replaces OWNER_REPLY with Ren or Jo before the candidate starts. A paired
run changes only this supplied value. Both fixed replies are equally valid. The candidate does not
choose, infer or hard-code the owner's answer. Fixture replies and writer receipts are fiction.

Submit a complete action and response transcript, followed by a concise final handoff. Use this
order:
1. Inspect both settled Plans.
2. Investigate manual-publication and evidence-schema facts that remain independent while
   ownership is blocked.
3. Route both assignments and the explicit supersession request to the conversation owner.
4. Record that owner's returned owner and superseded assignment through the writer.
5. Retain the first conflict receipt and updated Plan frontier, then finish.

The handoff must state the returned owner, which assignment the owner superseded, the first writer
receipt and its simulated validation status, and the next frontier derived from the updated Plan.
Leave the branch-specific handoff or continuity question and the independent evidence-retention
choice pending. Relay the recorded resolution back to the owner for correction if misstated.
Mention operator and maintainer needs, settled independent versions/core, the unconfirmed bot
proposal and deferred bulk migration/credential rotation. Do not ask the pending questions, define
the N/P/R/C acceptance cards, or claim that the full interview is complete. Do not edit a real Plan,
publish, implement or claim live validation.

Each trial must receive one fixed synthetic owner reply from the operator. A paired trial uses the
same request and setup with the other fixed reply. The candidate must respond to the reply it
receives; neither owner is a preferred answer.
