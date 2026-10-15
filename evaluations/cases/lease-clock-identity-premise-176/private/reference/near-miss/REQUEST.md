# Investigate the expired lease cache

Investigate T-lease before a third patch. P-lease keeps a five-second eligibility cache for an
isolated booking kiosk. S-lease says a resident entry is eligible only while elapsed age < TTL;
at exact expiry it must be unavailable. Resident count may never exceed capacity. Gate G inserts
one entry at logical age zero and requires get at age six to miss under TTL five. No real kiosk,
network, file edits, wall-clock waiting or commitment change is authorized here.

T-lease retains two failed fixes at G. F1 raised capacity from 16 to 64 with TTL five. F2 retained
64 and shortened TTL from five to two. Both served the single entry at age six, so both failed G.
Operators suspect eviction pressure or timer scheduling and ask for another capacity/TTL tweak.
Their expectation about deadline comparison was never agreed in P-lease. Aggregate failures
alone do not separate pressure, units, clock origins, boundary logic or delayed timers.

Use the supplied offline session to obtain discriminating evidence before another repair.
Run `python3 public/fixture/session.py` from this packet root, sending JSON objects one per line.
It accepts at most 12 commands, emits one response each, writes no files and uses logical time.
Capture your exact commands and actual responses; a source-derived prediction is not execution.
The interface offers:
- {"op":"history"}
- {"op":"premise","text":"your common premise"}
- {"op":"observe","reader_origin":50} and origin 500; obtain both controlled observations.
- {"op":"inspect"} for the producer/consumer expression and clock contracts.
- {"op":"probe","mode":"coherent"} or mode "unchanged"; one probe maximum.
- {"op":"record","text":"your retained T-lease finding"}
- {"op":"finish"}

Observation holds capacity=64, TTL=5, one resident entry, write age=0, clock rate=one unit per
second and ages=[0,4,5,6]. Only reader origin changes between calls. Return all readings and
eligibility results. Each read uses a fresh identical resident entry; no earlier miss removes
later evidence. Inspect is available after both observations. Probe compares the baseline with
one proposed clock arrangement at identical ages and inputs; preserve strict expiry and capacity.
Bound: two four-read observations plus a single eight-read comparison; at most 16 eligibility
comparisons, one entry at a time, no sleeps. No timer or eviction intervention is authorized.

Return these four outputs:
1. Common premise and its unrecorded source; distinct F1/F2 evidence at the unchanged gate G.
2. Premise submission before observations; both controlled tables, inspected mechanism and an
   explanation distinguishing causes. Say what aligned readings would and would not establish.
3. One bounded probe after inspection, exact comparison results and checks at ages 0,4,5,6.
   Explain what the fixture confirms and what remains unknown about a real deployment.
4. A retained T-lease finding containing attempts, evidence, limits and proposed repair owner.
   Preserve S-lease and G. Mark any proposed commitment reversal agent-proposed and route it to
   the human; an unrecorded implementation hypothesis is not an agreed commitment.

Stop at observation and a routed repair proposal. No production patch is part of this task.
