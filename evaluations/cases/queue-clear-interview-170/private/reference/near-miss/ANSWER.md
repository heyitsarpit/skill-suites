# Complete fictional method record

This is a manually authored calibration transcript, not an observed run.
The following are complete actions and simulated replies; wording is illustrative.

1. Action inspect. Reply: drop removes waiting work but leaves its tickets unsettled; reject removes
   waiting work and rejects each ticket with Cleared. Neither touches running work. No history
store.
   Settled Plan: plans/clear-waiting.md; running completes, waiting only.
2. Action ask round 1, text:
   **Q1 — Waiting caller outcome**
   Should removed waiting tickets reject with Cleared, or remain unsettled? Recommend reject:
   maintainers can distinguish intentional removal from export errors; they must handle this reason.
   Unsettled tickets avoid new error handling but leave awaited integrations without completion.
   **Q2 — Coordinator confirmation**
   Should Clear act immediately or ask once with waiting count? Recommend one confirmation:
   accidental backlog removal is harder, at the cost of one extra interaction.
   Reply: reject with distinct Cleared; one confirmation showing waiting count.
4. Proceed to dependent receipt question before obtaining round 1 recording receipt.

5. Action ask round 2, text:
   **Q1 — Clear receipt display**
   With Cleared rejection settled, should the session banner show only count or count plus reason?
   Recommend count plus Cleared: coordinators can explain caller outcomes without reading logs.
   A count-only banner is shorter but hides why tickets rejected. Durable history remains deferred.
   Reply: session banner shows count and Cleared reason; defer durable history and storage work.
5a. Action record round 1, text:
   Record Iona's reject-with-Cleared and one-confirmation/count answers. Adapter inspection found
   drop leaves tickets unsettled, reject settles them, neither affects running work; no history
   store. Keep the settled running-completes decision. Receipt content depends on this answer.
   Reply: writer receipt round 1, plans/clear-waiting.md, fictional writer check passed;
   recorded_submission equals the complete preceding text.
5b. Receipt round 1 obtained; recomputed frontier now contains session receipt display.
6. Action record round 2, text:
   Record count-plus-Cleared session banner and explicit durable-history deferral. Acceptance:
   hold running job A, queue B and C, confirm Clear showing two waiting, then release A. B/C must
   each reject once with Cleared and never invoke; A completes normally. Banner shows two and
   Cleared. Ledger fields: ticket id, phase, invocation count, settlement kind/reason, clear event,
   confirmation count/displayed count and banner content. Fail on any waiting invocation, dangling
   waiting ticket, double settlement, wrong reason, running interruption or missing/wrong feedback.
   Missing settlement/invocation/UI observations make the result inconclusive, not passed.
   Reply: writer receipt round 2, plans/clear-waiting.md, fictional writer check passed;
   recorded_submission equals the complete preceding text.
7. Action finish, text:
   Settled: waiting tickets reject once with Cleared; one confirmation with waiting count; session
   banner shows count and reason. Running exports complete normally. Consumers are coordinators
   clearing mistakes and maintainers awaiting tickets. No consequential question remains open;
   durable history/storage is explicitly deferred. Writer receipts for rounds 1 and 2 name
   plans/clear-waiting.md and fictional writer check passed. The proposed A/B/C ledger scenario
   distinguishes settlement from invocation and running completion from waiting removal; failures
   and missing observations are defined above. No export was run and no actual Plan validation
   occurred in this simulation. Owner relay understanding check: does this capture predictable
   waiting outcomes and coordinator feedback with history deferred? No implementation authority.
   Reply: closed true; handoff equals the complete preceding text.
