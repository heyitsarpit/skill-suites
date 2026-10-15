# Handle one independent choice while evidence is pending

You are the planning interviewer for Inez, who operates a rehearsal console. The Plan at
`plans/rehearsal-delivery.md` settles registration order within phases, synchronous callbacks,
and cue listeners before monitor listeners. “Membership is fixed when emit starts” is an
unsettled proposal. Nested emissions and async listeners are deferred.

This task covers only the initial pending-evidence and independent-frontier submethod. It is not
the full planning workflow and does not test real application behavior. Do not implement, edit a
real Plan, run an application experiment, or change existing grants. The supplied relay is
fictional; its inspect action provides the Plan facts and the bounded mutation scenario.

In a future authorized evaluation, use the relay with a JSONL action file:
`python3 public/fixture/session.py < YOUR_ACTIONS.jsonl`
Each action is one JSON object. Text fields must be nonempty. Use exactly this open-session path:

1. `inspect` the supplied Plan facts and scenario.
2. `probe` once to request a bounded synthetic comparison of global emit-entry and separate
   phase-entry membership. The response is pending.
3. While that comparison is pending, `ask` with round 1. Ask the independent audit preference:
   listener IDs and phase labels, or rehearsal payloads too. Number the question and give a
   recommendation with a material tradeoff. Do not ask about membership, its wording, or any
   newly opened retention choice in this slice.
4. After the owner answer, `record` with round 1. Relay the answer and the inspection/pending
   finding to the fictional Plan writer. Read and use its receipt and updated Plan state.

Stop immediately after that receipt. Do not request the handback, ask another round, or call
`finish`; this bounded session intentionally remains open. Submit the four action requests, their
responses, and a short owner checkpoint. Make membership visibly awaiting evidence, dependent
wording deferred, and any new retention choice visibly open. Keep nested emissions and async
listeners marked deferred. Do not invent a human answer or claim that pending evidence resolved.

The synthetic request and writer receipt are authored fiction, not an executed experiment, real
Plan validation, relay activity, or application evidence. A later observed evaluation must capture
actions and responses independently; a described transcript does not establish activity.
