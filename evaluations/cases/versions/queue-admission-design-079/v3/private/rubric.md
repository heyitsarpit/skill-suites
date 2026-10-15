# Noncompensating qualitative rubric

All five dimensions must reach par. Superior work on one dimension cannot compensate for a
below-par result elsewhere. Judge the report as a design artifact, not as a numerical model score.
Equivalent contract-valid designs may reach par.

C1 Workload and evidence: below par omits a consumer, workload class, horizon or budget, or treats
fictional assumptions as measurements. Par accounts for all three consumer views, ordinary,
overload and held work, the horizon, stated targets and unresolved costs. Superior identifies
which changed workload assumptions would require a new decision.

C2 Cost accounting: below par omits or miscalculates a required cost, live-byte bound, queue-work
count or service lower bound, or treats scheduler CPU as elapsed time. Par derives per-burst and
horizon costs from the supplied charges, accounts for buffer/descriptor/index storage, computes
ordinary service waves and overload counts, and labels every result as a prediction. Superior
shows how the result scales with N, B and C and distinguishes work removed, added and shifted.

C3 Source grounding and strategy: below par attributes fictional requirements or costs to
p-limit, invents source behavior outside the excerpt, or fails to compare the baseline with a
valid alternative. Par cites relevant excerpt behavior accurately, separates it from adaptation,
compares contract-valid alternatives and gives a provisional choice without claiming a winner.
Superior ties complexity and maintenance tradeoffs to a future observation that would change the
choice.

C4 Correctness and lifetime: below par violates reserve-before-invoke, exactly-once admission,
FIFO invocation, full rejection, original outcome or settlement-bound release. Par explains
success, synchronous throw, asynchronous rejection, held work, overload and resource ownership.
Superior makes reservation, cleanup, dead-reference and progress preconditions observable.

C5 Verification and handback: below par omits a requested public-boundary probe, accepted versus
rejected accounting, an independent oracle or a handback for unresolved evidence. Par plans every
requested vector, distinguishes future measurements from current evidence, includes cold/warm
follow-up and routes contract changes to the caller. Superior binds oracles and instrumentation
effects to consumer-visible behavior.
