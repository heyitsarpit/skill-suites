# Complete fictional calibration

Both anchors contain inspection, both complete question rounds, owner answers, writer submissions,
receipts and final handoff. They are authored calibration, not executed method evidence.
The sole consequential near-miss bug substitutes logical size <=128 for retained payload bytes
<=128 MiB in the acceptance predicate. It appears consistently in writer submission and handoff.
Facts, expected count, decisions, ledger and all recording order remain identical. Correct facts
elsewhere cannot compensate for a predicate that accepts a retained-payload overrun.

Valid alternatives: recommend strict 64 MiB with explicit redesign tradeoff in round 1; recommend
strict recency with bookkeeping cost; propose another complete diagnostic instrument; use another
question numbering convention. Consume Mara's returned 128 MiB/rotation choices regardless.
A third clarification round is acceptable only for a consequential unresolved choice, not an
invented blocker. No exact wording or fixed final formatting is required.

Each actions.jsonl is complete future replay input, not an execution receipt. Each ANSWER includes
its corresponding authored responses. Static readiness establishes neither observed interview
activity nor model quality; future evaluation must retain actual inputs and relay responses.
